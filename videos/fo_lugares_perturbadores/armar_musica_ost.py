# -*- coding: utf-8 -*-
"""Arma audio/musica.wav con la BANDA SONORA OFICIAL de Fallout NV, 3 y 4 (fo_lugares_perturbadores 15-dic; copia de fo_nv_enemigos).
Pistas en audio/ost/ (`_bajar_ost.py`, ids con álbum comprobado en audio/ost/_ids.json).   python armar_musica_ost.py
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


SECCIONES = [   # OST oficial (Inon Zur): NV 25-16, FO3 15-10, FO4 9-1; tramos SIN canto elegidos solos (fo_lugares_perturbadores, 15-dic-2026)
    ((0.0, T("p25")), [('fnv_main_title', 0, 126.7)]),
    ((T("p25"), T("p24")), [('fnv_rubble_of_the_forgotten', 0, 104.5)]),
    ((T("p24"), T("p23")), [('fnv_industrial_de_evolution', 25.5, 79.5), ('fnv_industrial_de_evolution', 110.5, 129.5), ('fnv_industrial_de_evolution', 135.5, 179.5)]),
    ((T("p23"), T("p22")), [('fnv_no_rest_for_these_bones', 0, 189.5)]),
    ((T("p22"), T("p21")), [('fnv_the_doctor_is_in', 0, None), ('fnv_the_doctor_is_in', 0, None), ('fnv_the_doctor_is_in', 0, 28.7)]),
    ((T("p21"), T("p20")), [('fnv_dam_nation', 0, 119.5)]),
    ((T("p20"), T("p19")), [('fnv_vipers_sting', 5.5, 146.1)]),
    ((T("p19"), T("p18")), [('fnv_not_my_vault', 0, 64.5), ('fnv_not_my_vault', 70.5, 94.5)]),
    ((T("p18"), T("p17")), [('fnv_hail_caesar', 0, 234.5)]),
    ((T("p17"), T("p16")), [('fnv_hail_caesar', 0, 234.5)]),
    ((T("p16"), T("p15")), [('fnv_the_courier_walks_softly', 0, 244.2)]),
    ((T("p15"), T("p14")), [('fo3_unwelcome_guest', 0, 217.4)]),
    ((T("p14"), T("p13")), [('fo3_the_ferals', 0, 195.8)]),
    ((T("p13"), T("p12")), [('fo3_what_remains', 0, 211.0)]),
    ((T("p12"), T("p11")), [('fo3_forgotten', 0, 213.8)]),
    ((T("p11"), T("p10")), [('fo3_wandering_the_wastes', 0, 205.4)]),
    ((T("p10"), T("p9")), [('fo3_forgotten', 0, 213.8)]),
    ((T("p9"), T("p8")), [('fo4_lonely_walls', 0, 64.5), ('fo4_lonely_walls', 75.5, 134.5)]),
    ((T("p8"), T("p7")), [('fo4_covert_action', 0, 212.3)]),
    ((T("p7"), T("p6")), [('fo4_portal_to_the_past', 0, 194.5)]),
    ((T("p6"), T("subs")), [('fo4_the_gulch', 0, 14.5), ('fo4_the_gulch', 30.5, 59.5), ('fo4_the_gulch', 65.5, 124.5)]),
    ((T("subs"), T("p5")), [('fo4_explore_and_discover', 0, 89.5)]),
    ((T("p5"), T("p4")), [('fo4_of_green_and_grey', 0, 69.5), ('fo4_of_green_and_grey', 90.5, 104.5), ('fo4_of_green_and_grey', 110.5, 285.2)]),
    ((T("p4"), T("p3")), [('fo4_covert_action', 0, 212.3)]),
    ((T("p3"), T("p2")), [('fo4_still_standing', 0, 241.7)]),
    ((T("p2"), T("p1")), [('fo4_the_gulch', 0, 14.5), ('fo4_the_gulch', 30.5, 59.5), ('fo4_the_gulch', 65.5, 124.5)]),
    ((T("p1"), T("cierre")), [('fo4_lonely_walls', 0, 64.5), ('fo4_lonely_walls', 75.5, 134.5)]),
    ((T("cierre"), None), [('fnv_main_title', 0, 126.7)]),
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
