# -*- coding: utf-8 -*-
"""Relieves y modelos retocados de las tomas C (Gavilán, 21-dic).  python relieves.py
   baldios_cima.png  la cima de Los Baldíos (48.2, 19.1), con cresta y una explanada arriba, para P8B
   bolsa_roja.glb    el saco del juego (sack01) con la tela teñida de rojo, para P2C"""
import io, json, os, struct
import numpy as np
from PIL import Image, ImageFilter
A = os.path.dirname(os.path.abspath(__file__)); WX = "E:/FabricaAnimaciones/wowexport/"


def cima(sal="baldios_cima.png", c=(.482, .191), R=4.7, meseta=1.35):
    w, h = 2048, 1365; X, Y = np.meshgrid((np.arange(w) + .5) / w, (np.arange(h) + .5) / h)
    dx, dz = (X - c[0]) * 100, (Y - c[1]) * 66.7; r, a = np.hypot(dx, dz), np.arctan2(dz, dx)
    q = np.random.default_rng(3); borde = sum(q.uniform(.02, .06) * np.sin(k * a + q.uniform(0, 6.28)) for k in range(2, 8))
    k = np.clip((r * (1 + borde) - meseta) / (R - meseta), 0, 1); z = (1 - k) ** 1.35
    cre = sum(q.uniform(.4, 1) * np.abs(np.sin(m * a / 2 + q.uniform(0, 6.28) + r * .5)) for m in (5, 9, 14)); cre = cre / cre.max()
    z = np.clip(z - .17 * cre * np.sin(np.pi * k) , 0, 1) * (k < 1)
    Image.fromarray((z * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(5)).save(os.path.join(A, "mapas", sal))


def bolsa():
    b = open(WX + "world/generic/passivedoodads/furniture/containers/sack01.glb", "rb").read(); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); bn = bytearray(b[28 + n:])
    print("sack01:", [m["name"] for m in j["materials"]], [i.get("mimeType") for i in j["images"]])
    for i in j["images"]:
        v = j["bufferViews"][i["bufferView"]]; o = v.get("byteOffset", 0); im = Image.open(io.BytesIO(bytes(bn[o:o + v["byteLength"]]))).convert("RGBA")
        x = np.asarray(im).astype(float); l = x[..., :3] @ [.3, .59, .11]; l = l / max(1, np.percentile(l, 97)) * 215
        y = np.stack([l * .92 + 14, l * .13, l * .12, np.full_like(l, 255)], -1).clip(0, 255).astype("uint8"); f = io.BytesIO(); Image.fromarray(y).convert("RGB").save(f, "PNG"); d = f.getvalue()
        while len(bn) % 4: bn.append(0)
        j["bufferViews"].append(dict(buffer=0, byteOffset=len(bn), byteLength=len(d))); i["bufferView"] = len(j["bufferViews"]) - 1; i["mimeType"] = "image/png"; bn += d
    while len(bn) % 4: bn.append(0)
    j["buffers"][0]["byteLength"] = len(bn); c = json.dumps(j, separators=(",", ":")).encode(); c += b" " * (-len(c) % 4)
    open(os.path.join(A, "modelos", "bolsa_roja.glb"), "wb").write(b[:8] + struct.pack("<I", 28 + len(c) + len(bn)) + struct.pack("<I", len(c)) + b"JSON" + c + struct.pack("<I", len(bn)) + b"BIN\0" + bytes(bn))


if __name__ == "__main__":
    cima(); bolsa()
