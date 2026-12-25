# -*- coding: utf-8 -*-
"""Personajes que wow.export sacó con TODAS las piezas a la vez (18 peinados, faldones, tabardos y capas encimados): deja una por grupo.
python limpia.py nombre pieza,pieza…  → reescribe creatures/o1_<nombre>.glb (respaldo .todas) · python limpia.py ver nombre…  → previews/piezas.jpg, sin GPU"""
import io, json, os, shutil, struct, sys
import numpy as np
from PIL import Image, ImageDraw
C = "C:/FabricaPesados/wowexport/creatures/o1_%s.glb"; A = os.path.dirname(os.path.abspath(__file__))
BASE = "Geoset0 Gloves1 Boots1 Trousers1 Belt1 Feet1 Torso1 HeadSwap1 HeadSwap2 Eyes1 Eyebrows2 EyeGlowB1".split()


def lee(f): b = open(f, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; return b, n, json.loads(b[20:20 + n]), b[28 + n:]


def limpia(nom, extra, sin=()):
    f = C % nom; o = f + ".todas"
    if not os.path.exists(o): shutil.copy2(f, o)
    b, n, j, _ = lee(o); q = (set(BASE) | set(extra)) - set(sin); van = []
    for x in j["nodes"]:
        if "mesh" not in x: continue
        k = x["name"].replace("o1_" + nom + "_", "")
        if k in q: van.append(k)
        else: x.pop("mesh"); x.pop("skin", None)
    c = json.dumps(j, separators=(",", ":")).encode(); c += b" " * (-len(c) % 4); r = b[20 + n:]; open(f, "wb").write(b[:8] + struct.pack("<I", 20 + len(c) + len(r)) + struct.pack("<I", len(c)) + b"JSON" + c + r); print(nom, van)


def arr(j, bn, i):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; t = {5121: "u1", 5123: "<u2", 5125: "<u4", 5126: "<f4"}[a["componentType"]]; k = {"SCALAR": 1, "VEC2": 2, "VEC3": 3}[a["type"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); w = np.dtype(t).itemsize * k; st = v.get("byteStride") or w
    return np.lib.stride_tricks.as_strided(np.frombuffer(bn, "u1", offset=o), (a["count"], w), (st, 1)).copy().view(t).reshape(-1, k)


def pinta(f, giro=-60, T=420):
    b, n, j, bn = lee(f); r = np.random.default_rng(1).dirichlet([1, 1, 1], 90); P, K, tex = [], [], {}
    for x in j["nodes"]:
        if "mesh" not in x: continue
        for p in j["meshes"][x["mesh"]]["primitives"]:
            m = j["materials"][p["material"]]; t = m.get("pbrMetallicRoughness", {}).get("baseColorTexture")
            if not t: continue
            s = j["textures"][t["index"]]["source"]
            if s not in tex: v = j["bufferViews"][int(j["images"][s]["bufferView"])]; q = v.get("byteOffset", 0); tex[s] = np.asarray(Image.open(io.BytesIO(bn[q:q + v["byteLength"]])).convert("RGBA"))
            I = arr(j, bn, p["indices"]).reshape(-1, 3).astype(int); V = arr(j, bn, p["attributes"]["POSITION"])[I]; U = arr(j, bn, p["attributes"]["TEXCOORD_0"])[I] % 1; H, W = tex[s].shape[:2]
            nn = np.cross(V[:, 1] - V[:, 0], V[:, 2] - V[:, 0]); nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9
            q = np.einsum("sk,tkc->tsc", r, V).reshape(-1, 3); u = np.einsum("sk,tkc->tsc", r, U).reshape(-1, 2); c = tex[s][(u[:, 1] * H).astype(int).clip(0, H - 1), (u[:, 0] * W).astype(int).clip(0, W - 1)]
            luz = np.repeat(.62 + .38 * np.abs(nn @ np.array([.6, .5, .6])), 90)[:, None]; ok = c[:, 3] > 90 if m.get("alphaMode") == "MASK" else np.ones(len(c), bool); P.append(q[ok]); K.append((c[:, :3] * luz)[ok])
    P, K = np.vstack(P), np.vstack(K); a = np.radians(giro); x = P[:, 0] * np.cos(a) + P[:, 2] * np.sin(a); z = -P[:, 0] * np.sin(a) + P[:, 2] * np.cos(a); h = P[:, 1].max(); im = np.full((T, T, 3), 70, "u1")
    o = np.argsort(z); e = T * .92 / max(h, 1.2 * np.abs(x).max()); X = (T / 2 + x[o] * e).astype(int).clip(0, T - 1); Y = (T * .97 - P[o, 1] * e).astype(int).clip(0, T - 1); im[Y, X] = K[o].clip(0, 255); return Image.fromarray(im)


def ver(noms, sal="previews/piezas.jpg"):
    T = 420; im = Image.new("RGB", (T * 4, (T + 18) * -(-len(noms) // 2)))
    for i, k in enumerate(noms):
        for s, g in enumerate((-60, 100)): im.paste(pinta(C % k if ".glb" not in k else k, g), ((i % 2 * 2 + s) * T, i // 2 * (T + 18)))
        ImageDraw.Draw(im).text((i % 2 * 2 * T + 6, i // 2 * (T + 18) + T + 3), k, fill="#fff")
    im.save(os.path.join(A, sal), quality=88)


if __name__ == "__main__":
    if sys.argv[1] == "ver": ver(sys.argv[2:])
    else: limpia(sys.argv[1], sys.argv[2].split(",") if len(sys.argv) > 2 else [], sys.argv[3].split(",") if len(sys.argv) > 3 else [])
