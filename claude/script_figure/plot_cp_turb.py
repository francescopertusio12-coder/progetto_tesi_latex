"""
Figura dei Cp alle sei stazioni: confronto SST k-omega / Spalart-Allmaras
(sezione 2.7 della tesi, fig:val_turb_cp).

Confronta, alle sei stazioni eta, a alpha = 2.38 deg sulla mesh baseline:
  - Fluent SST  (file andamento_cp_eta_XXX nella cartella SST)
  - Fluent SA   (file cp_eta_XXX_sa nella cartella SA)
  - ETW, run 153 punto 345 (andamento_cp_eta_XXX_exp.csv), in grigio sullo sfondo

Uso:
  python3 plot_cp_turb.py <cartella_SST> <cartella_SA> <file_pdf_di_uscita>
  python3 plot_cp_turb.py <cartella_SST> <cartella_SA> --urti   (stampa le posizioni d'urto)
Le curve di Fluent sono separate in dorso e ventre e disegnate come linee.
Richiede numpy e matplotlib.
"""
import sys
import os
import numpy as np
import matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt

SST_DIR, SA_DIR = sys.argv[1], sys.argv[2]
OUT = sys.argv[3] if len(sys.argv) > 3 else "fig_cp_turb.pdf"

STATIONS = ["201", "283", "502", "603", "846", "950"]
C_SST = "#1f4e8c"   # Fluent SST, questo lavoro
C_SA = "#b2182b"    # Fluent SA, questo lavoro
C_EXP = "#a6a6a6"   # ETW, sullo sfondo


def read_fluent_xy(path):
    """File xy di Fluent: 4 righe di intestazione, poi coppie x, Cp."""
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
    """Separa dorso e ventre.
    1) Nell'ordine del file i punti formano tratti contigui: si spezzano dove x salta
       (piu' di 0.02 c), dove il Cp salta di piu' di 0.4 (passaggio fra dorso e ventre)
       o dove x cambia verso (bordo d'attacco e d'uscita), cosi' ogni tratto
       sta su una sola superficie. I tratti tutti oltre x/c = 0.9995 (base del bordo
       d'uscita) si scartano.
    2) Ogni punto fra x/c = 0.02 e 0.96 riceve un'etichetta locale: nell'intorno i Cp
       formano due gruppi, il dorso e' quello piu' negativo (confine nel salto piu' grande).
    3) Ogni tratto prende l'etichetta della maggioranza dei suoi punti; i tratti senza
       punti etichettati (vicino ai bordi) si confrontano con il Cp medio di dorso e
       ventre nello stesso intervallo di x.
    Restituisce (x_dorso, cp_dorso), (x_ventre, cp_ventre), ordinati in x."""
    n = len(xc)
    loc = np.zeros(n, int)                      # +1 dorso, -1 ventre, 0 incerto
    for i in range(n):
        if xc[i] < 0.02 or xc[i] > 0.96:
            continue
        m = np.abs(xc - xc[i]) < w
        v = np.sort(cp[m])
        g = np.diff(v)
        if len(g) == 0 or g.max() < gap_min:
            continue
        loc[i] = 1 if cp[i] <= v[np.argmax(g)] else -1
    # tratti contigui e monotoni in x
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
    """Posizione d'urto sul dorso: punto medio del tratto con gradiente di Cp massimo."""
    x, c = up
    s = np.diff(c) / np.maximum(np.diff(x), 1e-9)
    xm = 0.5 * (x[1:] + x[:-1])
    m = (xm > lo) & (xm < hi)
    k = np.argmax(np.where(m, s, -np.inf))
    return xm[k]


def load(st):
    sst = split_surfaces(*read_fluent_xy(os.path.join(SST_DIR, f"andamento_cp_eta_{st}")))
    sa = split_surfaces(*read_fluent_xy(os.path.join(SA_DIR, f"cp_eta_{st}_sa")))
    exp = np.loadtxt(os.path.join(SST_DIR, f"andamento_cp_eta_{st}_exp.csv"), delimiter=",", skiprows=1)
    return sst, sa, exp


if OUT == "--urti":
    for st in STATIONS:
        sst, sa, _ = load(st)
        print(f"eta 0.{st}: urto SST {shock(sst[0]):.3f}  SA {shock(sa[0]):.3f}  "
              f"Cp min dorso SST {sst[0][1].min():.3f}  SA {sa[0][1].min():.3f}")
    sys.exit()

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["cmr10"], "mathtext.fontset": "cm",
    "axes.formatter.use_mathtext": True, "axes.unicode_minus": False,
    "font.size": 9, "axes.labelsize": 10, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.direction": "in", "ytick.direction": "in",
})

# tre righe da due pannelli, larga quanto il testo della tesi (396 pt = 5.48 in)
fig, axs = plt.subplots(3, 2, figsize=(5.48, 7.0), sharex=True, sharey=True)
for ax, st in zip(axs.flat, STATIONS):
    sst, sa, exp = load(st)
    ax.plot(exp[:, 0], exp[:, 1], "o", ms=3.6, mfc="none", mec=C_EXP, mew=0.7, zorder=1, label="ETW")
    for k, (xs, cs) in enumerate(sst):
        ax.plot(xs, cs, "-", lw=0.9, color=C_SST, zorder=3, label="SST $k$--$\\omega$" if k == 0 else None)
    for k, (xs, cs) in enumerate(sa):
        ax.plot(xs, cs, "--", lw=0.9, color=C_SA, zorder=4, dashes=(4, 2),
                label="Spalart--Allmaras" if k == 0 else None)
    ax.text(0.96, 0.05, rf"$\eta = 0.{st}$", transform=ax.transAxes, ha="right", va="bottom", fontsize=10)
    ax.set_xlim(-0.03, 1.03)
    ax.set_ylim(0.8, -1.2)            # asse dei Cp invertito
    ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax.set_yticks([-1.2, -0.8, -0.4, 0.0, 0.4, 0.8])
    ax.grid(True, color="#d9d9d9", lw=0.4)
    ax.set_axisbelow(True)
    ax.tick_params(top=True, right=True)

for ax in axs[-1, :]:
    ax.set_xlabel(r"$x/c$")
for ax in axs[:, 0]:
    ax.set_ylabel(r"$C_p$")

h, l = axs[0, 0].get_legend_handles_labels()
order = [1, 2, 0]                      # SST, SA, ETW
fig.legend([h[i] for i in order], [l[i] for i in order], loc="upper center", ncol=3,
           frameon=False, bbox_to_anchor=(0.5, 1.0), fontsize=9, handlelength=2.6)
fig.tight_layout(rect=(0, 0, 1, 0.965), h_pad=0.6, w_pad=0.8)
fig.savefig(OUT)
fig.savefig(os.path.splitext(OUT)[0] + "_preview.png", dpi=200)
print("scritto", OUT)
