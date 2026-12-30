"""
Figure della sezione 5.3 (griglie delle WMLES), a eta 0.50.

fig_wmles_grid_bl.pdf     (a) spessore dello strato limite a monte dell'urto su Grid 1 e Grid 2, con le due stime usate per
                              dimensionare le celle (turbolento dal bordo d'attacco e da x/c = 0.1); (b) celle nello spessore.
                              Dati: tabelle di bl_analysis.py (prod2: 4 istanti; prod3 les78: 12 istanti, 3.5-4.6 ms).
fig_wmles_grid_shock.pdf  (a, b) lato delle celle di Grid 2 e Grid 3 sul piano y = 0.3186 m, con la linea sonica di un istante
                              (R46 = 4.6 ms, R144 = 14.4 ms); (c) spessore dell'urto alle varie quote, due istanti per griglia
                              (R36, R46; R130, R144).
fig_wmles_grid_zoom.pdf   celle di Grid 3 sullo stesso piano (R144), per ingrandimenti: dominio, sezione dell'ala, bordo d'attacco, parete.
                              Contorni veri delle celle del solutore (cut_slices.py taglia le celle poliedriche con il piano).
fig_wmles_grid_zones.pdf  lato delle celle sopra il dorso di Grid 1 (R80, grid1_cut_s2_R80.npz nella cartella del tar) e Grid 2 (R46) in
                              funzione di x/c e della distanza dalla parete; per ogni lato, altezza fino a cui le celle non lo superano,
                              con mediana su 9 punti (0.045 c) per togliere i gradini fra celle. Strato limite calcolato e urto.
Spessore dell'urto = salto di pressione / gradiente massimo di pressione lungo una linea orizzontale.
Grid 1 = prod2, Grid 2 = prod3, Grid 3 = prod4.

Uso: python3 plot_wmles_grid.py griglie_daitarn.tar <cartella di uscita>
"""
import io, os, re, sys, tarfile
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.ticker import FixedFormatter, FixedLocator, NullLocator

TAR, OUT = sys.argv[1:3]
CHORD = 0.1363                                   # corda locale a eta 0.50 [m]
U, NU = 286.15, 1.7605e-5 / 0.6158               # come in make_case.py
C_2, C_3, C_S, C_E = "#6b6b6b", "#1f4e8c", "#c2410c", "#1a1a1a"
XL, ZL = (-0.3, 1.3), (-0.25, 1.65)
COL = ["#e9f0f8", "#d3e1f1", "#b5cde7", "#93b6db", "#6f9ccd", "#4b80ba", "#2f659f", "#0b2545"]      # 25.6 ... 0.4, <= 0.2 mm
CM, NM = ListedColormap(COL), BoundaryNorm(np.arange(-0.5, 8.5), 8)
plt.rcParams.update({
    "font.family": "serif", "font.serif": ["cmr10"], "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True,
    "axes.unicode_minus": False, "font.size": 9, "axes.labelsize": 9.5, "axes.titlesize": 9.5, "xtick.labelsize": 8,
    "ytick.labelsize": 8, "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.direction": "in", "ytick.direction": "in", "pdf.fonttype": 42})

tar = tarfile.open(TAR)
raw = lambda s: tar.extractfile([m for m in tar.getmembers() if m.name.endswith(s)][0]).read()


# ------------------------------------------------------------------ figura 1: strato limite
def table(s):
    up = raw(s).decode().split("=== DORSO ===")[1].split("=== VENTRE ===")[0]
    r = [[float(v) for v in l.split()[:7]] for l in up.split("\n") if re.match(r"\s*0\.\d\d\s", l)]
    a = np.array(r)[:, [0, 1, 6]]                # x/c, delta99 [mm], celle nello spessore
    return a[a[:, 0] <= 0.451]


