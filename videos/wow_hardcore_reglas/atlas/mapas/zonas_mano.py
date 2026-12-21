# -*- coding: utf-8 -*-
"""Contornos A MANO (el relleno automático se escapaba) de las 8 zonas más mortales del Hardcore sobre
azeroth_mundo_4k.jpg, en px de la hoja 1600x1067 → zonas_mundo.json (u, v 0-1). Comprobados en _zonas_mano_hoja.jpg."""
import json, math, os
import cv2, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQ, "..", "..", "..", ".."))
HW, HH = 1600, 1067
def elipse(cx, cy, rx, ry, n=18):
    return [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]
Z = {  # nombre en pantalla (ES oficial) · muertes (guion) · polígono en px de la hoja
 "elwynn": ("Bosque de Elwynn", 127819, [(1135,650),(1175,640),(1215,650),(1222,690),(1180,702),(1140,692)]),
 "poniente": ("Páramos de Poniente", 110043, [(1092,700),(1125,695),(1140,720),(1130,760),(1105,765),(1090,735)]),
 "dun_morogh": ("Dun Morogh", 97608, [(1100,520),(1160,505),(1235,515),(1250,545),(1235,590),(1160,585),(1110,580),(1095,550)]),
 "baldios": ("Los Baldíos", 83434, [(375,425),(455,400),(462,540),(440,600),(420,680),(380,640),(375,560),(365,490)]),
 "durotar": ("Durotar", 78608, elipse(515, 440, 22, 60)),
 "costa_oscura": ("Costa Oscura", 77331, [(340,185),(390,150),(440,140),(445,158),(372,192),(360,250),(350,300),(305,352),(290,350),(320,290),(335,230)]),
 "teldrassil": ("Teldrassil", 68005, elipse(262, 158, 46, 36)),
 "argenteos": ("Bosque de Argénteos", 32947, [(1080,380),(1125,365),(1140,345),(1135,380),(1110,400),(1105,440),(1090,455),(1070,430),(1075,400)]),
}
IM = cv2.imread(os.path.join(RAIZ, "videos/_kit_atlas3d/mapas/mundo/azeroth_mundo_4k.jpg"))
hoja = cv2.resize(IM, (HW, HH)); out = {}
for z, (nom, n, P) in Z.items():
    a = np.array(P, np.float64); M = cv2.moments(a.astype(np.float32))
    cx, cy = M["m10"] / M["m00"], M["m01"] / M["m00"]
    out[z] = dict(nombre=nom, muertes=n, centro=[round(cx / HW, 4), round(cy / HH, 4)],
                  poligono=[[round(x / HW, 4), round(y / HH, 4)] for x, y in P])
    cv2.polylines(hoja, [a.astype(np.int32).reshape(-1, 1, 2)], True, (0, 0, 255), 2)
    cv2.putText(hoja, z, (int(cx) - 30, int(cy)), cv2.FONT_HERSHEY_SIMPLEX, .5, (0, 0, 0), 2)
json.dump(out, open(os.path.join(AQ, "zonas_mundo.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
cv2.imwrite(os.path.join(AQ, "_zonas_mano_hoja.jpg"), hoja)
print({z: d["centro"] for z, d in out.items()})
