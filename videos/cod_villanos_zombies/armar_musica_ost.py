"""Arma audio/musica.wav con la BANDA SONORA OFICIAL de los CoD de los que habla cada puesto (toda la saga; regla del usuario del 23-oct-2026:
en los canales de videojuegos va la música del juego, NUNCA Lyria). Pistas en audio/ost/ (`_catalogo.txt`, `_bajar.sh`; álbum
oficial en «Stephen Barton - Topic» y su resubida completa en modENASh1). Receta de bt_mundos_ranking: cada sección a -23 LUFS,
fundidos cruzados de 2 s; la banda sonora se APARTA en los beats con sonido original (guion.SECUENCIA["ambiente_por"]).
    python armar_musica_ost.py         arma audio/musica.wav (luego `python fab.py cod_villanos_zombies mezcla`)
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
SECCIONES = [   # cod_villanos_zombies (3-dic-2026): 11 instrumentales OFICIALES de Kevin Sherwood (audio/ost/_catalogo.txt), cada
    # villano con la de SU juego o mapa cuando existe (Takeshi = Shi No Numa, Yuri = Ascension, Groph = Moon, Brutus = Mob of the Dead,
    # Maxis = Origins); las escenas cortas de remate (p14b, p09b, p03b, p02b, p01b) siguen con la pista de su puesto
    ("intro", [("z_damned7", 0)]), ("intro_b", [("z_damned7", 40)]), ("p20", [("z_noonethere", 0)]), ("p19", [("z_115", 0)]),
    ("gracias1", [("z_115", 60)]), ("p18", [("z_noonethere", 50)]), ("thunder", [("z_115", 100)]), ("p17", [("z_thegift", 0)]),
    ("p16", [("z_deadagain", 0)]), ("p15", [("z_theone", 0)]), ("p14", [("z_deadagain", 60)]), ("p13", [("z_abracadavre", 0)]),
    ("p12", [("z_cominghome", 0)]), ("crit1", [("z_theone", 60)]), ("p11", [("z_wefall", 0)]), ("p10", [("z_cominghome", 60)]),
    ("p09", [("z_thegift", 60)]), ("p08", [("z_wefall", 60)]), ("p07", [("z_wherearewe", 0)]), ("p06", [("z_damned7", 100)]),
    ("p05", [("z_noonethere", 100)]), ("gracias2", [("z_wefall", 120)]), ("p04", [("z_archangel", 0)]), ("p03", [("z_damned7", 160)]),
    ("gracias3", [("z_115", 150)]), ("p02", [("z_noonethere", 150)]), ("p01", [("z_theone", 120)]), ("p01b", [("z_abracadavre", 120)]),
    ("cierre", [("z_damned7", 220)]),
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