estimate = lambda x: 1e3 * 0.37 * x * CHORD * (U * x * CHORD / NU) ** -0.2
b1, b2 = table("prod2/bl_eta05_tabella.txt"), table("output_codici/bl_les78_eta05_tabella.txt")
fig, (p, q) = plt.subplots(1, 2, figsize=(5.48, 2.35))
fig.subplots_adjust(left=0.085, right=0.985, bottom=0.185, top=0.89, wspace=0.24)
x = np.linspace(0.12, 0.47, 60)
p.plot(x, estimate(x), color=C_E, lw=1, ls=(0, (4, 2)), label="Estimate from the leading edge")
p.plot(x, estimate(x - 0.1), color=C_E, lw=1, ls=(0, (1, 1.6)), label="Estimate from $x/c = 0.1$")
for ax, k in ((p, 1), (q, 2)):
    ax.plot(b1[:, 0], b1[:, k], "-o", color=C_2, mfc="white", mec=C_2, ms=4.2, lw=1.1)
    ax.plot(b2[:, 0], b2[:, k], "-s", color=C_3, ms=3.9, lw=1.1)
    ax.set(xlim=(0.12, 0.47), xlabel="$x/c$")
    ax.xaxis.set_major_locator(FixedLocator([0.15, 0.25, 0.35, 0.45]))
    ax.xaxis.set_major_formatter(FixedFormatter(["0.15", "0.25", "0.35", "0.45"]))
p.set(ylim=(0, 2.2), ylabel=r"$\delta_{99}$ (mm)"); p.yaxis.set_major_locator(FixedLocator([0, 0.5, 1, 1.5, 2]))
q.set(ylim=(0, 18), ylabel="Number of cells"); q.yaxis.set_major_locator(FixedLocator([0, 5, 10, 15]))
p.set_title("(a) Thickness", loc="left"); q.set_title("(b) Cells across the thickness", loc="left")
p.legend(loc="upper left", frameon=False, fontsize=8.5, handlelength=2.2, borderaxespad=0.3, labelspacing=0.3)
p.text(0.303, 0.545, "Grid 2", color=C_3, fontsize=8.5); p.text(0.355, 0.24, "Grid 1", color=C_2)
q.text(0.262, 14.2, "Grid 2", color=C_3, ha="right"); q.text(0.30, 3.3, "Grid 1", color=C_2)
fig.savefig(os.path.join(OUT, "fig_wmles_grid_bl.pdf")); plt.close(fig)
for xx, dd, _ in b2:
    print("x/c %.2f  Grid 2 %.3f mm  stima da LE %.3f (%+.0f%%)  stima da 0.1 %.3f (%+.0f%%)" % (xx, dd, estimate(xx), 100 * (dd / estimate(xx) - 1), estimate(xx - 0.1), 100 * (dd / estimate(xx - 0.1) - 1)))
print("strato limite: Grid 1", b1.tolist(), " Grid 2", b2.tolist())

# ------------------------------------------------------------------ figura 2: urto
W = np.load(io.BytesIO(raw("les78/wall_les78.npz")))["p1_X"]
x_le, z_le = W[W[:, 0].argmin(), [0, 2]]


def cut(name):
    d = np.load(io.BytesIO(raw(name))); xz, off = d["xz"], np.r_[0, np.cumsum(d["nv"])]
    return dict(xz=xz, off=off, lo=np.minimum.reduceat(xz, off[:-1]), hi=np.maximum.reduceat(xz, off[:-1]),
                p=d["pressure"], M=d["mach"])


g = {r: cut("cut_s2_%s.npz" % r) for r in ("R36", "R46", "R130", "R144")}


