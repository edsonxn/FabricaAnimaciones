# -*- coding: utf-8 -*-
"""Audio de la prueba: música de la biblioteca (la misma de mpm_monster) + whooshes en transiciones y pops/ticks en cada
elemento que entra. Mezcla con numpy y la pega al video mudo → demo_mg_docu.mp4."""
import os
import subprocess

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", "..", ".."))
SFX = "E:/FabricaAnimaciones/sfx_biblioteca"
SR = 48000
DUR, TX = 8.0, .6
TRANS = ["smoothleft", None, "circleopen", "slideup", "smoothright", "fadeblack", "smoothleft"]


def leer(ruta):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", ruta, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).copy()


# inicio de cada escena en el video unido
INI = [0.0]
for tr in TRANS:
    INI.append(INI[-1] + (DUR if tr is None else DUR - TX))
TOTAL = INI[-1] + DUR

W1, W2, W3 = "tequisquiapan__whoosh_1", "tequisquiapan__whoosh_2", "tequisquiapan__whoosh_3"
POP, POP2, TICK, DING, AGUA = "mods_ia_fusion__pop", "duo_promo_60__pop_a", "duo30_preguntas__check_b", "mods_ia_fusion__campana", \
    "duo30_lienzo__agua"
# (escena, segundo dentro de la escena, sonido, volumen)
EV = [(0, .9, POP, .5), (0, 6.2, DING, .45),
      (1, .6, POP2, .5), (1, .78, POP2, .5), (1, .96, POP2, .5), (1, 2.62, TICK, .55), (1, 3.0, TICK, .55), (1, 3.38, TICK, .55),
      (1, 5.55, W2, .6), (1, 5.9, AGUA, .5),
      (2, .2, W3, .45), (2, 1.0, POP, .5), (2, 2.6, W1, .35), (2, 3.0, POP, .5), (2, 4.9, W1, .35), (2, 5.3, POP, .5),
      (3, .9, POP2, .45), (3, 1.06, POP2, .45), (3, 1.22, POP2, .45), (3, 1.38, POP2, .45), (3, 2.3, POP, .5),
      (3, 2.85, W1, .45), (3, 3.15, W2, .4), (3, 4.7, DING, .45),
      (4, .3, POP, .5), (4, 1.7, POP2, .45), (4, 1.82, POP2, .45), (4, 1.94, POP2, .45),
      (4, 3.0, TICK, .35), (4, 3.16, TICK, .35), (4, 3.32, TICK, .35), (4, 5.2, DING, .45),
      (5, 1.2, POP, .5), (5, 1.5, POP, .5), (5, 2.0, W3, .3), (5, 3.2, TICK, .4), (5, 3.55, TICK, .4), (5, 3.9, TICK, .4),
      (5, 4.25, TICK, .4), (5, 4.6, TICK, .4), (5, 4.95, TICK, .4),
      (6, .5, W3, .4), (6, 1.5, TICK, .45), (6, 1.95, TICK, .45), (6, 2.4, TICK, .45), (6, 2.85, TICK, .45), (6, 3.7, POP, .55),
      (7, .7, TICK, .35), (7, .83, TICK, .35), (7, .96, TICK, .35), (7, 1.09, TICK, .35), (7, 1.22, TICK, .35),
      (7, 1.35, TICK, .35), (7, 3.7, W2, .4), (7, 4.6, DING, .5)]
# whoosh en cada transición
for i, tr in enumerate(TRANS):
    if tr:
        EV.append((i + 1, -.35, [W1, W2, W3][i % 3], .55))


def main():
    n = int((TOTAL + .5) * SR)
    mix = np.zeros((n, 2), np.float32)
    mus = leer(os.path.join(RAIZ, "videos", "mpm_monster", "audio", "lyria_tramo1.mp3"))[: n]
    env = np.ones(len(mus), np.float32)
    fi = int(.8 * SR)
    env[:fi] = np.linspace(0, 1, fi)
    fo = int(2.5 * SR)
    env[-fo:] = np.linspace(1, 0, fo)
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
    wav = os.path.join(AQUI, "_audio.f32")
    mix.astype(np.float32).tofile(wav)
    mudo = os.path.join(AQUI, "demo_mg_docu_mudo.mp4")
    out = os.path.join(AQUI, "demo_mg_docu.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mudo, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", wav,
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                    out], check=True)
    os.remove(wav)
    print(out, f"{TOTAL:.1f} s")


if __name__ == "__main__":
    main()
