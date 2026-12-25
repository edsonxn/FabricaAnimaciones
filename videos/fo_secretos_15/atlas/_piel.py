# -*- coding: utf-8 -*-
"""tono de piel por malla (mediana de lo que las UV usan de verdad): cara baja/cuello contra brazos y manos"""
import sys, re, io, struct, numpy as np
from PIL import Image
from _mat import J
def acc(j, b, i):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; n = {"SCALAR":1,"VEC2":2,"VEC3":3,"VEC4":4}[a["type"]]; dt = {5126:"<f4",5123:"<u2",5125:"<u4",5121:"u1"}[a["componentType"]]
    o = v.get("byteOffset",0)+a.get("byteOffset",0); return np.frombuffer(b, dt, a["count"]*n, o).reshape(-1, n)
def tono(j, b, p, cuello=False):
    m = j["materials"][p["material"]]; tx = m["pbrMetallicRoughness"]["baseColorTexture"]["index"]; im = j["images"][j["textures"][tx]["source"]]; v = j["bufferViews"][im["bufferView"]]
    I = np.asarray(Image.open(io.BytesIO(b[v.get("byteOffset",0):v.get("byteOffset",0)+v["byteLength"]])).convert("RGB")).astype(float); uv = acc(j, b, p["attributes"]["TEXCOORD_0"]); P = acc(j, b, p["attributes"]["POSITION"])
    if cuello: uv = uv[P[:,1] < 110]
    h, w = I.shape[:2]; c = I[(uv[:,1] % 1 * (h-1)).astype(int), (uv[:,0] % 1 * (w-1)).astype(int)]; return np.median(c, 0).round().astype(int), I.shape, m["pbrMetallicRoughness"].get("baseColorFactor")
if __name__ == "__main__":
    for n in sys.argv[1:]:
        j, b = J("vivo_"+n); print("==", n)
        for nd in j["nodes"]:
            if "mesh" not in nd: continue
            for p in j["meshes"][nd["mesh"]]["primitives"]:
                m = j["materials"][p["material"]] if "material" in p else {}; tx = m.get("pbrMetallicRoughness", {}).get("baseColorTexture")
                if not tx: continue
                nom = j["images"][j["textures"][tx["index"]]["source"]].get("name","")
                if re.search("headhuman|ufaced|upperbodymale|handmale|handfemale|headfemale|upperbodyfemale", nom): print("  ", nd["name"], nom, "cuello" if re.search("head|ufaced", nom) else "", *tono(j, b, p, bool(re.search("head|ufaced", nom))))
