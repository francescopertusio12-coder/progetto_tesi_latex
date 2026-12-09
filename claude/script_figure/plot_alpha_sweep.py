"""
Figure della sezione 2.8 (Angle-of-attack sweep).

  fig_alpha_coeffs.pdf : (a) CL-alpha, (b) CD-alpha, (c) polare CL-CD
  fig_cp_alpha.pdf     : Cp a eta = 0.283, 0.502, 0.846 per alpha = 0, 1, 2, 3 deg

Dati:
  - questo lavoro, Fluent SST, mesh medium: <RANS>/alpha_sweep/coefficienti_alpha_sweep.csv
    e <RANS>/alpha_sweep/alpha_N/andamento_cp_eta_XXX
  - punto di crociera, mesh baseline (alpha 2.38): valori della sezione 2.6 (scritti qui sotto)
  - Du e Agarwal 2017, SST: <RANS>/cl_WBT_paper_Du.csv, cd_WBT_paper_Du.csv (righe 11-18; digitalizzati)
  - NTF, Ames, ETW (Rivers et al. 2015, Fig. 12, pannelli ingranditi; digitalizzati):
    <RANS>/cp_eta_diversi/dati_digitalizzati/{NTF,Ames}_{cl,cd}.csv, ETW_cd.csv
    ETW: solo il punto run 153 / 345 (alpha 2.88, CL 0.498, CD 269.3) per CL e polare.

Uso:  python3 plot_alpha_sweep.py <cartella RANS> <cartella di uscita>
Richiede numpy e matplotlib.
"""
import sys
import os
import numpy as np
import matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

RANS, OUT = sys.argv[1], sys.argv[2]
SW = os.path.join(RANS, "alpha_sweep")
DD = os.path.join(RANS, "cp_eta_diversi", "dati_digitalizzati")

C_PRES = "#1f4e8c"   # questo lavoro
C_DU = "#7a7a7a"     # Du e Agarwal
C_EXP = "#1a1a1a"    # gallerie
AR = 9.0

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["cmr10"], "mathtext.fontset": "cm",
    "axes.formatter.use_mathtext": True, "axes.unicode_minus": False,
    "font.size": 9, "axes.labelsize": 10, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.direction": "in", "ytick.direction": "in",
})


def ld(path):
    return np.loadtxt(path, delimiter=",", skiprows=1)


def style(ax):
    ax.grid(True, color="#d9d9d9", lw=0.4)
    ax.set_axisbelow(True)
    ax.tick_params(top=True, right=True)


# ---------------------------------------------------------------- coefficienti
s = np.genfromtxt(os.path.join(SW, "coefficienti_alpha_sweep.csv"), delimiter=",", skip_header=2)
a, cl, cd = s[:, 0], s[:, 1], s[:, 2]                    # cd in counts
BASE = dict(a=2.38, cl=0.49931053, cd=277.56646)          # sezione 2.6, mesh baseline

du_cl, du_cd = ld(os.path.join(RANS, "cl_WBT_paper_Du.csv"))[10:18], ld(os.path.join(RANS, "cd_WBT_paper_Du.csv"))[10:18]
du_cd[:, 1] *= 1e4
keep = du_cd[:, 0] < 3.5                                   # il punto a 4 deg (582 counts) e' fuori scala in (b) e (c)

tun = {}
for t in ("NTF", "Ames"):
    c, d = ld(os.path.join(DD, f"{t}_cl.csv")), ld(os.path.join(DD, f"{t}_cd.csv"))
    d[:, 1] *= 1e4
    m = (d[:, 0] >= c[0, 0]) & (d[:, 0] <= c[-1, 0])      # punti di resistenza dentro la curva di portanza
    tun[t] = dict(cl=c, cd=d, pol=np.column_stack([d[m, 1], np.interp(d[m, 0], c[:, 0], c[:, 1])]))
etw_cd = ld(os.path.join(DD, "ETW_cd.csv")); etw_cd[:, 1] *= 1e4
ETW_PT = dict(a=2.88, cl=0.498, cd=269.3)

MK = {"NTF": "s", "Ames": "D", "ETW": "^"}
MS = {"NTF": 3.8, "Ames": 3.4, "ETW": 4.0}

fig, axs = plt.subplots(2, 2, figsize=(5.48, 4.9))
axA, axB, axC, axL = axs[0, 0], axs[0, 1], axs[1, 0], axs[1, 1]

# (a) CL - alpha
axA.plot(du_cl[:, 0], du_cl[:, 1], "--", color=C_DU, lw=0.9, dashes=(4, 2), zorder=2)
axA.plot(du_cl[:, 0], du_cl[:, 1], "v", ms=3.6, mfc="white", mec=C_DU, mew=0.8, zorder=2)
for t in ("NTF", "Ames"):
    axA.plot(*tun[t]["cl"].T, MK[t], ms=MS[t], mfc="none", mec=C_EXP, mew=0.7, zorder=3)
