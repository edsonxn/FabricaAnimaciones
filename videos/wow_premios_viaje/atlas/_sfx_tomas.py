# -*- coding: utf-8 -*-
"""SFX de las 33 tomas Atlas (22-dic-2026): sonidos ORIGINALES de WoW (atlas/sfx/_fuente.txt, §R16) en los segundos LOCALES de
_eventos2d.json y de lo que se ve en previews/<T>_capa.jpg → render/<T>_sfx.json ([seg, ruta, vol]; efectos.py los suma a PISTAS y
multiplica por .5, por eso se escriben al doble: `vol` de aquí = el real). Cada archivo se iguala antes (ventana de 0,3 s más fuerte a -16 dBFS, tope -1 dB) para que `vol` signifique lo mismo.
  python atlas/_sfx_tomas.py"""
import json, os, subprocess
import numpy as np
A = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(A, "sfx"); P = os.path.join(S, "listo"); os.makedirs(P, exist_ok=True)
LARGO = dict(zepelin=5.2, oleaje=6.0, velas=5.0, tambor=4.2, quimera=2.4, botella=1.2, botella_b=1.2, explosion=3.0, gigante_mar=2.6, gigante_piedra=2.8, burbuja_a=1.6, burbuja_b=2.6,
             pluma_a=1.4, pluma_b=1.4, temblor=2.4, piedra_g=3.0, piedra_m=2.0, piedra_ch=1.2, mision_ok=2.6, mision=1.6, sucubo=2.0, risa=1.3, bocina=3.0, elem_aggro=2.0, zambullida=2.4)
SR = 44100


