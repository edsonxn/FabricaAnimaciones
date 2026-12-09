# -*- coding: utf-8 -*-
"""Arma audio/musica.wav con la BANDA SONORA OFICIAL de Skyrim (regla del usuario, 23-oct-2026: en Warcraft, Tamriel,
Runa Caída y Crónicas del gaming va la música del juego, no Lyria). Copiado de er_malenia_atrocidades / tes_sentinel_teaser. Pistas en audio/ost/
(yt-dlp de «Jeremy Soule - Topic», `_bajar_ost.py`, ids en audio/ost/_ids.json): 18 pistas que no usó tes_haces_mal (9-dic-2026, tes_tesoros_escondidos).
    python armar_musica_ost.py        (desde la carpeta del video; luego `python fab.py tes_tesoros_escondidos ambiente` y `mezcla`)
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
APARTA_DB = -14.0    # la banda sonora baja esto donde suena el juego (beats con ambiente_por en guion.SECUENCIA)

# (inicio, fin) de cada sección en el video y las pistas que la llenan en orden: (archivo, desde s)
_ESC = {e["id"]: e["t0"] for e in json.load(open("timeline.json", encoding="utf-8"))["escenas"]}


def T(esc, dt=-2.5):
    """Inicio de la escena `esc` en timeline.json (menos dt: la pista nueva entra justo antes de que hable la voz). Así las
    secciones siguen solas a la voz cuando cambia (siete voces, 3-nov-2026)."""
    return round(_ESC[esc] + dt, 2)


SECCIONES = [   # tes_tesoros_escondidos (9-dic-2026): 18 pistas nuevas respecto a tes_haces_mal; SIN CANTO (audio/ost/_canto.json)
    ((0.0, T("p15")), [("from_past_to_present", 0)]),         # gancho
    ((T("p15"), T("p14")), [("silent_footsteps", 0)]),        # 15 Guarda Pineda (sótano, bandidos)
    ((T("p14"), T("cr1")), [("the_jerall_mountains", 0)]),    # 14 Azote de trols
    ((T("cr1"), T("p13")), [("around_the_fire", 0)]),         # crítica 1 (Rina)
    ((T("p13"), T("p12")), [("out_of_the_cold", 0)]),         # 13 cofres hundidos
    ((T("p12"), T("p11")), [("wind_guide_you", 0)]),          # 12 islote del muerto
    ((T("p11"), T("p10")), [("journeys_end", 0)]),            # 11 Lorenzo
    ((T("p10"), T("p9")), [("into_darkness", 0)]),            # 10 Punta de la Arpía (bruja)
    ((T("p9"), T("cr2")), [("sky_above_voice_within", 0)]),   # 9 Laberinto de Shalidor (magia)
    ((T("cr2"), T("p8")), [("imperial_throne", 0)]),          # crítica 2 (Edatronash)
    ((T("p8"), T("p7")), [("under_an_ancient_sun", 0)]),      # 8 Posibilidad Fugaz (Bern)
    ((T("p7"), T("p6")), [("silent_footsteps", 70)]),         # 7 hacha detrás del trono (túmulo)
    ((T("p6"), T("cr3")), [("dawn", 70)]),                    # 6 granja Barleydark
    ((T("cr3"), T("p5")), [("around_the_fire", 60)]),         # crítica 3 (Juan Pe)
    ((T("p5"), T("p4")), [("far_horizons", 0)]),              # 5 Kagrumez
    ((T("p4"), T("campana")), [("out_of_the_cold", 90)]),     # 4 mapa VIII (costa helada)
    ((T("campana"), T("p3")), [("kynes_peace", 0)]),          # campaña
    ((T("p3"), T("p2")), [("solitude", 50)]),                 # 3 Falas a medianoche
    ((T("p2"), T("p1")), [("journeys_end", 100)]),            # 2 fantasma de Kjenstag
    ((T("p1"), T("cierre")), [("from_past_to_present", 120)]),  # 1 Hoja del juramento de Bolar
    ((T("cierre"), None), [("ancient_stones", 210)]),         # cierre
]


_CJ = os.path.join("audio", "ost", "_canto.json")
CANTO = json.load(open(_CJ, encoding="utf-8")) if os.path.exists(_CJ) else {}   # nucleo/ost_canto.py (12-nov-2026)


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
    total = float(tl.get("total") or tl.get("duracion") or max(e["fin"] for e in tl["escenas"]))
    meter = pyln.Meter(SR)
    out = np.zeros((int(total * SR) + SR, 2))
    nc = int(CRUCE * SR)
    for (t0, t1), pistas in SECCIONES:
        t1 = total if t1 is None else t1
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
        _usado, _resto = [], (t1 - t0 + CRUCE)
        for n, desde in pistas:
            d = min(_resto, len(cargar(n)) / SR - desde)
            _usado.append((n, desde, d))
            _resto -= d
            if _resto <= 0:
                break
        for n, desde, d in _usado:
            malas = [c for c in CANTO.get(n, []) if desde - 5 < c < desde + d]
            if malas:
                raise SystemExit(f"CANTO bajo la voz: {n} {desde:.0f}-{desde + d:.0f} s pisa canto en {malas} (sección {t0:.0f}-{t1:.0f})")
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
    out *= gan[:, None]
    print(f"banda sonora apartada {APARTA_DB} dB en {sum(1 for v in vols.values() if v > 0)} beats con sonido original")
    out[-4 * SR:] *= rampa(4 * SR, False)
    sf.write(os.path.join("audio", "musica.wav"), out.astype(np.float32), SR, subtype="FLOAT")
    print(f"audio/musica.wav listo ({len(out) / SR:.2f} s)")


if __name__ == "__main__":
    main()
