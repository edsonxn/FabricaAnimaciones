# -*- coding: utf-8 -*-
"""Arma audio/musica.wav con la BANDA SONORA OFICIAL de Fallout: New Vegas (fo_nv_enemigos 10-dic; antes fo_mojave_despues 3-dic; antes fo_yermo_capital 30-nov; antes fo_enemigos_ocultos 23-nov); antes Fallout 4 (Inon Zur; fo_nunca_f4, 17-nov-2026; antes Skyrim) (regla del usuario, 23-oct-2026: en Warcraft, Tamriel,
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


SECCIONES = [   # OST oficial de Fallout: New Vegas (Inon Zur) por puesto (fo_nv_enemigos, 10-dic-2026); orden distinto a fo_mojave_despues
    ((0.0, T("p15")), [("fnv_the_courier_walks_softly", 0)]),        # saludo + gancho
    ((T("p15"), T("p14")), [("fnv_rubble_of_the_forgotten", 0, 98), ("fnv_rubble_of_the_forgotten", 112)]),    # rey acechador del lago
    ((T("p14"), T("p13")), [("fnv_not_my_vault", 0, 64), ("fnv_not_my_vault", 116, 159)]),   # Refugio 34
    ((T("p13"), T("p12")), [("fnv_monsters_of_the_mojave", 0, 78), ("fnv_monsters_of_the_mojave", 92)]),     # geco de fuego legendario
    ((T("p12"), T("p11")), [("fnv_beneath_the_streets", 0)]),        # ratas de las alcantarillas
    ((T("p11"), T("p10")), [("fnv_out_of_business", 0, 133), ("fnv_beneath_the_streets", 120)]),            # hormiga reina
    ((T("p10"), T("p9")), [("fnv_the_doctor_is_in", 0), ("fnv_out_of_business", 165)]),            # Big MT, Espécimen 73
    ((T("p9"), T("p8")), [("fnv_no_rest_for_these_bones", 0)]),      # la Divisoria
    ((T("p8"), T("p7")), [("fnv_vipers_sting", 6)]),                 # acechador nocturno
    ((T("p7"), T("p6")), [("fnv_dam_nation", 136), ("fnv_dam_nation", 0, 113)]),   # mutascorpius reina
    ((T("p6"), T("p5")), [("fnv_industrial_de_evolution", 25, 79), ("fnv_industrial_de_evolution", 136, 179)]),   # Ironbelly
    ((T("p5"), T("subs")), [("fnv_mountaintop_movement", 16, 129)]),   # arnés Y-17
    ((T("subs"), T("p4")), [("fnv_gangs_of_new_vegas", 0)]),          # suscripción
    ((T("p4"), T("p3")), [("fnv_primm_and_proper", 0, 163), ("fnv_gangs_of_new_vegas", 60)]),              # abuelas de Freeside
    ((T("p3"), T("p2")), [("fnv_boys_and_ghouls", 71)]),   # Zion
    ((T("p2"), T("p1")), [("fnv_hail_caesar", 0)]),                   # misiles, Royez y Gaius Magnus
    ((T("p1"), T("cierre")), [("fnv_dam_nation", 0, 113), ("fnv_the_courier_walks_softly", 60)]),                # alienígenas
    ((T("cierre"), None), [("fnv_main_title", 0)]),                   # despedida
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