def thickness(g, zc, semi=0.06):
    """spessore dell'urto [m] sulla linea orizzontale a z = z_LE + zc c: fra i passaggi da supersonico a subsonico si prende
    quello con il rapporto di pressione maggiore; finestra di +-0.06 c, o di 3 celle se piu' larga"""
    z = z_le + zc * CHORD
    m = (g["lo"][:, 1] <= z) & (g["hi"][:, 1] > z) & (g["lo"][:, 0] > x_le - 0.1 * CHORD) & (g["hi"][:, 0] < x_le + 1.2 * CHORD)
    o = np.argsort(g["lo"][m, 0]); x = 0.5 * (g["lo"][m, 0] + g["hi"][m, 0])[o]; pr, M = g["p"][m][o], g["M"][m][o]
    h = (g["hi"][m, 0] - g["lo"][m, 0])[o]; s = (x - x_le) / CHORD; best = (0, np.nan)
    for j in np.where((M[:-1] > 1) & (M[1:] <= 1))[0]:
        if not 0.3 < s[j] < 0.95:
            continue
        L = max(semi * CHORD, 3 * h[j]); w = abs(x - x[j]) < L; xx, pp = x[w], pr[w]
        dp = np.diff(pp) / np.diff(xx); k = np.argmax(dp); xm = 0.5 * (xx[k] + xx[k + 1])
        p1, p2 = pp[xx <= xm].min(), pp[xx >= xm].max()
        best = max(best, (p2 / p1, (p2 - p1) / dp[k]))
    return best[1]


def grid_map(ax, g, title):
    lo, hi = (g["lo"] - [x_le, z_le]) / CHORD, (g["hi"] - [x_le, z_le]) / CHORD
    m = np.where((hi[:, 0] > XL[0]) & (lo[:, 0] < XL[1]) & (hi[:, 1] > ZL[0]) & (lo[:, 1] < ZL[1]))[0]
    side = 1e3 * (g["hi"] - g["lo"]).max(1)[m]
    lev = np.clip(np.round(np.log2(409.6 / side)).astype(int) - 4, 0, 7); lev[side < 0.3] = 7
    P = [(g["xz"][g["off"][i]:g["off"][i + 1]] - [x_le, z_le]) / CHORD for i in m]
    for sel, lw, ec in ((side <= 3, 0.12, "face"), (side > 3, 0.25, "white")):
        ax.add_collection(PolyCollection([P[i] for i in np.where(sel)[0]], array=lev[sel], cmap=CM, norm=NM, lw=lw,
                                         edgecolors=ec, rasterized=True))
    # linea sonica: il campo, costante nelle celle, e' dipinto su una griglia regolare dalle celle grosse alle fini
    nx, nz = 640, 760; F = np.zeros((nz, nx))
    ix = lambda v, l, n: np.clip((v - l[0]) / (l[1] - l[0]) * n, 0, n).astype(int)
    a0, a1, c0, c1 = ix(lo[m, 0], XL, nx), ix(hi[m, 0], XL, nx), ix(lo[m, 1], ZL, nz), ix(hi[m, 1], ZL, nz)
    for i in np.argsort(-side):
        F[c0[i]:max(c1[i], c0[i] + 1), a0[i]:max(a1[i], a0[i] + 1)] = g["M"][m[i]]
    xx = XL[0] + (np.arange(nx) + 0.5) * (XL[1] - XL[0]) / nx; zz = ZL[0] + (np.arange(nz) + 0.5) * (ZL[1] - ZL[0]) / nz
    cs = ax.contour(xx, zz, F, [1.0], colors="none"); seg = max(cs.allsegs[0], key=len); cs.remove()
    ax.plot(seg[:, 0], seg[:, 1], color=C_S, lw=1.1)
    ax.set(xlim=XL, ylim=ZL, xlabel=r"$(x-x_\mathrm{LE})/c$"); ax.set_aspect("equal"); ax.set_facecolor("#c9c7bd")
    ax.set_title(title, loc="left")
    ax.xaxis.set_major_locator(FixedLocator([0, 0.5, 1])); ax.yaxis.set_major_locator(FixedLocator([0, 0.5, 1, 1.5]))


