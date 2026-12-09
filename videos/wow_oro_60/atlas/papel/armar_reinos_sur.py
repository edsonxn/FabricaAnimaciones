# -*- coding: utf-8 -*-
"""Papel reinos_sur + losa de las Estepas Ardientes para la toma est_1 (8-dic-2026).
  python atlas/papel/armar_reinos_sur.py
Copia TAL CUAL el papel y las losas de wow_bandas_9dic (rect [[35600, 19950], [42000, 23550]], mapa M de las Estepas = zamimg 46,
rect de Forever [[37632, 21086], [40444, 22960]]) y mezcla la zona «estepas» en zonas.json / zonas_m.json / rects_zona_m.json.
El papel es el mapa; la composición de la toma es nueva (§R51)."""
import json, os, shutil
AQ = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(os.path.dirname(AQ))
B9 = os.path.join(os.path.dirname(V), "wow_bandas_9dic")
BP = os.path.join(B9, "atlas", "papel")
R = "reinos_sur"
for s in ("papel", "base", "base_orla", "losas"):
    shutil.copy2(os.path.join(BP, f"{R}_{s}.jpg"), os.path.join(AQ, f"{R}_{s}.jpg"))
for f in ("estepas.jpg", "estepas_4k.jpg", "crestagrana.jpg"):
    d = os.path.join(V, "mapas", f)
    if not os.path.exists(d):
        shutil.copy2(os.path.join(B9, "mapas", f), d)
shutil.copy2(os.path.join(AQ, f"{R}_papel.jpg"), os.path.join(V, "mapas", f"{R}.jpg"))
rj = os.path.join(V, "mapas", "_rects.json")
RE = json.load(open(rj, encoding="utf-8"))
RB = json.load(open(os.path.join(B9, "mapas", "_rects.json"), encoding="utf-8"))
RE[R] = dict(RB[R]); RE[R]["nota"] = "sur de los Reinos del Este (Elwynn, Crestagrana, Estepas Ardientes, Garganta), copiado de wow_bandas_9dic (toma est_1, 8-dic)"
json.dump(RE, open(rj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
zb = json.load(open(os.path.join(BP, "zonas_m.json"), encoding="utf-8"))
for nom in ("zonas.json", "zonas_m.json"):
    p = os.path.join(AQ, nom)
    z = json.load(open(p, encoding="utf-8"))
    for k in ("estepas", "crestagrana", "garganta"):
        z[k] = dict(pintura=zb[k]["pintura"], lienzo=zb[k]["lienzo"])
    json.dump(z, open(p, "w", encoding="utf-8"), indent=0)
rp = os.path.join(AQ, "rects_zona_m.json")
rz = json.load(open(rp, encoding="utf-8"))
rb = json.load(open(os.path.join(BP, "rects_zona_m.json"), encoding="utf-8"))
rz["losas"][R] = rb["losas"][R]
for k in ("estepas", "crestagrana", "garganta"):
    rz["zonas"][k] = rb["zonas"][k]
json.dump(rz, open(rp, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("listo")
