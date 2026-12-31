# -*- coding: utf-8 -*-
"""refs + relieve de los sitios de fo_misiones_crueles en UNA lectura del .esm → bethesda_crudo/fo/mis_<n>_wl.json; y quién está colocado cerca (ACRE/ACHR)."""
import json, sys, struct
from collections import Counter
sys.path.insert(0, "C:/FabricaAnimaciones/nucleo/atlas3d/bethesda"); import esm
C = "C:/FabricaAnimaciones/videos/_kit_atlas3d/bethesda_crudo/fo/"
SIT = dict(gibson=(24083, -19740, 9000), repconn=(-8472, -29784, 9000), cotton=(63127, -89233, 8000), aerotech=(-522, 74941, 6000), v34=(0, 0, 0))
if __name__ == "__main__":
    lec = esm.Lector("fo"); mods = lec.modelos()
    nom = {}; act = []
    for t, fid, fl, i, tam, pila in lec.recorre(lambda e: e in (b"NPC_", b"CREA", b"WRLD")):
        if t in (b"NPC_", b"CREA"):
            e = f = m = None; k = []
            for st, sd in esm.subregistros(esm.datos(lec.buf, i, tam, fl)):
                s = sd.rstrip(b"\0").decode("latin-1", "replace")
                if st == b"EDID": e = s
                elif st == b"FULL": f = s
                elif st == b"MODL": m = s
                elif st == b"NIFZ": k = [x for x in sd.decode("latin-1").split("\0") if x]
            nom[fid] = (e, f, m, k)
        elif t in (b"ACHR", b"ACRE"):
            b = p = None
            for st, sd in esm.subregistros(esm.datos(lec.buf, i, tam, fl)):
                if st == b"NAME": b = struct.unpack("<I", sd)[0]
                elif st == b"DATA": p = struct.unpack_from("<6f", sd)
            act.append((b, p))
    json.dump({hex(k): v for k, v in nom.items() if v[0] and any(q in ((v[0] or "") + (v[1] or "")).lower() for q in ("dog", "rey", "rex", "lupa", "violetta", "gibson"))}, open("_perros.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    marc = lec.marcadores("WastelandNV"); v = [m for m in marc if "34" in m[0]]; print("34:", v)
    refs, lands = lec.saca("WastelandNV")
    if v: SIT["v34"] = (v[0][1], v[0][2], 8000)
    for n, (x, y, r) in SIT.items():
        if not r: continue
        b = (x - r, y - r, x + r, y + r)
        o = [["meshes/" + m if not m.startswith("meshes/") else m, *q[1:]] for q in refs if b[0] <= q[1] <= b[2] and b[1] <= q[2] <= b[3] and (m := mods.get(q[0])) and m.endswith(".nif") and "marker" not in m]
        la = {k: v_ for k, v_ in lands.items() if (lambda a, c: not (a * 4096 + 4096 < b[0] or a * 4096 > b[2] or c * 4096 + 4096 < b[1] or c * 4096 > b[3]))(*map(int, k.split(",")))}
        json.dump(dict(mundo="WastelandNV", refs=o, land=la), open(C + f"mis_{n}_wl.json", "w", encoding="utf-8"))
        print("##", n, round(x), round(y), len(o), "refs", len(la), "celdas"); print("   ", [(m.split("/")[-1], c) for m, c in Counter(q[0] for q in o).most_common(60)])
        print("   gente:", [(nom[q][0], [round(z) for z in p]) for q, p in act if p and q in nom and b[0] <= p[0] <= b[2] and b[1] <= p[1] <= b[3]][:40])
