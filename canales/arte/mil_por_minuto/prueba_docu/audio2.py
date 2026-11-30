# -*- coding: utf-8 -*-
"""Audio de la prueba 2 (mapas): otro tramo de música de mpm_monster + whooshes en transiciones y pops/ticks sincronizados
con lo que entra en demo2.py. → demo2_mg_mapas.mp4"""
import os
import subprocess

import numpy as np

from audio import AGUA, DING, POP, POP2, SFX, SR, TICK, W1, W2, W3, leer

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", "..", ".."))
DUR, TX, N = 8.0, .6, 8
INI = [i * (DUR - TX) for i in range(N)]
TOTAL = INI[-1] + DUR

EV = [(0, 2.2, POP, .5)] + [(0, 3.0 + i * .32, W1, .18) for i in range(6)] + [(0, 4.1 + i * .32, TICK, .4) for i in range(6)]
EV += [(1, .2, W3, .4), (1, 1.4, AGUA, .3), (1, 3.0, W2, .35), (1, 6.0, DING, .45), (1, 6.4, POP, .5)]
EV += [(2, .4 + i * .12, POP2, .4) for i in range(6)] + [(2, 1.2, W1, .4), (2, 7.0, DING, .5)]
EV += [(3, .6 + i * .1, POP2, .32) for i in range(0, 14, 2)] + [(3, 2.4, W2, .35)] + [(3, 3.0 + j * .25, POP, .45) for j in range(3)]
EV += [(3, 4.3, W3, .45), (3, 5.3, DING, .45)]
EV += [(4, .3, W1, .4)] + [(4, .9 + i * .5, TICK, .3) for i in range(13)] + [(4, 6.9, DING, .45)]
EV += [(5, .4, W3, .35)] + [(5, 1.9 + c * .8, POP, .5) for c in range(4)] + [(5, 5.6 + q * .2, POP2, .4) for q in range(3)]
EV += [(6, .7 + i * .42, TICK, .45) for i in range(8)] + [(6, 4.3, W2, .45), (6, 6.2, DING, .5)]
EV += [(7, 1.5, W3, .35)] + [(7, 2.5 + j * .55, W2, .18) for j in range(3)] + [(7, 4.3, POP, .55), (7, 4.4, DING, .4)]
for i in range(1, N):
    EV.append((i, -.35, [W1, W2, W3][i % 3], .55))


def main():
    n = int((TOTAL + .5) * SR)
    mix = np.zeros((n, 2), np.float32)
    mus = leer(os.path.join(RAIZ, "videos", "mpm_monster", "audio", "lyria_tramo3.mp3"))[: n]
    env = np.ones(len(mus), np.float32)
    fi, fo = int(.8 * SR), int(2.5 * SR)
    env[:fi] = np.linspace(0, 1, fi)
    fin = min(len(mus), int(TOTAL * SR))
    env[fin - fo:fin] = np.linspace(1, 0, fo)
    env[fin:] = 0
    mix[: len(mus)] += mus * env[:, None] * .32
    cache = {}
    for esc, t, son, vol in EV:
        if son not in cache:
            cache[son] = leer(f"{SFX}/{son}.mp3")
        s = cache[son]
        p = int((INI[esc] + t) * SR)
        if p < 0:
            continue
        m = min(len(s), n - p)
        mix[p:p + m] += s[:m] * vol
    pico = np.abs(mix).max()
    if pico > .95:
        mix *= .95 / pico
    wav = os.path.join(AQUI, "_audio2.f32")
    mix.astype(np.float32).tofile(wav)
    out = os.path.join(AQUI, "demo2_mg_mapas.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(AQUI, "demo2_mudo.mp4"), "-f", "f32le", "-ac", "2", "-ar",
                    str(SR), "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    "-movflags", "+faststart", out], check=True)
    os.remove(wav)
    print(out, f"{TOTAL:.1f} s")


if __name__ == "__main__":
    main()
