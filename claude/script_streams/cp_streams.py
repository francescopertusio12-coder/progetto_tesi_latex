"""
Estrazione dei Cp di parete del run STREAmS alle sei stazioni eta (versione rivista di
estrazione_cp_eta_diversi_CRM.py).

Per ogni stazione:
  - facce dell'ala (patch classificate 'wing': esclude fusoliera, coda e basi del bordo d'uscita)
    con il centro entro |y - eta*29.3815| < tol (default 0.025 m);
  - x/c con bordo d'attacco e d'uscita locali: estremi delle sezioni Fluent alla stazione, spostati
    lungo la freccia per la y di ogni faccia (pendenze ricavate dagli stessi estremi);
  - dorso e ventre dal segno di n_z; il verso delle normali (uscenti o entranti) si riconosce
    confrontando la quota media dei due gruppi fra x/c 0.2 e 0.6.
Senza patch (--no-patch): facce con x < 50 m e |n_x| < 0.9, come nello script di settembre.

Uso:
  python3 cp_streams.py <cartella_run> [--faces wall_mean_faces.csv] [--out cp_streams.csv]
                        [--tol 0.025] [--bin 0.002] [--group nome=componente ...] [--no-patch]
Scrive un csv (stazione, eta, superficie +1 dorso / -1 ventre, x/c, Cp, x, y, z, nz)
e stampa per ogni stazione numero di facce, Cp minimo sul dorso e posizione dell'urto.
"""
import os
import sys
import argparse
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import streams_lib as L

ap = argparse.ArgumentParser()
ap.add_argument("run_dir")
ap.add_argument("--faces", default="wall_mean_faces.csv")
ap.add_argument("--out", default="cp_streams.csv")
ap.add_argument("--tol", type=float, default=0.025)
ap.add_argument("--bin", type=float, default=0.002, help="larghezza dei cassetti in x/c per l'urto (0 = punti)")
ap.add_argument("--group", action="append", default=[])
ap.add_argument("--no-patch", action="store_true")
a = ap.parse_args()

faces_path = a.faces if os.path.isabs(a.faces) else os.path.join(a.run_dir, a.faces)
need = ("x", "y", "z", "nz", "cp") + (("nx",) if a.no_patch else ("rank", "idx"))
D, header = L.read_faces(faces_path, need=need)

if a.no_patch:
    wing = (D["x"] < 50.0) & (np.abs(D["nx"]) < 0.9)
    print("  ala: x < 50 m e |n_x| < 0.9 (senza patch)")
else:
    _, comp, _ = L.assign_patches(a.run_dir, D["rank"], D["idx"], L.parse_overrides(a.group))
    wing = comp == "wing"
    print(f"  facce dell'ala: {wing.sum()}")

rows = []
signs = []
print(f"\n{'eta':>6s} {'dorso':>6s} {'ventre':>6s} {'dx_LE[mm]':>10s} {'dx_TE[mm]':>10s} {'Cp min dorso':>13s} {'urto':>6s}")
for st in L.STATIONS:
    y0 = L.ETA[st] * L.B2
    m = wing & (np.abs(D["y"] - y0) < a.tol)
    x, y, z, nz, cp = D["x"][m], D["y"][m], D["z"][m], D["nz"][m], D["cp"][m]
    xc = L.local_chord_coord(st, x, y)
    # verso delle normali: il dorso e' il gruppo piu' alto fra x/c 0.2 e 0.6
    w = (xc > 0.2) & (xc < 0.6)
    zp, zn = z[w & (nz > 0)], z[w & (nz < 0)]
    sgn = 1 if (len(zp) and len(zn) and zp.mean() > zn.mean()) else -1
    signs.append(sgn)
    surf = np.where(sgn * nz > 0, 1, -1)
    # differenza fra gli estremi dei punti e quelli delle sezioni Fluent (metodo di settembre)
    xle0, xte0 = L.XEXT[st]
    dle, dte = (x.min() - xle0) * 1e3, (x.max() - xte0) * 1e3
    up = L.bin_curve(xc[surf == 1], cp[surf == 1], a.bin)
    print(f"{L.ETA[st]:6.3f} {int((surf == 1).sum()):6d} {int((surf == -1).sum()):6d} {dle:10.1f} {dte:10.1f}"
          f" {up[1].min():13.3f} {L.shock(up):6.3f}")
    for i in range(len(x)):
        rows.append((st, L.ETA[st], surf[i], xc[i], cp[i], x[i], y[i], z[i], nz[i]))

if len(set(signs)) > 1:
    print("ATTENZIONE: il verso delle normali risulta diverso fra le stazioni:", signs)
else:
    print(f"\nnormali {'uscenti dal corpo' if signs[0] == 1 else 'entranti nel corpo (dorso con n_z < 0)'}")
print("dx_LE, dx_TE: estremi dei punti della fascia meno estremi delle sezioni Fluent (non usati per x/c)")

with open(a.out, "w") as f:
    f.write("station,eta,surface,xc,cp,x,y,z,nz\n")
    for r in rows:
        f.write(f"{r[0]},{r[1]:.3f},{r[2]:d},{r[3]:.6f},{r[4]:.6f},{r[5]:.6f},{r[6]:.6f},{r[7]:.6f},{r[8]:.5f}\n")
print(f"scritto {a.out} ({len(rows)} punti)")
