# -*- coding: utf-8 -*-
"""30-dic: dónde están colocados los personajes de T2-T6 y refs de las granjas de la RNC y de Freeside (una lectura del .esm)."""
import json, sys, struct, re
from collections import Counter
sys.path.insert(0, "C:/FabricaAnimaciones/nucleo/atlas3d/bethesda"); import esm
C = "C:/FabricaAnimaciones/videos/_kit_atlas3d/bethesda_crudo/fo/"
lec = esm.Lector("fo"); mods = lec.modelos(); nom = {}; mun = {}; celda = {}; act = []
Q = re.compile("walter|phebus|ethel|heck|haversam|bright|weathers|frankw|horowitz|morgan|violet|lupa|king$|therex|^rex|rey|securitron", re.I)
for t, fid, fl, i, tam, pila in lec.recorre(lambda e: e in (b"NPC_", b"CREA", b"WRLD", b"CELL")):
    if t in (b"NPC_", b"CREA", b"WRLD", b"CELL"):
        for st, sd in esm.subregistros(esm.datos(lec.buf, i, tam, fl)):
            if st == b"EDID": (nom if t in (b"NPC_", b"CREA") else mun if t == b"WRLD" else celda)[fid] = sd.rstrip(b"\0").decode("latin-1"); break
    elif t in (b"ACHR", b"ACRE"):
        b = p = None
        for st, sd in esm.subregistros(esm.datos(lec.buf, i, tam, fl)):
            if st == b"NAME": b = struct.unpack("<I", sd)[0]
            elif st == b"DATA": p = struct.unpack_from("<6f", sd)
        w = next((struct.unpack("<I", e)[0] for e, g in pila if g == 1), None); c = next((struct.unpack("<I", e)[0] for e, g in pila if g == 6), None); act.append((b, p, w, c))
for b, p, w, c in act:
    n = nom.get(b, "")
    if Q.search(n) and p: print(n, [round(v) for v in p[:3]], round(p[5] * 57.3), mun.get(w), celda.get(c))
print("MUNDOS", sorted(mun.values()))
def guarda(n, mundo, x, y, r):
    refs, lands = lec.saca(mundo, (x - r, y - r, x + r, y + r)); o = [["meshes/" + m if not m.startswith("meshes/") else m, *q[1:]] for q in refs if (m := mods.get(q[0])) and m.endswith(".nif") and "marker" not in m]
    json.dump(dict(mundo=mundo, refs=o, land=lands), open(C + f"mis_{n}_wl.json", "w", encoding="utf-8")); print("##", n, len(o), len(lands), [(m.split("/")[-1], c) for m, c in Counter(q[0] for q in o).most_common(50)])
guarda("granjas", "WastelandNV", -9320, 85176, 7000)
