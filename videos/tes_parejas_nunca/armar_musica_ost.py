# -*- coding: utf-8 -*-
"""Arma audio/musica.wav con la BANDA SONORA OFICIAL de Skyrim (regla del usuario, 23-oct-2026: en Warcraft, Tamriel,
Runa Caída y Crónicas del gaming va la música del juego, no Lyria). Copiado de er_malenia_atrocidades / tes_sentinel_teaser. Pistas en audio/ost/
(yt-dlp de «Jeremy Soule - Topic», `_bajar_ost.py`, ids en audio/ost/_ids.json): 9 pistas (17-dic-2026, tes_parejas_nunca).
    python armar_musica_ost.py        (desde la carpeta del video; luego `python fab.py tes_parejas_nunca ambiente` y `mezcla`)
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


SECCIONES = [   # tes_parejas_nunca (17-dic-2026): tanda de tes_dialogos_cambian, ninguna de los 2 videos anteriores; SIN CANTO
    # (audio/ost/_canto.json: a_chance_meeting 25/70, the_white_river 65, awake 10/15; unbroken_road sin medir → no se usa)
    ((0.0, T("reglas")), [("a_chance_meeting", 80), ("blackreach", 0)]),            # gancho (boda, Muiri)
    ((T("reglas"), T("p15")), [("the_bannered_mare", 0)]),                           # reglas (Riften, Maramal)
    ((T("p15"), T("p14")), [("seven_thousand_steps", 0), ("shed_your_travails", 0)]),  # 15 Onmund (Colegio)
    ((T("p14"), T("p13")), [("blackreach", 0)]),                                     # 14 Brelyna (Colegio)
    ((T("p13"), T("p12")), [("streets_of_whiterun", 0)]),                            # 13 Sondas (Cruce de Agua Oscura)
    ((T("p12"), T("p11")), [("shed_your_travails", 0)]),                             # 12 Angrenor + crítica 1 (Ventalia)
    ((T("p11"), T("p10")), [("the_bannered_mare", 50)]),                             # 11 Ysolda (Carrera Blanca)
    ((T("p10"), T("p9")), [("the_white_river", 110)]),                               # 10 Mjoll (Riften)
    ((T("p9"), T("p8")), [("awake", 20), ("streets_of_whiterun", 60)]),             # 9 Camila (Cauce Boscoso)
    ((T("p8"), T("p7")), [("blackreach", 90)]),                                      # 8 Anwen (Markarth)
    ((T("p7"), T("p6")), [("streets_of_whiterun", 130)]),                            # 7 Benor + crítica 2 (Morthal)
    ((T("p6"), T("p5")), [("shed_your_travails", 90)]),                              # 6 Jordis (Soledad)
    ((T("p5"), T("campana")), [("a_chance_meeting", 130), ("seven_thousand_steps", 0)]),  # 5 Uthgerd
    ((T("campana"), T("p4")), [("the_white_river", 160)]),                           # campaña
    ((T("p4"), T("p3")), [("streets_of_whiterun", 190), ("blackreach", 200)]),      # 4 Revyn (Ventalia)
    ((T("p3"), T("p2")), [("blackreach", 160), ("awake", 20)]),                     # 3 Vilkas (Jorrvaskr)
    ((T("p2"), T("p1")), [("the_bannered_mare", 100), ("shed_your_travails", 160)]),  # 2 Taarie (Soledad)
    ((T("p1"), T("cierre")), [("the_white_river", 70), ("blackreach", 210)]),       # 1 Muiri (Markarth, Hermandad Oscura)
    ((T("cierre"), None), [("seven_thousand_steps", 0), ("a_chance_meeting", 80), ("the_bannered_mare", 0)]),  # cierre (Farkas)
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
