# -*- coding: utf-8 -*-
"""Música de er_gideon_atrocidades: BANDA SONORA OFICIAL de Elden Ring (nunca Lyria). Molde: er_fia_atrocidades.
Lee las pistas de er_fia_atrocidades y er_sellen_atrocidades (no borrar esos audio/ost).
    python armar_musica_ost.py   (en carril_cpu; luego `python fab.py er_gideon_atrocidades mezcla`)
"""
import json
import os

import numpy as np
import pyloudnorm as pyln
import soundfile as sf
from scipy.signal import resample_poly

SR = 48000
CRUCE = 2.0          # fundido cruzado entre secciones (s)
LUFS = -23.0         # cada sección a la misma sonoridad (la mezcla luego la baja bajo la voz)

# (escena donde empieza, pistas en orden: (archivo, desde s)); la sección dura hasta la siguiente
SECCIONES = [   # er_gideon_atrocidades (31-dic-2026)
    ("intro", [("mesa", 100)]),                       # su alegría y su voz en la Mesa Redonda (bajito)
    ("introb", [("tema", 60)]),                       # presentación
    ("p5", [("campeones", 0)]),                       # #5 la Mesa Redonda arde
    ("p5b", [("mesa", 0)]),                           # el pasillo y la silla vacía
    ("p4", [("limgrave", 0), ("liurnia", 0)]),        # #4 Nepheli, la aldea de los albináuricos
    ("p4b", [("limgrave", 90)]),                      # Velo Tormentoso, el trono
    ("p3", [("sorcerers", 0)]),                       # #3 la poción de Seluvis
    ("p3b", [("rennala", 0)]),                        # la marioneta, Dolores
    ("p3c", [("caelid", 0)]),                         # Ensha y el medallón
    ("p2", [("mesa", 40), ("subsuelo", 0)]),          # #2 los Dos Dedos
    ("p2b", [("volcan", 0)]),                         # el fuego y su pelea en Leyndell
    ("p2c", [("eterna", 120)]),                       # lo que lo hizo temblar
    ("cierre", [("liurnia", 60)]),                    # la fila y la suscripción
    ("p1", [("eterna", 0)]),                          # #1 Miquella y el capullo
    ("p1b", [("mesa", 0)]),                           # el pago y la frase que casi nadie oyó (bajito)
    ("p1c", [("tema", 0)]),                           # la última línea
]

def cargar(n):
    ruta = next(r for r in (os.path.join("..", v, "audio", "ost", n + ".wav") for v in ("er_fia_atrocidades", "er_sellen_atrocidades")) if os.path.exists(r))
    x, sr = sf.read(ruta, always_2d=True)
    if sr != SR:
        g = np.gcd(sr, SR)
        x = resample_poly(x, SR // g, sr // g, axis=0)
    return x[:, :2] if x.shape[1] >= 2 else np.repeat(x, 2, axis=1)


def rampa(n, sube=True):
    r = np.linspace(0, 1, n) if sube else np.linspace(1, 0, n)
    return np.sin(r * np.pi / 2)[:, None]


def main():
    tl = json.load(open("timeline.json", encoding="utf-8"))
    total = float(tl["total"])
    t0s = {e["id"]: float(e["t0"]) for e in tl["escenas"]}
    meter = pyln.Meter(SR)
    out = np.zeros((int(total * SR) + SR, 2))
    nc = int(CRUCE * SR)
    for i, (esc, pistas) in enumerate(SECCIONES):
        cuando = lambda e: float(e[1:]) if e.startswith("@") else t0s[e]   # «@329.0» = sección que empieza en ese segundo
        t0 = 0.0 if i == 0 else cuando(esc)
        t1 = cuando(SECCIONES[i + 1][0]) if i + 1 < len(SECCIONES) else total
        largo = int((t1 - t0 + CRUCE) * SR)                         # se solapa CRUCE con la siguiente
        seg = np.zeros((0, 2))
        for n, desde in pistas:
            x = cargar(n)[int(desde * SR):]
            if len(seg):
                k = min(nc, len(seg), len(x))
                seg[-k:] = seg[-k:] * rampa(k, False) + x[:k] * rampa(k)
                seg = np.vstack([seg, x[k:]])
            else:
                seg = x
            if len(seg) >= largo:
                break
        while len(seg) < largo:                                       # si aún falta, repite la primera pista
            x = cargar(pistas[0][0])
            k = min(nc, len(seg), len(x))
            seg[-k:] = seg[-k:] * rampa(k, False) + x[:k] * rampa(k)
            seg = np.vstack([seg, x[k:]])
        seg = seg[:largo].copy()
        l = meter.integrated_loudness(seg)
        seg *= 10 ** ((LUFS - l) / 20)
        if t0 == 0:
            seg[:SR] *= rampa(SR)
        else:
            seg[:nc] *= rampa(nc)
        seg[-nc:] *= rampa(nc, False)
        i0 = int(max(0.0, t0 - CRUCE / 2) * SR) if t0 > 0 else 0
        out[i0:i0 + len(seg)] += seg[:len(out) - i0]
        print(f"{t0:7.1f}-{t1:7.1f}  {' + '.join(p for p, _ in pistas):24s}  {l:6.1f} LUFS -> {LUFS}")
    out = out[:int(total * SR)]
    out[-4 * SR:] *= rampa(4 * SR, False)
    sf.write(os.path.join("audio", "musica.wav"), out.astype(np.float32), SR, subtype="FLOAT")
    print(f"audio/musica.wav listo ({len(out) / SR:.2f} s)")


if __name__ == "__main__":
    main()
