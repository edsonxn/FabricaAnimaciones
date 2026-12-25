# -*- coding: utf-8 -*-
"""Crines, aletas y pelos que salen como placas opacas: recorte (MASK) PIEZA POR PIEZA en creatures/o1_*.glb (respaldo .opaco).   python crines.py [--aplica]"""
import glob, io, json, os, shutil, struct, sys
import numpy as np
from PIL import Image
from limpia import lee, arr
r = np.random.default_rng(1).dirichlet([1, 1, 1], 60)
for f in sorted(glob.glob("C:/FabricaPesados/wowexport/creatures/o1_*.glb")):
    if any(k in f for k in ("diablo_polvo", "ecto_")): continue          # son humo y baba: su alfa es del efecto
    b, n, j, bn = lee(f); inf, cam = [], False
    if "materials" not in j: print("SIN MATERIALES", f); continue
    for x in j["nodes"]:
        if "mesh" not in x: continue
        for p in j["meshes"][x["mesh"]]["primitives"]:
            m = j["materials"][p["material"]]; t = m.get("pbrMetallicRoughness", {}).get("baseColorTexture")
            if not t or m.get("alphaMode") in ("MASK", "BLEND"): continue
            v = j["bufferViews"][int(j["images"][j["textures"][t["index"]]["source"]]["bufferView"])]; q = v.get("byteOffset", 0); al = np.asarray(Image.open(io.BytesIO(bn[q:q + v["byteLength"]])).convert("RGBA"))[..., 3]; H, W = al.shape
            uv = arr(j, bn, p["attributes"]["TEXCOORD_0"])[arr(j, bn, p["indices"]).reshape(-1, 3).astype(int)] % 1; q = np.einsum("sk,tkc->tsc", r, uv); hue = (al[(q[..., 1] * H).astype(int).clip(0, H - 1), (q[..., 0] * W).astype(int).clip(0, W - 1)] < 115).mean(1)
            fr, med = float((hue > .05).mean()), float(hue.mean())
            if fr >= .25: inf.append((x["name"].split("_")[-1], len(uv), round(fr, 2), round(med, 2)))
            if "EyeGlow" in x["name"] and med > .9: x["_fuera"] = cam = True          # en el juego no se ve; opaco deja los ojos en blanco
            elif fr >= .25 and .04 < med < .85 and not x["name"].endswith("Geoset0"): j["materials"].append({**m, "alphaMode": "MASK", "alphaCutoff": .45, "doubleSided": True}); p["material"] = len(j["materials"]) - 1; cam = True
    for x in j["nodes"]:
        if x.pop("_fuera", 0): x.pop("mesh"); x.pop("skin", None)
    if inf: print(os.path.basename(f)[3:-4], inf)
    if cam and "--aplica" in sys.argv:
        if not os.path.exists(f + ".opaco"): shutil.copy2(f, f + ".opaco")
        c = json.dumps(j, separators=(",", ":")).encode(); c += b" " * (-len(c) % 4); s = b[20 + n:]; open(f, "wb").write(b[:8] + struct.pack("<I", 20 + len(c) + len(s)) + struct.pack("<I", len(c)) + b"JSON" + c + s)
