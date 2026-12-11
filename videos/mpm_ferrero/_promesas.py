# -*- coding: utf-8 -*-
"""Hoja de PROMESAS (§R33) de mpm_ferrero (10-dic-2026): por cada fila de promesas.md toma los segundos anotados en la
columna ✔ (p. ej. «✔ 108-126.6 s» → 108 y 126.6) y saca el cuadro REAL (clip + capa de efectos) en ese segundo.
Cuadro tomado de fo_nv_enemigos/_promesas.py (cuadro/rotulo/hojas). No reescribe promesas.md.
    python _promesas.py      (desde cualquier lado)  →  previews/promesas_NN.jpg (12 por hoja)"""
import glob
import json  # noqa: F401
import os
import re
import sys

import cv2
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
sys.path.insert(0, AQUI)

import secuencia_fx as SF  # noqa: E402

capa = SF.cargar()
S = capa.S
mmss = lambda t: f"{int(t // 60)}:{t % 60:04.1f}"


def _legible(r):
    if not os.path.exists(r):
        return False
    c = cv2.VideoCapture(r)
    ok = c.isOpened() and c.read()[0]
    c.release()
    return ok


def cuadro(t, mw=480, mh=270):
    kb = next((j for j, b in enumerate(capa.bs) if b["t0"] <= t < b["t1"]), len(capa.bs) - 1)
    b = capa.bs[kb]
    f = capa.aplicar(capa.envolver(S._fuente(b, kb, True, capa), b).cuadro(t), t)
    return cv2.resize(f, (mw, mh), interpolation=cv2.INTER_AREA), b


def rotulo(m, txt):
    mh, mw = m.shape[:2]
    cv2.rectangle(m, (0, mh - 24), (mw, mh), (20, 18, 18), -1)
    cv2.putText(m, txt.encode("ascii", "replace").decode(), (5, mh - 7), cv2.FONT_HERSHEY_SIMPLEX, .42, (90, 214, 255), 1,
                cv2.LINE_AA)


def promesas():
    """[(fila, t)] desde promesas.md: números «NNN.N» (o rangos «A-B») antes de « s» en la última columna."""
    out = []
    for l in open("promesas.md", encoding="utf-8"):
        m = re.match(r"\| (\S+) \|", l)
        if not m or m.group(1) == "Frase":
            continue
        celda = l.rstrip().rstrip("|").split("|")[-1]
        celda = re.sub(r"\d+-dic|proceso_\S+|fx_\d+|medios \d+\S*|arreglos \d+|at_\w+|extra \S+", "", celda)
        ts = []
        for a, b in re.findall(r"(\d{1,3}(?:\.\d)?)(?:[-/](\d{1,3}(?:\.\d)?))?(?= ?s\b|/| \+|-)", celda):
            for x in (a, b):
                if x and (20 < float(x) < 936 or m.group(1).startswith("intro")) and float(x) not in ts:
                    ts.append(float(x))
        for t in ts[:3]:
            out.append((m.group(1), t))
    return out


def main():
    faltan = [d for d in capa.fx if d["tipo"] == "video" and not _legible(d["ruta"])]
    if faltan:
        print("sin render todavía:", ", ".join(os.path.basename(d["ruta"]) for d in faltan))
        capa.fx = [d for d in capa.fx if d not in faltan]
    ps = promesas()
    for viejo in glob.glob("previews/promesas_*.jpg"):
        os.remove(viejo)
    minis = []
    for i, (fila, t) in enumerate(ps):
        m, b = cuadro(t + .4)
        rotulo(m, f"{i + 1} {mmss(t)} {b['id'][6:]} {fila}")
        minis.append(m)
    cols, n = 4, 12
    for h in range(0, len(minis), n):
        g = minis[h:h + n] + [np.zeros_like(minis[0])] * (-len(minis[h:h + n]) % cols)
        ruta = f"previews/promesas_{h // n + 1:02d}.jpg"
        cv2.imwrite(ruta, np.vstack([np.hstack(g[i:i + cols]) for i in range(0, len(g), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 85])
        print(ruta)
    print(len(ps), "cuadros")


if __name__ == "__main__":
    main()
