# -*- coding: utf-8 -*-
"""Sonidos ORIGINALES de WoW para la segunda mitad (§R16) → audio/juego/<nombre>.ogg, con su FileDataID en _fuente.txt. Dentro de turno.py."""
import json, os, sys
A = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"); sys.path.insert(0, A + "/../../../nucleo/atlas3d/wowexport"); sys.stdout.reconfigure(encoding="utf-8")
import puente; from puente import js
D = os.path.normpath(A + "/../audio/juego").replace("\\", "/"); os.makedirs(D, exist_ok=True); L = json.load(open(A + "/sonidos.json", encoding="utf-8")); mal = []
puente.abrir(); puente.cargar()
try:
    for n, i in L.items():
        if os.path.exists(f"{D}/{n}.ogg"): continue
        try: js("const d=await require_core().view.casc.getFile(%d);await d.writeToFile(%s);return 1" % (i, json.dumps(f"{D}/{n}.ogg")), 60)
        except Exception as e: mal.append((n, repr(e)[:100]))
finally: puente.cerrar()
json.dump(L, open(D + "/_fuente.json", "w"), indent=0); print(len(os.listdir(D)) - 1, "de", len(L), mal)
