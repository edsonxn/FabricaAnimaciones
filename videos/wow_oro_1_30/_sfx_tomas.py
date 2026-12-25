# -*- coding: utf-8 -*-
"""SFX de las 24 tomas Atlas (25-dic): sonidos ORIGINALES de WoW (atlas/sfx/_fuente.txt, §R16) en segundos LOCALES, sacados de las
tiras previews/_sndN.jpg (un cuadro cada 0,5 s) → atlas/render/<T>_sfx.json ([seg, ruta, vol]; efectos.py los suma a PISTAS y los
multiplica por .5, por eso se escriben al doble). Cada archivo se iguala antes a -16 dBFS para que `vol` signifique lo mismo.
  python _sfx_tomas.py   → luego `fx --sin-montaje`, `mezcla` y `final` (dentro de turno.py)"""
import glob, json, os, subprocess
import numpy as np
V = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(V, "atlas"); S = os.path.join(A, "sfx"); P = os.path.join(S, "listo"); os.makedirs(P, exist_ok=True)
LARGO = dict(oleaje=5.0, velas=5.0, tambor=4.2, quimera=2.4, temblor=3.0, piedra_g=2.4, piedra_m=1.8, cookingpreparea=3.0, tailoring=2.6, fogata=2.9, levelup=3.6, portal_mazmorra=3.0,
             fishingbobber_ver2_1=2.4, botella=1.2, burbuja_b=2.6, elem_aggro=2.2, explosion=2.6, zambullida=2.2, vigia_muere_a=2.6)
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


def paso(a, b, n, v=.3, ns=("lobo_paso_a", "lobo_paso_b")): return [(round(a + (b - a) * i / max(n - 1, 1), 2), ns[i % len(ns)], v) for i in range(n)]


M = (.05, "mapa", .45)
PICO = ("mininghita", "mininghitb", "mininghitc", "mininghitd", "mininghite")
def pico(ts, v=.5): return [(t, PICO[i % 5], v) for i, t in enumerate(ts)]


