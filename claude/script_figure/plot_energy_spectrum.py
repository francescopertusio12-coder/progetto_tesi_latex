"""
Figura dello spettro di energia (sezione 2.6 della tesi, fig:turb_spectrum).

Distribuzione dell'energia cinetica turbolenta fra i vortici di diversa dimensione, e parte risolta
o modellata in DNS, LES e RANS.
  - Spettro modello di Pope (2000), eq. 6.246-6.248, con C = 1.5, beta = 5.2, p0 = 2; c_L e c_eta trovati
    imponendo che energia e dissipazione abbiano il valore corretto. R_lambda = 600 (esempio).
  - Ascissa: dimensione l = 2 pi / (numero d'onda), scala logaritmica, decrescente verso destra; l0 e' la scala
    integrale L11 (come Pope, p. 242), eta la lunghezza di Kolmogorov.
  - Ordinata: numero d'onda per spettro, cosi' che l'area sotto la curva sia energia (Pope, eq. 6.262).
  - Delta: esempio, dove il 90% dell'energia sta nei vortici piu' grandi (Pope, Table 6.2: l = 0.16 L11).

Uso: python3 plot_energy_spectrum.py fig_energy_spectrum.pdf
"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = sys.argv[1] if len(sys.argv) > 1 else "fig_energy_spectrum.pdf"
RL, C, BETA, P0, SHARE = 600.0, 1.5, 5.2, 2.0, 0.90
C_RES, C_MOD, C_TXT = "#1f4e8c", "#d4d4d4", "#444444"

# --- spettro modello, unita' di Kolmogorov (epsilon = nu = 1) ---
ktot = 1.5 * RL / np.sqrt(15.0)
L = ktot**1.5
K = np.logspace(np.log10(1e-3 / L), 1.3, 40000)
integ = lambda f: np.sum(0.5 * (f[1:] * K[1:] + f[:-1] * K[:-1]) * np.diff(np.log(K)))

def spec(cl, ce):
    fl = (K * L / np.sqrt((K * L)**2 + cl))**(5.0 / 3.0 + P0)
    return C * K**(-5.0 / 3.0) * fl * np.exp(-BETA * ((K**4 + ce**4)**0.25 - ce))

res = lambda p: np.array([integ(spec(*p)) / ktot - 1.0, integ(2.0 * K**2 * spec(*p)) - 1.0])
p = np.array([6.78, 0.40])
for _ in range(50):
    f = res(p)
    J = np.column_stack([(res(p + np.eye(2)[i] * p[i] * 1e-5) - f) / (p[i] * 1e-5) for i in (0, 1)])
    p = p - np.linalg.solve(J, f)
E = spec(*p)
L11 = 3.0 * np.pi / (4.0 * ktot) * integ(E / K)
ke = K * E / ktot
cum = np.concatenate([[0.0], np.cumsum(0.5 * (ke[1:] + ke[:-1]) * np.diff(np.log(K)))])
x = K * L11 / (2.0 * np.pi)                      # l0 / l
x_cut = np.interp(SHARE, cum, x)
x_eta = L11
print("l_Delta/l0 = %.3f, eta/l0 = %.2e, energia totale %.4f" % (1.0 / x_cut, 1.0 / x_eta, cum[-1]))

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["cmr10"], "mathtext.fontset": "cm",
    "axes.formatter.use_mathtext": True, "axes.unicode_minus": False,
    "font.size": 9, "axes.labelsize": 10, "xtick.labelsize": 10, "ytick.labelsize": 9,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.direction": "in", "ytick.direction": "in", "pdf.fonttype": 42,
})
XL = (0.02, 5000.0)
fig, (ax, bx) = plt.subplots(2, 1, figsize=(5.48, 3.6), sharex=True,
                             gridspec_kw={"height_ratios": [2.1, 1.0], "hspace": 0.0})
xp = np.logspace(np.log10(XL[0]), np.log10(XL[1]), 500)      # pochi punti: PDF leggero
xp = np.sort(np.append(xp, x_cut))
kp = np.interp(xp, x, ke)
a, b = xp <= x_cut, xp >= x_cut
ax.fill_between(xp[a], 0, kp[a], color=C_RES, alpha=0.18, lw=0)
ax.fill_between(xp[b], 0, kp[b], color=C_MOD, alpha=0.9, lw=0)
ax.plot(xp, kp, color=C_RES, lw=1.9)
ax.set_xscale("log")
ax.set_xlim(*XL)
ax.set_ylim(0, 1.16 * ke.max())
ax.set_yticks([])
ax.set_ylabel("Kinetic energy")
ax.text(0.62, 0.42 * ke.max(), "large eddies:\n90% of the energy", ha="center", va="center", color=C_TXT, linespacing=1.25)
ax.text(9.0, 0.30 * ke.max(), "small eddies:\n10% of the energy", ha="left", va="center", color=C_TXT, linespacing=1.25)

for y, name, xr in ((2, "DNS", XL[1]), (1, "LES", x_cut), (0, "RANS", None)):
    if xr:
        bx.barh(y, xr - XL[0], left=XL[0], height=0.62, color=C_RES, lw=0)
        bx.text(np.sqrt(XL[0] * xr), y, "resolved", ha="center", va="center", color="white")
    if xr != XL[1]:
        s = xr or XL[0]
        bx.barh(y, XL[1] - s, left=s, height=0.62, color=C_MOD, lw=0)
        bx.text(np.sqrt(s * XL[1]), y, "modelled", ha="center", va="center", color="black")
bx.set_ylim(-0.6, 2.75)
bx.set_yticks([0, 1, 2])
bx.set_yticklabels(["RANS", "LES", "DNS"])
bx.tick_params(axis="y", length=0)
for c in (ax, bx):
    c.minorticks_off()
    c.axvline(x_cut, color=C_TXT, lw=0.8, ls="--", zorder=0.5 if c is bx else 3)
bx.set_xticks([1.0, x_cut, x_eta])
bx.set_xticklabels([r"$\ell_0$", r"$\Delta$", r"$\eta$"])
bx.set_xlabel(r"Size of the eddies $\ell$, decreasing to the right (logarithmic scale)", fontsize=9)
ax.tick_params(axis="x", length=0)
fig.tight_layout(pad=0.4, h_pad=0.0)
fig.subplots_adjust(hspace=0.0)
# Shows: Energia turbolenta per dimensione dei vortici: curva sopra, barre DNS, LES e RANS sotto. Il 90% dell'energia sta nei vortici piu' grandi di Delta, che la LES risolve; la DNS risolve tutto, le RANS modellano tutto.
# Changed: etichetta dei vortici piccoli con la quota di energia; curva con meno punti.
# Methods:
# 1. Spettro modello di Pope (2000, eq. 6.246-6.248), con numero di Reynolds di Taylor 600 come esempio.
# 2. Costanti trovate imponendo energia e dissipazione; percentuali controllate con la Table 6.2 di Pope.
# 3. Curva moltiplicata per il numero d'onda, cosi' che l'area sotto la curva sia energia.
# 4. Delta posto, come esempio, dove il 90% dell'energia sta nei vortici piu' grandi.
fig.savefig(OUT)
