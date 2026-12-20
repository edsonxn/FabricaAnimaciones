# -*- coding: utf-8 -*-
"""mc_farlands · qué mundo lleva cada toma, cuándo empieza y cuándo brota/se hunde (segundos del VIDEO → locales).
mundos.py lo usa para hornear la malla; tomas.py para la cámara y las capas. Tiempos amarrados a palabras (tiempos.w/f):
se ajustan solos al rehacer `tiempo` (con timeline provisional mientras no exista el real)."""
import mundos as MU
from tiempos import w, f

B = MU.Borde
TOMAS = {
    "T1": (0.0, round(f("intro_5")[1] + 1.3, 2)),
    "T2": (round(f("ruido_1")[0] - .3, 2), round(f("ruido_9")[1] + 1.2, 2)),     # ruido_1-9 seguidas (T2-T4 de mc-video)
}


def L(nombre, t):
    return round(t - TOMAS[nombre][0], 3)


# ---------------------------------------------------------------------------------------------- T1 · gancho (intro_0-5)
def T1_tiempos():
    t_muro = L("T1", w("intro_1", "rises") - .1)
    t_cima = L("T1", w("intro_1", "sky", fin=True) + .2)
    return dict(
        t0=L("T1", w("intro_0", "walk") + .05),                 # «WALK in a straight line»: el mundo carga delante
        t_stop=L("T1", w("intro_0", "stops")),                  # el frente de chunks llega al borde (z = 46)
        t_muro=t_muro, muro_vel=round((t_cima - t_muro) / B.TECHO, 4),
        t_casc=L("T1", w("intro_1", "waterfalls") - .25),
        t_anios=L("T1", w("intro_3", "years") - .9),            # «fourteen and a half YEARS later»
    )


def _T1():
    k = T1_tiempos()
    # el frente de chunks va POR DELANTE de la cámara (revisión de cuadros 19-dic: a 2.5 s el frente iba pegado a ella y el
    # cuadro salía vacío): llega al muro en «TWELVE» (≈ 4 s), no en «stops»
    vel = (124 - B.BORDE) / (w("intro_0", "twelve") - k["t0"])
    Z = MU.ZonaCamino((64, 64), 62, B.CAMINO_Z, 124, k["t0"] - .35, vel=vel, lado=.025, semilla=1)
    return "borde", Z, dict(parte="suelo", t_anios=k["t_anios"])


def _T1m():
    # la pared, aparte: sube (pop de abajo arriba) en «RISES»; en intro_4 se hunde y la MISMA malla vuelve a brotar en columnas
    # (popAdelanto + desfase en tomas.py). Su `sube` (columnas desde el camino hacia los lados) va antes de t_muro.
    k = T1_tiempos()
    Z = MU.ZonaMuro((64, 64), 62, B.CAMINO_Z, k["t_muro"] - 2.2, semilla=2)
    return "borde", Z, dict(parte="muro", t_muro=k["t_muro"], muro_vel=k["muro_vel"], t_casc=k["t_casc"])


