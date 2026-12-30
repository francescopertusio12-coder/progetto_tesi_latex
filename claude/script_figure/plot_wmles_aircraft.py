"""
Figura della sezione 5.3: griglia finale (Grid 3 = prod4_V3) sull'aereo intero -> fig_wmles_grid_aircraft.pdf

(a) lato delle celle prescritto sulla superficie, dorso (sopra) e ventre (sotto): regole di make_case_prod4.py applicate ai
    triangoli di walls_jaxa484.npz, con le due regioni vicino a parete (0.1 mm sul dorso fino a x/c 0.75, 0.05 mm sul ventre fra
    x/c 0.03 e 0.20). Controllo: le aree per livello coincidono con bande.txt di prod4_V3.
(b) zona fine sopra l'ala: superfici chiuse create con la funzione dome_surface di make_case_prod4.py (0.4 mm fino a 0.60 c, 0.8 mm
    fino a 1.55 c). Controllo: volumi 0.01528 e 0.00656 m3, come nel log. La semiala e' specchiata: flusso da sinistra a destra.

Uso: python3 plot_wmles_aircraft.py walls_jaxa484.npz griglie_daitarn.tar <cartella di uscita>        (circa 3 minuti)
"""
import os, sys, tarfile
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.colors import BoundaryNorm, ListedColormap, to_rgb

WALLS, TAR, OUT = sys.argv[1:4]
S = np.load(WALLS); D0, U, NU = 0.4096, 286.15, 1.7605e-5 / 0.6158
plt.rcParams.update({"font.family": "serif", "font.serif": ["cmr10"], "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True,
                     "axes.unicode_minus": False, "font.size": 9, "axes.labelsize": 9.5, "xtick.labelsize": 8, "pdf.fonttype": 42})
COL = {13: "#1f4e8c", 12: "#6d9acb", 11: "#c3d9ee", 10: "#f2c27e", 9: "#ece7dc", 8: "#c9c2b2", 7: "#8f8878"}

# ------------------------------------------------------------------ livello prescritto su ogni triangolo
delta = lambda x: 0.37 * np.maximum(x, 1e-6) * (U * np.maximum(x, 1e-6) / NU) ** -0.2
level = lambda side: np.clip(np.round(np.log2(D0 / side)).astype(int), 7, 12)


def chord_map(P, Pte, T, n=400):
    """x/c, corda e baricentro di ogni triangolo"""
    x, y = np.r_[P[:, 0], Pte[:, 0]], np.r_[P[:, 1], Pte[:, 1]]; o = np.argsort(y); e = np.linspace(y.min(), y.max(), n + 1)
    k = np.searchsorted(y[o], e); r = [(0.5 * (e[i] + e[i + 1]), x[o][k[i]:k[i + 1]]) for i in range(n) if k[i + 1] - k[i] > 5]
    cen = P[T].mean(1); yc = [q[0] for q in r]
    xl = np.interp(cen[:, 1], yc, [q[1].min() for q in r]); xt = np.interp(cen[:, 1], yc, [q[1].max() for q in r])
    return np.clip((cen[:, 0] - xl) / (xt - xl), 0, 1), xt - xl, cen


surf = []
for name, te, n in (("wing", "te_ala", 10.0), ("tail", "te_tail", 6.0)):
    P, T = S[name + "-Pg_P"], S[name + "-Pg_T"]; xc, c, cen = chord_map(P, S[te + "-Pg_P"], T); L = level(delta(np.maximum(xc, 0.1) * c) / n)
    if name == "wing":
        nz = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]])[:, 2]
        mid = np.where(abs(cen[:, 1] - 0.5 * cen[:, 1].max()) < 0.003)[0]; up = np.sign(nz) == np.sign(nz[mid[cen[mid, 2].argmax()]])
        L[up & (xc < 0.75)] = np.maximum(L[up & (xc < 0.75)], 12); L[up & (xc < 0.45)] = 13
        L[~up & (xc > 0.03) & (xc < 0.20) & (cen[:, 1] > 0.19) & (cen[:, 1] < 0.62)] = 13
    surf.append((P, T, L))
P, T = S["body-Pg_P"], S["body-Pg_T"]; surf.append((P, T, level(delta(np.maximum(P[T].mean(1)[:, 0] - P[:, 0].min(), 0.01)) / 8.0)))
surf += [(S[k + "-Pg_P"], S[k + "-Pg_T"], np.full(len(S[k + "-Pg_T"]), 12)) for k in ("te_ala", "te_tail")]
A, B, C = (np.concatenate([P[T[:, i]] for P, T, _ in surf]) for i in range(3)); LEV = np.concatenate([s[2] for s in surf])
N = np.cross(B - A, C - A); N /= np.maximum(np.linalg.norm(N, axis=1), 1e-30)[:, None]
BAR = np.array([(i, j, 4 - i - j) for i in range(5) for j in range(5 - i)], float); BAR = (BAR + 0.15) / (BAR + 0.15).sum(1)[:, None]
PX = 1500                                        # pixel per metro


