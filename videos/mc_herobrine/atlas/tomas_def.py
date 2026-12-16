# -*- coding: utf-8 -*-
"""mc_herobrine · qué mundo lleva cada toma, cuándo empieza y cuándo brota/se hunde (segundos del VIDEO → locales).
mundos.py lo usa para hornear la malla; tomas.py para la cámara y las capas."""
import mundos as MU
from tiempos import w, f

# inicio/fin de cada toma en segundos del video (amarrados a la voz)
# v2 (15-dic): amarradas a las frases (se ajustan solas a cada `tiempo`); v1 con segundos fijos en voz/_v1/tomas_def_v1.py
from tiempos import TOTAL
TOMAS = {
    "T1": (0.0, round(f("intro_4")[1] + 1.52, 2)),
    "T2": (round(w("ojos_1", "screenshot") + .28, 2), round(f("ojos_5")[1] + 1.42, 2)),
    "T3": (round(f("relato_2")[0] - .38, 2), round(w("relato_8", "dead") - .2, 2)),
    "T4": (round(f("stream_3")[0] - .3, 2), round(w("stream_7", "not") - .33, 2)),
    "T5": (round(f("removido_0")[0] - .25, 2), round(f("removido_9")[1] + .93, 2)),
    "T6": (round(f("mods_0")[0] - .3, 2), round(f("mods_4")[1] + 1.4, 2)),
    "T7": (round(f("hallado_2")[0] - .26, 2), round(f("hallado_5")[0] - .3, 2)),      # T9 entra justo después
    "T9": (round(f("hallado_5")[0] - .27, 2), round(f("hallado_5")[1] + 1.0, 2)),
    "T10": (round(f("oficial_0")[0] - .3, 2), round(f("oficial_4")[1] + 1.2, 2)),
    "T8": (round(f("cierre_2")[0] - .35, 2), round(TOTAL, 2)),
}


def L(nombre, t):
    return round(t - TOMAS[nombre][0], 3)


def _T1():
    # «Somewhere in the FOG of a 2010 Minecraft world» → la zona brota del mapa desde donde está Herobrine
    Z = MU.Zona((63, 57), 31, MU.Niebla.HERO, L("T1", w("intro_0", "fog") + .1), vel=24, semilla=1)
    return "niebla", Z, dict(pelada=None)


def _T2():
    # «a DARK CAVE»: el cerro con la galería brota desde la boca
    Z = MU.Zona((64, 66), 28, MU.Cueva.BOCA, L("T2", w("ojos_1", "dark") - .2), vel=26, semilla=2)
    return "cueva", Z, dict(t_rocola=L("T2", w("ojos_2", "thirteen") - .3))


def _T3():
    # «The version that SPREAD everywhere»: la costa brota; luego se cavan los túneles, sale la pirámide, se pela la arboleda
    Z = MU.Zona((68, 66), 32, (76, 72), L("T3", w("relato_2", "spread")), vel=24, semilla=3)
    return "costa", Z, dict(t_tunel=L("T3", w("relato_4", "tunnels") - .2), t_pira=L("T3", w("relato_5", "perfect") - .4),
                            t_hojas=L("T3", w("relato_6", "leaves") - .3))


def _T4():
    # «The LEGEND was already out»: la casa a medio hacer brota; «the HALF-BUILT house» → brotan las hiladas de arriba
    Z = MU.Zona((62, 60), 27, (62, 58), L("T4", w("stream_3", "moderators")), vel=24, semilla=4)
    return "casa", Z, dict(t_casa=L("T4", w("stream_5", "half-built")))


def _T5():
    # «Mojang found the PERFECT ANSWER»: la pradera brota desde el claro
    Z = MU.Zona((64, 64), 32, (64, 64), L("T5", w("removido_0", "perfect")), vel=24, semilla=5)
    return "pradera", Z, dict(t_cerezo=L("T5", w("removido_7", "trails")))


def _T6():
    # MODS (v2): «If Mojang wouldn't add him, the PLAYERS would»: el claro del altar brota; altar, antorchas, túnel y grava
    Z = MU.Zona((66, 62), 28, (66, 60), L("T6", w("mods_0", "players")), vel=24, semilla=6)
    return "altar", Z, dict(t_altar=L("T6", w("mods_2", "gold")), t_nether=L("T6", w("mods_2", "netherrack")),
                            t_antorchas=L("T6", w("mods_2", "redstone")), t_fuego=L("T6", w("mods_2", "light") + .3),
                            t_campo=L("T6", w("mods_3", "redstone")), t_tunel=L("T6", w("mods_4", "tunnel")),
                            t_diamante=L("T6", w("mods_4", "diamonds")), t_grava=L("T6", w("mods_4", "suffocate") - .2))


def _T7():
    # «rebuilt the terrain in the picture, BLOCK BY BLOCK»: la colina de la foto se levanta columna a columna, lenta
    Z = MU.Zona((62, 46), 30, MU.Niebla.COLINA, L("T7", w("hallado_2", "rebuilt")), vel=4.2, semilla=7)
    return "niebla", Z, dict(pelada=None)


def _T9():
    # «Copeland's WORLD survived too»: su mundo, de noche, con la casa del directo ya completa
    Z = MU.Zona((62, 58), 26, (61, 56), L("T9", w("hallado_5", "world")), vel=24, semilla=9)
    return "casa", Z, dict(t_casa=L("T9", w("hallado_5", "world")) + .4)


def _T10():
    # «Doesn't EXIST. And yet…»: la plaza de MINECON brota; el pedestal al nombrar MINECON
    Z = MU.Zona((64, 60), 28, (64, 62), L("T10", w("oficial_0", "exist")), vel=24, semilla=10)
    return "expo", Z, dict(t_plaza=L("T10", w("oficial_0", "exist")) + .5, t_pedestal=L("T10", w("oficial_2", "minecon")))


def _T8():
    # «a grove of trees with NO LEAVES»: el bosque del sureste brota al atardecer; se pela en «no leaves»
    Z = MU.Zona((80, 82), 26, (80, 86), L("T8", w("cierre_2", "maybe")), vel=24, semilla=8)
    return "niebla", Z, dict(pelada=L("T8", w("cierre_4", "leaves") - .2), claro=(62, 86, 96, 104))


MUNDOS_TOMA = {"T1": _T1, "T2": _T2, "T3": _T3, "T4": _T4, "T5": _T5, "T6": _T6, "T7": _T7, "T8": _T8, "T9": _T9, "T10": _T10}