# ---------------------------------------------------------------------------------------------- T2 · ruido_1-9 (cómo se rompe)
def T2_tiempos():
    l = lambda t: L("T2", t)                                                      # noqa: E731
    t_hojas = l(w("ruido_1", "sixteen") - .1)
    t_cubo = l(w("ruido_2", "every"))
    return dict(
        t_suelo=l(w("ruido_1", "rewrite")),
        t_hojas=t_hojas, hojas_paso=round((l(w("ruido_1", "stacked", fin=True)) - t_hojas) / 16, 3),
        t_hojas_fin=l(w("ruido_2", "density")),
        t_cubo=t_cubo, cubo_paso=round((l(w("ruido_2", "stone")) - t_cubo) / 26, 3),
        t_cubo_fin=l(w("ruido_3", "further") + .5),
        t_barras=l(w("ruido_3", "bigger") - .3), t_techo=l(w("ruido_3", "ceiling") - .2),
        t_perfil=l(w("ruido_4", "ceiling")), t_ext=l(w("ruido_4", "repeats") - .2),
        ext_paso=round((l(w("ruido_4", "forever", fin=True)) - l(w("ruido_4", "repeats") - .2)) / 44, 4),
        t_queso=l(w("ruido_5", "swiss") - .1),
        t_antorchas=l(w("ruido_6", "dark")), t_orilla=l(w("ruido_6", "trees") - .1),
        t_pila=l(w("ruido_7", "once") - .1), pila_paso=round((w("ruido_7", "limit") - w("ruido_7", "once")) / 6, 3), t_agua=l(w("ruido_7", "flooded") - .6),
        t_pozo=l(w("ruido_8", "abyss") - .1),
        t_relleno=l(w("ruido_9", "turned") - .2),
        t_lin_z=l(w("ruido_4", "twelve") - .1), t_lin_x=l(w("ruido_7", "both")), t_lin_y=l(w("ruido_8", "third") - .1),
        t_regla=l(w("ruido_5", "top") - .1),
        regla_paso=round((l(w("ruido_5", "bedrock", fin=True)) - l(w("ruido_5", "top") - .1)) / 80, 4),
    )


def _T2parte(parte, zona=False):
    T = T2_tiempos()
    T["t_barras_fin"] = T["t_perfil"] + .5               # 19-dic: las barras y su techo se van al acabar «ceiling» (revisor)
    Z = MU.Zona((96, 92), 60, (96, 96), T["t_suelo"], vel=30, semilla=4) if zona else MU.TODO
    return "ruido", Z, dict(parte=parte, T=T)


TOMAS["T5"] = (round(f("raro_1")[0] - .34, 3), round(f("raro_3")[1] + .75, 3))


def T5_tiempos():
    l = lambda t: round(t - TOMAS["T5"][0], 3)                      # noqa: E731
    return dict(t_suelo=l(w("raro_1", "up") + .05), t_arena=l(w("raro_3", "thousands") - .1), arena_dur=2.6,
                arena_alto=14, arena_dens=.55)


def _T5parte(parte):
    T = T5_tiempos()
    Z = MU.Zona((64, 66), 40, (64, 66), T["t_suelo"], vel=34, semilla=6)
    return "cima", Z, dict(parte=parte, T=T)


TOMAS["T6"] = (round(f("raro_5")[0] - .32, 3), round(f("raro_7")[1] + 1.1, 3))


def T6_tiempos():
    l = lambda t: round(t - TOMAS["T6"][0], 3)                      # noqa: E731
    return dict(t_llano=l(w("raro_5", "thirty-two")), t_antorchas=l(w("raro_5", "light") - .3),
                t_farther=l(w("raro_6", "and") - .5), farther_paso=.075,
                t_alfombra=l(w("raro_7", "shortcut") - .1), t_chico=l(w("raro_7", "smaller") - .1),
                t_nether=l(w("raro_7", "so") + .1), t_portal1=l(w("raro_7", "point") - .2),
                t_portal2=l(w("raro_7", "step") - .2), t_crash=l(w("raro_7", "crashes")))


def _T6():
    return "lejos", MU.TODO, dict(parte="zona", T=T6_tiempos())


TOMAS["T7"] = (round(f("kurt_1")[0] - .3, 3), round(f("kurt_4")[1] + 1.0, 3))


def T7_tiempos():
    l = lambda t: round(t - TOMAS["T7"][0], 3)                      # noqa: E731
    return dict(t_suelo=l(w("kurt_1", "at") + .05), t_casa=l(w("kurt_1", "normal") - .5),
                t_lapso=l(w("kurt_3", "walking")), t_lapso_fin=l(w("kurt_3", "hours", fin=True)),
                t_postes=l(w("kurt_4", "little")), postes_paso=round((l(w("kurt_4", "episode", 2, fin=True))
                                                                       - l(w("kurt_4", "little"))) / 12, 3))


def _T7():
    T = T7_tiempos()
    return "oeste", MU.Zona((64, 66), 66, (108, 66), T["t_suelo"], vel=40, semilla=8), dict(parte="todo", T=T)


