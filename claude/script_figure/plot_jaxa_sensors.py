"""
Figura del caso di prova del capitolo 5 (fig:wmles_sensors).

(a) pianta del semimodello JAXA usato nelle WMLES (sagoma ricavata dalla proiezione in pianta delle facce di parete, celle
    1 x 2 mm, mappa_les5.npz), linea dei dischetti del trip della galleria (x/c = 0.10) e sezioni di misura;
(b) posizione in corda di prese stazionarie e sensori instazionari (Koike et al. 2016, Table 2).
La linea a x/c = 0.10 e' ottenuta spostando di 0.05 corde la linea di trip del calcolo (trip_lines_wing.dat, x/c = 0.05).

Uso: python3 plot_jaxa_sensors.py mappa_les5.npz trip_lines_wing.dat fig_jaxa_sensors.pdf
"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

MAP, TRIP, OUT = sys.argv[1:4]
B2 = 1.26927 / 2.0                      # semiapertura [m], Koike Table 1
C_S, C_P, C_T, C_TXT = "#1f4e8c", "#1a1a1a", "#b5651d", "#444444"

# Koike et al. 2016, Table 2
PORTS = {0.5021: [0.0000, 0.0099, 0.0248, 0.0497, 0.0996, 0.1995, 0.2994, 0.3994, 0.4994, 0.6995, 0.8998, 0.9499],
         0.6028: [0.0000, 0.0097, 0.0245, 0.0494, 0.0992, 0.1990, 0.2989, 0.3988, 0.4988, 0.6990, 0.8995, 0.9497]}
SENS = {0.4997: [0.2819, 0.3040, 0.3260, 0.3480, 0.3700, 0.3920, 0.4140, 0.4360, 0.4581, 0.5700, 0.6800, 0.7903],
        0.6004: [0.1605, 0.1854, 0.2102, 0.2351, 0.2600, 0.2848, 0.3097, 0.3346, 0.3595, 0.4950, 0.6310, 0.7677]}

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["cmr10"], "mathtext.fontset": "cm",
    "axes.formatter.use_mathtext": True, "axes.unicode_minus": False,
    "font.size": 9, "axes.labelsize": 10, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.direction": "in", "ytick.direction": "in", "pdf.fonttype": 42,
})

d = np.load(MAP)
xc = 0.5 * (d["xe"][1:] + d["xe"][:-1]); yc = 0.5 * (d["ye"][1:] + d["ye"][:-1])
solid = np.isfinite(d["cp_up"]) | np.isfinite(d["cp_lo"])
low = yc < 0.072                        # fusoliera: le facce sono piu' grandi delle celle della mappa, si riempiono i vuoti
S = solid[low]
for j in range(low.sum()):
    idx = np.where(S[j])[0]
    for a, b in zip(idx[:-1], idx[1:]):
        if b - a < 25:
            S[j, a:b] = True
solid[low] = S
for i in np.where(solid[low].any(axis=0))[0]:
    solid[: np.where(solid[low, i])[0].max() + 1, i] = True
xg = np.concatenate([[xc[0] - 0.001], xc, [xc[-1] + 0.001]]); yg = np.concatenate([yc, [yc[-1] + 0.002]])
Z = np.zeros((yg.size, xg.size)); Z[:-1, 1:-1] = solid


def edges(y):
    """bordo d'attacco e d'uscita dell'ala alla quota y (primo tratto continuo della sagoma)"""
    x = xc[solid[np.argmin(abs(yc - y))]]
    s = np.split(x, np.where(np.diff(x) > 0.004)[0] + 1)[0]
    return s[0] - 0.0005, s[-1] + 0.0005


rows = [l.split() for l in open(TRIP) if not l.startswith("#")]
n = int(rows[1][0]); tr = np.array(rows[2:2 + n], float)      # linea del dorso
k = np.arange(4, n - 1, 8)
xt = np.array([x + 0.05 * (edges(y)[1] - edges(y)[0]) for x, y in tr[k, :2]]); yt = tr[k, 1]
xt = np.where(yt > 0.235, np.polyval(np.polyfit(yt[yt > 0.235], xt[yt > 0.235], 2), yt), xt)

fig = plt.figure(figsize=(5.48, 4.05))
ax = fig.add_axes([0.075, 0.415, 0.915, 0.575])
ax.contourf(xg, yg, Z, [0.5, 1.5], colors=["#e4e7ec"])
ax.contour(xg, yg, Z, [0.5], colors=["#8a8f99"], linewidths=0.6)
ax.plot(xt, yt, "--", color=C_T, lw=1.1)
for eta, lab in ((0.50, r"$\eta = 0.50$"), (0.60, r"$\eta = 0.60$")):
    a, b = edges(eta * B2)
    ax.plot([a, b], [eta * B2] * 2, "-", color=C_S, lw=1.6, solid_capstyle="butt")
    ax.text(b + 0.012, eta * B2, lab, ha="left", va="center", color=C_S)
ax.annotate("trip dots, $x/c = 0.10$", xy=(np.interp(0.45, yt, xt), 0.45), xytext=(0.72, 0.525), ha="right", va="center",
            color=C_T, arrowprops=dict(arrowstyle="-", color=C_T, lw=0.6, shrinkA=2, shrinkB=2))
ax.annotate("", xy=(0.24, 0.32), xytext=(0.09, 0.32), arrowprops=dict(arrowstyle="-|>", color=C_TXT, lw=0.9))
ax.text(0.165, 0.335, r"$U_\infty$", ha="center", va="bottom", color=C_TXT)
ax.set_aspect("equal"); ax.set_xlim(0.03, 1.45); ax.set_ylim(0.0, 0.665)
ax.set_xlabel("$x$ [m]", labelpad=1); ax.set_ylabel("$y$ [m]")
ax.text(0.012, 0.965, "(a)", transform=ax.transAxes, ha="left", va="top")

bx = fig.add_axes([0.275, 0.105, 0.690, 0.215])
ticks = []
for y, (eta, xs, kind) in zip((3.15, 2.35, 0.95, 0.15), ((0.6028, PORTS[0.6028], "p"), (0.6004, SENS[0.6004], "s"),
                                                       (0.5021, PORTS[0.5021], "p"), (0.4997, SENS[0.4997], "s"))):
    if kind == "p":
        bx.plot(xs, [y] * 12, "o", color=C_P, ms=3.4, mew=0, clip_on=False)
    else:
        bx.plot(xs, [y] * 12, "s", mfc="white", mec=C_S, mew=0.9, ms=3.6, clip_on=False)
    ticks.append((y, ("ports" if kind == "p" else "unsteady sensors") + r", $\eta = %.3f$" % eta))
bx.axvline(0.10, ls="--", color=C_T, lw=0.9, zorder=0)
bx.set_yticks([t[0] for t in ticks]); bx.set_yticklabels([t[1] for t in ticks]); bx.tick_params(axis="y", length=0)
bx.set_xlim(-0.02, 1.0); bx.set_ylim(-0.45, 3.75); bx.set_xticks(np.arange(0, 1.01, 0.1))
bx.set_xlabel("$x/c$", labelpad=1)
fig.text(0.012, 0.335, "(b)", ha="left", va="top")
for s in ("top", "right"):
    bx.spines[s].set_visible(False)
fig.savefig(OUT)
if OUT.endswith(".pdf"):
    fig.savefig(OUT[:-4] + ".png", dpi=200)