def raster(right, upv, cam, lim, light, mirror=False, grey=False):
    """proiezione ortografica con z-buffer: 15 punti per triangolo; colore = livello, ombra = normale"""
    s = np.array([1, -1, 1.0]) if mirror else np.ones(3); W, H = int((lim[1] - lim[0]) * PX), int((lim[3] - lim[2]) * PX)
    dep, idx = np.full(W * H, -1e9), np.full(W * H, -1)
    for b in BAR:
        Q = (b[0] * A + b[1] * B + b[2] * C) * s; u, v = ((Q @ right - lim[0]) * PX).astype(int), ((Q @ upv - lim[2]) * PX).astype(int)
        ok = np.where((u >= 0) & (u < W) & (v >= 0) & (v < H))[0]; i, w = v[ok] * W + u[ok], (Q @ cam)[ok]
        o = np.argsort(w, kind="stable"); i, w, t = i[o], w[o], ok[o]; m = w > dep[i]; idx[i[m]] = t[m]; dep[i[m]] = w[m]
    lut = np.zeros((14, 3)); lut[list(COL)] = [(0.86, 0.87, 0.88) if grey else to_rgb(v) for v in COL.values()]
    l = np.array(light) / np.linalg.norm(light); k = idx >= 0; im = np.ones((W * H, 4)); im[~k, 3] = 0
    im[k, :3] = lut[LEV[idx[k]]] * (0.66 + 0.34 * abs((N * s)[idx[k]] @ l))[:, None]; im = im.reshape(H, W, 4)
    for _ in range(3):                           # chiude i pochi pixel vuoti
        k = im[..., 3] > 0; sh = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]
        n = sum(np.roll(k, q, (0, 1)) * 1.0 for q in sh); c = sum(np.roll(im[..., :3] * k[..., None], q, (0, 1)) for q in sh)
        h = ~k & (n >= 5); im[h, :3] = c[h] / n[h][:, None]; im[h, 3] = 1
    return im


# ------------------------------------------------------------------ zona fine (funzione originale)
with tarfile.open(TAR) as t:
    src = t.extractfile([m for m in t.getmembers() if m.name.endswith("nuova_mesh/make_case_prod4.py")][0]).read().decode()
env = {"np": np, "S": S}; exec(compile(src[src.index("DOME = np.array"):src.index("if args.pocket:")], "make_case_prod4", "exec"), env)
yw = S["wing-Pg_P"][:, 1]; ys = np.r_[np.arange(yw.min() + 0.004, yw.max() - 0.002, 0.012), yw.max() - 0.002]
dome = {k: env["dome_surface"](ys, z)[0] for k, z in (("out", None), ("in", 0.60))}
el, az = np.radians(24), np.radians(38); cam = np.array([-np.cos(el) * np.sin(az), -np.cos(el) * np.cos(az), np.sin(el)])
ri = np.cross([0, 0, 1.0], cam); ri /= np.linalg.norm(ri); uv = np.cross(cam, ri); MIR = np.array([1, -1, 1.0]); NX = 161
q = np.r_[A[::50] * MIR, dome["out"] * MIR]; lim3 = ((q @ ri).min() - 0.02, (q @ ri).max() + 0.02, (q @ uv).min() - 0.02, (q @ uv).max() + 0.02)
LIGHT = np.array([-0.5, -0.4, 0.9]); K = np.r_[np.arange(0, NX - 1, 4), NX - 1]; K = np.r_[K, 2 * NX - 1 - K[::-1]]


