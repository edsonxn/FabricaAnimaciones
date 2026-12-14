# -*- coding: utf-8 -*-
"""Arma una CIUDAD del juego en su sitio real → un .glb para el Kit Atlas (13-dic-2026, estilo_atlas3d §8.17).
Lee las referencias que sacó esm.py, se queda con lo que pide el filtro, saca .nif + texturas (modelo.preparar) y la arma en
Blender (ciudad_blender.py). Coordenadas del juego menos `centro` (queda escrito en <salida>.json para colocarla en el mapa).

  python -I -X utf8 nucleo/atlas3d/bethesda/ciudad.py tes <refs.json> <nombre> --centro x y z [--incluye a,b] [--quita c,d]
         [--caja x0 y0 x1 y1]
"""
import json
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import modelo as MO  # noqa: E402


def opt(a, k, n=1, por=None):
    if k not in a:
        return por
    i = a.index(k)
    return a[i + 1] if n == 1 else a[i + 1:i + 1 + n]


def main(a):
    juego, nombre = a[0], a[2]
    refs = []
    for r in a[1].split(","):
        refs += json.load(open(r, encoding="utf-8"))["refs"]
    inc = (opt(a, "--incluye") or "").split(",")
    quita = [q for q in (opt(a, "--quita") or "").split(",") if q]
    caja = [float(v) for v in opt(a, "--caja", 4)] if "--caja" in a else None
    centro = [float(v) for v in opt(a, "--centro", 3)]
    fuera = [float(v) for v in opt(a, "--fuera", 4)] if "--fuera" in a else None      # caja que se QUITA (la ciudad ya hecha)
    sel = [r for r in refs if any(i in r[0] for i in inc) and not any(q in r[0] for q in quita)
           and (not caja or (caja[0] <= r[1] <= caja[2] and caja[1] <= r[2] <= caja[3]))
           and not (fuera and fuera[0] <= r[1] <= fuera[2] and fuera[1] <= r[2] <= fuera[3])]
    unicos = sorted({r[0] for r in sel})
    print(len(sel), "referencias ·", len(unicos), "modelos únicos", flush=True)
    rutas, faltan = MO.preparar(juego, unicos, estricto=False)
    if faltan:
        print(len(faltan), "sin sacar (otros .bsa o texturas):", *faltan[:12], sep="\n  ")
    crudo = os.path.join(MO.KIT, "bethesda_crudo", juego)
    salida = os.path.join(MO.KIT, MO.JUEGOS[juego]["carpeta"], nombre + ".glb")
    plan = dict(salida=salida, centro=centro, tope_textura=int(opt(a, "--tope", por=512)),
                refs=[[os.path.join(crudo, *r[0].split("/")), *r[1:]] for r in sel])
    pp = os.path.join(crudo, f"_plan_{nombre}.json")
    json.dump(plan, open(pp, "w", encoding="utf-8"))
    r = subprocess.run([MO.BLENDER, "-b", "--factory-startup", "--python", os.path.join(AQUI, "ciudad_blender.py"), "--",
                        MO.PYNIFLY, pp], capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("\n".join(l for l in r.stdout.splitlines() if l.startswith(("REFS", "GLB", "FALLA", "Traceback"))))
    if r.returncode or not os.path.exists(salida):
        print(r.stdout[-2500:], r.stderr[-2500:])
        raise SystemExit(1)
    xs, ys, zs = [s[1] for s in sel], [s[2] for s in sel], [s[3] for s in sel]
    json.dump(dict(centro=centro, n=len(sel), bbox=[min(xs), min(ys), min(zs), max(xs), max(ys), max(zs)]),
              open(salida[:-4] + ".json", "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1:])