TOMAS["T8a"] = (round(f("quitadas_0")[0] - .3, 3), round(f("quitadas_1")[1] + 1.0, 3))


def T8a_tiempos():
    l = lambda t: round(t - TOMAS["T8a"][0], 3)                     # noqa: E731
    return dict(t_suelo=l(w("quitadas_0", "in") + .05), t_regen=l(w("quitadas_0", "arrived") - .1), regen_paso=.16,
                t_empuja=l(w("quitadas_1", "pushed")), t_lejos=l(w("quitadas_1", "away", fin=True)))


def _T8a(parte):
    return "aventura", MU.TODO, dict(parte=parte, T=T8a_tiempos())


TOMAS["T9b"] = (round(f("llegada_6")[0] - .3, 3), round(f("llegada_8")[1] + 1.0, 3))


def T9b_tiempos():
    l = lambda t: round(t - TOMAS["T9b"][0], 3)                     # noqa: E731
    return dict(t_suelo=l(w("llegada_6", "then") + .05))


def _T9b():
    T = T9b_tiempos()
    L_ = MU.Llegada
    Z = MU.ZonaGrande((62, 74), 58, (L_.BORDE, L_.CAMINO_Z), T["t_suelo"], vel=40, semilla=9, borde=L_.BORDE)
    return "llegada", Z, dict(parte="todo")


TOMAS["T10"] = (round(f("regreso_3")[0] - .3, 3), round(f("regreso_5")[1] + 1.0, 3))


def T10_tiempos():
    l = lambda t: round(t - TOMAS["T10"][0], 3)                     # noqa: E731
    return dict(t_plat=l(w("regreso_3", "there's") + .02), t_boton=l(w("regreso_3", "menu") - .1),
                t_comando=l(w("regreso_3", "special") - .05), t_portal=l(w("regreso_4", "terrain") - .1),
                t_enciende=l(w("regreso_4", "nether") - .15), t_lava=l(w("regreso_4", "nether") + .05),
                t_end=l(w("regreso_4", "end") - .7), t_sube=l(w("regreso_4", "rise") - .45))


TOMAS["T11"] = (round(f("cierre_5")[0] - .3, 3), round(f("cierre_5")[1] + 2.2, 3))


def T11_tiempos():
    l = lambda t: round(t - TOMAS["T11"][0], 3)                     # noqa: E731
    return dict(t_suelo=l(w("cierre_5", "somewhere") + .05), t_muro=l(w("cierre_5", "wall") - .1), muro_vel=.025,
                t_antorcha=l(w("cierre_5", "next") - .05), t_pasos=l(w("cierre_5", "waiting")))


def _T11():
    T = T11_tiempos()
    C_ = MU.Cierre
    Z = MU.ZonaGrande((74, 74), 58, (124, C_.CAMINO_Z), T["t_suelo"], vel=34, semilla=31, borde=C_.BORDE)
    return "cierre", Z, dict(T=T)


MUNDOS_TOMA = {"T1": _T1, "T1m": _T1m,
               "T2": lambda: _T2parte("suelo", True), "T2h": lambda: _T2parte("hojas"), "T2c": lambda: _T2parte("cubo"),
               "T2b": lambda: _T2parte("barras"), "T2e": lambda: _T2parte("borde"), "T2p": lambda: _T2parte("pila"),
               "T2r": lambda: _T2parte("relleno", True),
               "T5": lambda: _T5parte("suelo"), "T5a": lambda: _T5parte("arena"), "T6": _T6, "T7": _T7,
               "T8a": lambda: _T8a("viejo"), "T8n": lambda: _T8a("nuevo"), "T8w": lambda: _T8a("pared"), "T9b": _T9b,
               "T10": lambda: ("regreso", MU.TODO, dict(parte="zona", T=T10_tiempos())),
               "T10w": lambda: ("regreso", MU.TODO, dict(parte="pared", T=T10_tiempos())),
               "T11": _T11}
