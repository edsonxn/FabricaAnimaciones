# -*- coding: utf-8 -*-
"""Losa de la Peste del Oeste sobre el papel peste_norte (toma oeste_1), 8-dic-2026.
  python atlas/papel/armar_peste_oeste.py [--out DIR]  → <DIR>/peste_norte_losas.jpg con peste_este + peste_oeste
                                                        + zona peste_oeste en zonas.json / zonas_m.json / rects_zona_m.json
- Mapa M = el de Bandas (wow_bandas_9dic/mapas/peste_oeste.jpg), rect de Forever [[36976, 11104], [41104, 13856]].
- Contorno = el de zonas_m.json de Bandas (k8_peste: el de zonas.json rellenaba Alterac)."""
import json, os, shutil, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armar_sur as S

AQ, V = S.AQ, S.V
R = "peste_norte"
B9 = os.path.join(os.path.dirname(V), "wow_bandas_9dic")
RECT_O = [[36976, 11104], [41104, 13856]]
RECT_E = [[39349, 10627], [43219, 13207]]
fm = os.path.join(V, "mapas", "peste_oeste.jpg")
if not os.path.exists(fm):
    shutil.copy2(os.path.join(B9, "mapas", "peste_oeste.jpg"), fm)
zb = json.load(open(os.path.join(B9, "atlas", "papel", "zonas_m.json"), encoding="utf-8"))["peste_oeste"]
for nom in ("zonas.json", "zonas_m.json"):
    p = os.path.join(AQ, nom)
    z = json.load(open(p, encoding="utf-8"))
    z["peste_oeste"] = dict(pintura=zb["pintura"], lienzo=zb["lienzo"])
    json.dump(z, open(p, "w", encoding="utf-8"), indent=0)
RECTS = json.load(open(os.path.join(V, "mapas", "_rects.json"), encoding="utf-8"))
zm = json.load(open(os.path.join(AQ, "zonas_m.json"), encoding="utf-8"))
L = S.modulo("losas_bandas", os.path.join(S.B, "losas.py"))
OUT = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else AQ
L.AQ, L.OUT, L.MAP, L.RECTS = AQ, OUT, os.path.join(V, "mapas"), RECTS
L.MM = {"peste_este": (139, "peste_este.jpg", RECT_E), "peste_oeste": (28, "peste_oeste.jpg", RECT_O)}
L.VECINAS, L.PROPIO = {}, {}
usado, _, tam = L.armar(R, {z: np.array(zm[z]["lienzo"], np.float64) for z in ("peste_este", "peste_oeste")})
rp = os.path.join(AQ, "rects_zona_m.json")
rz = json.load(open(rp, encoding="utf-8"))
rz["losas"][R] = dict(archivo=f"atlas/papel/{R}_losas.jpg", tam=list(tam), zonas=usado)
rz["zonas"]["peste_oeste"] = dict(rect=RECT_O, score=None, mapa="mapas/peste_oeste.jpg",
                                  fuente="mapa y rect de wow_bandas_9dic (places kind=zone de wowhead forever)")
json.dump(rz, open(rp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("listo")
