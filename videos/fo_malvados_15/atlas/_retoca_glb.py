# -*- coding: utf-8 -*-
"""_retoca_glb.py : retoques de material/posición a los GLB que SOLO usa este video (28-dic, revisor). Idempotente; escribe a .tmp y cambia de golpe."""
import json, os, struct
MF = "C:/FabricaAnimaciones/videos/_kit_atlas3d/modelos_fo/"
def abre(n):
    b = open(MF + n, "rb").read(); k = struct.unpack("<I", b[12:16])[0]; return json.loads(b[20:20 + k]), b[20 + k:]
def guarda(n, j, r):
    s = json.dumps(j, separators=(",", ":")).encode(); s += b" " * (-len(s) % 4)
    open(MF + n + ".tmp", "wb").write(struct.pack("<4sII", b"glTF", 2, 20 + len(s) + len(r)) + struct.pack("<I4s", len(s), b"JSON") + s + r); os.replace(MF + n + ".tmp", MF + n); print(n)
j, r = abre("vivo_cass.glb")                      # pelirroja: a la sombra del sombrero la sien salía gris
for a in j["materials"]:
    if a["name"].startswith("Hat"): a["pbrMetallicRoughness"]["baseColorFactor"] = [1, .30, .11, 1]; a["emissiveFactor"] = [.055, .013, .003]
    if a["name"].startswith("Eyebrow"): a["pbrMetallicRoughness"]["baseColorFactor"] = [.6, .17, .06, 1]
guarda("vivo_cass.glb", j, r)
j, r = abre("sec_griffin_sitio.glb")              # la caja de madera flotaba un poco
for x in j["nodes"]:
    if x.get("name") == "sscratetallstatic": x["translation"][1] = 7.5
guarda("sec_griffin_sitio.glb", j, r)
j, r = abre("tanque_cloro.glb")
for a in j["materials"]:
    if a["name"].startswith("HoldingTank01:3"): a["pbrMetallicRoughness"].update(baseColorFactor=[.10, .11, .08, 1], roughnessFactor=.8, metallicFactor=0)
guarda("tanque_cloro.glb", j, r)
# sombras horneadas de McCarran (planos sin alfa al pie de muros, torres y terminal): salían como tiras lisas negras o claras
import re
SOMBRA = re.compile(r"^(wall(Long|Dmg0\d|Reg|End):2|tower01:3|tower02:3|tower03:2|Object02:0|NV_McCarran_Terminal05:9)\.")
for n in ("sec_mccarran_base.glb", "sec_torre_noche.glb"):
    j, r = abre(n); q = 0
    for m in j["meshes"]:
        v = [p for p in m["primitives"] if not SOMBRA.match(j["materials"][p["material"]].get("name", ""))]
        if v and len(v) < len(m["primitives"]): q += len(m["primitives"]) - len(v); m["primitives"] = v
        elif not v:
            for x in j["nodes"]:
                if x.get("mesh") is not None and j["meshes"][x["mesh"]] is m: x.pop("mesh"); q += 1
    print("sombras fuera", q); guarda(n, j, r)