H = 3.25; w = 0.315; h = w * 5.48 * (ZL[1] - ZL[0]) / (XL[1] - XL[0]) / H
fig = plt.figure(figsize=(5.48, H))
a, b, c = (fig.add_axes([v, 0.285, u, h]) for v, u in ((0.082, w), (0.413, w), (0.762, 0.222)))
grid_map(a, g["R46"], "(a) Grid 2"); grid_map(b, g["R144"], "(b) Grid 3")
a.set_ylabel(r"$(z-z_\mathrm{LE})/c$"); b.set_yticklabels([])
cb = fig.colorbar(plt.cm.ScalarMappable(cmap=CM, norm=NM), cax=fig.add_axes([0.082, 0.115, 0.646, 0.03]), ticks=range(8),
                  orientation="horizontal")
cb.ax.set_xticklabels(["25.6", "12.8", "6.4", "3.2", "1.6", "0.8", "0.4", r"$\leq$0.2"]); cb.ax.tick_params(length=0)
cb.ax.minorticks_off(); cb.outline.set_linewidth(0.5); cb.set_label("Cell side (mm)", fontsize=9, labelpad=1)
Z = np.arange(0.20, 0.901, 0.05)
for r, st in (("R36", dict(marker="o", ms=3.4, mfc="white", mec=C_2, mew=1)), ("R46", dict(marker="o", ms=3.4, mfc="white", mec=C_2, mew=1)),
              ("R130", dict(marker="s", ms=3, mfc=C_3, mec="none")), ("R144", dict(marker="s", ms=3, mfc=C_3, mec="none"))):
    t = np.array([thickness(g[r], z) for z in Z]); c.plot(t / CHORD, Z, ls="none", **st)
    print("urto", r, "spessore [mm]", dict(zip(Z.round(2).tolist(), (1e3 * t).round(2).tolist())))
c.set(xscale="log", xlim=(0.0028, 0.5), ylim=ZL, xlabel="Thickness$/c$"); c.set_title("(c) Shock", loc="left")
c.yaxis.set_major_locator(FixedLocator([0, 0.5, 1, 1.5])); c.yaxis.set_major_formatter(FixedFormatter([""] * 4))
c.xaxis.set_major_locator(FixedLocator([0.01, 0.1])); c.xaxis.set_major_formatter(FixedFormatter(["0.01", "0.1"]))
c.xaxis.set_minor_locator(NullLocator())
c.text(0.098, 1.0, "Grid 2", color=C_2); c.text(0.0036, 1.0, "Grid 3", color=C_3)
fig.savefig(os.path.join(OUT, "fig_wmles_grid_shock.pdf"), dpi=400); plt.close(fig)

# ------------------------------------------------------------------ figura 3: celle per ingrandimenti successivi
G3 = g["R144"]


def wall_x(z):
    """x della parete alla quota z: fine della fila continua di celle che arriva da monte"""
    m = np.where((G3["lo"][:, 1] <= z) & (G3["hi"][:, 1] > z) & (abs(G3["lo"][:, 0] - x_le) < 5e-3))[0]
    m = m[np.argsort(G3["lo"][m, 0])]; e = G3["hi"][m[0], 0]
    for i in m[1:]:
        if G3["lo"][i, 0] > e + 3e-6:
            break
        e = max(e, G3["hi"][i, 0])
    return e


zz = np.linspace(z_le - 1e-3, z_le + 1e-3, 201); wx = np.array([wall_x(z) for z in zz])
LE = np.array([wx.min(), zz[wx.argmin()]])           # punto piu' avanzato della sezione sul piano del taglio


def draw_cells(ax, x, z, scale):
    """celle vere nella finestra; spessore del tratto proporzionale al lato stampato, cosi' le zone fini non diventano una macchia"""
    lo, hi = scale * (G3["lo"] - LE), scale * (G3["hi"] - LE)
    m = np.where((hi[:, 0] > x[0]) & (lo[:, 0] < x[1]) & (hi[:, 1] > z[0]) & (lo[:, 1] < z[1]))[0]
    lw = np.clip(0.16 * (hi[m] - lo[m]).max(1) * 2.36 * 72 / (x[1] - x[0]), 0.02, 0.45)
    ax.add_collection(PolyCollection([scale * (G3["xz"][G3["off"][i]:G3["off"][i + 1]] - LE) for i in m], facecolors="white",
                                     edgecolors=C_3, linewidths=lw, rasterized=len(m) > 8000))
    ax.set(xlim=x, ylim=z, xlabel=r"$x-x_\mathrm{LE}$ (%s)" % ("m" if scale == 1 else "mm")); ax.set_aspect("equal"); ax.set_facecolor("#c9c7bd")