axA.plot(ETW_PT["a"], ETW_PT["cl"], MK["ETW"], ms=MS["ETW"], mfc="none", mec=C_EXP, mew=0.7, zorder=3)
axA.plot(a, cl, "-o", color=C_PRES, lw=1.0, ms=4.0, zorder=4)
axA.plot(BASE["a"], BASE["cl"], "o", ms=4.6, mfc="white", mec=C_PRES, mew=1.0, zorder=5)
axA.set_xlim(-0.25, 4.25); axA.set_ylim(0.0, 0.7)
axA.set_xlabel(r"$\alpha$ [deg]"); axA.set_ylabel(r"$C_L$")

# (b) CD - alpha
axB.plot(du_cd[keep, 0], du_cd[keep, 1], "--", color=C_DU, lw=0.9, dashes=(4, 2), zorder=2)
axB.plot(du_cd[keep, 0], du_cd[keep, 1], "v", ms=3.6, mfc="white", mec=C_DU, mew=0.8, zorder=2)
for t in ("NTF", "Ames"):
    axB.plot(*tun[t]["cd"].T, MK[t], ms=MS[t], mfc="none", mec=C_EXP, mew=0.7, zorder=3)
axB.plot(*etw_cd.T, MK["ETW"], ms=MS["ETW"], mfc="none", mec=C_EXP, mew=0.7, zorder=3)
axB.plot(a, cd, "-o", color=C_PRES, lw=1.0, ms=4.0, zorder=4)
axB.plot(BASE["a"], BASE["cd"], "o", ms=4.6, mfc="white", mec=C_PRES, mew=1.0, zorder=5)
axB.set_xlim(-0.25, 4.25); axB.set_ylim(150, 400)
axB.set_xlabel(r"$\alpha$ [deg]"); axB.set_ylabel(r"$C_D$ [counts]")

# (c) polare
axC.plot(du_cd[keep, 1], du_cl[keep, 1], "--", color=C_DU, lw=0.9, dashes=(4, 2), zorder=2)
axC.plot(du_cd[keep, 1], du_cl[keep, 1], "v", ms=3.6, mfc="white", mec=C_DU, mew=0.8, zorder=2)
for t in ("NTF", "Ames"):
    axC.plot(*tun[t]["pol"].T, MK[t], ms=MS[t], mfc="none", mec=C_EXP, mew=0.7, zorder=3)
axC.plot(ETW_PT["cd"], ETW_PT["cl"], MK["ETW"], ms=MS["ETW"], mfc="none", mec=C_EXP, mew=0.7, zorder=3)
axC.plot(cd, cl, "-o", color=C_PRES, lw=1.0, ms=4.0, zorder=4)
axC.plot(BASE["cd"], BASE["cl"], "o", ms=4.6, mfc="white", mec=C_PRES, mew=1.0, zorder=5)
axC.set_xlim(150, 400); axC.set_ylim(0.0, 0.7)
axC.set_xlabel(r"$C_D$ [counts]"); axC.set_ylabel(r"$C_L$")

for ax, lab in ((axA, "(a)"), (axB, "(b)"), (axC, "(c)")):
    style(ax)
    ax.text(0.04, 0.95, lab, transform=ax.transAxes, va="top")
axA.set_xticks([0, 1, 2, 3, 4]); axB.set_xticks([0, 1, 2, 3, 4])
axC.set_xticks([150, 200, 250, 300, 350, 400])

# legenda nel quarto riquadro
axL.axis("off")
H = [
    Line2D([], [], color=C_PRES, lw=1.0, marker="o", ms=4.0),
    Line2D([], [], color=C_PRES, lw=0, marker="o", ms=4.6, mfc="white", mew=1.0),
    Line2D([], [], color=C_DU, lw=0.9, ls=(0, (4, 2)), marker="v", ms=3.6, mfc="white", mew=0.8),
    Line2D([], [], color=C_EXP, lw=0, marker=MK["NTF"], ms=MS["NTF"], mfc="none", mew=0.7),
    Line2D([], [], color=C_EXP, lw=0, marker=MK["Ames"], ms=MS["Ames"], mfc="none", mew=0.7),
    Line2D([], [], color=C_EXP, lw=0, marker=MK["ETW"], ms=MS["ETW"], mfc="none", mew=0.7),
]
L = ["Present, medium grid",
     "Present, baseline grid",
     "Du and Agarwal",
     "NTF", "Ames 11-ft", "ETW"]
axL.legend(H, L, loc="center", frameon=False, fontsize=9, handlelength=2.6, labelspacing=0.9)

fig.tight_layout(h_pad=1.0, w_pad=1.2)
fig.savefig(os.path.join(OUT, "fig_alpha_coeffs.pdf"))
fig.savefig(os.path.join(OUT, "fig_alpha_coeffs_preview.png"), dpi=200)
plt.close(fig)


# ---------------------------------------------------------------- Cp
def read_xy(path):
    """File xy di Fluent: 4 righe di intestazione, poi coppie x, Cp."""
    P = []
    for line in open(path, errors="ignore").readlines()[4:]:
        p = line.split()
        if len(p) == 2:
            try:
                P.append((float(p[0]), float(p[1])))
            except ValueError:
                pass
    return np.array(P)


