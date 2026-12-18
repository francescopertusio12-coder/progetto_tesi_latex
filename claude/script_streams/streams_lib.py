"""
Funzioni comuni per il post-processing del run STREAmS sul CRM (sezione 2.9 della tesi).

Usato da coeff_streams.py, cp_streams.py, plot_cp_streams.py, plot_conv_streams.py,
tab_streams.py: tenere questo file nella stessa cartella degli script.
Richiede numpy (pandas, se c'e', solo per leggere piu' in fretta il csv delle facce).
"""
import os
import re
import sys
import glob
import numpy as np

# ----------------------------------------------------------------- grandezze di riferimento
ALPHA_DEG = 2.38
S_REF = 191.845            # m^2, semimodello
C_REF = 7.005              # m
B2 = 29.3815               # m, semiapertura (y = eta * B2)
X_MRC = (33.678, 11.906, 4.520)   # centro dei momenti (25% MAC), m
# corrente asintotica (stato_tesi, sezione 3): gas perfetto, R = 287
P_INF, T_INF, U_INF, R_GAS = 4022.0, 310.83, 300.3059, 287.0
RHO_INF = P_INF / (R_GAS * T_INF)
Q_INF = 0.5 * RHO_INF * U_INF ** 2

STATIONS = ["201", "283", "502", "603", "846", "950"]
ETA = {s: float("0." + s) for s in STATIONS}

# estremi x delle sezioni Fluent (m): bordo d'attacco e d'uscita a ogni stazione
XEXT = {
    "201": (27.3544, 37.5179),
    "283": (29.1898, 37.9440),
    "502": (34.0894, 40.3987),
    "603": (36.3492, 41.9321),
    "846": (41.7857, 45.6211),
    "950": (44.1125, 47.2001),
}

# Fluent SA, baseline, alpha 2.38 (stato_tesi, sezione 8). CD in counts.
FLUENT_SA = {
    "total": dict(CL=0.50523427, CD=276.96, CDp=153.03, CDf=123.95, CM=-0.051173),
    "fuselage": dict(CL=0.06092, CDp=43.69, CDf=57.35, CM=+0.04899),
    "wing": dict(CL=0.46000, CDp=114.34, CDf=53.49, CM=-0.16047),
    "tail": dict(CL=-0.01569, CDp=-2.72, CDf=13.10, CM=+0.06035),
}
for _k in ("fuselage", "wing", "tail"):
    FLUENT_SA[_k]["CD"] = FLUENT_SA[_k]["CDp"] + FLUENT_SA[_k]["CDf"]

COMPONENTS = ["fuselage", "wing", "tail", "bases"]


def wind_axes(alpha_deg=ALPHA_DEG):
    a = np.radians(alpha_deg)
    d = np.array([np.cos(a), 0.0, np.sin(a)])     # resistenza
    l = np.array([-np.sin(a), 0.0, np.cos(a)])    # portanza
    return d, l


# ----------------------------------------------------------------- bordo d'attacco e d'uscita locali
def _edge_slopes():
    """Pendenze dx/dy del bordo d'attacco e d'uscita ricavate dagli estremi delle sezioni Fluent.
    Bordo d'attacco: una sola retta (pendenza circa 0.7615, freccia circa 37.3 deg).
    Bordo d'uscita: interno (0.201-0.283) e esterno (0.603-0.950); il cambio e' a eta circa 0.37."""
    y = np.array([ETA[s] * B2 for s in STATIONS])
    xle = np.array([XEXT[s][0] for s in STATIONS])
    xte = np.array([XEXT[s][1] for s in STATIONS])
    s_le = np.polyfit(y, xle, 1)[0]
    s_te_in = (xte[1] - xte[0]) / (y[1] - y[0])
    s_te_out = np.polyfit(y[3:], xte[3:], 1)[0]
    return s_le, s_te_in, s_te_out


S_LE, S_TE_IN, S_TE_OUT = _edge_slopes()
ETA_BREAK = 0.37


