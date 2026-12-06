# -*- coding: utf-8 -*-
"""Papeles y losas de fer_1 (Feralas), tue_1 (Baldios -> Trinquete -> Bahia del Botin) y cuna_1 (Cuna del Invierno), 6-dic-2026.
  python atlas/papel/armar_oro.py     → papel/{oeste_kalimdor,mundo_sur,cuna_norte}_{papel,base,base_orla,losas}.jpg
                                        + zonas (feralas, baldios, tuercespina, cuna_invierno) MEZCLADAS en zonas.json / zonas_m.json
                                        + rects_zona_m.json (feralas, baldios, tuercespina, cuna_invierno = rects de Wowhead)
Mismo método que armar_sur.py / armar_ung.py (papel.py y losas.py de Bandas, sin tocarlos). Los mapas M van con el rect de Wowhead
(ruta_forever/_coords_check.py), sin correlación."""
import json, os, shutil, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armar_sur as S

AQ, V = S.AQ, S.V
RECTS = json.load(open(os.path.join(V, "mapas", "_rects.json"), encoding="utf-8"))
S.RECTS = RECTS
P = S.modulo("papel_bandas", os.path.join(S.B, "papel.py"))
P.AQ, P.RECTS = AQ, RECTS
aj = json.load(open(os.path.join(AQ, "_ajuste.json")))
pin = P.limpias(aj)
PAPELES = ("oeste_kalimdor", "mundo_sur", "cuna_norte")
if "--sin-papel" not in sys.argv:
    for R in PAPELES:
        P.papel(R, 4096, aj, pin)
        P.base(R)
        P.papel(R, 4096, aj, pin, orla=P.ORLA)

# contornos (semillas en el lienzo, lejos de rótulos)
P.PINS = {"fer": [14496, 20880], "bal": [19500, 18500], "tue": [38300, 27100], "cun": [20287, 10028]}
P.ZONAS = {"kalimdor": {"feralas": "fer", "baldios": "bal", "cuna_invierno": "cun"}, "reinos_este": {"tuercespina": "tue"}}
zj = os.path.join(AQ, "zonas.json")
viejo = json.load(open(zj, encoding="utf-8")) if os.path.exists(zj) else {}
nuevo = P.zonas(aj)                                    # sobreescribe zonas.json
viejo.update(nuevo)
json.dump(viejo, open(zj, "w", encoding="utf-8"), indent=0)

MM = {"feralas": (357, "feralas.jpg", [[11160, 18656], [17832, 23104]]),
      "baldios": (17, "baldios.jpg", [[13866, 14836], [23594, 21322]]),
      "tuercespina": (33, "tuercespina.jpg", [[35244, 25058], [41370, 29142]]),
      "cuna_invierno": (618, "cuna_invierno.jpg", [[16688, 8192], [23504, 12736]])}
mj = os.path.join(AQ, "zonas_m.json")
zm = json.load(open(mj, encoding="utf-8")) if os.path.exists(mj) else {}
for z, (_, _, rect) in MM.items():
    pol = nuevo[z]["lienzo"]
    zm[z] = dict(pintura=nuevo[z]["pintura"], lienzo=S.recortar_a_m(pol, rect))
json.dump(zm, open(mj, "w", encoding="utf-8"), indent=0)

L = S.modulo("losas_bandas", os.path.join(S.B, "losas.py"))
L.AQ, L.OUT, L.MAP, L.RECTS = AQ, AQ, os.path.join(V, "mapas"), RECTS
L.MM = MM
L.VECINAS, L.PROPIO = {}, {}
rz = json.load(open(os.path.join(AQ, "rects_zona_m.json"), encoding="utf-8"))
for R in PAPELES:
    shutil.copy2(os.path.join(AQ, f"{R}_papel.jpg"), os.path.join(V, "mapas", f"{R}.jpg"))
    pols = {z: np.array(zm[z]["lienzo"], np.float64) for z in MM}
    usado, _, tam = L.armar(R, pols)
    rz["losas"][R] = dict(archivo=f"atlas/papel/{R}_losas.jpg", tam=list(tam), zonas=usado)
for z, (a, f, rect) in MM.items():
    rz["zonas"][z] = dict(rect=rect, score=None, mapa=f"mapas/{f}", fuente="Wowhead (zona)")
json.dump(rz, open(os.path.join(AQ, "rects_zona_m.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("listo")
