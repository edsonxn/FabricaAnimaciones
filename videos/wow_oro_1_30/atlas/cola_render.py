# -*- coding: utf-8 -*-
"""Renderiza en orden de video las tomas apuntadas en render/aprobadas.txt (una por renglón, SOLO con ✔ del revisor) que aún no tengan mp4.
   python cola_render.py aprobar T…  → congela el JSON en render/ y las apunta (sin GPU) · python cola_render.py  → renderiza (dentro de turno.py); relee la lista tras cada toma"""
import json, os, shutil, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(A, "render"); os.makedirs(D, exist_ok=True); L = os.path.join(D, os.environ.get("LISTA", "aprobadas") + ".txt")      # LISTA=aprobadas_2 → segundo turno
ORDEN = "G1 P15A P15B P15C P14A P14B P14C P13A P13B P13C P12A P12B P12C P11A P11B P11D P10A P10C P9A P9B P8A P8B P7A P7B".split()
lee = lambda: [x.strip() for x in open(L, encoding="utf-8") if x.strip()] if os.path.exists(L) else []
if sys.argv[1:2] == ["aprobar"]:
    ya = lee()
    for T in sys.argv[2:]:
        assert T in ORDEN, T
        shutil.copy(os.path.join(A, "tomas", T + ".json"), os.path.join(D, T + ".json"))
        if T not in ya: ya.append(T)
    open(L, "w", encoding="utf-8").write("\n".join(sorted(ya, key=ORDEN.index)) + "\n"); print("aprobadas:", *sorted(ya, key=ORDEN.index)); sys.exit()
hechas = set()
while True:
    q = [T for T in sorted(lee(), key=ORDEN.index) if T not in hechas and not os.path.exists(os.path.join(D, T + ".mp4"))]
    if not q: break
    hechas.add(q[0]); subprocess.run([sys.executable, os.path.join(A, "render_toma.py"), q[0]])
print("cola: listo", *sorted(hechas, key=ORDEN.index))
