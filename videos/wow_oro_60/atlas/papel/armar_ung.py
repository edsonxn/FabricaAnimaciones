# -*- coding: utf-8 -*-
"""Añade UN'GORO (mapa M mapas/ungoro.jpg = zamimg, 1024x683) a las losas del sur de Kalimdor (sil_3/ung_1, 5-dic-2026).
  python atlas/papel/armar_ung.py   → zonas.json (+ungoro), zonas_m.json, rects_zona_m.json, sur_kalimdor_losas.jpg (silithus + ungoro)
El contorno sale de la pintura (semilla en el centro del cráter); el registro del mapa M: la mancha VERDE del cráter se
busca dentro del contorno por correlación (como armar_sur.registrar, que usa el llano de Silithus). Sin rect de Wowhead guardado."""
import json, os, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armar_sur as S

AQ, V = S.AQ, S.V
rz = json.load(open(os.path.join(AQ, "rects_zona_m.json"), encoding="utf-8"))
rect_s = rz["zonas"]["silithus"]["rect"]
P = S.modulo("papel_bandas", os.path.join(S.B, "papel.py"))
P.AQ, P.RECTS = AQ, S.RECTS
P.PINT = {"kalimdor": P.PINT["kalimdor"]}
aj = json.load(open(os.path.join(AQ, "_ajuste.json")))
P.PINS = {"sil": S.SEM, "ung": [17640, 23525]}
P.ZONAS = {"kalimdor": {"silithus": "sil", "ungoro": "ung"}}
zs = P.zonas(aj)
polu = zs["ungoro"]["lienzo"]

# registro: mancha verde (cráter) del mapa M contra el contorno pintado
E = 8.0
pol = np.array(polu); X0, Y0 = pol.min(0) - 2500; X1, Y1 = pol.max(0) + 2500
W, H = int((X1 - X0) / E), int((Y1 - Y0) / E)
Mk = np.zeros((H, W), np.uint8); cv2.fillPoly(Mk, [np.round((pol - [X0, Y0]) / E).astype(np.int32)], 1)
Mi = Mk.astype(np.float32) * 2 - 1
src = cv2.imread(os.path.join(V, "mapas", "ungoro.jpg"))
hsv = cv2.cvtColor(src, cv2.COLOR_BGR2HSV)
verde = ((hsv[..., 0] > 28) & (hsv[..., 0] < 55) & (hsv[..., 1] > 60)).astype(np.uint8)
verde = cv2.morphologyEx(verde, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
verde = cv2.morphologyEx(verde, cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(verde)
verde = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
verde = cv2.dilate(verde, np.ones((3, 3), np.uint8), iterations=14)             # hasta media cresta de montaña
T0 = verde.astype(np.float32) * 2 - 1
best = None
for w in np.arange(2800, 5600, 25):
    tw, th = int(round(w / E)), int(round(w / 1.5 / E))
    if th >= H or tw >= W: continue
    r = cv2.matchTemplate(Mi, cv2.resize(T0, (tw, th), interpolation=cv2.INTER_AREA), cv2.TM_CCOEFF_NORMED)
    _, v, _, loc = cv2.minMaxLoc(r)
    if best is None or v > best[0]: best = (v, w, loc)
v, w, (lx, ly) = best
x0, y0 = X0 + lx * E, Y0 + ly * E
rect_u = [[round(x0), round(y0)], [round(x0 + w), round(y0 + w / 1.5)]]
print("registro Un'Goro: score %.3f rect %s" % (v, rect_u))
polm_u = S.recortar_a_m(polu, rect_u)
polm_s = json.load(open(os.path.join(AQ, "zonas_m.json"), encoding="utf-8"))["silithus"]["lienzo"]
json.dump({"_nota": "contornos recortados a su mapa M", "silithus": dict(pintura="kalimdor", lienzo=polm_s),
           "ungoro": dict(pintura="kalimdor", lienzo=polm_u)}, open(os.path.join(AQ, "zonas_m.json"), "w", encoding="utf-8"), indent=0)

L = S.modulo("losas_bandas", os.path.join(S.B, "losas.py"))
L.AQ, L.OUT, L.MAP, L.RECTS = AQ, AQ, os.path.join(V, "mapas"), S.RECTS
L.MM = {"silithus": (1377, "silithus.jpg", rect_s), "ungoro": (490, "ungoro.jpg", rect_u)}
L.VECINAS, L.PROPIO = {}, {}
usado, zz, tam = L.armar(S.R, {"silithus": np.array(polm_s, np.float64), "ungoro": np.array(polm_u, np.float64)})
rz["zonas"]["ungoro"] = dict(rect=rect_u, score=round(float(v), 3), mapa="mapas/ungoro.jpg")
rz["losas"][S.R]["zonas"] = usado
json.dump(rz, open(os.path.join(AQ, "rects_zona_m.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("listo", usado)