d0, d1 = G3["lo"].min(0) - LE, G3["hi"].max(0) - LE; asp = (d1[1] - d0[1]) / (d1[0] - d0[0])     # il primo riquadro e' il dominio
WIN = [((d0[0], d1[0]), (d0[1] + d1[1]) / 2, 1), ((-0.24, 0.38), 0.045, 1), ((-4, 8), 1.0, 1e3), ((-0.8, 1.0), 0.0, 1e3)]
fig, ax = plt.subplots(2, 2, figsize=(5.48, 4.95)); ax = ax.ravel()
fig.subplots_adjust(left=0.095, right=0.985, bottom=0.085, top=0.955, wspace=0.24, hspace=0.30)
for n, ((x, zc, s), tt) in enumerate(zip(WIN, ("(a) Whole domain", "(b) Wing section", "(c) Leading edge", "(d) Detail"))):
    h = (x[1] - x[0]) * asp; draw_cells(ax[n], x, (zc - h / 2, zc + h / 2), s); ax[n].set_title(tt, loc="left")
    if n:                                                                              # zona ingrandita, sul riquadro precedente
        k = WIN[n - 1][2] / s; ax[n - 1].add_patch(plt.Rectangle((k * x[0], k * (zc - h / 2)), k * (x[1] - x[0]), k * h, fill=False, ec=C_S, lw=1.1, zorder=5))
ax[0].set_ylabel(r"$z-z_\mathrm{LE}$ (m)"); ax[2].set_ylabel(r"$z-z_\mathrm{LE}$ (mm)")
ax[0].set_xticks([-5, 0, 5, 10]); ax[0].set_yticks([-5, 0, 5]); ax[3].set_xticks([-0.5, 0, 0.5, 1]); ax[3].set_yticks([-0.5, 0, 0.5])
fig.savefig(os.path.join(OUT, "fig_wmles_grid_zoom.pdf"), dpi=600); plt.close(fig)

# ------------------------------------------------------------------ figura 4: zone di celle sopra il dorso, Grid 1 e Grid 2
WALL = np.load(io.BytesIO(raw("les78/wall_les78.npz"))); up = W[WALL["p1_up"].astype(bool)]
bins = np.linspace(x_le, x_le + CHORD, 701); k = np.digitize(up[:, 0], bins) - 1; ok = [j for j in range(700) if (k == j).any()]
xs = np.linspace(up[k == ok[0], 0].mean(), up[k == ok[-1], 0].mean(), 1201)
zs = np.interp(xs, [up[k == j, 0].mean() for j in ok], [up[k == j, 2].mean() for j in ok])
win = np.hanning(25) / np.hanning(25).sum()
sm = np.convolve(np.r_[2 * zs[0] - zs[12:0:-1], zs, 2 * zs[-1] - zs[-2:-14:-1]], win, "valid"); far = xs > x_le + 0.03 * CHORD
zs[far] = sm[far]; dz = np.gradient(zs, xs); nx, nz = -dz / np.hypot(dz, 1), 1 / np.hypot(dz, 1)
XQ, DQ = np.linspace(0.012, 0.972, 193), np.geomspace(2.5e-5, 0.06, 190)