def local_chord_coord(st, x, y):
    """x/c con bordo d'attacco e d'uscita locali alla y di ogni punto (correzione lineare
    attorno agli estremi Fluent della stazione: toglie l'effetto della freccia dentro la fascia)."""
    y0 = ETA[st] * B2
    xle0, xte0 = XEXT[st]
    s_te = S_TE_IN if ETA[st] < ETA_BREAK else S_TE_OUT
    xle = xle0 + S_LE * (y - y0)
    xte = xte0 + s_te * (y - y0)
    return (x - xle) / (xte - xle)


# ----------------------------------------------------------------- lettura di singleideal.ini
def read_ini(path):
    """Restituisce {chiave_minuscola: valore_stringa} (commenti dopo ';' o '#' tolti)."""
    out = {}
    if not os.path.isfile(path):
        return out
    with open(path, errors="ignore") as f:
        for line in f:
            line = re.split(r"[;#]", line, 1)[0].strip()
            if "=" in line:
                k, v = line.split("=", 1)
                out.setdefault(k.strip().lower(), v.strip())
    return out


def ini_check(run_dir):
    """Stampa le righe dell'ini che servono a controllare il caso (non le usa per i conti)."""
    ini = read_ini(os.path.join(run_dir, "singleideal.ini"))
    keys = [k for k in ini if k in ("sutherland", "rans_model", "restart_type", "num_iter")
            or "alpha" in k or "aoa" in k or "arearef" in k]
    for k in keys:
        print(f"  ini: {k} = {ini[k]}")
    return ini


# ----------------------------------------------------------------- csv delle facce di parete
def _norm(name):
    n = name.strip().lower()
    n = re.sub(r"[\[\(].*?[\]\)]", "", n)      # toglie unita' tra parentesi
    return n.strip().replace(" ", "_").replace("-", "_")


_CANDIDATES = {
    "rank": ["rank", "proc", "partition", "part", "irank"],
    "idx": ["local_face_index", "local_index", "face_index", "local_face", "iface", "face_id", "face", "idx"],
    "x": ["x", "xc", "x_c", "xf", "x_face"],
    "y": ["y", "yc", "y_c", "yf", "y_face"],
    "z": ["z", "zc", "z_c", "zf", "z_face"],
    "nx": ["nx", "n_x", "normal_x", "nxf"],
    "ny": ["ny", "n_y", "normal_y", "nyf"],
    "nz": ["nz", "n_z", "normal_z", "nzf"],
    "cp": ["cp", "c_p"],
}
_PATTERNS = {   # forze: Fp_x, F_p_x, Fpx, Fpress_x, ... / Fv_x, Fvisc_x, Ftau_x, ...
    "fpx": r"^f_?p(ress(ure)?)?_?x$", "fpy": r"^f_?p(ress(ure)?)?_?y$", "fpz": r"^f_?p(ress(ure)?)?_?z$",
    "fvx": r"^f_?(v(isc(ous)?)?|tau)_?x$", "fvy": r"^f_?(v(isc(ous)?)?|tau)_?y$", "fvz": r"^f_?(v(isc(ous)?)?|tau)_?z$",
}


def map_columns(header):
    names = [_norm(h) for h in header]
    col = {}
    for key, cands in _CANDIDATES.items():
        for c in cands:
            if c in names:
                col[key] = names.index(c)
                break
    for key, pat in _PATTERNS.items():
        for i, n in enumerate(names):
            if re.match(pat, n):
                col[key] = i
                break
    return col