def listo(n):
    dst = os.path.join(P, n + ".wav")
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", os.path.join(S, n + ".ogg"), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(b, np.float32).reshape(-1, 2).copy()
    if n in LARGO: x = x[:int(LARGO[n] * SR)]
    k = int(.3 * SR); c = np.concatenate([[0.], np.cumsum((x.astype(np.float64) ** 2).mean(1))]); e = (c[k:] - c[:-k]) / k if len(c) > k + 1 else c[-1:] / k
    x *= min(10 ** (-16 / 20) / max(np.sqrt(e.max()), 1e-6), 10 ** (-1 / 20) / max(np.abs(x).max(), 1e-6))
    f = min(int(.35 * SR), len(x) // 3); x[-f:] *= np.linspace(1, 0, f)[:, None]; g = int(.004 * SR); x[:g] *= np.linspace(0, 1, g)[:, None]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", dst], input=x.astype(np.float32).tobytes(), check=True)


def rep(n, ts, v): return [(t, n, v) for t in ts]


M = (.05, "mapa", .5)                         # la cámara baja del mapa
E = {
 "G": rep("pluma_a", [.4], .4) + rep("icono", [.5, .92, 1.42, 1.98, 2.28, 2.58, 2.86, 3.36, 3.62, 4.06, 4.34, 4.62, 4.92, 5.2], .6),
 "P10A": [M, (5.78, "arana", .4), (10.44, "bolsa_b", .6), (14.72, "metal_b", .5), (18.32, "metal_b", .5)],
 "P10B": [(.1, "oleaje", .55), (3.2, "velas", .5), (5.4, "arana", .3), (15.19, "botin_toma", .6)],
 "P9A": [(4.06, "bolsa_a", .5), (6.3, "mapa", .5), (14.3, "piedra_m", .5), (18.5, "arana", .4)],
 "P9B": [(1.7, "arana", .4), (6.0, "cuero_a", .5), (8.4, "bolsa_b", .6), (10.0, "bolsa_a", .5)],
 "P8A": [M, (2.2, "elem_aggro", .4)] + rep("agua_a", [6.38, 6.51, 6.64, 6.77, 6.9], .5) + [(7.78, "agua_b", .7), (8.74, "elem_at", .5)],
 "P8B": [M, (1.12, "tambor", .35)] + rep("chapuzon", [9.77, 10.25, 10.73], .5) + [(10.9, "elem_aggro", .4)],
 "P8C": [(.4, "botella_b", .5), (5.3, "botella", .6)],
 "P7C": [(5.74, "reloj", .6), (7.3, "truco", .4)],
 "P7A": [M] + rep("piedra_ch", [5.2, 5.43, 5.66, 5.89], .4) + [(12.0, "piedra_m", .5)],
 "P7B": [(.9, "botella", .5), (3.2, "metal_a", .6), (8.76, "piedra_m", .6), (11.7, "temblor", .4), (12.1, "gigante_piedra", .55), (15.8, "gigante_paso", .5)],
 "P6D": [(.3, "truco", .45), (8.7, "reloj", .5)],
 "P6A": rep("cuero_b", [.55, .79, 1.03, 1.27, 1.51, 1.75], .35) + [(8.35, "botin_toma", .6)],
 "P6B": [(2.64, "furbolg", .55), (5.1, "papel_a", .6), (6.68, "risa", .4)],
 "P6C": [(2.0, "pluma_b", .5), (3.98, "papel_b", .6), (4.4, "piedra_g", .45)],
 "P5C": [(.1, "mapa", .5), (6.3, "reloj", .45)],
 "P5A": [M, (2.4, "oleaje", .45), (3.5, "gigante_mar", .45), (5.2, "temblor", .5), (6.2, "cuero_a", .6), (8.2, "velas", .35), (15.2, "mapa", .5)],
 "P5B": [M, (3.0, "oleaje", .45)] + rep("icono", [6.22, 6.44, 6.67, 6.89, 7.12, 7.34, 7.57, 7.79, 8.02, 8.25], .55) + rep("botella", [8.82, 9.12, 9.42, 9.72, 10.02], .35) +
        [(11.3, "zambullida", .6), (12.3, "gigante_mar", .6), (14.2, "gigante_paso", .5), (16.2, "mapa", .5)],
 "P4E": [(.5, "fuego", .5), (2.0, "fogata", .5), (6.1, "fuego", .5), (7.3, "fuego", .45)],
 "P4C": [(1.44, "cuero_b", .6)] + rep("gigante_paso", [7.0, 7.16, 7.32], .5),
 "P4A": [(.2, "mapa", .5), (3.74, "papel_a", .6), (4.84, "papel_b", .6)],
 "P4B": [M, (1.7, "piedra_g", .45), (3.6, "tambor", .4), (4.3, "fuego", .35)] + rep("boton", [7.6, 7.92, 8.24, 8.56], .6),
 "P4D": [(2.58, "metal_a", .5), (7.6, "anillo", .6)],
 "P3E": [(.7, "cuero_b", .6), (1.3, "cuero_a", .6)] + rep("anillo", [4.82, 5.0, 5.18, 5.36, 5.54], .5),
 "P3A": [(.1, "oleaje", .45), (3.42, "papel_a", .6), (8.33, "agua_b", .5), (14.23, "agua_a", .6)],
 "P3B": [(2.16, "furbolg", .4), (8.9, "mapa", .5)] + rep("cascada", [10.4, 12.9], .45) + [(13.21, "botin_abre", .6)],
 "P3C": rep("cascada", [.1, 2.7], .45) + [(7.22, "barril", .6), (7.35, "zambullida", .5)],
 "P3D": [(3.08, "papel_a", .6), (5.55, "pluma_a", .6)],
 "P2D": [(5.1, "bolsa_b", .6), (7.92, "gema", .5), (9.08, "truco", .4), (10.18, "botin_toma", .6)],
 "P2A": [(1.06, "metal_b", .5), (3.0, "oleaje", .45), (9.91, "chapuzon", .6), (15.17, "burbuja_b", .5)],
 "P2B": [(.1, "zepelin", .35), (5.42, "bocina", .35), (6.6, "explosion", .6), (9.0, "fuego", .5), (12.65, "drake", .55)],
 "P2C": [(5.36, "mision", .5), (6.71, "botin_toma", .7)],
 "P1A": [M, (5.4, "sucubo", .4), (11.9, "botella", .5), (12.12, "desvanece", .6)] + rep("nieve_a", [12.6, 13.4, 14.2, 15.0], .6) + rep("nieve_b", [13.0, 13.8, 14.6], .6) + [(16.2, "quimera", .5)],
}
if __name__ == "__main__":
    for n in sorted({x[1] for L in E.values() for x in L}): listo(n)
    tot = 0
    for T, L in E.items():
        a = json.load(open(os.path.join(A, "render", T + ".json"), encoding="utf-8"))["a"]
        malos = [x for x in L if x[0] >= a]; assert not malos, (T, a, malos); tot += len(L)
        json.dump([[t, os.path.join(P, n + ".wav"), round(v * 2, 2)] for t, n, v in sorted(L)], open(os.path.join(A, "render", T + "_sfx.json"), "w", encoding="utf-8"), indent=0)
    print(len(E), "tomas ·", tot, "sonidos")
