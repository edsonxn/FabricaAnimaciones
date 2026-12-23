# -*- coding: utf-8 -*-
"""REGLA DE ORO N.º 1 del Kit Atlas (8-dic-2026; RGC §R58, estilo_atlas3d U19): cada frase, una animación NUEVA, y ningún
efecto o animación se recicla en el MISMO video.

    python nucleo/atlas3d/repetidos.py videos/<v> [--max-hueco 6] [--detalle]

Lee todas las tomas del video (atlas/tomas/*.json, con su ventana global de _lista.json) y:
  · ERROR  firma repetida: el mismo efecto usado en dos momentos distintos del video.
      - acentos (sello, nova, luz, luces, fuego, nieve, huellas, huevos, zarpas, brasa, cueva…): firma = tipo
        (un sello rúnico es el mismo efecto aunque cambie de color); varias capas del mismo tipo que entran a la vez
        (≤ 1,5 s) cuentan como UN uso (un evento en tres puntos).
      - modelo / lámina / ícono / recortable: firma = tipo + asset (archivo) → el candelabro en 4 campamentos = reciclaje.
      - una capa con "vuelve": "<razón>" queda exenta (el MISMO ser u objeto que la voz vuelve a nombrar).
      - letrero: firma = estilo + entrada (placa/rebote, pergamino/desenrolla, mision/escribe…; enmienda 8-dic: «lo mismo
        aplica a la forma de presentar los textos y tarjetas»). Los letreros de UNA toma con la misma firma son una familia
        (un uso); la misma pareja en otra toma = reciclaje.
  · ERROR  recorrido de cámara repetido: dos tomas con la misma secuencia de movimientos (acerca, aleja, gira, inclina,
    paneo…; consecutivos iguales se funden). Enmienda 8-dic: «en el video NO se repite NADA, tampoco el recorrido de cámara».
  · AVISO  hueco > --max-hueco s sin que entre nada nuevo sobre el mapa (letreros y gramática sí cuentan como cambio).
Gramática exenta de la firma (se repite de diseño, con contenido nuevo): mapa, losa, polvo, niebla, ambiente,
ruta, flecha, bandera, diorama (su forma la vigila chequeo.py, U7).
"""
import glob
import json
import os
import sys
from collections import defaultdict

GRAMATICA = {"mapa", "losa", "polvo", "niebla", "ambiente", "ruta", "flecha", "bandera", "diorama",
             "estadio_nfl", "jugadores_nfl", "holo_nfl",   # Kit NFL (§13): el escenario y el reparto son la base de cada jugada
             # Kit de arenas (§15, 22-dic-2026): mismo código visual en todas las jugadas para que lo lea quien nunca jugó (pedido de
             # Edson); `vision`, `hielo` y `hechizo` siguen contando como animación
             "foco_jugador", "senal", "flecha_ataque", "regla", "rotulo"}
CON_ASSET = ("gltf", "imagen", "icono", "textura")


def _asset(c):
    for k in CON_ASSET:
        v = c.get(k)
        if isinstance(v, str) and v:
            return os.path.basename(v)
    return None


ENTRADA = {"placa": "rebote", "pergamino": "desenrolla", "mision": "escribe", "piedra": "sube", "runa": "runas",
           "cinta": "gira", "cartel": "clavo", "tinta": "barrido", "oro": "zoom", "planta": "sube"}     # = ENTRADA_LETRERO de atlas.js


def firma(c):
    t = c.get("tipo")
    if t in GRAMATICA:
        return None
    if t == "letrero":
        e = c.get("estilo") if c.get("estilo") in ENTRADA else "placa"
        return f"letrero:{e}/{c.get('entrada') or ENTRADA[e]}"
    a = _asset(c)
    return f"{t}:{a}" if a else t