def split_by_cp(xc, cp, w=0.02, gap_min=0.05):
    """Separazione dorso/ventre basata sui valori di Cp (stessa logica di plot_cp_turb.py).
    Funziona quando il dorso ha piu' aspirazione del ventre (qui: alpha = 2 e 3 deg)."""
    n = len(xc)
    loc = np.zeros(n, int)
    for i in range(n):
        if xc[i] < 0.02 or xc[i] > 0.96:
            continue
        m = np.abs(xc - xc[i]) < w
        v = np.sort(cp[m]); g = np.diff(v)
        if len(g) == 0 or g.max() < gap_min:
            continue
        loc[i] = 1 if cp[i] <= v[np.argmax(g)] else -1
    pieces, cur, sgn = [], [0], 0
    for i in range(1, n):
        dx = xc[i] - xc[i - 1]; s_new = np.sign(dx)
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
    out = np.zeros(n, int)
    for p, l in zip(pieces, lab):
        out[p] = l
    return out


def node_labels(st):
    """La mesh e la superficie sono le stesse per tutti gli alpha: i nodi coincidono.
    Si etichettano dorso/ventre sui casi a 2 e 3 deg e si applica l'etichetta per coordinata x."""
    lab = {}
    for ref in (3, 2):
        P = read_xy(os.path.join(SW, f"alpha_{ref}", f"andamento_cp_eta_{st}"))
        x = P[:, 0]; xc = (x - x.min()) / (x.max() - x.min())
        L = split_by_cp(xc, P[:, 1])
        for v, l in zip(np.round(x, 4), L):
            if l != 0:
                lab.setdefault(v, set()).add(l)
    return lab


def surfaces(alpha, st, lab):
    P = read_xy(os.path.join(SW, f"alpha_{alpha}", f"andamento_cp_eta_{st}"))
    x, cp = P[:, 0], P[:, 1]
    xc = (x - x.min()) / (x.max() - x.min())
    L = np.array([next(iter(lab[v])) if v in lab and len(lab[v]) == 1 else 0 for v in np.round(x, 4)])
    ile = np.argmin(x)
    res = []
    for sgn in (1, -1):
        m = (L == sgn) | (np.arange(len(x)) == ile)
        xs, cs = xc[m], cp[m]
        o = np.argsort(xs); xs, cs = xs[o], cs[o]
        k = xs < 0.9995
        xs, cs = xs[k], cs[k]
        _, u = np.unique(xs, return_index=True)
        res.append((xs[u], cs[u]))
    return res


ALPHAS = [0, 1, 2, 3]
RAMP = ["#7fa3d6", "#4a78bb", "#1f4e8c", "#0a1f3f"]      # da chiaro a scuro con alpha
LS = [(0, (1.2, 1.4)), (0, (5, 1.5, 1.2, 1.5)), (0, (4, 2)), "-"]
LW = [1.15, 1.0, 1.0, 1.0]
STATIONS = ["283", "502", "846"]

fig, axs = plt.subplots(2, 2, figsize=(5.48, 4.9), sharex=True, sharey=True)
for ax, st in zip([axs[0, 0], axs[0, 1], axs[1, 0]], STATIONS):
    lab = node_labels(st)
    for al, c, ls, lw in zip(ALPHAS, RAMP, LS, LW):
        for xs, cs in surfaces(al, st, lab):
            ax.plot(xs, cs, color=c, ls=ls, lw=lw, zorder=2 + al)
    ax.text(0.96, 0.05, rf"$\eta = 0.{st}$", transform=ax.transAxes, ha="right", va="bottom", fontsize=10)
    ax.set_xlim(-0.03, 1.03); ax.set_ylim(0.8, -1.2)
    ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1.0]); ax.set_yticks([-1.2, -0.8, -0.4, 0.0, 0.4, 0.8])
    style(ax)
axs[1, 1].axis("off")
for ax in (axs[0, 0], axs[0, 1], axs[1, 0]):
    ax.tick_params(labelbottom=True)
    ax.set_xlabel(r"$x/c$")
axs[0, 0].set_ylabel(r"$C_p$"); axs[1, 0].set_ylabel(r"$C_p$")
H = [Line2D([], [], color=c, ls=ls, lw=lw) for c, ls, lw in zip(RAMP, LS, LW)]
axs[1, 1].legend(H, [rf"$\alpha = {al}^\circ$" for al in ALPHAS], loc="center", frameon=False,
                 fontsize=9.5, handlelength=3.2, labelspacing=0.9,
                 title="SST, medium grid", title_fontsize=9)
fig.tight_layout(h_pad=1.0, w_pad=1.0)
fig.savefig(os.path.join(OUT, "fig_cp_alpha.pdf"))
fig.savefig(os.path.join(OUT, "fig_cp_alpha_preview.png"), dpi=200)
print("scritte fig_alpha_coeffs.pdf e fig_cp_alpha.pdf in", OUT)
