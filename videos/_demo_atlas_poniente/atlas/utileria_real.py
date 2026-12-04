# -*- coding: utf-8 -*-
"""Dónde está DE VERDAD cada molino, granja, granero, espantapájaros, torre… de Poniente (3-dic-2026): lee los
`adt_X_Y_ModelPlacementInformation.csv` que deja wow.export (pestaña Maps → Export OBJ) y los pasa a coordenadas de
zona (0-100, como Wowhead) y a u,v de los rects de atlas/tomas.py. Así las minis del mapa M van donde están en el
juego («NO MENTIR EN PANTALLA», U16) y no donde caen bonito.
Conversión (comprobada con el molino solitario de los acantilados: CSV → 40,7; 17,6 vs. 40,6; 17,1 de la jarra del
tesoro): X_juego = 17066,666 − PositionZ ; Y_juego = 17066,666 − PositionX ; Poniente = [Y 3016,67 → −483,33] ×
[X −9400 → −11733,33] (mapa M de la zona, 3500 × 2333 yardas).

  python videos/_demo_atlas_poniente/atlas/utileria_real.py   → atlas/_utileria_real.json + resumen
"""
import csv
import glob
import json
import os
import re

AQ = os.path.dirname(os.path.abspath(__file__))
CARP = r"E:\FabricaAnimaciones\wowexport\maps\azeroth"
CASILLAS = ["28_52", "29_50", "29_51", "29_52", "30_50", "30_51", "30_52"]
CLAVES = {          # nombre del archivo del modelo → clase
    "westfallwindmill": "molino", "westfallscarecrow": "espantapajaros", "westfall_human_farm": "granja",
    "moonbrook_human_farm": "granja_arroyo", "westfall_barn": "granero", "westfall_humantwostory": "casa",
    "westfall_stable": "establo", "westfall_lumbermill": "aserradero", "guardtower": "torre_guardia",
    "westfall_tower": "torre", "sentinel": "torre", "moonbrook": "arroyo", "westfallhaystack": "pajar",
    "westfallwagon": "carreta", "deadcow": "vaca_muerta", "westfallruins": "ruinas", "tombstone": "lapida",
    "lighthouse": "faro", "deadmine": "minas", "mineentrance": "boca_mina", "mine": "mina", "defias": "defias",
}


def zona(px, pz):
    X = 17066.666 - pz
    Y = 17066.666 - px
    return round((3016.67 - Y) / 3500 * 100, 2), round((-9400 - X) / 2333.33 * 100, 2)


def main():
    out, vistos = [], set()
    for c in CASILLAS:
        f = os.path.join(CARP, f"adt_{c}_ModelPlacementInformation.csv")
        if not os.path.exists(f):
            print("falta", c)
            continue
        for r in csv.DictReader(open(f, encoding="utf-8", errors="replace"), delimiter=";"):
            nombre = os.path.basename(r["ModelFile"].replace("\\", "/"))[:-4].lower()
            clase = next((v for k, v in CLAVES.items() if k in nombre), None)
            if not clase:
                continue
            zx, zy = zona(float(r["PositionX"]), float(r["PositionZ"]))
            k = (nombre, round(zx, 1), round(zy, 1))
            if k in vistos:                     # la misma pieza aparece en las casillas vecinas
                continue
            vistos.add(k)
            out.append(dict(clase=clase, modelo=nombre, casilla=c, zona=[zx, zy], alto=round(float(r["PositionY"]), 1),
                            giro=round(float(r["RotationY"]), 1), escala=float(r["ScaleFactor"] or 1), tipo=r["Type"]))
    out.sort(key=lambda d: (d["clase"], d["zona"]))
    json.dump(out, open(os.path.join(AQ, "_utileria_real.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    for cl in sorted({d["clase"] for d in out}):
        xs = [d for d in out if d["clase"] == cl]
        print(f"{cl:15s} {len(xs):3d}  " + "  ".join(f"{d['zona'][0]:.1f},{d['zona'][1]:.1f}" for d in xs[:12]))


if __name__ == "__main__":
    main()
