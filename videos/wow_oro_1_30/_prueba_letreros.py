# -*- coding: utf-8 -*-
"""Los 15 letreros de puesto sobre su clip, recortados → previews/letreros_v2.jpg."""
import json

import cv2
import numpy as np
from PIL import Image

import efectos as e

B = json.load(open("beats.json", encoding="utf8"))
H = Image.new("RGB", (1650, 900))
L = [d for d in e.FX if d.get("fn") and d.get("nombre", "").startswith("atlas letrero")]
for i, d in enumerate(L):
    k = [b for b in B if b["t0"] <= d["en"] + 3 < b["t1"]][0]
    c = cv2.VideoCapture(f"medios/{k['id']}.mp4")
    c.set(1, int(max(0, d["en"] + 3 - k["t0"]) * c.get(5)))
    im = Image.fromarray(c.read()[1][..., ::-1]).convert("RGBA")
    f = d["fn"](3, d["dur"], None)
    f = Image.fromarray(np.ascontiguousarray(f[..., [2, 1, 0, 3]]), "RGBA")
    z = Image.new("RGBA", im.size)
    z.paste(f, (int(d.get("x", .5) * 1920 - f.width / 2), int(d.get("y", .5) * 1080 - f.height / 2)))
    im.alpha_composite(z)
    H.paste(im.crop((0, 600, 1100, 960)).resize((550, 180)).convert("RGB"), (i % 3 * 550, i // 3 * 180))
H.save("previews/letreros_v2.jpg", quality=88)
