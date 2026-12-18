# -*- coding: utf-8 -*-
"""Relieve del diorama de Leyndell (18-dic, Gavilán): preparar_er.py no ve agua tierra adentro (el mapa no tiene mar aquí) →
el contorno sale del anillo de murallas (--corte) y este script rehace _agua y _alt:
  · AGUA = el foso pintado (turquesa/gris azulado: HSV h 70-110, s > 18) dentro del contorno → se hunde;
  · MESETA = la capital sobre una plataforma con pared en el borde (las murallas) + el sombreado pintado SUAVE
    (lección §12: cierre 35 px + σ 16 o sale un bosque de agujas) + la plaza central un poco más alta.
  python -X utf8 dio/_leyndell.py
"""
import json, os
import cv2
import numpy as np

AQ = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(AQ, "leyndell")
U0, V0, U1, V1 = .385, .33, .495, .43
rec = cv2.imread(B + "_rec.jpg")
hh, ww = rec.shape[:2]
pol = json.load(open(B + "_pol.json"))
px = np.array([[(u - U0) / (U1 - U0) * ww, (v - V0) / (V1 - V0) * hh] for u, v in pol], np.int32)
zona = np.zeros((hh, ww), np.uint8); cv2.fillPoly(zona, [px], 1)
hsv = cv2.cvtColor(rec, cv2.COLOR_BGR2HSV)
h, s, v = hsv[..., 0].astype(int), hsv[..., 1].astype(int), hsv[..., 2].astype(int)
agua = ((h >= 28) & (h <= 75) & (s > 18) & (s < 80) & (v > 70)).astype(np.uint8) & zona
agua = cv2.morphologyEx(agua, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
agua = cv2.morphologyEx(agua, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
n, lab, st, _ = cv2.connectedComponentsWithStats(agua, 8)
agua = np.isin(lab, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 4000]).astype(np.uint8)
d = cv2.distanceTransform(zona, cv2.DIST_L2, 5)
pared = 1 - np.exp(-d / 14.0)
L = cv2.cvtColor(rec, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32)
luz = cv2.GaussianBlur(L, (0, 0), 6) - cv2.GaussianBlur(L, (0, 0), 30)
luz = cv2.morphologyEx(np.clip(luz / 40, -1, 1), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (35, 35)))
luz = cv2.GaussianBlur(luz, (0, 0), 16)
yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
U = U0 + (xx + .5) / ww * (U1 - U0); V = V0 + (yy + .5) / hh * (V1 - V0)
plaza = np.exp(-(((U - .4535) / .012) ** 2 + ((V - .3895) / .012) ** 2))
alt = .45 * pared + .10 * luz * pared + .14 * plaza * pared
alt -= cv2.GaussianBlur(agua.astype(np.float32), (0, 0), 6) * .32
alt = cv2.GaussianBlur(alt, (0, 0), 3) * zona
alt = np.clip(alt / (np.percentile(alt[zona > 0], 99.7) + 1e-6), 0, 1)
cv2.imwrite(B + "_alt.png", (alt * 65535).astype(np.uint16))
cv2.imwrite(B + "_agua.png", (cv2.GaussianBlur(agua.astype(np.float32), (0, 0), 1.5) * 255).astype(np.uint8))
t = lambda x: cv2.resize(x if x.ndim == 3 else cv2.cvtColor(x, cv2.COLOR_GRAY2BGR), (320, int(320 * hh / ww)))
ver = rec.copy(); cv2.polylines(ver, [px.reshape(-1, 1, 2)], True, (40, 40, 255), 6)
cv2.imwrite(B + "_ver2.jpg", np.hstack([t(ver), t((alt * 255).astype(np.uint8)), t(agua * 255)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
print("agua", round(agua.mean() * 100, 1), "% · zona", round(zona.mean() * 100, 1), "%")