def read_faces(path, need=("rank", "idx", "x", "y", "z", "fpx", "fpy", "fpz", "fvx", "fvy", "fvz")):
    """Legge wall_mean_faces.csv. Restituisce (dict di array, intestazione originale)."""
    with open(path, errors="ignore") as f:
        header = f.readline().strip().lstrip("#").split(",")
    col = map_columns(header)
    miss = [k for k in need if k not in col]
    if miss:
        print("ERRORE: colonne non riconosciute:", miss)
        print("intestazione del file:", header)
        print("-> incollare l'intestazione in chat, si aggiunge il nome agli elenchi di streams_lib.py")
        sys.exit(1)
    try:
        import pandas as pd
        arr = pd.read_csv(path, usecols=sorted(set(col.values()))).to_numpy(dtype=float)
        pos = {i: k for k, i in enumerate(sorted(set(col.values())))}
        data = {k: arr[:, pos[i]] for k, i in col.items()}
    except ImportError:
        arr = np.loadtxt(path, delimiter=",", skiprows=1, usecols=sorted(set(col.values())))
        pos = {i: k for k, i in enumerate(sorted(set(col.values())))}
        data = {k: arr[:, pos[i]] for k, i in col.items()}
    for k in ("rank", "idx"):
        if k in data:
            data[k] = np.rint(data[k]).astype(np.int64)
    print(f"letto {path}: {len(data['x'])} facce")
    print("  colonne usate: " + ", ".join(f"{k}={header[i].strip()}" for k, i in sorted(col.items(), key=lambda t: t[1])))
    return data, header


# ----------------------------------------------------------------- patch (boundaries_*.dat)
def read_boundaries(path):
    """Restituisce una lista di dict(name, nfaces, start).
    Formato di STREAmS (verificato il 10 dicembre): righe di commento con '#', 'Number of boundaries:',
    il numero di patch, poi per ogni patch tre righe: nome, numero di facce, prima faccia.
    Accetta anche nome e numeri sulla stessa riga e blocchi in stile OpenFOAM con nFaces / startFace."""
    with open(path, errors="ignore") as f:
        txt = "\n".join(l for l in f.read().splitlines() if not l.lstrip().startswith("#"))
    pats = []
    if "nfaces" in txt.lower():
        for m in re.finditer(r"(\w+)\s*\{[^}]*?nFaces\s+(\d+)\s*;[^}]*?startFace\s+(\d+)\s*;", txt, re.S | re.I):
            pats.append(dict(name=m.group(1), nfaces=int(m.group(2)), start=int(m.group(3))))
        return pats
    tok = [t for t in re.split(r"[\s,;]+", txt) if t]
    isint = [bool(re.match(r"^[-+]?\d+$", t)) for t in tok]
    declared = None
    i = 0
    while i < len(tok):
        if isint[i]:
            i += 1
            continue
        j = i + 1
        while j < len(tok) and isint[j]:
            j += 1
        ints = [int(t) for t in tok[i + 1:j]]
        if len(ints) == 1 and tok[i].lower().startswith("boundaries"):
            declared = ints[0]
        elif len(ints) == 2:
            pats.append(dict(name=tok[i], nfaces=ints[0], start=ints[1]))
        elif len(ints) == 3:       # es. tipo, nfacce, prima faccia: la prima faccia e' il numero piu' grande
            s = max(ints)
            rest = sorted(ints)
            rest.remove(s)
            pats.append(dict(name=tok[i], nfaces=rest[-1], start=s))
        i = j
    if declared is not None and declared != len(pats):
        print(f"ATTENZIONE: {path} dichiara {declared} patch, lette {len(pats)}")
    return pats


def classify(name, overrides=None):
    """Componente di una patch dal nome: fuselage, wing, tail, bases, oppure None."""
    if overrides and name in overrides:
        return overrides[name]
    n = name.lower()
    if n.startswith("procboundary"):
        return None
    if re.search(r"(^|[_\-])te($|[_\-])|base|trailing", n):
        return "bases"
    if "fus" in n or "body" in n:
        return "fuselage"
    if "ala" in n or "wing" in n:
        return "wing"
    if "coda" in n or "tail" in n or "htp" in n or "stab" in n:
        return "tail"
    return None


