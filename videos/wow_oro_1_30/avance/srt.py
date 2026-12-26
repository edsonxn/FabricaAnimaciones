"""Mete en salida/wow_oro_1_30.srt los diálogos del avance (del .srt del capítulo), corridos a su sitio. Va tras `final`; se puede repetir."""
import json
import os
import re
import sys

D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(D)
sys.stdout.reconfigure(encoding="utf-8")
S = "salida/wow_oro_1_30.srt"


def g(x):
    h, m, s = x.strip().split(":")
    return int(h) * 3600 + int(m) * 60 + float(s.replace(",", "."))


def p(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def lee(f):
    r = []
    for b in re.split(r"\n\s*\n", open(f, encoding="utf-8-sig").read().replace("\r", "").strip()):
        n = b.split("\n")
        a, z = n[1].split(" --> ")
        r.append((g(a), g(z), "\n".join(n[2:])))
    return r


J = json.load(open("avance/avance.json", encoding="utf8"))
tl = json.load(open("timeline.json", encoding="utf8"))
f = [x for e in tl["escenas"] for x in e["frases"] if x["key"] == "trailer_2"][0]
A0 = base = round((f["t1"] + .35) * 30) / 30          # igual que _AV0 en efectos.py
nuevas = []
for _, a, z in J["tramos"]:
    nuevas += [(base + max(x, a) - a, base + min(y, z) - a, t)
               for x, y, t in lee("../novela_ermitano/salida/siete_costillas_v2.srt") if y > a + .2 and x < z - .2]
    base += z - a
R = sorted([x for x in lee(S) if not (x[0] >= A0 - .01 and x[1] <= base + .01)] + nuevas)
malos = [x for x, y in zip(R, R[1:]) if x[1] > y[0] + .05]
if "--ver" not in sys.argv:
    with open(S, "w", encoding="utf-8") as h:
        h.write("\n\n".join(f"{i + 1}\n{p(a)} --> {p(z)}\n{t}" for i, (a, z, t) in enumerate(R)) + "\n")
print(f"avance {A0:.2f}-{base:.2f}: {len(nuevas)} líneas; {len(R)} en total; encimadas: {len(malos)}")
for a, z, t in nuevas:
    print(" ", p(a), t.replace("\n", " / "))