def dome_layer(P, col, alpha):
    """facce rivolte verso chi guarda, disegnate piene su un'immagine a parte e poi rese trasparenti"""
    R = (P * MIR).reshape(len(ys), 2 * NX, 3)[:, K]; n = R.shape[1]; nxt = np.r_[1:n, 0]
    q = np.stack([R[:-1], R[:-1][:, nxt], R[1:][:, nxt], R[1:]], 2).reshape(-1, 4, 3); m = np.cross(q[:, 2] - q[:, 0], q[:, 3] - q[:, 1])
    m /= np.maximum(np.linalg.norm(m, axis=1), 1e-30)[:, None]; c = R.mean(1); own = np.repeat((c[1:] + c[:-1]) / 2, n, 0)
    m *= np.sign(((q.mean(1) - own) * m).sum(1))[:, None]; f = m @ cam > 1e-3; q, m = q[f], m[f]; o = np.argsort(q.mean(1) @ cam); q, m = q[o], m[o]
    fc = np.array(to_rgb(col)) * (0.74 + 0.26 * np.clip(m @ LIGHT / np.linalg.norm(LIGHT), 0, 1))[:, None]
    W, H = int((lim3[1] - lim3[0]) * PX), int((lim3[3] - lim3[2]) * PX); fig = plt.figure(figsize=(W / 300, H / 300), dpi=300); fig.patch.set_alpha(0)
    ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off"); ax.set(xlim=lim3[:2], ylim=lim3[2:])
    ax.add_collection(PolyCollection(np.stack([q @ ri, q @ uv], -1), facecolors=fc, edgecolors=fc, linewidths=0.4))
    ax.add_collection(PolyCollection([np.c_[R[-1] @ ri, R[-1] @ uv]], facecolors=[np.array(to_rgb(col)) * 0.88]))
    fig.canvas.draw(); im = np.asarray(fig.canvas.buffer_rgba()).astype(float)[::-1] / 255; plt.close(fig); im = im.copy(); im[..., 3] *= alpha
    return im, R


# ------------------------------------------------------------------ figura
lim = (0.03, 1.46, -0.01, 0.65); X, Y, Z = np.eye(3)
top, bot = raster(X, Y, Z, lim, (-0.3, 0.35, 0.9)), raster(X, Y, -Z, lim, (-0.3, 0.35, -0.9))
body = raster(ri, uv, cam, lim3, LIGHT, mirror=True, grey=True); d_in, d_out = dome_layer(dome["in"], "#f2b05a", 0.78), dome_layer(dome["out"], "#d8c9a6", 0.50)
H, wa, wb = 3.15, 2.42, 3.06; ha, hb = wa * 1.32 / 1.44, wb * (lim3[3] - lim3[2]) / (lim3[1] - lim3[0]); yc = H - 0.27 - ha / 2
fig = plt.figure(figsize=(5.48, H)); a = fig.add_axes([0, (yc - ha / 2) / H, wa / 5.48, ha / H]); b = fig.add_axes([1 - wb / 5.48, (yc - hb / 2) / H, wb / 5.48, hb / H])
a.imshow(top, origin="lower", extent=lim, interpolation="antialiased"); a.imshow(bot, origin="lower", extent=(lim[0], lim[1], -lim[2], -lim[3]), interpolation="antialiased")
a.set(xlim=(0.025, 1.465), ylim=(-0.66, 0.66), aspect="equal"); a.axis("off")
a.text(0.05, 0.50, "Upper surface", fontsize=8.5, va="center"); a.text(0.05, -0.50, "Lower surface", fontsize=8.5, va="center")
for im, z in ((body, 1), (d_in[0], 2), (d_out[0], 3)):
    b.imshow(im, origin="lower", extent=lim3, zorder=z, interpolation="antialiased")
for R, col in ((d_in[1], "#a8660f"), (d_out[1], "#7b6a45")):
    for i in np.linspace(0, len(ys) - 1, 5).round().astype(int):
        Q = np.r_[R[i], R[i][:1]]; b.plot(Q @ ri, Q @ uv, color=col, lw=0.45, zorder=5)
b.set(xlim=lim3[:2], ylim=lim3[2:], aspect="equal"); b.axis("off")
b.text(0.548, 0.475, "0.8 mm", fontsize=8, ha="center", va="center", zorder=9); b.text(0.548, 0.268, "0.4 mm", fontsize=8, ha="center", va="center", zorder=9)
fig.text(0.01, 1 - 0.13 / H, "(a) Side of the cells at the wall", fontsize=9.5, va="center")
fig.text(1 - wb / 5.48 + 0.03, 1 - 0.13 / H, "(b) Fine region above the wing", fontsize=9.5, va="center")
cb = fig.colorbar(plt.cm.ScalarMappable(cmap=ListedColormap(list(COL.values())), norm=BoundaryNorm(np.arange(-0.5, 7.5), 7)),
                  cax=fig.add_axes([0.2, 0.42 / H, 0.6, 0.10 / H]), orientation="horizontal", ticks=range(7))
cb.ax.set_xticklabels(["0.05", "0.1", "0.2", "0.4", "0.8", "1.6", "3.2"]); cb.ax.tick_params(length=0); cb.ax.minorticks_off()
cb.outline.set_linewidth(0.5); cb.set_label("Cell side (mm)", labelpad=1)
fig.savefig(os.path.join(OUT, "fig_wmles_grid_aircraft.pdf"), dpi=400); fig.savefig(os.path.join(OUT, "fig_wmles_grid_aircraft.png"), dpi=300); plt.close(fig)
