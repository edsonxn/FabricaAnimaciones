# -*- coding: utf-8 -*-
"""Apila muestras (previews/_cand/<id>.jpg) de 3 en 3 → previews/_cand/_p_<n>.jpg, para mirarlas con menos lecturas."""
import os, sys
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ids = [i for i in sys.argv[2:] if os.path.exists(f"previews/_cand/{i}.jpg")]
for k in range(0, len(ids), 3):
    ims = [Image.open(f"previews/_cand/{i}.jpg") for i in ids[k:k + 3]]
    out = Image.new("RGB", (640, sum(im.height for im in ims)), (0, 0, 0)); y = 0
    for im in ims:
        out.paste(im, (0, y)); y += im.height
    p = f"previews/_cand/_p_{sys.argv[1]}_{k // 3}.jpg"; out.save(p, quality=82); print(p, ids[k:k + 3])
