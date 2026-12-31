# -*- coding: utf-8 -*-
"""Ajolote: cuadros a 1080p con luz real, uno por plano (dos o tres si dura), para comprobar manos y objetos (Tlacuache, 27-dic: en la tira de 400 px no se ve que un pan flota).
Dentro de turno.py: python ajo_grande.py cocina ropero → previews/_ajo/grande/<escena>/  ·  --lista solo dice cuántos"""
import json, os, shutil, subprocess, sys
sys.stdout.reconfigure(encoding="utf8"); A = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(A))
def tiempos(n):
    T = json.load(open(f"{A}/toma/{n}.json", encoding="utf8")); de, a = T["de"], T["a"]; c = sorted({max(p["de"], de) for q in T["capas"] if q["tipo"] == "planos" for p in q["lista"] if p["de"] < a} | {de}) + [a]; o = []
    for x, y in zip(c, c[1:]):
        d = y - x; k = [.5] if d < 1.4 else [.25, .8] if d < 3 else [.15, .5, .88]
        o += [round(round((x + d * q) * 30) / 30, 3) for q in k]
    return de, sorted(set(o))
for n in [q for q in sys.argv[1:] if q[0] != "-"]:
    de, t = tiempos(n); print(n, len(t), flush=True)
    if "--lista" in sys.argv: continue
    d = f"{A}/previews/_ajo/grande/{n}"; shutil.rmtree(d, ignore_errors=True)
    r = subprocess.run([sys.executable, "-X", "utf8", f"{R}/nucleo/atlas3d/render.py", f"{A}/toma/{n}.json", d, "--cuadros", *map(str, t)], cwd=R, capture_output=True, text=True, encoding="utf8", errors="replace"); print(n, r.returncode, (r.stdout or r.stderr)[-160:].replace("\n", " "), flush=True)
