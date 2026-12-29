# -*- coding: utf-8 -*-
"""Arma audio/musica.wav con la BANDA SONORA OFICIAL de Elden Ring (regla del usuario, 23-oct-2026: Runa Caída usa la música
del juego, no Lyria). Molde: er_godfrey_atrocidades/armar_musica_ost.py, adaptado a er_rykard (22-nov) y a er_maliketh_atrocidades (27-nov-2026) a er_bayle_atrocidades (16-dic-2026) a er_zampaheces_atrocidades (18-dic-2026) y a er_rennala_atrocidades (19-dic-2026); los
cortes salen de los t0 de timeline.json.
Pistas en audio/ost/ (bajar_ost.py; canales oficiales «- Topic»): tema = «Elden Ring» · volcan = «Volcano Manor» · academia =
«Academy of Raya Lucaria» · liurnia = «Liurnia of the Lakes» · rykard = «God-Devouring Serpent» · mesa = «Roundtable Hold» ·
rennala = «Rennala, Queen of the Full Moon» · maliketh = «Beast Clergyman / Maliketh»
    python armar_musica_ost.py        (desde la carpeta del video; luego `python fab.py er_rennala_atrocidades mezcla`)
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
SECCIONES = [   # er_fia_atrocidades (28-dic-2026)
    ("intro", [("mesa", 0)]),                         # el abrazo en la Mesa Redonda (bajito: suena su voz)
    ("introb", [("tema", 60)]),                       # presentación
    ("p5", [("mesa", 20)]),                           # #5 el cuarto de Fia
    ("p5b", [("mesa", 60), ("eterna", 0)]),           # el oficio que cuenta en secreto
    ("p4", [("campeones", 0), ("subsuelo", 0)]),      # #4 los Campeones de Fia, Rogier
    ("p4b", [("liurnia", 0)]),                        # Lionel y el vestido en Leyndell
    ("p3", [("mesa", 0), ("limgrave", 60)]),          # #3 la daga
    ("p3b", [("eterna", 60)]),                        # el mensaje, Raíz Profunda
    ("p2", [("subsuelo", 20), ("eterna", 120)]),      # #2 Godwyn, la torre
    ("p2b", [("fortissax", 0)]),                      # el dragón del sueño
    ("p1", [("eterna", 0)]),                          # #1 la criatura
    ("p1b", [("caelid", 0)]),                         # el gemelo
    ("cierre", [("liurnia", 60)]),                    # la fila y la suscripción
    ("p1c", [("mesa", 0)]),                           # el abrazo otra vez
    ("p1d", [("tema", 0)]),                           # la última línea
]

def cargar(n):
    x, sr = sf.read(os.path.join("audio", "ost", n + ".wav"), always_2d=True)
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
