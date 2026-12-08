# -*- coding: utf-8 -*-
"""Papel y losa de peste_1 (Tierras de la Peste del Este), 8-dic-2026.
  python atlas/papel/armar_peste.py   → papel/peste_norte_{papel,base,base_orla,losas}.jpg
                                        + zona peste_este MEZCLADA en zonas.json / zonas_m.json / rects_zona_m.json
Mismo método que armar_oro.py (papel.py y losas.py de Bandas, sin tocarlos).
- Papel «peste_norte» = lienzo [[30000, 8500], [46000, 17500]] (16:9): mar entre continentes al oeste (costura de Kalimdor) y el
  norte de los Reinos del Este (Tirisfal, Peste del Oeste/Este, Tierras del Interior).
- Mapa M de la zona = zamimg classicplus eses 139 (mapas/peste_este.jpg, el pergamino de la tecla M con Zul'Mashar, Mano de Tyr…).
  Tiene el ENCUADRE DE CLASSIC (no el rect de Forever [[39542, 10792], [43672, 13544]] de wow_ruta_forever/_mapa_mundo.py).
  Rect de Classic en el lienzo DERIVADO: escala lienzo/yarda = 0,96 (medida en Cuna del Invierno 6816/7100 y Tanaris 6624/6900)
  × WorldMapArea de Classic (4031,25 × 2687,5 yd) = 3870 × 2580, anclado en Khaelyn (Classic 81,6, 59,2 = Forever 71,8, 49,5).
  Comprobado con Mano de Tyr (→ 83,4, 81,2; icono del mapa M ≈ 81, 83), Cruce de Corin (→ 61,9, 68,7; cruce ≈ 60,6, 67,5) y
  Bosque de la Plaga (→ 31,2, 37,8; rótulo ≈ 35, 36): APROXIMADO (±2 % de la zona)."""
import json, os, shutil, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armar_sur as S

AQ, V = S.AQ, S.V
R = "peste_norte"
RECT_PAPEL = [[30000, 8500], [46000, 17500]]
RECT_M = [[39349, 10627], [43219, 13207]]
rj = os.path.join(V, "mapas", "_rects.json")
RECTS = json.load(open(rj, encoding="utf-8"))
if R not in RECTS:
    RECTS[R] = dict(rect=RECT_PAPEL, zoom=6, tam=[4096, 2304],
                    nota="norte de los Reinos del Este en 16:9: mar al oeste, Peste del Oeste/Este, Tierras del Interior (toma peste_1, 8-dic)")
    json.dump(RECTS, open(rj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
fm = os.path.join(V, "mapas", "peste_este.jpg")
if not os.path.exists(fm):
    shutil.copy2(os.path.join(os.path.dirname(V), "wow_ruta_forever", "mapas", "peste_este.jpg"), fm)
S.RECTS = RECTS
P = S.modulo("papel_bandas", os.path.join(S.B, "papel.py"))
P.AQ, P.RECTS = AQ, RECTS
aj = json.load(open(os.path.join(AQ, "_ajuste.json")))
if "--sin-papel" not in sys.argv:
    pin = P.limpias(aj)
    P.papel(R, 4096, aj, pin)
    P.base(R)
    P.papel(R, 4096, aj, pin, orla=P.ORLA)

P.PINS = {"pes": [41500, 12000]}
P.ZONAS = {"reinos_este": {"peste_este": "pes"}}
zj = os.path.join(AQ, "zonas.json")
viejo = json.load(open(zj, encoding="utf-8"))
nuevo = P.zonas(aj)                                    # sobreescribe zonas.json → se mezcla
viejo.update(nuevo)
json.dump(viejo, open(zj, "w", encoding="utf-8"), indent=0)

MM = {"peste_este": (139, "peste_este.jpg", RECT_M)}
mj = os.path.join(AQ, "zonas_m.json")
zm = json.load(open(mj, encoding="utf-8"))
zm["peste_este"] = dict(pintura=nuevo["peste_este"]["pintura"], lienzo=S.recortar_a_m(nuevo["peste_este"]["lienzo"], RECT_M))
json.dump(zm, open(mj, "w", encoding="utf-8"), indent=0)

L = S.modulo("losas_bandas", os.path.join(S.B, "losas.py"))
L.AQ, L.OUT, L.MAP, L.RECTS = AQ, AQ, os.path.join(V, "mapas"), RECTS
L.MM = MM
L.VECINAS, L.PROPIO = {}, {}
rz = json.load(open(os.path.join(AQ, "rects_zona_m.json"), encoding="utf-8"))
shutil.copy2(os.path.join(AQ, f"{R}_papel.jpg"), os.path.join(V, "mapas", f"{R}.jpg"))
usado, _, tam = L.armar(R, {"peste_este": np.array(zm["peste_este"]["lienzo"], np.float64)})
rz["losas"][R] = dict(archivo=f"atlas/papel/{R}_losas.jpg", tam=list(tam), zonas=usado)
rz["zonas"]["peste_este"] = dict(rect=RECT_M, score=None, mapa="mapas/peste_este.jpg",
                                 fuente="zamimg 139 (encuadre Classic); rect derivado (ver cabecera de armar_peste.py)")
json.dump(rz, open(os.path.join(AQ, "rects_zona_m.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("listo")
