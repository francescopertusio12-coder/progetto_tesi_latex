"""
Tabella STREAmS / Fluent SA / differenza (sezione 2.9), nello stesso formato di tab:val_turb.

Legge il json di coeff_streams.py; i valori di Fluent SA sono quelli della sezione 8 di stato_tesi.md
(scritti in streams_lib.py). Le differenze (STREAmS meno Fluent) sono calcolate prima di arrotondare;
le basi del bordo d'uscita sono nei totali ma non hanno una riga propria.

Uso:  python3 tab_streams.py coeff_streams.json [--tex tab_streams.tex]
Scrive la tabella LaTeX (bozza: la didascalia va rivista prima di inserirla) e stampa i numeri.
"""
import os
import sys
import json
import argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import streams_lib as L

ap = argparse.ArgumentParser()
ap.add_argument("json")
ap.add_argument("--tex", default="tab_streams.tex")
a = ap.parse_args()

with open(a.json) as f:
    R = json.load(f)
ST, FL = R["total"], L.FLUENT_SA["total"]
Q = ["CL", "CD", "CDp", "CDf", "CM"]
ND = dict(CL=4, CD=1, CDp=1, CDf=1, CM=3)
# riga di Fluent scritta come in tab:val_turb (li' l'attrito SA e' 123.9: il valore pieno e' probabilmente appena sotto 123.95)
FLUENT_TEX = ["0.5052", "277.0", "153.0", "123.9", "$-0.051$"]


def val(v, k):
    s = f"{v:.{ND[k]}f}"
    return f"${s}$" if s.startswith("-") else s


def dif(v, k):
    s = f"{v:+.{ND[k]}f}"
    if float(s) == 0:
        s = f"{0:.{ND[k]}f}"
    return f"${s}$"


print("                CL        CD      CDp      CDf       CM")
print("STREAmS   " + " ".join(f"{ST[k]:9.5f}" if k in ("CL", "CM") else f"{ST[k]:8.2f}" for k in Q))
print("Fluent SA " + " ".join(f"{FL[k]:9.5f}" if k in ("CL", "CM") else f"{FL[k]:8.2f}" for k in Q))
print("diff.     " + " ".join(f"{ST[k] - FL[k]:+9.5f}" if k in ("CL", "CM") else f"{ST[k] - FL[k]:+8.2f}" for k in Q))
comps = [("fuselage", "fuselage"), ("wing", "wing"), ("tail", "horizontal tail")]
have = all(c in R.get("components", {}) for c, _ in comps)
if have:
    for c, _ in comps:
        s, f = R["components"][c], L.FLUENT_SA[c]
        print(f"  {c:8s}" + " ".join(f"{s[k] - f[k]:+9.5f}" if k in ("CL", "CM") else f"{s[k] - f[k]:+8.2f}" for k in Q))
    b = R["components"].get("bases")
    if b:
        print(f"  basi del bordo d'uscita STREAmS: CDp {b['CDp']:+.2f}, CDf {b['CDf']:+.2f} counts (Fluent SA: -1.23 e -1.05 in tutto)")
dcl = ST["CL"] - FL["CL"]
print(f"\nDelta CL {dcl:+.4f} = {100 * dcl / FL['CL']:+.1f}%, circa {dcl / 0.15:+.2f} deg con 0.15/deg"
      f" ({dcl / 0.144:+.2f} deg con 0.144/deg della 2.8)")

lines = [
    "% BOZZA generata da tab_streams.py: didascalia da rivedere prima di inserirla nel capitolo",
    "\\begin{table}[htbp]",
    "  \\centering",
    "  \\caption{Integral coefficients at the cruise condition ($\\alpha = \\SI{2.38}{\\degree}$, baseline grid, "
    "Spalart--Allmaras model) computed with STREAmS and Fluent. Drag coefficients are given in counts, $C_{D,p}$ and "
    "$C_{D,f}$ being the pressure and friction contributions. The differences (STREAmS minus Fluent) are computed "
    "before rounding and are also given for the single components; those of the trailing-edge bases are included "
    "in the totals but not listed.}",
    "  \\label{tab:val_streams}",
    "  \\small",
    "  \\begin{tabular}{lccccc}",
    "    \\hline",
    "     & $C_L$ & $C_D$ & $C_{D,p}$ & $C_{D,f}$ & $C_M$ \\\\",
    "    \\hline",
    "    STREAmS                    & " + " & ".join(val(ST[k], k) for k in Q) + " \\\\",
    "    Fluent                     & " + " & ".join(FLUENT_TEX) + " \\\\",
    "    Difference                 & " + " & ".join(dif(ST[k] - FL[k], k) for k in Q) + " \\\\",
]
if have:
    for c, name in comps:
        s, f = R["components"][c], L.FLUENT_SA[c]
        lines.append(f"    \\quad {name:22s} & " + " & ".join(dif(s[k] - f[k], k) for k in Q) + " \\\\")
lines += ["    \\hline", "  \\end{tabular}", "\\end{table}"]
with open(a.tex, "w") as f:
    f.write("\n".join(lines) + "\n")
print(f"scritto {a.tex}")
