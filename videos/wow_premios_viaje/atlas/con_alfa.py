# -*- coding: utf-8 -*-
"""wow.export escribe todos los materiales como opacos: el follaje sale con recuadros negros. `alfa(rel)` hace una copia en atlas/modelos/alfa/ con
alphaMode MASK en los materiales cuya textura tiene recorte, y devuelve su url. Usar SOLO con hojas, redes y telas (en lo demás el alfa es brillo)."""
import glob, io, json, os, re, struct
import numpy as np
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); WX = "E:/FabricaAnimaciones/wowexport/"


def alfa(rel, solo=None):          # solo="skin": en criaturas, nada más los materiales de piel (los de brillo se dejan)
    f, nom = WX + rel, os.path.basename(rel); d = os.path.join(A, "modelos", "alfa"); o = os.path.join(d, nom)
    url = "/videos/wow_premios_viaje/atlas/modelos/alfa/" + nom
    if os.path.exists(o) and os.path.getmtime(o) >= os.path.getmtime(f): return url
    b = open(f, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); bn = b[28 + n:]
    if "EXT_texture_webp" in j.get("extensionsUsed", []): return "/videos/_kit_atlas3d/wx/" + rel          # ya aligerado: trae su MASK
    for m in j["materials"]:
        t = m.get("pbrMetallicRoughness", {}).get("baseColorTexture")
        if not t or (solo and solo not in m.get("name", "")): continue
        v = j["bufferViews"][int(j["images"][j["textures"][t["index"]]["source"]]["bufferView"])]; x = v.get("byteOffset", 0)
        im = Image.open(io.BytesIO(bn[x:x + v["byteLength"]]))
        if im.mode == "RGBA" and .05 < (np.asarray(im)[..., 3] < 128).mean() < .97: m.update(alphaMode="MASK", alphaCutoff=.45, doubleSided=True)
    c = json.dumps(j, separators=(",", ":")).encode(); c += b" " * (-len(c) % 4); r = b[20 + n:]
    os.makedirs(d, exist_ok=True); open(o, "wb").write(b[:8] + struct.pack("<I", 20 + len(c) + len(r)) + struct.pack("<I", len(c)) + b"JSON" + c + r); return url


FOLLAJE = re.compile(r"tree|bush|fern|plant|palm|grass|vine|web|leaf|leav|canopy|lily|reed|flower|shrub|cattail|moss|branch|thistle|ivy|kelp|seaweed|weed", re.I)
NO = re.compile(r"stump|treelog|root|hut|house|bridge|_col|planter|statue|treehouse", re.I)


def zonas():
    """copia el follaje de todas las zonas del video; avisa si dos archivos distintos comparten nombre"""
    from hoja_modelos import Z, archivos
    v = sorted({r for z in Z if z not in ("criaturas", "suelos") for r in archivos(z) if FOLLAJE.search(os.path.basename(r)) and not NO.search(os.path.basename(r))})
    vistos, con, mal = {}, 0, []
    for r in v:
        b = os.path.basename(r)
        if b in vistos: mal.append((vistos[b], r)); continue
        vistos[b] = r
        try:
            u = alfa(r); o = WX + r if "/wx/" in u else os.path.join(A, "modelos", "alfa", b); d = open(o, "rb").read(2_000_000); n = struct.unpack("<I", d[12:16])[0]
            con += b'"MASK"' in d[20:20 + n]
        except Exception as e: mal.append((r, repr(e)[:90]))
    print(len(v), "modelos de follaje ·", con, "con recorte ·", len(mal), "problemas"); [print("  ", m) for m in mal]


def _lee(j, bn, i):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0)
    t = {5121: np.uint8, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}[a["componentType"]]; k = {"SCALAR": 1, "VEC2": 2}[a["type"]]; w = np.dtype(t).itemsize * k
    st = v.get("byteStride") or w
    return np.stack([np.frombuffer(bn, t, k, o + q * st) for q in range(a["count"])]) if st != w else np.frombuffer(bn, t, a["count"] * k, o).reshape(-1, k)


def criatura(nom, pat="skin", corte=.25):
    """url de la criatura con las aletas, pelos y colmillos recortados. Se decide PIEZA POR PIEZA: aletas y cuerpo comparten textura, y en el cuerpo
    el alfa es brillo (recortarlo le abría huecos en el pecho a Negolash). Solo se recorta la pieza con ≥ 25 % de triángulos con hueco."""
    f, d = WX + "npc_ok/" + nom + ".glb", os.path.join(A, "modelos", "alfa"); o = os.path.join(d, nom + "_p.glb"); url = "/videos/wow_premios_viaje/atlas/modelos/alfa/" + nom + "_p.glb"
    if os.path.exists(o) and os.path.getmtime(o) >= os.path.getmtime(f): return url
    b = open(f, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); bn = b[28 + n:]; rng = np.random.default_rng(1).dirichlet([1, 1, 1], 60); inf = []
    for m in j["meshes"]:
        for p in m["primitives"]:
            mt = j["materials"][p["material"]]; t = mt.get("pbrMetallicRoughness", {}).get("baseColorTexture")
            if not t or not any(k in mt.get("name", "").lower() for k in pat.split("|")): continue
            v = j["bufferViews"][int(j["images"][j["textures"][t["index"]]["source"]]["bufferView"])]; x = v.get("byteOffset", 0)
            im = Image.open(io.BytesIO(bn[x:x + v["byteLength"]]))
            if im.mode != "RGBA": continue
            al = np.asarray(im)[..., 3]; H, W = al.shape; uv = _lee(j, bn, p["attributes"]["TEXCOORD_0"])[_lee(j, bn, p["indices"]).reshape(-1, 3)] % 1
            q = np.einsum("sk,tkc->tsc", rng, uv); hue = (al[(q[..., 1] * H).astype(int).clip(0, H - 1), (q[..., 0] * W).astype(int).clip(0, W - 1)] < 115).mean(1); fr = float((hue > .05).mean()); inf.append(round(fr, 2))
            if fr >= corte: j["materials"].append({**mt, "alphaMode": "MASK", "alphaCutoff": .45, "doubleSided": True}); p["material"] = len(j["materials"]) - 1
    c = json.dumps(j, separators=(",", ":")).encode(); c += b" " * (-len(c) % 4); r = b[20 + n:]
    os.makedirs(d, exist_ok=True); open(o, "wb").write(b[:8] + struct.pack("<I", 20 + len(c) + len(r)) + struct.pack("<I", len(c)) + b"JSON" + c + r); print(nom, "piezas de piel con hueco:", inf); return url


if __name__ == "__main__": zonas()
