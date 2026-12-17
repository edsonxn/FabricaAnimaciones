"""Arma audio/musica.wav con la BANDA SONORA OFICIAL de los CoD de los que habla cada puesto (toda la saga; regla del usuario del 23-oct-2026:
en los canales de videojuegos va la música del juego, NUNCA Lyria). Pistas en audio/ost/ (`_catalogo.txt`, `_bajar.sh`; álbum
oficial en «Stephen Barton - Topic» y su resubida completa en modENASh1). Receta de bt_mundos_ranking: cada sección a -23 LUFS,
fundidos cruzados de 2 s; la banda sonora se APARTA en los beats con sonido original (guion.SECUENCIA["ambiente_por"]).
    python armar_musica_ost.py         arma audio/musica.wav (luego `python fab.py cod_sin_resolver mezcla`)
"""
import json
import os
import subprocess
import sys

import numpy as np

SR = 48000
CRUCE = 2.0
LUFS = -23.0
APARTA_DB = -14.0       # la banda sonora baja esto donde suena el juego (beats con ambiente_por en guion.SECUENCIA)

# escena del guion -> pistas que la llenan en orden: (slug, desde s). OST oficial de cada saga (audio/ost/_catalogo.txt)
SECCIONES = [   # cod_sin_resolver (17-dic-2026): OST OFICIAL de Zombies por el juego de cada puesto (audio/ost/_catalogo.txt);
    # ninguna de las 7 de MITOS (alone/well/shockwave/drowning/rememberus/damned100ae/fallingpieces). WWII/IW/BO4 sin pista propia
    # en el catálogo → Damned 3 / No One There / Dead Fragment (menú y temas generales de Zombies).
    ("intro", [("z_archangel", 0)]), ("intro_b", [("z_archangel", 45)]), ("p20", [("bo7_damned8", 0)]), ("p19", [("bo1_damned", 0)]),
    ("p18", [("z_damned3", 0)]), ("p17", [("z_115", 0)]), ("gracias1", [("dead_fragment", 0)]), ("p16", [("z_noonethere", 0)]),
    ("p15", [("z_snakeskin", 0)]), ("p14", [("cw_echoes", 0)]), ("p13", [("z_noonethere", 60)]), ("p12", [("z_carrion", 0)]),
    ("p11", [("z_damned3", 60)]), ("meta1", [("dead_fragment", 50)]), ("p10", [("z_deadagain", 0)]), ("p09", [("z_gift", 0)]),
    ("gracias2", [("dead_fragment", 100)]), ("p08", [("z_damned3", 120)]), ("p07", [("bo7_damned8", 60)]), ("p06", [("z_wherearewe", 0)]),
    ("gracias3", [("dead_fragment", 150)]), ("p05", [("z_running", 0)]), ("p04", [("z_pareidolia", 0)]), ("gracias4", [("z_115", 60)]),
    ("p03", [("z_115", 100)]), ("p03b", [("z_115", 140)]), ("p02", [("z_cominghome", 0)]), ("p02b", [("z_cominghome", 40)]),
    ("p01", [("z_archangel", 90)]), ("cierre", [("z_archangel", 150)]),
]
# SONIDOS NOMBRADOS (citas, regla 10 del 19-nov-2026): la banda sonora se aparta en el hueco «post» de cada escena con cita
# (del fin de su última frase al final de la escena, leído de timeline.json: sigue valiendo si cambia el tiempo)
def _tramos_citas():
    import guion
    tl = json.load(open("timeline.json", encoding="utf-8"))
    post = {e["id"] for e in guion.ESCENAS if e.get("post", 0) >= 2.0}
    return [(float(e["frases"][-1]["t1"]) - .2, float(e["t1"]) + .1) for e in tl["escenas"] if e["id"] in post]


TRAMOS_SONIDO = _tramos_citas()