def zones(name, data=None):
    """altezza [m] fino a cui le celle hanno lato <= 409.6/2^L mm, lungo la normale al dorso, per L = 13 ... 9"""
    d = np.load(data) if data else np.load(io.BytesIO(raw(name))); off = np.r_[0, np.cumsum(d["nv"])]
    lo, hi = np.minimum.reduceat(d["xz"], off[:-1]), np.maximum.reduceat(d["xz"], off[:-1])
    lev = np.clip(np.round(np.log2(0.4096 / (hi - lo).max(1))).astype(int), 0, 13); L = np.full((len(DQ), len(XQ)), -1)
    for j, x in enumerate(x_le + XQ * CHORD):
        n = np.array([np.interp(x, xs, nx), np.interp(x, xs, nz)]); n /= np.hypot(*n)
        P = np.c_[x + n[0] * DQ, np.interp(x, xs, zs) + n[1] * DQ]
        q = np.where((hi >= P.min(0) - 1e-6).all(1) & (lo <= P.max(0) + 1e-6).all(1))[0]
        for i in q[np.argsort(lev[q])]:
            L[((P >= lo[i]) & (P <= hi[i])).all(1), j] = lev[i]
    H = {}
    for l in (13, 12, 11, 10, 9):
        bad = [np.where((v < l) & (v >= 0))[0] for v in L.T]; h = np.array([DQ[b[0]] if len(b) else DQ[-1] for b in bad]); h[h < 1e-4] = 0
        H[l] = np.array([np.median(h[max(0, i - 4):i + 5]) for i in range(len(h))])
    return H


ZONE = {13: "#1f4e8c", 12: "#6d9acb", 11: "#c3d9ee", 10: "#f2c27e", 9: "#ece7dc"}
# urto a eta 0.50: galleria 0.34 e Tamaki e Kawai 0.497 (Fig. 17, griglia fine), come nella 5.2.3; Grid 1 0.62-0.65 (20 istanti); Grid 2 0.59
z1, z2 = zones(None, os.path.join(os.path.dirname(os.path.abspath(TAR)), "grid1_cut_s2_R80.npz")), zones("cut_s2_R46.npz")
fig, ax = plt.subplots(2, 1, figsize=(5.48, 3.8), sharex=True); fig.subplots_adjust(left=0.105, right=0.985, bottom=0.105, top=0.91, hspace=0.2)
for a, h, bl, sh, tt in ((ax[0], z1, b1, 0.63, "(a) Grid 1"), (ax[1], z2, b2, 0.59, "(b) Grid 2")):
    low = np.full(len(XQ), 0.03)
    for l, col in ZONE.items():
        top = np.maximum(1e3 * h[l], low); a.fill_between(XQ, low, top, color=col, lw=0); low = top
    a.plot(bl[:, 0], bl[:, 1], "-o", color="k", mfc="white", ms=3.6, lw=1.1, mew=0.9)
    for x, ls in ((0.34, (0, (4, 2))), (0.497, (0, (1, 1.5))), (sh, "-")):
        a.axvline(x, color=C_S, lw=1.2, ls=ls)
    a.set(yscale="log", ylim=(0.03, 60), xlim=(0.02, 0.96), ylabel="Wall distance (mm)"); a.set_title(tt, loc="left")
    a.set_yticks([0.1, 1, 10]); a.set_yticklabels(["0.1", "1", "10"]); a.text(sh + 0.007, 40, "Computed", color=C_S, fontsize=8, va="center")
for x, t in ((0.34, "Experiment"), (0.497, "Tamaki and Kawai")):
    ax[0].text(x, 66, t, color=C_S, fontsize=8, va="bottom", ha="center")
for a, x, y, t, col in ((0, .09, .075, "0.05 mm", "w"), (0, .294, .075, "0.1 mm", "w"), (0, .80, .4, "0.2 mm", "k"), (0, .80, 5.6, "0.4 mm", "k"),
                        (0, .10, 22, r"$\geq$ 1.6 mm", "k"), (1, .09, .075, "0.05 mm", "w"), (1, .68, .2, "0.1 mm", "w"),
                        (1, .86, .4, "0.2 mm", "k"), (1, .80, 8.5, "0.4 mm", "k")):
    ax[a].text(x, y, t, color=col, fontsize=8, ha="center", va="center")
ax[1].set_xlabel("$x/c$"); fig.savefig(os.path.join(OUT, "fig_wmles_grid_zones.pdf")); plt.close(fig)