def assign_patches(run_dir, rank, idx, overrides=None, verbose=True):
    """Per ogni faccia (rank, indice locale) trova il nome della patch e il componente.
    Prova prima la numerazione delle facce della partizione (offset 0, -1, +1 rispetto a startFace);
    se non funziona, l'indice come numero d'ordine fra le facce di parete."""
    patch = np.empty(len(idx), dtype=object)
    comp = np.empty(len(idx), dtype=object)
    modes = {}
    for r in np.unique(rank):
        fn = os.path.join(run_dir, f"boundaries_{r:06d}.dat")
        if not os.path.isfile(fn):
            print(f"ERRORE: manca {fn}")
            sys.exit(1)
        pats = read_boundaries(fn)
        if not pats:
            print(f"ERRORE: nessuna patch letta da {fn}")
            sys.exit(1)
        m = rank == r
        ii = idx[m]
        pats = [p for p in pats if p["nfaces"] > 0]     # patch vuote in questa partizione (stessa prima faccia della successiva)
        st = np.array([p["start"] for p in pats])
        nf = np.array([p["nfaces"] for p in pats])
        order = np.argsort(st)
        st, nf = st[order], nf[order]
        names = [pats[k]["name"] for k in order]
        best = None
        for off in (0, -1, 1):
            k = np.searchsorted(st, ii + off, side="right") - 1
            ok = (k >= 0) & (ii + off < st[np.clip(k, 0, None)] + nf[np.clip(k, 0, None)])
            frac = ok.mean()
            if best is None or frac > best[0]:
                best = (frac, off, k, ok)
        frac, off, k, ok = best
        if frac > 0.999:
            pn = np.array(names, dtype=object)[np.clip(k, 0, None)]
            pn[~ok] = "?"
            modes[r] = f"indice di faccia (offset {off:+d})"
        else:
            # indice = numero d'ordine fra le facce di parete, patch di parete in ordine di startFace
            wall = [q for q in range(len(names)) if classify(names[q], overrides) is not None]
            cum = np.concatenate([[0], np.cumsum(nf[wall])])
            base = ii.min()
            if cum[-1] != len(ii):
                print(f"ERRORE rank {r}: le facce di parete ({len(ii)}) non corrispondono a nessuna"
                      f" numerazione; patch lette da {fn}:")
                for q in range(len(names)):
                    print(f"   {names[q]:30s} n={nf[q]:9d} start={st[q]:10d} -> {classify(names[q], overrides)}")
                print("  -> incollare in chat questo elenco e le prime righe di wall_mean_faces.csv")
                sys.exit(1)
            kk = np.searchsorted(cum, ii - base, side="right") - 1
            pn = np.array([names[wall[q]] for q in kk], dtype=object)
            modes[r] = f"numero d'ordine fra le facce di parete (da {base})"
        patch[m] = pn
        comp[m] = np.array([classify(p, overrides) if p != "?" else None for p in pn], dtype=object)
        if verbose:
            cnt = {p: int((pn == p).sum()) for p in np.unique(pn)}
            exp = {names[q]: int(nf[q]) for q in range(len(names))}
            s = ", ".join(f"{p} [{classify(p, overrides)}] {c}" + ("" if exp.get(p) == c else f" (attese {exp.get(p)})")
                          for p, c in cnt.items())
            print(f"  rank {r}: {modes[r]}; {s}")
    return patch, comp, modes


def parse_overrides(items):
    out = {}
    for it in items or []:
        k, v = it.split("=", 1)
        out[k.strip()] = v.strip()
    return out


# ----------------------------------------------------------------- file Fluent ed ETW (da plot_cp_turb.py)
def read_fluent_xy(path):
    """File xy di Fluent: 4 righe di intestazione, poi coppie x, Cp. x/c con minimo e massimo del file."""
    x, cp = [], []
    with open(path, errors="ignore") as f:
        for line in f.readlines()[4:]:
            p = line.split()
            if len(p) < 2:
                continue
            try:
                x.append(float(p[0])); cp.append(float(p[1]))
            except ValueError:
                pass
    x, cp = np.array(x), np.array(cp)
    return (x - x.min()) / (x.max() - x.min()), cp


