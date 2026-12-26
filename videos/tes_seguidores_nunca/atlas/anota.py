"""suma tomas terminadas a la tabla de PLAN.md: python anota.py toma…"""
import json, sys
A = "C:/FabricaAnimaciones/videos/tes_seguidores_nunca/atlas/"
L, V = (json.load(open(A + f"tomas/_{n}.json", encoding="utf8")) for n in ("lista", "ventanas"))
s = open(A + "PLAN.md", encoding="utf8").read().split("\n"); i = max(k for k, x in enumerate(s) if x.startswith("| at_"))
for n in sys.argv[1:]:
    a, b = L[n]; v = V.get(n)
    if any(x.startswith(f"| {n} | `atlas") for x in s): continue
    i += 1; s.insert(i, f"| {n} | `atlas/render/{n}.mp4` | {a:.1f}-{b:.1f} | {b-a:.2f} | " + (", ".join(f"{q[0]:.2f}-{q[1]:.2f}" for q in v) if v else "—") + " |")
open(A + "PLAN.md", "w", encoding="utf8").write("\n".join(s))
