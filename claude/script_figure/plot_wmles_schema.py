"""
Schema della WMLES (sezione 2.7 della tesi, fig:turb_wmles).

(a) Strato limite con la griglia della LES: celle proporzionali a delta, raccordo a h_wm = 0.2 delta (Larsson et al. 2016, p. 210), tre celle sotto il raccordo.
    Profilo di velocita': legge di parete di van Driest piu' scia di Coles (Pope 2000), Re_tau = 2000, solo come esempio.
(b) Modello di parete: griglia fine fra la parete e h_wm; il profilo e' la soluzione del modello di equilibrio
    (Larsson et al. 2016, eq. 3 e 5, kappa = 0.41, A+ = 17) a densita' costante.

Uso: python3 plot_wmles_schema.py fig_wmles_schema.pdf
"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = sys.argv[1] if len(sys.argv) > 1 else "fig_wmles_schema.pdf"
BLUE, GRID, BAND, TXT = "#1f4e8c", "#b5b5b5", "#e9e9e9", "#333333"
RET, HWM, NB = 2000.0, 0.2, 3

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["cmr10"], "mathtext.fontset": "cm",
    "axes.formatter.use_mathtext": True, "axes.unicode_minus": False,
    "font.size": 9, "axes.linewidth": 0.6, "pdf.fonttype": 42,
})
cum = lambda f, y: np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(y))])

# profilo di tutto lo strato limite (a)
yp = np.concatenate([[0.0], np.geomspace(1e-2, RET, 3000)])
lm = 0.41 * yp * (1 - np.exp(-yp / 26.0))
up = cum(2.0 / (1.0 + np.sqrt(1.0 + 4.0 * lm**2)), yp) + 2 * 0.5 / 0.41 * np.sin(0.5 * np.pi * yp / RET)**2
y, u = yp / RET, up / up[-1]
# soluzione del modello di equilibrio (b)
ym = np.concatenate([[0.0], np.geomspace(1e-2, HWM * RET, 1500)])
um = cum(1.0 / (1.0 + 0.41 * ym * (1 - np.exp(-ym / 17.0))**2), ym)
um, ym = um / um[-1], ym / ym[-1]

fig = plt.figure(figsize=(5.48, 2.75))
ax = fig.add_axes([0.068, 0.115, 0.450, 0.855])
bx = fig.add_axes([0.620, 0.115, 0.205, 0.855])

# (a) griglia della LES
d = HWM / NB
W = 18 * d
H = 1.2
ax.axhspan(0, HWM, color=BAND, lw=0, zorder=0)
for k in range(int(round(H / d)) + 1):
    ax.plot([0, W], [k * d, k * d], color=GRID, lw=0.45, zorder=1)
for k in range(int(round(W / d)) + 1):
    ax.plot([k * d, k * d], [0, H], color=GRID, lw=0.45, zorder=1)
x0, sc = 0.06, 0.58
ye = np.append(y, H)
ax.plot(x0 + sc * np.append(u, 1.0), ye, color=BLUE, lw=1.9, zorder=4)
ax.plot([x0, x0], [0, H], color=BLUE, lw=0.8, zorder=4)
for yy in np.arange(0.5, 17) * d:
    ax.annotate("", (x0 + sc * np.interp(yy, ye, np.append(u, 1.0)), yy), (x0, yy),
                arrowprops=dict(arrowstyle="-|>,head_length=0.25,head_width=0.11", color=BLUE, lw=0.6, shrinkA=0, shrinkB=0), zorder=3)
ax.plot([0, W], [HWM, HWM], color=TXT, lw=1.1, zorder=5)
ax.plot([0, W], [1, 1], color=TXT, lw=0.9, ls="--", zorder=5)
box = dict(boxstyle="square,pad=0.18", fc="white", ec="none")
ax.text(0.925, 0.60, "outer part:\neddies computed\nby the LES", ha="center", va="center", bbox=box, zorder=6, linespacing=1.25)
ax.text(0.925, 0.10, "inner part:\nwall model", ha="center", va="center", bbox=dict(boxstyle="square,pad=0.12", fc=BAND, ec="none"), zorder=6, linespacing=1.15)
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.set_yticks([0, HWM, 1.0])
ax.set_yticklabels([r"$0$", r"$h_{wm}$", r"$\delta$"], fontsize=10)
ax.set_xticks([])
ax.tick_params(length=0)
ax.set_xlabel("(a) grid of the LES", labelpad=5)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.spines["left"].set_linewidth(0.6)
ax.spines["bottom"].set_linewidth(2.2)

# (b) modello di parete
bx.set_facecolor(BAND)
yg = np.geomspace(0.012, 1.0, 17)
for v in yg:
    bx.plot([0, 1.18], [v, v], color=GRID, lw=0.45, zorder=1)
bx.plot(0.04 + um, ym, color=BLUE, lw=1.9, zorder=4)
bx.plot([1.04], [1.0], "o", color=BLUE, ms=4.5, zorder=6, clip_on=False)
bx.set_xlim(0, 1.18)
bx.set_ylim(0, 1.0)
bx.set_xticks([])
bx.set_yticks([0, 1.0])
bx.set_yticklabels([r"$0$", r"$h_{wm}$"], fontsize=10)
bx.tick_params(length=0)
bx.set_xlabel("(b) wall model", labelpad=5)
bx.spines["right"].set_visible(False)
bx.spines["top"].set_linewidth(1.1)
bx.spines["bottom"].set_linewidth(2.2)
ar = dict(arrowstyle="-|>,head_length=0.4,head_width=0.18", color=TXT, lw=1.0, shrinkA=0, shrinkB=0)
bx.annotate("", (1.10, 1.0), (1.86, 1.0), arrowprops=ar, annotation_clip=False, zorder=7)
bx.text(1.60, 0.985, "$u,\\ T$\nfrom the\nLES", ha="center", va="top", linespacing=1.3)
bx.annotate("", (1.86, 0.0), (1.18, 0.0), arrowprops=ar, annotation_clip=False, zorder=7)
bx.text(1.60, 0.03, "$\\tau_w,\\ q_w$\nto the\nLES", ha="center", va="bottom", linespacing=1.3)
fig.savefig(OUT)