E = {
 "G1": [(.45, "metal_b", .5), (1.2, "metal_a", .35), (4.6, "metal_b", .45), (6.5, "piedra_ch", .5), (7.2, "gigante_paso", .5), (11.6, "piedra_ch", .5), (12.4, "bolsa_b", .5),
        (13.0, "hierba_toma", .5), (13.5, "botin_toma", .5), (14.4, "bolsa_a", .5), (15.0, "metal_a", .6), (17.0, "metal_b", .4)],
 "P15A": [(.9, "zancudo_aggro_a", .4), (2.6, "zancudo_aggro_b", .35), (4.3, "zancudo_ataque_a", .3), (6.9, "gigante_paso", .5), (12.4, "hierba_toma", .5), (14.0, "hierba_toma", .45), (15.8, "herbalismsearcha", .4), (17.3, "mapa", .45)],
 "P15B": [(1.95, "hierba_toma", .6), (2.4, "hierba_toma", .5), (3.7, "tailoring", .35), (10.8, "herbalismsearchb", .45), (12.9, "herbalismsearchc", .5), (15.3, "hierba_toma", .6), (17.3, "hoja_abre", .5), (17.6, "gema", .45)],
 "P15C": [(2.9, "monedas_grandes", .5), (4.4, "tambor", .15), (9.9, "metal_a", .5)] + rep("metal_b", [10.4, 10.9], .4) + [(12.9, "gigante_paso", .55), (13.2, "fogata", .5)] + rep("piedra_ch", [13.9, 14.3, 14.8], .45) + [(16.0, "fuego", .55), (16.6, "fogata", .5)],
 "P14A": [(.5, "jabali_aggro_a", .45), (1.3, "temblor", .4), (3.6, "jabali_aggro_b", .35), (5.9, "temblor", .5), (6.6, "jabali_ataque_a", .4), (8.9, "jabali_aggro_a", .35), (11.4, "quimera", .3), (12.0, "nieve_b", .6), (12.5, "jabali_herido_a", .4), (13.4, "mapa", .45)] +
         rep("botin_toma", [14.6, 15.8, 17.0, 18.2], .3),
 "P14B": [(1.0, "bolsa_b", .5), (3.6, "moneda_c", .5), (6.1, "moneda_g", .55), (6.6, "moneda_g", .5), (7.1, "moneda_g", .45), (5.4, "jabali_aggro_b", .4), (8.4, "jabali_ataque_b", .3), (10.6, "papel_a", .45), (12.0, "papel_b", .4)],
 "P14C": [(.4, "jabali_aggro_a", .5), (1.05, "nieve_a", .5), (1.45, "nieve_b", .7), (2.0, "jabali_herido_a", .45), (3.1, "nieve_c", .5), (3.5, "nieve_b", .7), (3.75, "jabali_muere_a", .55), (4.9, "levelup", .5)],
 "P13A": [(4.2, "piedra_m", .5), (4.9, "piedra_ch", .5)] + pico([4.6, 5.1, 5.6]) + [(9.8, "piedra_m", .5)] + pico([10.0, 10.45]) + pico([13.4, 14.0], .35) + [(15.9, "piedra_ch", .5), (16.5, "piedra_ch", .45)] + pico([17.7, 18.3, 18.9, 19.4], .3),
 "P13B": [(.4, "lobo_aggro_a", .45), (1.4, "lobo_ataque_a", .5), (2.5, "fuego", .55), (2.8, "lobo_muere_a", .5), (4.5, "moneda_g", .5)] + pico([5.9, 6.3], .5) + [(6.5, "moneda_g", .5), (6.95, "moneda_g", .45)] + pico([7.5, 8.2], .35) + [(7.9, "lobo_gruñe", .5), (8.8, "lobo_gruñe_b", .4)] + pico([9.6, 10.3], .3),
 "P13C": rep("hierba_toma", [1.6, 2.6, 3.6], .4) + [(4.6, "hierba_toma", .45), (6.2, "bolsa_a", .45), (7.6, "barril", .6), (7.9, "piedra_g", .5)],
 "P12A": [(5.4, "nieve_c", .6), (5.9, "nieve_d", .55), (6.4, "nieve_c", .6), (6.9, "nieve_ligera", .5), (9.4, "moneda_c", .4), (12.9, "nieve_d", .5)] + rep("moneda_c", [13.3, 13.9, 14.5, 15.1, 15.7], .35),
 "P12B": [(1.6, "papel_a", .35), (3.95, "papel_b", .6), (5.0, "mapa", .45), (7.4, "papel_b", .6), (8.5, "mapa", .5), (10.9, "papel_a", .55), (11.4, "papel_b", .5), (11.9, "papel_a", .45)],
 "P12C": [(1.2, "piedra_ch", .4)] + rep("moneda_g", [5.4, 5.9, 6.4], .45) + [(8.3, "moneda_g", .55), (9.8, "hoja_abre", .4), (11.8, "tigre_aggro", .55), (12.6, "tigre_ataque_a", .3)],
 "P11A": [(.8, "lobo_gruñe_b", .35), (4.6, "lobo_ataque_a", .4), (5.9, "fuego", .45), (6.3, "lobo_muere_a", .45), (6.7, "bolsa_b", .45), (7.6, "bolsa_b", .45)],
 "P11B": [(1.7, "lobo_gruñe", .4), (3.05, "lobo_aggro_a", .65), (4.4, "fuego", .55), (4.7, "lobo_muere_a", .5), (5.1, "bolsa_b", .5), (6.1, "lobo_aggro_b", .35), (6.9, "fuego", .5), (7.1, "lobo_herido_a", .4), (7.9, "fuego", .45), (8.2, "lobo_muere_a", .4),
          (10.2, "desuello_a", .55), (11.3, "desuello_b", .5), (12.2, "cuero_a", .4)],
 "P11D": [(.4, "bolsa_b", .4), (1.4, "chapuzon", .4), (1.7, "cookingpreparea", .4), (5.4, "hacha_carne", .5), (5.9, "hacha_carne_b", .45), (7.1, "bolsa_b", .5), (7.4, "gigante_paso", .55)],
 "P10A": [(4.6, "agua_a", .6), (5.0, "agua_b", .45), (7.1, "agua_a", .6), (7.4, "agua_b", .45), (9.0, "agua_a", .6), (12.4, "chapuzon", .5), (13.3, "chapuzon", .55), (13.7, "burbuja_a", .45), (16.0, "burbuja_b", .45), (17.0, "hoja_abre", .5)],
 "P10C": [(.35, "fishbite", .6), (.9, "agua_a", .4), (4.0, "raptor_aggro_a", .5), (6.4, "raptor_ataque_a", .4), (7.0, "agua_b", .3)],
 "P9A": rep("papel_a", [1.4, 1.75], .35) + [(2.1, "papel_b", .5), (2.95, "piedra_ch", .5), (3.4, "diario_abre", .55), (8.9, "gema", .35), (13.0, "orco_ataque_a", .4), (14.4, "botin_abre", .5), (16.1, "metal_a", .5), (16.5, "gema", .5)],
 "P9B": [(.1, "diario_abre", .5), (.5, "icono", .5), (1.0, "icono", .5), (3.4, "pagina", .6), (5.5, "tailoring", .2), (6.5, "mapa", .45), (7.5, "icono", .45), (9.5, "bolsa_a", .4), (11.5, "pagina", .6)] + rep("piedra_m", [12.7, 13.2], .35) +
        [(13.5, "bolsa_b", .5), (14.0, "bolsa_a", .5), (15.0, "botin_abre", .5), (17.1, "papel_b", .55), (17.5, "piedra_ch", .5)],
 "P8A": [(1.4, "elem_aggro", .5), (2.3, "barril", .35), (3.5, "elem_at", .35), (7.0, "barril", .35), (8.4, "elem_aggro", .35), (9.8, "nieve_a", .5), (10.4, "nieve_b", .65), (10.9, "desvanece", .45), (11.1, "botin_toma", .55), (12.7, "elem_aggro", .35)] + rep("bolsa_a", [14.2, 14.6], .35),
 "P8B": [(.3, "elem_aggro", .35), (6.4, "nieve_b", .6), (6.9, "nieve_a", .5), (7.2, "nieve_b", .55), (11.0, "elem_at", .35)] + paso(12.0, 14.8, 12, .45, ("gigante_paso", "piedra_ch")) + [(15.1, "metal_a", .55), (15.6, "lobo_gruñe", .4), (18.3, "desvanece", .5)],
 "P7A": [(1.4, "temblor", .45), (5.9, "cria_aggro_a", .5), (7.0, "cria_aggro_b", .4), (9.4, "fuego", .6), (9.8, "fogata", .35), (11.4, "cria_ataque_a", .4), (11.9, "piedra_ch", .5), (15.4, "gema", .5)],
 "P7B": [(.1, "fogata", .4), (3.2, "burbuja_a", .55), (3.9, "fuego", .5), (4.3, "fogata", .35), (5.9, "fuego", .6), (6.0, "orco_herido", .4), (8.8, "burbuja_b", .4), (12.0, "cria_aggro_a", .45), (13.7, "cria_muere_a", .4), (14.0, "gigante_paso", .45), (15.3, "moneda_g", .5), (15.5, "fuego", .45)],
}
OTRO = {"moneda_c": "monedas_chicas", "moneda_g": "monedas_grandes"}
if __name__ == "__main__":
    E = {T: sorted((t, OTRO.get(n, n), v) for t, n, v in L) for T, L in E.items()}
    for n in sorted({x[1] for L in E.values() for x in L}): listo(n)
    tot = 0
    for T, L in E.items():
        a = json.load(open(os.path.join(A, "render", T + ".json"), encoding="utf-8"))["a"]
        assert not [x for x in L if x[0] >= a], (T, a, L); tot += len(L)
        json.dump([[t, os.path.join(P, n + ".wav"), round(v * 2, 2)] for t, n, v in L], open(os.path.join(A, "render", T + "_sfx.json"), "w", encoding="utf-8"), indent=0)
        for f in glob.glob(os.path.join(V, "sfx", T + "_*.mp3")): os.remove(f)        # copias que efectos.py hace de estos mismos
    print(len(E), "tomas ·", tot, "sonidos")
