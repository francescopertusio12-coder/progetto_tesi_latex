"""
Storia di convergenza del run STREAmS da progress.out (sezione 2.9 della tesi).

Colonne di progress.out (stato_tesi, sezione 8.1): 1 iterazione; 4-5 probabilmente residui
(da verificare nel sorgente); 6-8 forza di pressione (x, y, z), 9-11 forza viscosa, assi corpo,
gia' adimensionali. Con alpha = 2.38 deg:
    CL = Fz cos(a) - Fx sin(a),   CD = Fx cos(a) + Fz sin(a),   F = pressione + viscosa.
Si leggono solo le righe con almeno 11 colonne numeriche.

Uso:
  python3 plot_conv_streams.py progress.out [altri progress.out in ordine] --out fig_streams_conv.pdf
        [--mark ITER] [--res] [--last 5000] [--start ITER] [--cl-lim a,b] [--cd-lim a,b] [--solo-stat]
  --mark   linea verticale tratteggiata a un'iterazione (es. il cambio di viscosita', 100100)
  --res    aggiunge in alto le colonne 4 e 5 in scala logaritmica (etichette provvisorie)
  --last   numero di iterazioni finali su cui calcolare media, oscillazione e deriva
  --start  prima iterazione disegnata
Stampa le statistiche finali; con --solo-stat non disegna.
"""
import os
import sys
import argparse
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import streams_lib as L

ap = argparse.ArgumentParser()
ap.add_argument("files", nargs="+")
ap.add_argument("--out", default="fig_streams_conv.pdf")
ap.add_argument("--mark", type=float, default=None)
ap.add_argument("--res", action="store_true")
ap.add_argument("--last", type=int, default=5000)
ap.add_argument("--start", type=float, default=None)
ap.add_argument("--cl-lim", default=None)
ap.add_argument("--cd-lim", default=None)
ap.add_argument("--alpha", type=float, default=L.ALPHA_DEG)
ap.add_argument("--solo-stat", action="store_true")
a = ap.parse_args()

rows = []
for fn in a.files:
    nbad, ncol = 0, set()
    with open(fn, errors="ignore") as f:
        for line in f:
            p = line.split()
            if len(p) < 11:
                nbad += 1
                continue
            try:
                rows.append([float(p[i]) for i in (0, 3, 4, 5, 6, 7, 8, 9, 10)])
                ncol.add(len(p))
            except ValueError:
                nbad += 1
    print(f"{fn}: righe lette {len(rows)} (cumulative), scartate {nbad}, colonne per riga {sorted(ncol)}")
R = np.array(rows)
it, r1, r2 = R[:, 0], R[:, 1], R[:, 2]
F = R[:, 3:6] + R[:, 6:9]
ca, sa = np.cos(np.radians(a.alpha)), np.sin(np.radians(a.alpha))
CL = F[:, 2] * ca - F[:, 0] * sa
CD = (F[:, 0] * ca + F[:, 2] * sa) * 1e4
CDp = (R[:, 3] * ca + R[:, 5] * sa) * 1e4
CDf = (R[:, 6] * ca + R[:, 8] * sa) * 1e4
if np.any(np.diff(it) <= 0):
    k = np.where(np.diff(it) <= 0)[0]
    print(f"ATTENZIONE: iterazioni non crescenti in {len(k)} punti, il primo dopo l'iterazione {it[k[0]]:.0f}")
print(f"iterazioni da {it[0]:.0f} a {it[-1]:.0f}")

N = min(a.last, len(it))
print(f"\nultime {N} iterazioni ({it[-N]:.0f}-{it[-1]:.0f}):")
for name, v, fmt in (("CL", CL, ".5f"), ("CD", CD, ".2f"), ("CDp", CDp, ".2f"), ("CDf", CDf, ".2f")):
    w = v[-N:]
    slope = np.polyfit(it[-N:], w, 1)[0] * 1e4
    h = N // 2
    print(f"  {name:4s} media {w.mean():{fmt}}  finale {w[-1]:{fmt}}  min-max {w.max() - w.min():{fmt}}"
          f"  deriva lineare {slope:+.2e} ogni 10^4 it.  (media seconda meta' - prima {w[h:].mean() - w[:h].mean():+.2e})")
