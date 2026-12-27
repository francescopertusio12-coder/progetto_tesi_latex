"""
Figura della legge di parete (sezione 2.3 della tesi, fig:turb_law_of_wall).

Profilo di velocita' medio di uno strato limite turbolento in unita' di parete:
  - legge di parete di van Driest (Pope 2000, eq. 7.144-7.145, kappa = 0.41, A+ = 26), integrata numericamente;
  - contributo di scia di Coles nella regione esterna (Pope 2000, eq. 7.148-7.149, Pi = 0.5);
  - per confronto u+ = y+ e legge logaritmica (kappa = 0.41, B = 5.2, Pope 2000, eq. 7.43-7.44).
Il profilo e' calcolato per Re_tau = 1000 (valore di esempio). Zone: y+ = 5, y+ = 30, y = 0.2 delta.

Uso: python3 plot_law_of_wall.py fig_law_of_wall.pdf
"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = sys.argv[1] if len(sys.argv) > 1 else "fig_law_of_wall.pdf"
KAPPA, B, APLUS, PI, RETAU = 0.41, 5.2, 26.0, 0.5, 1000.0
C_PROF, C_REF, C_TXT = "#1f4e8c", "#7a7a7a", "#444444"

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["cmr10"], "mathtext.fontset": "cm",
    "axes.formatter.use_mathtext": True, "axes.unicode_minus": False,
    "font.size": 9, "axes.labelsize": 10, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.direction": "in", "ytick.direction": "in", "pdf.fonttype": 42,
})

yp = np.concatenate([[0.0], np.logspace(-2, np.log10(RETAU), 20000)])
lm = KAPPA * yp * (1.0 - np.exp(-yp / APLUS))
dudy = 2.0 / (1.0 + np.sqrt(1.0 + 4.0 * lm**2))
up = np.concatenate([[0.0], np.cumsum(0.5 * (dudy[1:] + dudy[:-1]) * np.diff(yp))])
up += PI / KAPPA * 2.0 * np.sin(0.5 * np.pi * yp / RETAU)**2

fig, ax = plt.subplots(figsize=(5.48, 3.35))
edges = [1.0, 5.0, 30.0, 0.2 * RETAU, RETAU]
names = ["viscous\nsublayer", "buffer\nlayer", "logarithmic\nregion", "outer\nregion"]
for k, (a, b) in enumerate(zip(edges[:-1], edges[1:])):
    ax.axvspan(a, b, color="#eaf0f7" if k % 2 == 0 else "#f6f6f6", lw=0, zorder=0)
    ax.text(np.sqrt(a * b), 28.3, names[k], ha="center", va="top", color=C_TXT, linespacing=1.15)

y1 = np.logspace(0, np.log10(14.0), 200)
ax.plot(y1, y1, ":", color=C_REF, lw=1.3)
y2 = np.logspace(np.log10(7.0), np.log10(RETAU), 200)
ax.plot(y2, np.log(y2) / KAPPA + B, "--", color=C_REF, lw=1.2)
m = yp >= 1.0
ax.plot(yp[m], up[m], "-", color=C_PROF, lw=1.9)

ax.text(6.3, 4.6, r"$u^+ = y^+$", color=C_TXT, ha="left", va="center")
ax.text(6.3, 11.6, r"$u^+ = \frac{1}{\kappa}\,\ln y^+ + B$", color=C_TXT, ha="right", va="center")
for x, s in ((0.2 * RETAU, r"$y = 0.2\,\delta$"), (RETAU, r"$y = \delta$")):
    ax.plot([x, x], [0, 2.4], color=C_TXT, lw=0.7)
    ax.text(x / 1.08, 1.2, s, ha="right", va="center", color=C_TXT)

ax.set_xscale("log")
ax.set_xlim(1.0, 1500.0)
ax.set_ylim(0.0, 29.0)
ax.set_xticks([1, 5, 10, 30, 100, 1000])
ax.set_xticklabels(["1", "5", "10", "30", "100", "1000"])
ax.minorticks_off()
ax.set_yticks([0, 5, 10, 15, 20, 25])
ax.set_xlabel(r"$y^+$")
ax.set_ylabel(r"$u^+$")
fig.tight_layout(pad=0.4)
# Shows: Legge di parete: grafico u+ contro y+ (scala logaritmica) con sottostrato viscoso, buffer, zona logaritmica e regione esterna. Il profilo segue u+ = y+ fino a circa 5 e la legge logaritmica da circa 30.
# Methods:
# 1. Legge di parete di van Driest (Pope 2000, eq. 7.144-7.145; kappa 0.41, A+ 26), integrata numericamente.
# 2. Contributo di scia di Coles nella regione esterna (Pope 2000, eq. 7.148-7.149; Pi 0.5).
# 3. Spessore dello strato limite fissato a 1000 unita' di parete, come esempio.
# 4. Linee grigie: u+ = y+ e legge logaritmica con kappa 0.41 e B 5.2.
# 5. Zone: y+ 5, y+ 30 e un quinto dello spessore.
fig.savefig(OUT)
