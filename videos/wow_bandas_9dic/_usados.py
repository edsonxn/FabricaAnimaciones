# -*- coding: utf-8 -*-
"""Índice de tramos de YouTube ya usados en OTROS videos (fuentes.json y busquedas.json de videos/*) → _usados_otros.json
({id: [[archivo, desde], ...]}). Regla «no reciclar escenas»: nada a < 15 s de un tramo usado en otro video (2-dic-2026)."""
import glob, json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
U = {}
def add(i, f, d):
    if i and re.fullmatch(r"[\w-]{11}", i):
        U.setdefault(i, []).append([f, float(d or 0)])
def walk(o, f):
    if isinstance(o, dict):
        u = o.get("url") or o.get("video") or ""
        if isinstance(u, str) and u:
            m = re.search(r"(?:v=|youtu\.be/)([\w-]{11})", u)
            add(m.group(1) if m else u, f, o.get("desde", 0))
        for v in o.values():
            walk(v, f)
    elif isinstance(o, list):
        for v in o:
            walk(v, f)
for f in glob.glob("../*/fuentes.json") + glob.glob("../*/busquedas.json"):
    if "wow_bandas_9dic" in f:
        continue
    try:
        walk(json.load(open(f, encoding="utf-8")), os.path.relpath(f, ".."))
    except Exception as e:
        print("X", f, e)
json.dump(U, open("_usados_otros.json", "w", encoding="utf-8"))
print(len(U), "ids usados en otros videos")
