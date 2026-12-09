# -*- coding: utf-8 -*-
"""Arma audio/musica.wav con la BANDA SONORA OFICIAL de Fallout 4 (fo_commonwealth_despues 9-dic-2026; antes New Vegas en fo_mojave_despues 3-dic; antes fo_yermo_capital 30-nov; antes fo_enemigos_ocultos 23-nov); antes Fallout 4 (Inon Zur; fo_nunca_f4, 17-nov-2026; antes Skyrim) (regla del usuario, 23-oct-2026: en Warcraft, Tamriel,
Runa Caída y Crónicas del gaming va la música del juego, no Lyria). Copiado de er_malenia_atrocidades / tes_sentinel_teaser. Pistas en audio/ost/
(yt-dlp de «Jeremy Soule - Topic», `_bajar_ost.py`, ids en audio/ost/_ids.json), 19 pistas copiadas de tes_cosas_nunca, tes_armas_poderosas y tes_cosas_inutiles (30-oct-2026).
    python armar_musica_ost.py        (desde la carpeta del video; luego `python fab.py tes_secretos_40 ambiente` y `mezcla`)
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


SECCIONES = [   # 9-dic: SOLO tramos sin canto (audio/ost/_canto.json) repartidos por `_musica_sin_canto.py`; (archivo, desde, hasta)
    ((0.0, T("linea")), [('fo4_still_standing', 0.5, 55.5)]),
    ((T("linea"), T("c1")), [('fo4_portal_to_the_past', 0.5, 43.0)]),
    ((T("c1"), T("c2")), [('fo4_lonely_walls', 0.5, 64.5), ('fo4_lonely_walls', 75.5, 108.5)]),
    ((T("c2"), T("c3")), [('fo4_of_the_people__for_the_people', 0.5, 83.0)]),
    ((T("c3"), T("c4")), [('fo4_explore_and_discover', 0.5, 89.5), ('fo4_explore_and_discover', 115.5, 121.0)]),
    ((T("c4"), T("c5")), [('fo4_the_gulch', 0.5, 14.5), ('fo4_the_gulch', 30.5, 59.5), ('fo4_the_gulch', 65.5, 99.0)]),
    ((T("c5"), T("c6")), [('fo4_of_green_and_grey', 0.5, 69.5), ('fo4_of_green_and_grey', 90.5, 103.5)]),
    ((T("c6"), T("c7")), [('fo4_moonlit_ranging', 0.5, 34.5), ('fo4_moonlit_ranging', 40.5, 59.5), ('fo4_moonlit_ranging', 65.5, 79.0)]),
    ((T("c7"), T("c8")), [('fo4_tale_of_oak_and_elm', 20.5, 105.5)]),
    ((T("c8"), T("c9")), [('fo4_a_galaxy_apart', 0.5, 78.0)]),
    ((T("c9"), T("subs")), [('fo4_of_the_people__for_the_people', 83.0, 173.0)]),
    ((T("subs"), T("c10")), [('fo4_portal_to_the_past', 43.0, 68.0)]),
    ((T("c10"), T("c11")), [('fo4_covert_action', 0.5, 78.0)]),
    ((T("c11"), T("c12")), [('fo4_lonely_walls', 108.5, 134.5), ('fo4_lonely_walls', 140.5, 164.5), ('fo4_lonely_walls', 180.5, 207.0)]),
    ((T("c12"), T("c13")), [('fo4_explore_and_discover', 121.0, 179.5), ('fo4_explore_and_discover', 195.5, 234.0)]),
    ((T("c13"), T("mundo")), [('fo4_liberty_lives', 0.5, 120.5)]),
    ((T("mundo"), T("cierre")), [('fo4_summers_past', 0.5, 39.5), ('fo4_summers_past', 50.5, 64.5), ('fo4_summers_past', 70.5, 81.5)]),
    ((T("cierre"), None), [('fo4_still_standing', 55.5, 124.9)]),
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
        for p in pistas:
            n, desde, hasta = (p + (None,))[:3]                       # (archivo, desde[, hasta]): hasta corta antes de un canto
            x = cargar(n)[int(desde * SR):int(hasta * SR) if hasta else None]
            if len(seg):
                k = min(nc, len(seg), len(x))
                seg[-k:] = seg[-k:] * rampa(k, False) + x[:k] * rampa(k)
                seg = np.vstack([seg, x[k:]])
            else:
                seg = x
            if len(seg) >= largo:
                break
        if len(seg) < largo:
            raise SystemExit(f"Falta música en la sección {t0:.0f}-{t1:.0f}: {len(seg) / SR:.0f} de {largo / SR:.0f} s (añade otra pista)")
        while len(seg) < largo:                                       # si aún falta, repite la primera pista
            x = cargar(pistas[0][0])
            k = min(nc, len(seg), len(x))
            seg[-k:] = seg[-k:] * rampa(k, False) + x[:k] * rampa(k)
            seg = np.vstack([seg, x[k:]])
        _usado, _resto = [], (t1 - t0 + CRUCE)
        for p in pistas:
            n, desde, hasta = (p + (None,))[:3]
            d = min(_resto, (hasta or len(cargar(n)) / SR) - desde)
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
        print(f"{t0:7.1f}-{t1:7.1f}  {' + '.join(p[0] for p in pistas):24s}  {l:6.1f} LUFS -> {LUFS}")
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
