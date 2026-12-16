# -*- coding: utf-8 -*-
"""Papel Pip-Boy del Mojave para fo_nv_enemigos (10-dic-2026; copia de videos/fo_mojave_despues/mapas/pipboy.py del 3-dic; receta de videos/_atlas_yermo/mapas/pipboy.py, docs/estilo_atlas3d.md §9).
El mapa ORIGINAL del mundo de New Vegas («Wasteland nv 1024 no map.png» del mapa interactivo de la wiki, a 2048 px en
mojave_original.png, copiado de videos/fo_enemigos_ocultos/mapas/mojave.png) es gris con su rejilla y sus escuadras: el
Pip-Boy lo muestra teñido. Aquí:
  mojave_6k.jpg   = ×4 Real-ESRGAN (nucleo/atlas3d/reescalar.py, --lado 6144)
  mojave_pip.jpg  = teñido con la rampa de fósforo de mg_fo (verde del canal; sin repintar nada: sigue siendo el original)
  lugares.json    = marcadores del mapa interactivo de la wiki (Map:FNV World Map, px/1024 → u,v), _marcadores_wiki.json
    python videos/fo_nv_enemigos/mapas/pipboy.py
"""
import json
import os

import cv2
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
FONDO = np.array([6, 28, 10], np.float32)
VERDE = np.array([40, 255, 70], np.float32)
BRILLO = np.array([200, 255, 205], np.float32)


def rampa(g):
    L = np.clip((g - .03) / .92, 0, 1) ** 1.05
    c = FONDO[None, None] * (1 - L[..., None]) + VERDE[None, None] * L[..., None]
    k = np.clip((L - .82) / .18, 0, 1)[..., None]
    return c * (1 - k * .6) + BRILLO[None, None] * k * .6


if __name__ == "__main__":
    im = cv2.imread(os.path.join(AQUI, "mojave_6k.jpg"), cv2.IMREAD_COLOR)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    g = np.clip((g - .02) / .9, 0, 1) ** .85                     # el mapa de NV es más oscuro que el de FO3: se abre un poco
    out = rampa(g)[..., ::-1]
    cv2.imwrite(os.path.join(AQUI, "mojave_pip.jpg"), np.clip(out, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
    m = json.load(open(os.path.join(AQUI, "_marcadores_wiki.json"), encoding="utf-8"))["FNV World Map"]["markers"]
    lug = {}
    for mk in m:
        slug = "".join(c if c.isalnum() else "_" for c in mk["t"].lower()).strip("_")
        while "__" in slug:
            slug = slug.replace("__", "_")
        lug[slug] = dict(t=mk["t"], uv=[round(mk["pos"][0] / 1024, 4), round(mk["pos"][1] / 1024, 4)], cat=mk["cat"])
    json.dump(lug, open(os.path.join(AQUI, "lugares.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    p = cv2.resize(cv2.imread(os.path.join(AQUI, "mojave_pip.jpg")), (640, 640), interpolation=cv2.INTER_AREA)
    for k, v in lug.items():
        if any(s in k for s in ("strip_north", "hoover", "goodsprings", "primm", "novac", "mccarran", "fortification", "nellis",
                                "hidden_valley", "nipton", "jacobstown", "freeside_s_north", "camp_golf", "mojave_outpost",
                                "legate", "bitter_springs", "boulder_city", "red_rock_canyon", "helios", "searchlight")):
            x, y = int(v["uv"][0] * 640), int(v["uv"][1] * 640)
            cv2.circle(p, (x, y), 4, (255, 255, 255), -1)
            cv2.putText(p, v["t"][:16], (x + 5, y - 3), cv2.FONT_HERSHEY_SIMPLEX, .3, (255, 255, 255), 1)
    cv2.imwrite(os.path.join(AQUI, "_ver_lugares.jpg"), p)
    print(len(lug), "lugares; mojave_pip.jpg", im.shape)
