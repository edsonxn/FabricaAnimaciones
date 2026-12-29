# -*- coding: utf-8 -*-
"""Vidrios, brasas y placas que Bethesda pinta sin textura salen BLANCOS: se les da su color (vidrio oscuro, ceniza, piedra). Solo toca los sec_* y la caja de este video.
  python -X utf8 _vidrio.py"""
import glob, json, os, struct, sys
MF = "C:/FabricaAnimaciones/videos/_kit_atlas3d/modelos_fo/"
MIOS = ["novac_noche", "novac_noche_llano", "crimson_patio_llano", "outpost_sitio", "outpost_sitio_llano", "mccarran_base", "strip_noche", "torre_noche", "gomorra_puerta", "gomorra_puerta_abierto", "legado_campo", "legado_campo_llano"]
COL = (("FirePit", (.07, .06, .055), .95), ("Monument", (.045, .040, .034), .95), ("Plaque", (.16, .13, .08), .7), ("Planter", (.10, .085, .07), .95), ("Concblock", (.2, .19, .17), .95), ("Workbench", (.10, .09, .08), .8), ("WorkBench", (.10, .09, .08), .8), ("SafeFloor", (.17, .165, .155), .95))
for n in [x + ".glb" for x in sys.argv[1:]] or [f"sec_{x}.glb" for x in MIOS] + ["caja_piso.glb", "fogata_legion.glb", "lumbre.glb"]:      # con nombres: solo esos (la T1 congelada no se toca)
    f = MF + n
    if not os.path.exists(f): print("no está", n); continue
    b = open(f, "rb").read(); k = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + k]); m = 0
    for a in j["materials"]:
        p = a.setdefault("pbrMetallicRoughness", {})
        if "baseColorTexture" in p: continue
        c, r = next(((c, r) for q, c, r in COL if q in a.get("name", "")), ((.035, .045, .055), .28)); p.update(baseColorFactor=[*c, 1], roughnessFactor=r, metallicFactor=0); m += 1
    for x in j["nodes"]:                                                 # remate de muro suelto que tapaba a quien sube a la torre (T3)
        if n == "sec_torre_noche.glb" and x.get("name") == "wallend.001": x.pop("mesh", None)
    s = json.dumps(j, separators=(",", ":")).encode(); s += b" " * (-len(s) % 4); r = b[20 + k:]
    d = struct.pack("<4sII", b"glTF", 2, 12 + 8 + len(s) + len(r)) + struct.pack("<I4s", len(s), b"JSON") + s + r
    open(f + ".tmp", "wb").write(d); os.replace(f + ".tmp", f); print(n, m)