def recorrido(cam):
    """secuencia de movimientos de la cámara de una toma: acerca/aleja/gira+/gira-/inclina+/inclina-/paneo (fundidos)."""
    if not isinstance(cam, list) or len(cam) < 2:
        return ()
    out = []
    for a, b in zip(cam, cam[1:]):
        dd = (b.get("dist", 0) - a.get("dist", 0)) / max(a.get("dist", 1), 1)
        dg = b.get("giro", 0) - a.get("giro", 0)
        di = b.get("incl", 0) - a.get("incl", 0)
        dp = ((b.get("u", 0) - a.get("u", 0)) ** 2 + (b.get("v", 0) - a.get("v", 0)) ** 2) ** .5
        cand = [(abs(dd) / .18, "acerca" if dd < 0 else "aleja"), (abs(dg) / 10, "gira+" if dg > 0 else "gira-"),
                (abs(di) / 8, "inclina+" if di > 0 else "inclina-"), (dp / .06, "paneo")]
        k, m = max(cand)
        m = m if k >= 1 else "quieto"
        if not out or out[-1] != m:
            out.append(m)
    return tuple(x for x in out if x != "quieto") or ("quieto",)


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(2)
    vdir = args[0]
    maxh = float(args[args.index("--max-hueco") + 1]) if "--max-hueco" in args else 6.0
    detalle = "--detalle" in args
    tdir = os.path.join(vdir, "atlas", "tomas")
    lista = json.load(open(os.path.join(tdir, "_lista.json"), encoding="utf-8"))
    usos = defaultdict(list)        # firma -> [(t_global, toma)]
    huecos = []
    recorridos = defaultdict(list)  # secuencia de cámara -> [tomas]
    for nom, (g0, g1) in sorted(lista.items(), key=lambda kv: kv[1][0]):
        f = os.path.join(tdir, nom + ".json")
        if not os.path.exists(f):
            continue
        d = json.load(open(f, encoding="utf-8"))
        rc = recorrido(d.get("camara"))
        if len(rc) >= 2:
            recorridos[rc].append(nom)
        entradas = []
        for c in d.get("capas", []):
            t0 = c.get("t0")
            if not isinstance(t0, (int, float)):
                continue
            entradas.append(t0)
            fi = firma(c)
            if fi and not c.get("vuelve"):
                usos[fi].append((round(g0 + t0, 2), nom))
        ts = sorted(set([0.0] + [t for t in entradas if 0 <= t <= g1 - g0] + [g1 - g0]))
        for a, b in zip(ts, ts[1:]):
            if b - a > maxh:
                huecos.append((nom, round(g0 + a, 1), round(g0 + b, 1), round(b - a, 1)))
    errores = 0
    for fi, L in sorted(usos.items(), key=lambda kv: -len(kv[1])):
        L.sort()
        eventos = []
        for t, nom in L:                       # agrupa las que entran juntas (≤ 1,5 s): un evento en varios puntos
            if eventos and eventos[-1][1] == nom and (t - eventos[-1][0] <= 1.5 or fi.startswith("letrero:")):
                continue
            eventos.append((t, nom))
        if len(eventos) > 1:
            errores += len(eventos) - 1
            tomas = sorted({n for _, n in eventos})
            linea = f"ERROR firma repetida {fi!r}: {len(eventos)} usos en {', '.join(tomas)}"
            if detalle:
                linea += "  @ " + " ".join(f"{t:.1f}" for t, _ in eventos)
            print(linea)
    for rc, tomas in recorridos.items():
        if len(tomas) > 1:
            errores += len(tomas) - 1
            print(f"ERROR recorrido de cámara repetido {' → '.join(rc)}: {', '.join(tomas)}")
    for nom, a, b, d in huecos:
        print(f"AVISO {nom}: {d:.1f} s sin evento nuevo ({a:.1f}-{b:.1f} s del video)")
    print(f"-- {errores} reciclajes (ERROR) y {len(huecos)} huecos > {maxh:g} s (AVISO) · regla RGC §R58 / U19")
    sys.exit(1 if errores else 0)


if __name__ == "__main__":
    main()
