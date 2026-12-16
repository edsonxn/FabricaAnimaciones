# -*- coding: utf-8 -*-
"""Recorta la CARA (R44) de cada retrato de UESP: img/caras_src/*.jpg → img/<slug>_cara.png (cuadrada, 512).
Detección con la cascada de OpenCV (anime/juego a veces falla) → si no, CAJA manual en fracciones del retrato."""
import glob, os, sys
import cv2
sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
CAJA = {"delvin": (.5, .12, .15), "galmar": (.52, .17, .16), "heimskr": (.5, .165, .13), "farkas": (.5, .15, .12), "vilkas": (.5, .155, .12), "maro": (.49, .105, .11), "kodlak": (.49, .14, .13), "falion": (.475, .105, .11), "harkon": (.55, .14, .125)}   # rev/caras_rec.jpg: la cascada falló
cas = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
for f in sorted(glob.glob(os.path.join(AQUI, "img", "caras_src", "*.jpg"))):
    slug = os.path.splitext(os.path.basename(f))[0]
    im = cv2.imread(f)
    if im is None:
        continue
    h, w = im.shape[:2]
    if slug in CAJA:
        cx, cy, l = CAJA[slug]; cx, cy, l = cx * w, cy * h, l * w; modo = "manual"
    else:
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
        caras = cas.detectMultiScale(g, 1.08, 4, minSize=(w // 30, w // 30))
        caras = [c for c in caras if c[1] < h * .55]
        if not len(caras):
            print(f"  {slug:10} SIN DETECCIÓN"); continue
        x, y, cw, ch = max(caras, key=lambda c: c[2])
        cx, cy, l = x + cw / 2, y + ch * .52, cw * 2.1; modo = "auto"
    x0, y0 = int(max(0, cx - l / 2)), int(max(0, cy - l / 2)); x1, y1 = int(min(w, x0 + l)), int(min(h, y0 + l))
    c = cv2.resize(im[y0:y1, x0:x1], (512, 512), interpolation=cv2.INTER_LANCZOS4)
    cv2.imwrite(os.path.join(AQUI, "img", f"{slug}_cara.png"), c)
    print(f"  {slug:10} {modo} caja {x0},{y0}-{x1},{y1}")