def cargar(n):
    import soundfile as sf
    from scipy.signal import resample_poly
    x, sr = sf.read(os.path.join("audio", "ost", n + ".wav"), always_2d=True)
    if sr != SR:
        g = np.gcd(sr, SR)
        x = resample_poly(x, SR // g, sr // g, axis=0)
    return x[:, :2] if x.shape[1] >= 2 else np.repeat(x, 2, axis=1)


def rampa(n, sube=True):
    r = np.linspace(0, 1, n) if sube else np.linspace(1, 0, n)
    return np.sin(r * np.pi / 2)[:, None]


def armar():
    import pyloudnorm as pyln
    import soundfile as sf
    tl = json.load(open("timeline.json", encoding="utf-8"))
    total = float(tl["total"])
    t0s = {e["id"]: float(e["t0"]) for e in tl["escenas"]}
    t0s.update({b["id"]: float(b["t0"]) for b in json.load(open("beats.json", encoding="utf-8"))})   # cortes por beat
    cortes = [(t0s[i], pistas) for i, pistas in SECCIONES]
    meter = pyln.Meter(SR)
    out = np.zeros((int(total * SR) + SR, 2))
    nc = int(CRUCE * SR)
    for k, (t0, pistas) in enumerate(cortes):
        t1 = cortes[k + 1][0] if k + 1 < len(cortes) else total
        largo = int((t1 - t0 + CRUCE) * SR)
        seg = np.zeros((0, 2))
        for n, desde in pistas:
            x = cargar(n)[int(desde * SR):]
            if len(seg):
                c = min(nc, len(seg), len(x))
                seg[-c:] = seg[-c:] * rampa(c, False) + x[:c] * rampa(c)
                seg = np.vstack([seg, x[c:]])
            else:
                seg = x
            if len(seg) >= largo:
                break
        while len(seg) < largo:                                  # si aún falta, repite la primera pista
            x = cargar(pistas[0][0])
            c = min(nc, len(seg), len(x))
            seg[-c:] = seg[-c:] * rampa(c, False) + x[:c] * rampa(c)
            seg = np.vstack([seg, x[c:]])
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
        print(f"{t0:7.1f}-{t1:7.1f}  {' + '.join(p for p, _ in pistas):30s}  {l:6.1f} LUFS -> {LUFS}")
    out = out[:int(total * SR)]
    # SONIDO ORIGINAL (el usuario, 26-oct-2026): en los beats con ambiente_por la banda sonora se aparta y se oye el juego
    import guion
    vols = guion.SECUENCIA.get("ambiente_por", {})
    gan = np.ones(len(out))
    r = int(.5 * SR)
    for b in json.load(open("beats.json", encoding="utf-8")):
        if vols.get(b["id"], 0) > 0:
            i0, i1 = int(b["t0"] * SR), min(len(out), int(b["t1"] * SR))
            g = 10 ** (APARTA_DB / 20)
            gan[i0:i1] = np.minimum(gan[i0:i1], g)
            gan[max(0, i0 - r):i0] = np.minimum(gan[max(0, i0 - r):i0], np.linspace(1, g, i0 - max(0, i0 - r)))
            gan[i1:i1 + r] = np.minimum(gan[i1:i1 + r], np.linspace(g, 1, len(gan[i1:i1 + r])))
    g = 10 ** (APARTA_DB / 20)
    for a, b in TRAMOS_SONIDO:
        i0, i1 = int(a * SR), min(len(out), int(b * SR))
        gan[i0:i1] = np.minimum(gan[i0:i1], g)
        gan[max(0, i0 - r):i0] = np.minimum(gan[max(0, i0 - r):i0], np.linspace(1, g, i0 - max(0, i0 - r)))
        gan[i1:i1 + r] = np.minimum(gan[i1:i1 + r], np.linspace(g, 1, len(gan[i1:i1 + r])))
    out *= gan[:, None]
    print(f"banda sonora apartada {APARTA_DB} dB en {sum(1 for v in vols.values() if v > 0)} beats con sonido original")
    out[-4 * SR:] *= rampa(4 * SR, False)
    sf.write(os.path.join("audio", "musica.wav"), out.astype(np.float32), SR, subtype="FLOAT")
    print(f"audio/musica.wav listo ({len(out) / SR:.2f} s)")


if __name__ == "__main__":
    armar()