w = CD[-N:] - np.polyval(np.polyfit(it[-N:], CD[-N:], 1), it[-N:])
sp = np.abs(np.fft.rfft(w * np.hanning(N)))
fr = np.fft.rfftfreq(N, d=np.median(np.diff(it[-N:])))
k = 1 + np.argmax(sp[1:])
print(f"  oscillazione di CD: periodo dominante circa {1 / fr[k]:.0f} iterazioni, ampiezza (scarto quadratico) {w.std():.2f} counts")
for n in (100, 1000, N):
    print(f"  media delle ultime {n:5d} it.: CL {CL[-n:].mean():.5f}  CD {CD[-n:].mean():.2f}"
          f"  CDp {CDp[-n:].mean():.2f}  CDf {CDf[-n:].mean():.2f}")
print(f"  colonne 4 e 5: iniziale {r1[0]:.3e} {r2[0]:.3e}, finale {r1[-1]:.3e} {r2[-1]:.3e}, "
      f"decadi {np.log10(r1[0] / r1[-1]) if r1[-1] > 0 else np.nan:.2f} {np.log10(r2[0] / r2[-1]) if r2[-1] > 0 else np.nan:.2f}")
if a.solo_stat:
    sys.exit()

plt = L.thesis_style()
m = it >= a.start if a.start is not None else np.ones(len(it), bool)
x = it[m] / 1e3


def lims(s, v, half):
    if s:
        return [float(t) for t in s.split(",")]
    c = v[-N:].mean()
    return c - half, c + half


if a.res:
    fig = plt.figure(figsize=(L.FIG_W, 4.4))
    gs = fig.add_gridspec(2, 2)
    axR = fig.add_subplot(gs[0, :])
    axs = [fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1])]
    axR.semilogy(x, r1[m], "-", lw=0.8, color=L.C_STREAMS, label="column 4")
    axR.semilogy(x, r2[m], "-", lw=0.8, color="#7a7a7a", label="column 5")
    axR.set_ylabel("Residual")
    axR.legend(frameon=False, fontsize=8.5, loc="upper right")
    axR.set_xlabel(r"Iteration [$\times 10^{3}$]")
    L.style_ax(axR)
    panels = [(axR, "(a)"), (axs[0], "(b)"), (axs[1], "(c)")]
else:
    fig, axs = plt.subplots(1, 2, figsize=(L.FIG_W, 2.35))
    panels = [(axs[0], "(a)"), (axs[1], "(b)")]

axs[0].plot(x, CL[m], "-", lw=0.8, color=L.C_STREAMS)
axs[0].set_ylim(*lims(a.cl_lim, CL, 0.02))
axs[0].set_ylabel(r"$C_L$")
axs[1].plot(x, CD[m], "-", lw=0.8, color=L.C_STREAMS)
axs[1].set_ylim(*lims(a.cd_lim, CD, 15.0))
axs[1].set_ylabel(r"$C_D$ [counts]")
for ax in axs:
    ax.set_xlabel(r"Iteration [$\times 10^{3}$]")
    L.style_ax(ax)
for ax, lab in panels:
    if a.mark is not None:
        ax.axvline(a.mark / 1e3, color="#7a7a7a", lw=0.6, ls=(0, (4, 2)))
    ax.set_xlim(0 if it[m][0] <= 1000 else x[0], x[-1])
    ax.text(0.03, 0.95, lab, transform=ax.transAxes, va="top", zorder=10,
            bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="none"))
fig.tight_layout(w_pad=2.0)
fig.savefig(a.out)
fig.savefig(os.path.splitext(a.out)[0] + "_preview.png", dpi=200)
print("scritto", a.out)
