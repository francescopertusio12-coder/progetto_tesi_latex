"""
Coefficienti integrali del run STREAmS: CL, CD (pressione e attrito), CM, totali e per componente.

Legge wall_mean_faces.csv (scritto da postprocess_wall.py) e boundaries_00000X.dat nella cartella del run.
  - assi vento con alpha = 2.38 deg: d = (cos a, 0, sin a), l = (-sin a, 0, cos a)
  - CM attorno a (33.678, 11.906, 4.520) m, asse y, positivo cabrante:
        My = sum[(z - zr) Fx - (x - xr) Fz],  CM = My / (q S c),  S = 191.845 m^2, c = 7.005 m
  - componenti dal nome delle patch: fuselage, wing, tail, bases (basi del bordo d'uscita);
    per correggere un'attribuzione: --group nome_patch=componente (ripetibile)

Uso:
  python3 coeff_streams.py <cartella_run> [--faces wall_mean_faces.csv] [--out coeff_streams.json]
                           [--alpha 2.38] [--qinf Pa] [--group nome=componente ...] [--no-patch]
Scrive il json (letto da tab_streams.py) e stampa un riepilogo.
"""
import os
import sys
import json
import argparse
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import streams_lib as L

ap = argparse.ArgumentParser()
ap.add_argument("run_dir")
ap.add_argument("--faces", default="wall_mean_faces.csv")
ap.add_argument("--out", default="coeff_streams.json")
ap.add_argument("--alpha", type=float, default=L.ALPHA_DEG)
ap.add_argument("--qinf", type=float, default=L.Q_INF)
ap.add_argument("--group", action="append", default=[])
ap.add_argument("--no-patch", action="store_true", help="solo totali, senza leggere boundaries_*.dat")
a = ap.parse_args()

faces_path = a.faces if os.path.isabs(a.faces) else os.path.join(a.run_dir, a.faces)
print(f"cartella: {os.path.abspath(a.run_dir)}")
L.ini_check(a.run_dir)
D, header = L.read_faces(faces_path)

Fp = np.column_stack([D["fpx"], D["fpy"], D["fpz"]])
Fv = np.column_stack([D["fvx"], D["fvy"], D["fvz"]])
r = np.column_stack([D["x"], D["y"], D["z"]])

d, l = L.wind_axes(a.alpha)
raw_cd = (Fp + Fv).sum(0) @ d
if abs(raw_cd) > 1.0:
    norm = a.qinf * L.S_REF
    print(f"  forze in N: normalizzate con q = {a.qinf:.3f} Pa, S = {L.S_REF} m^2 (q S = {norm:.1f} N)")
else:
    norm = 1.0
    print("  forze gia' adimensionali (somma della resistenza < 1): nessuna normalizzazione")
Fp, Fv = Fp / norm, Fv / norm
xr = np.array(L.X_MRC)


def coeffs(m):
    fp, fv, rr = Fp[m].sum(0), Fv[m].sum(0), r[m] - xr
    myp = ((rr[:, 2] * Fp[m, 0]) - (rr[:, 0] * Fp[m, 2])).sum() / L.C_REF
    myv = ((rr[:, 2] * Fv[m, 0]) - (rr[:, 0] * Fv[m, 2])).sum() / L.C_REF
    return dict(
        n=int(m.sum()),
        CL=float((fp + fv) @ l), CLp=float(fp @ l), CLv=float(fv @ l),
        CD=float((fp + fv) @ d * 1e4), CDp=float(fp @ d * 1e4), CDf=float(fv @ d * 1e4),
        CYp=float(fp[1]), CM=float(myp + myv), CMp=float(myp), CMv=float(myv),
        xmin=float(r[m, 0].min()), xmax=float(r[m, 0].max()),
        ymin=float(r[m, 1].min()), ymax=float(r[m, 1].max()),
        zmin=float(r[m, 2].min()), zmax=float(r[m, 2].max()),
    )


allm = np.ones(len(Fp), bool)
res = dict(run_dir=os.path.abspath(a.run_dir), faces=faces_path, alpha=a.alpha, q=a.qinf if norm != 1 else None,
           total=coeffs(allm), components={}, patches={})

if not a.no_patch:
    ov = L.parse_overrides(a.group)
    patch, comp, modes = L.assign_patches(a.run_dir, D["rank"], D["idx"], ov)
    comp = np.array([c if c is not None else "other" for c in comp], dtype=object)
    for p in sorted(set(patch)):
        res["patches"][str(p)] = coeffs(patch == p)
        res["patches"][str(p)]["component"] = str(comp[patch == p][0])
    for c in L.COMPONENTS + ["other"]:
        m = comp == c
        if m.any():
            res["components"][c] = coeffs(m)
    res["modes"] = {str(k): v for k, v in modes.items()}

# ----------------------------------------------------------------- stampa
T = res["total"]
print("\nTOTALE (CD in counts)")
print(f"  CL {T['CL']:.5f}  (p {T['CLp']:.5f}, v {T['CLv']:+.5f})")
print(f"  CD {T['CD']:.2f}  (p {T['CDp']:.2f}, f {T['CDf']:.2f})")
print(f"  CM {T['CM']:+.5f}  (p {T['CMp']:+.5f}, v {T['CMv']:+.5f})")
print(f"  forza laterale di pressione / (q S) {T['CYp']:+.4f}  (con la pressione relativa circa +0.11, come la"
      f" 'Pressure force' y di postprocess_wall; con quella assoluta circa -3.4)")

if res["patches"]:
    print("\nPER PATCH: componente, facce, CL, CDp, CDf, CM, intervalli x / y / z (m)")
    for p, c in res["patches"].items():
        print(f"  {p:24s} {c['component']:9s} {c['n']:8d}  {c['CL']:+.5f} {c['CDp']:+8.2f} {c['CDf']:+8.2f} {c['CM']:+.5f}"
              f"   x {c['xmin']:.2f}-{c['xmax']:.2f}  y {c['ymin']:.2f}-{c['ymax']:.2f}  z {c['zmin']:.2f}-{c['zmax']:.2f}")
    print("\nPER COMPONENTE, con Fluent SA (stessa mesh) per confronto")
    print(f"  {'':10s} {'CL':>9s} {'CDp':>8s} {'CDf':>8s} {'CM':>9s}   | Fluent SA: CL, CDp, CDf, CM")
    s = dict(CL=0, CDp=0, CDf=0, CM=0)
    for k, c in res["components"].items():
        f = L.FLUENT_SA.get(k)
        fs = f"{f['CL']:+.5f} {f['CDp']:+8.2f} {f['CDf']:+8.2f} {f['CM']:+.5f}" if f else "-"
        print(f"  {k:10s} {c['CL']:+.5f} {c['CDp']:+8.2f} {c['CDf']:+8.2f} {c['CM']:+.5f}   | {fs}")
        for q in s:
            s[q] += c[q]
    print(f"  {'somma':10s} {s['CL']:+.5f} {s['CDp']:+8.2f} {s['CDf']:+8.2f} {s['CM']:+.5f}   (deve ridare il totale)")

coef = os.path.join(a.run_dir, "wall_mean_coefficients.csv")
if os.path.isfile(coef):
    print(f"\nper controllo, {coef}:")
    with open(coef, errors="ignore") as f:
        for i, line in enumerate(f):
            if i >= 30:
                break
            print("  " + line.rstrip())

with open(a.out, "w") as f:
    json.dump(res, f, indent=1)
print(f"\nscritto {a.out}")
