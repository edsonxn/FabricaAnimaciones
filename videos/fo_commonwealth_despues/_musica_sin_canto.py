# -*- coding: utf-8 -*-
"""Reparte la OST por sección usando SOLO tramos sin canto (audio/ost/_canto.json de nucleo/ost_canto.py): cada sección toma
primero tramos limpios de su pista elegida y, si no alcanza, de otras pistas limpias; imprime SECCIONES para armar_musica_ost.py.
(fo_commonwealth_despues, 9-dic-2026)"""
import json
import soundfile as sf

tl = {e["id"]: (e["t0"], e["t1"]) for e in json.load(open("timeline.json", encoding="utf-8"))["escenas"]}
canto = json.load(open("audio/ost/_canto.json", encoding="utf-8"))
largo = {n: sf.info(f"audio/ost/{n}.wav").duration for n in canto}
PLAN = [("intro", "linea", "fo4_still_standing"), ("linea", "c1", "fo4_portal_to_the_past"), ("c1", "c2", "fo4_lonely_walls"),
        ("c2", "c3", "fo4_of_the_people__for_the_people"), ("c3", "c4", "fo4_explore_and_discover"), ("c4", "c5", "fo4_the_gulch"),
        ("c5", "c6", "fo4_of_green_and_grey"), ("c6", "c7", "fo4_moonlit_ranging"), ("c7", "c8", "fo4_tale_of_oak_and_elm"),
        ("c8", "c9", "fo4_a_galaxy_apart"), ("c9", "subs", "fo4_of_the_people__for_the_people"), ("subs", "c10", "fo4_portal_to_the_past"),
        ("c10", "c11", "fo4_covert_action"), ("c11", "c12", "fo4_lonely_walls"), ("c12", "c13", "fo4_explore_and_discover"),
        ("c13", "mundo", "fo4_liberty_lives"), ("mundo", "cierre", "fo4_summers_past"), ("cierre", None, "fo4_still_standing")]
RESPALDO = ["fo4_covert_action", "fo4_a_galaxy_apart", "fo4_liberty_lives", "fo4_of_the_people__for_the_people",
            "fo4_still_standing", "fo4_portal_to_the_past"]


def limpios(n):
    cs = sorted(canto[n])
    out, ini = [], 0.0
    for c in cs:
        if c - ini >= 12:
            out.append([ini + .5, c - .5])
        ini = max(ini, c + 5)
    if largo[n] - ini >= 12:
        out.append([ini + .5, largo[n] - 1])
    return out


libres = {n: limpios(n) for n in canto}
usado = {n: [] for n in canto}
fin_total = max(t1 for _, t1 in tl.values())
for a, b, pref in PLAN:
    t0 = 0.0 if a == "intro" else tl[a][0] - 2.5
    t1 = fin_total if b is None else tl[b][0] - 2.5
    falta = t1 - t0 + 2.0 + 1.0
    piezas = []
    for n in [pref] + [r for r in RESPALDO if r != pref]:
        for iv in libres[n]:
            if falta <= 0:
                break
            ini = iv[0]
            for (u0, u1) in usado[n]:                     # no repetir el mismo tramo si se puede
                if u0 <= ini < u1:
                    ini = u1
            if iv[1] - ini < 12:
                continue
            d = min(iv[1] - ini, falta + 2.0)
            piezas.append((n, round(ini, 1), round(ini + d, 1)))
            usado[n].append((ini, ini + d))
            falta -= d - 2.0
        if falta <= 0:
            break
    ta = '0.0' if a == "intro" else f'T("{a}")'
    tb = 'None' if b is None else f'T("{b}")'
    print(f"    (({ta}, {tb}), {piezas}),")
