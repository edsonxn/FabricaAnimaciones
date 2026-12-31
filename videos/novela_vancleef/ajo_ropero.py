# -*- coding: utf-8 -*-
"""Ajolote, 27-dic: las paredes de ADENTRO del ropero del camarote (set/ajo_ropero.glb, anexo de «camarote» y «camarote_roto»).
El mueble del juego solo tiene cara hacia afuera y el motor pinta una sola cara: con las hojas abiertas se veía el cuarto a través del costado. Mismos triángulos, volteados y 2.5 cm hacia adentro, con la misma tabla más oscura."""
import io, json, os, sys, numpy as np
from PIL import Image
import ajo_cala as K; from recorta_wmo import leer; from arma_set import Set
A = os.path.dirname(os.path.abspath(__file__)); j, B = leer(A + "/set/camarote.glb"); C = np.array([.62, 1.9, -5.95])
def lee(i): a = j["accessors"][i]; b = j["bufferViews"][a["bufferView"]]; k = {"SCALAR": 1, "VEC2": 2, "VEC3": 3}[a["type"]]; t = {5126: np.float32, 5123: np.uint16, 5125: np.uint32}[a["componentType"]]; return np.frombuffer(B, t, a["count"] * k, b.get("byteOffset", 0) + a.get("byteOffset", 0)).reshape(-1, k)
def ropero():
    for z in j["meshes"]:
        for q in z["primitives"]:
            P = lee(q["attributes"]["POSITION"]); I = lee(q["indices"]).astype(int).reshape(-1, 3); e = P[I].reshape(-1, 3)
            if len(I) < 90 and abs(e.min(0) - [-.38, .19, -6.48]).max() < .03 and abs(e.max(0) - [1.61, 3.44, -5.23]).max() < .03: return P, lee(q["attributes"]["TEXCOORD_0"]), I, j["materials"][q["material"]]
P, U, I, m = ropero(); t = P[I]; n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); a = np.linalg.norm(n, axis=1) / 2; n /= 2 * a[:, None] + 1e-9
k = (a > 1.1) & (abs(n[:, 1]) < .3); assert k.sum() == 6, k.sum()      # fondo y dos costados
w = j["bufferViews"][j["images"][j["textures"][m["pbrMetallicRoughness"]["baseColorTexture"]["index"]]["source"]]["bufferView"]]; im = np.asarray(Image.open(io.BytesIO(bytes(B[w.get("byteOffset", 0):w.get("byteOffset", 0) + w["byteLength"]]))).convert("RGB"), float)
s = Set(); mt = s.textura(Image.fromarray(np.clip(im * .68 * (.98, .80, .66), 0, 255).astype(np.uint8)), "ajo_ropero", .95); V = (t[k] - n[k][:, None] * .025)[:, ::-1]; N = np.repeat(-n[k], 3, 0)
s.malla(V.reshape(-1, 3).astype(np.float32), N.astype(np.float32), U[I[k][:, ::-1]].reshape(-1, 2).astype(np.float32), np.arange(18).reshape(-1, 3).astype(np.uint32), mt, "ajo_ropero"); s.guarda(A + "/set/ajo_ropero.glb"); print(V.reshape(-1, 3).min(0), V.reshape(-1, 3).max(0))
