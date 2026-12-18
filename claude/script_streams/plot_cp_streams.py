"""
Figura dei Cp alle sei stazioni: STREAmS contro Fluent SA (stessa mesh, stesso modello, stessa alpha),
con le misure ETW sullo sfondo (sezione 2.9 della tesi). Stesso formato di fig_cp_turb.pdf.

Dati:
  - STREAmS: csv scritto da cp_streams.py
  - Fluent SA: <cp_eta_diversi>/dati_digitalizzati/M085_Re6mln_experimental_comparison/cp/spalart_almaras/cp_eta_XXX_sa
  - ETW, run 153 punto 345: <cp_eta_diversi>/andamento_cp_eta_XXX_exp.csv

Uso:
  python3 plot_cp_streams.py <cp_streams.csv> <cartella cp_eta_diversi> <file_pdf>  [--bin 0.002] [--punti]
  python3 plot_cp_streams.py <cp_streams.csv> <cartella cp_eta_diversi> --urti        [--bin 0.002]
--punti disegna i centri delle facce invece della linea (per controllo, non per la tesi).
--urti stampa posizioni d'urto (criterio di plot_cp_turb.py), Cp minimo sul dorso e scarti STREAmS - Fluent.
"""
import os
import sys
import csv
import argparse
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import streams_lib as L

ap = argparse.ArgumentParser()
ap.add_argument("cp_csv")
ap.add_argument("cp_dir")
ap.add_argument("out", nargs="?", default="fig_cp_streams.pdf")
ap.add_argument("--urti", action="store_true")
ap.add_argument("--bin", type=float, default=0.002)
ap.add_argument("--punti", action="store_true")
ap.add_argument("--sa-dir", default=None)
a = ap.parse_args()

SA_DIR = a.sa_dir or os.path.join(a.cp_dir, "dati_digitalizzati", "M085_Re6mln_experimental_comparison",
                                  "cp", "spalart_almaras")

S = {st: {1: [[], []], -1: [[], []]} for st in L.STATIONS}
with open(a.cp_csv) as f:
    for r in csv.DictReader(f):
        S[r["station"]][int(r["surface"])][0].append(float(r["xc"]))
        S[r["station"]][int(r["surface"])][1].append(float(r["cp"]))


def streams(st, raw=False):
    out = []
    for s in (1, -1):
        xc, cp = np.array(S[st][s][0]), np.array(S[st][s][1])
        keep = (xc > -0.01) & (xc < 1.01)
        out.append(L.bin_curve(xc[keep], cp[keep], 0.0 if raw else a.bin))
    return out


def load(st):
    sa = L.split_surfaces(*L.read_fluent_xy(os.path.join(SA_DIR, f"cp_eta_{st}_sa")))
    exp = np.loadtxt(os.path.join(a.cp_dir, f"andamento_cp_eta_{st}_exp.csv"), delimiter=",", skiprows=1)
    return streams(st), sa, exp


if a.urti:
    print("x/c dell'urto sul dorso (gradiente massimo fra 0.3 e 0.85), Cp minimo sul dorso,")
    print("scarto quadratico medio STREAmS - Fluent SA fra x/c 0.05 e 0.95, lontano dagli urti (+-0.05)")
    print(f"{'eta':>6s} {'urto ST':>8s} {'urto SA':>8s} {'diff':>6s} {'Cpmin ST':>9s} {'Cpmin SA':>9s}"
          f" {'rms dorso':>10s} {'rms ventre':>11s}")
    for st in L.STATIONS:
        stw, sa, _ = load(st)
        xs1, xs2 = L.shock(stw[0]), L.shock(sa[0])
        rms = []
        for k in (0, 1):
            xf, cf = sa[k]
            ci = np.interp(xf, *stw[k])
            m = (xf > 0.05) & (xf < 0.95)
            if k == 0:
                m &= (np.abs(xf - xs1) > 0.05) & (np.abs(xf - xs2) > 0.05)
            rms.append(np.sqrt(np.mean((ci[m] - cf[m]) ** 2)))
        print(f"{L.ETA[st]:6.3f} {xs1:8.3f} {xs2:8.3f} {xs1 - xs2:+6.3f} {stw[0][1].min():9.3f} {sa[0][1].min():9.3f}"
              f" {rms[0]:10.3f} {rms[1]:11.3f}")
    print("(a 0.201 e 0.283 l'urto e' debole: la posizione dal gradiente massimo e' poco significativa)")
    sys.exit()

plt = L.thesis_style()
fig, axs = plt.subplots(3, 2, figsize=(L.FIG_W, 7.0), sharex=True, sharey=True)
for ax, st in zip(axs.flat, L.STATIONS):
    stw, sa, exp = load(st)
    ax.plot(exp[:, 0], exp[:, 1], "o", ms=3.6, mfc="none", mec=L.C_ETW, mew=0.7, zorder=1, label="ETW")
    if a.punti:
        for k, (xs, cs) in enumerate(streams(st, raw=True)):
            ax.plot(xs, cs, ".", ms=1.5, color=L.C_STREAMS, zorder=3, label="STREAmS" if k == 0 else None)
    else:
        for k, (xs, cs) in enumerate(stw):
            ax.plot(xs, cs, "-", lw=0.9, color=L.C_STREAMS, zorder=3, label="STREAmS" if k == 0 else None)
    for k, (xs, cs) in enumerate(sa):
        ax.plot(xs, cs, "--", lw=0.9, color=L.C_FLUENT_SA, zorder=4, dashes=(4, 2),
                label="Fluent" if k == 0 else None)
    ax.text(0.96, 0.05, rf"$\eta = 0.{st}$", transform=ax.transAxes, ha="right", va="bottom", fontsize=10)
    ax.set_xlim(-0.03, 1.03)
    ax.set_ylim(0.8, -1.2)
    ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax.set_yticks([-1.2, -0.8, -0.4, 0.0, 0.4, 0.8])
    L.style_ax(ax)

for ax in axs[-1, :]:
    ax.set_xlabel(r"$x/c$")
for ax in axs[:, 0]:
    ax.set_ylabel(r"$C_p$")

h, lab = axs[0, 0].get_legend_handles_labels()
order = [lab.index("STREAmS"), lab.index("Fluent"), lab.index("ETW")]
fig.legend([h[i] for i in order], [lab[i] for i in order], loc="upper center", ncol=3,
           frameon=False, bbox_to_anchor=(0.5, 1.0), fontsize=9, handlelength=2.6)
fig.tight_layout(rect=(0, 0, 1, 0.965), h_pad=0.6, w_pad=0.8)
fig.savefig(a.out)
fig.savefig(os.path.splitext(a.out)[0] + "_preview.png", dpi=200)
print("scritto", a.out)