def split_surfaces(xc, cp, w=0.02, gap_min=0.05):
    """Separa dorso e ventre di una curva Fluent (stessa funzione di plot_cp_turb.py)."""
    n = len(xc)
    loc = np.zeros(n, int)
    for i in range(n):
        if xc[i] < 0.02 or xc[i] > 0.96:
            continue
        m = np.abs(xc - xc[i]) < w
        v = np.sort(cp[m])
        g = np.diff(v)
        if len(g) == 0 or g.max() < gap_min:
            continue
        loc[i] = 1 if cp[i] <= v[np.argmax(g)] else -1
    pieces, cur, sgn = [], [0], 0
    for i in range(1, n):
        dx = xc[i] - xc[i - 1]
        s_new = np.sign(dx)
        if abs(dx) > 0.02 or abs(cp[i] - cp[i - 1]) > 0.4 or (sgn != 0 and s_new != 0 and s_new != sgn):
            pieces.append(cur); cur, sgn = [i], 0
        else:
            cur.append(i)
            if s_new != 0:
                sgn = s_new
    pieces.append(cur)
    pieces = [np.array(p) for p in pieces if xc[p].min() < 0.9995]
    lab = np.zeros(len(pieces), int)
    for k, p in enumerate(pieces):
        v = loc[p][loc[p] != 0]
        if len(v):
            lab[k] = 1 if v.sum() >= 0 else -1
    for k, p in enumerate(pieces):
        if lab[k] != 0:
            continue
        lo, hi = xc[p].min() - 0.02, xc[p].max() + 0.02
        mu = [cp[q][(xc[q] >= lo) & (xc[q] <= hi)] for q, l in zip(pieces, lab) if l == 1]
        ml = [cp[q][(xc[q] >= lo) & (xc[q] <= hi)] for q, l in zip(pieces, lab) if l == -1]
        mu, ml = np.concatenate(mu or [np.array([])]), np.concatenate(ml or [np.array([])])
        if len(mu) and len(ml):
            lab[k] = 1 if abs(cp[p].mean() - mu.mean()) <= abs(cp[p].mean() - ml.mean()) else -1
    out = []
    for s in (1, -1):
        idx = np.concatenate([p for p, l in zip(pieces, lab) if l == s])
        idx = idx[xc[idx] < 0.9995]
        idx = np.unique(np.append(idx, np.argmin(xc)))
        o = idx[np.argsort(xc[idx])]
        out.append((xc[o], cp[o]))
    return out


def shock(up, lo=0.3, hi=0.85):
    """Posizione d'urto sul dorso: punto medio del tratto con gradiente di Cp massimo
    (stesso criterio di plot_cp_turb.py --urti)."""
    x, c = up
    s = np.diff(c) / np.maximum(np.diff(x), 1e-9)
    xm = 0.5 * (x[1:] + x[:-1])
    m = (xm > lo) & (xm < hi)
    k = np.argmax(np.where(m, s, -np.inf))
    return xm[k]


def bin_curve(xc, cp, w):
    """Media a cassetti di larghezza w in x/c (cassetti vuoti scartati). w <= 0: punti ordinati."""
    o = np.argsort(xc)
    xc, cp = xc[o], cp[o]
    if w <= 0:
        return xc, cp
    b = np.floor(xc / w).astype(np.int64)
    ub, inv = np.unique(b, return_inverse=True)
    n = np.bincount(inv)
    return np.bincount(inv, xc) / n, np.bincount(inv, cp) / n


# ----------------------------------------------------------------- stile delle figure della tesi
def thesis_style():
    import matplotlib
    matplotlib.use("pdf")
    import matplotlib.pyplot as plt
    plt.rcParams.update({
        "font.family": "serif", "font.serif": ["cmr10"], "mathtext.fontset": "cm",
        "axes.formatter.use_mathtext": True, "axes.unicode_minus": False,
        "font.size": 9, "axes.labelsize": 10, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
        "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
        "xtick.direction": "in", "ytick.direction": "in",
    })
    return plt


def style_ax(ax):
    ax.grid(True, color="#d9d9d9", lw=0.4)
    ax.set_axisbelow(True)
    ax.tick_params(top=True, right=True)


FIG_W = 5.48          # in, larghezza del testo (396 pt)
C_STREAMS = "#1f4e8c"
C_FLUENT_SA = "#b2182b"   # come la SA in fig_cp_turb.pdf
C_ETW = "#a6a6a6"         # come in fig_cp_turb.pdf (sullo sfondo)
