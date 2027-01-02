# Hoja de las MG nuevas, sobre un cuadro gris a escala 1920: python _mg_prueba.py [nombre]
import sys
from PIL import Image
import numpy as np, mg_datos as M
C = dict(medidor=(9, [.6, 5], (2.5, 7.5)), llavero=(15, [.6, 3, 4.5, 6, 11], (2.4, 7, 13)), diario=(20, [.3, 4, 8, 12, 16.5], (3, 6.5, 11, 15, 18.5)), urna=(12, [.5, 6.5, 9], (3.1, 7.8, 9.6)),
         dial=(9, [.6, 3.5], (1.8, 6)), nucleos=(14, [.6, 3, 7, 9.5], (1.2, 4.5, 7.6, 11.5)))
q = []
for n in sys.argv[1:] or C:
    dur, mk, ts = C[n]; fn = M.CASOS[n]()
    for t in ts:
        a = fn(t, dur, mk); im = Image.fromarray(a[..., [2, 1, 0, 3]])
        f = Image.new("RGB", (1920, 1080), (112, 104, 84)); f.paste(im, ((1920 - im.width) // 2, (1080 - im.height) // 2), im); q.append(f.resize((640, 360), Image.LANCZOS))
H = Image.new("RGB", (3 * 642, (len(q) + 2) // 3 * 362))
for i, x in enumerate(q): H.paste(x, (i % 3 * 642, i // 3 * 362))
H.save("previews/mg_hoja.jpg", quality=86); print(len(q))
