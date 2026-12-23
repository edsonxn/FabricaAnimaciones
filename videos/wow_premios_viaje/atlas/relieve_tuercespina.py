# -*- coding: utf-8 -*-
"""Relieve de la Vega de Tuercespina para las tomas del n.º 5: costa REAL (sacada del color del mapa y repasada a mano en el cabo del sur),
playa que baja suave al mar y lomas del dibujo.   →  mapas/tuercespina_relieve.png   (0,10 = nivel del mar; ver MAR en tomas.py)"""
import os

import cv2
import numpy as np

A = os.path.dirname(os.path.abspath(__file__))
im = cv2.imread(os.path.join(A, "mapas/tuercespina_4k.jpg"))
W, H = 2048, 1366
im = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA)
hsv = cv2.cvtColor(cv2.GaussianBlur(im, (0, 0), 2), cv2.COLOR_BGR2HSV).astype(int)
tierra = ((hsv[..., 1] > 118) & (hsv[..., 0] > 15) & (hsv[..., 0] < 42) & (hsv[..., 2] > 70)).astype("uint8")
# solo dentro de este contorno grueso (fuera están el marco quemado y el mar abierto)
grueso = [(.10, .05), (.77, .05), (.77, .30), (.70, .42), (.55, .54), (.45, .55), (.42, .62), (.385, .70), (.355, .745), (.35, .79), (.34, .83), (.31, .85), (.27, .85), (.235, .82), (.215, .68), (.225, .50), (.27, .36), (.22, .27), (.14, .13)]
isla = [(.3655, .770), (.374, .769), (.384, .771), (.389, .780), (.396, .784), (.400, .780), (.394, .770), (.3925, .764), (.400, .763), (.409, .761), (.416, .772), (.4195, .785), (.4215, .799),
        (.420, .820), (.4205, .835), (.4165, .850), (.4125, .860), (.404, .867), (.396, .872), (.385, .876), (.373, .874), (.370, .865), (.363, .852), (.3585, .838), (.361, .825), (.363, .819), (.358, .799), (.363, .785)]
px = lambda ps: (np.array(ps) * [W, H]).astype("int32")
lim = np.zeros((H, W), "uint8")
cv2.fillPoly(lim, [px(grueso)], 1)
m = cv2.morphologyEx(tierra & lim, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19)))
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
# cabo del sur, a mano sobre la rejilla del 4K
cabo = [(.300, .700), (.3585, .700), (.352, .718), (.341, .731), (.336, .744), (.338, .757), (.3395, .770), (.3285, .777), (.3225, .788), (.320, .799), (.3245, .8105),
        (.3235, .8205), (.318, .8175), (.313, .8125), (.307, .818), (.302, .8225), (.299, .8285), (.290, .828), (.281, .823), (.274, .825), (.272, .836), (.268, .8415), (.261, .839),
        (.264, .823), (.260, .814), (.252, .808), (.245, .799), (.2405, .780), (.241, .762), (.262, .768), (.290, .764), (.290, .740), (.275, .728), (.262, .726)]
vent = np.zeros((H, W), "uint8")
cv2.rectangle(vent, tuple(px([(.232, .735)])[0].tolist()), tuple(px([(.364, .85)])[0].tolist()), 1, -1)
m[vent > 0] = 0
cv2.fillPoly(m, [px(cabo)], 1)
cv2.fillPoly(m, [px(isla)], 1)
islote = [(.2235, .702), (.229, .697), (.236, .6965), (.2405, .699), (.2385, .708), (.2375, .716), (.2325, .7255), (.2285, .721), (.225, .712)]      # el de Mok'rash (23,2 · 72,1)
cv2.fillPoly(m, [px(islote)], 1)
u = 100 / W                                                    # unidades del mapa por píxel
den = cv2.distanceTransform(m, cv2.DIST_L2, 5) * u
fue = cv2.distanceTransform(1 - m, cv2.DIST_L2, 5) * u
gris = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(float) / 255
det = cv2.GaussianBlur(gris, (0, 0), 4) - cv2.GaussianBlur(gris, (0, 0), 24)
r = np.random.default_rng(3)
lom = cv2.resize(r.random((34, 51)), (W, H), interpolation=cv2.INTER_CUBIC)
s = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1))
alt = .10 + .085 * s(den / 1.1) + s((den - 1.0) / 3.2) * (.16 + .20 * lom + np.clip(det * 2.6, -.12, .45)) + .05 * s(den / 2) * (lom - .5)
mar = .10 * (1 - s(fue / 1.5))
alt = np.where(m > 0, alt, mar)
alt = cv2.GaussianBlur(np.clip(alt, 0, 1), (0, 0), 2.2)
cv2.imwrite(os.path.join(A, "mapas/tuercespina_relieve.png"), (alt * 255).round().astype("uint8"))
np.save(os.path.join(A, "mapas/tuercespina_relieve.npy"), alt.astype("float32"))
v = im.copy()
c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
cv2.drawContours(v, c, -1, (0, 0, 255), 2)
cv2.imwrite(os.path.join(A, "previews/relieve_tuercespina.jpg"), np.concatenate([cv2.resize(v, (1024, 683)), cv2.resize(cv2.cvtColor((alt * 255).astype("uint8"), cv2.COLOR_GRAY2BGR), (1024, 683))], 1))
print("tierra", round(float(m.mean()), 3), "alt max", round(float(alt.max()), 2))
