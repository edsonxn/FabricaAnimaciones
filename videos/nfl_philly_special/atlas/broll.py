# -*- coding: utf-8 -*-
"""B-ROLL del Philly Special (pedido de Tlacuache, 20-dic-2026): 12 planos de 12-20 s, movimiento lento, composición
distinta en cada uno, SIN logos. Look validado de la T1: U.S. Bank DE DÍA (recreación), jugador detallado (Hikky, CC-BY).
uso: python videos/nfl_philly_special/atlas/broll.py   → atlas/broll/tomas/brNN_*.json (render: ver ESTADO.md § Atlas)"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
sys.path.insert(0, RAIZ)
sys.path.insert(0, AQUI)
from nucleo.atlas3d.nfl.nfl import Toma, EQUIPOS, jugador, CIAN, NARANJA, MODELO_JUGADOR  # noqa: E402
import tomas as TM  # noqa: E402

EQ = dict(TM.EQ)
EQ["PHI_COACH"] = dict(camiseta="#004c54", numero="#004c54", pantalon="#1c1f22", gorra="#004c54", medias="#1c1f22",
                       guantes="#c79a7a", tacos="#111111")
EQ["REF"] = EQUIPOS["REF"]
EQ["NE_STAFF"] = dict(camiseta="#0b2347", numero="#0b2347", pantalon="#1c1f22", gorra="#0b2347", medias="#1c1f22",
                      guantes="#c79a7a", tacos="#111111")
DUR = 28.0                     # 20-dic (Tlacuache): 25-30 s por plano, cámara que recorre mucho (dolly/órbita/grúa)
OUT = os.path.join(AQUI, "broll", "tomas")


def base(nombre, dur=DUR, desenfoque=3.5, sat=1.1):
    T = Toma(nombre, 0, dur)
    T.capa(TM.estadio_dia())
    TM.luz_dia(T, sat=sat, desenfoque=desenfoque)
    return T


def marcador(lineas, pos=(-70.0, 27.0, 0.0), giro=90, ancho=42):
    return dict(tipo="marcador", pos=list(pos), giro=giro, ancho=ancho, lineas=lineas)


def jug_quietos(t=0.0, invisibles=False, solo=None):
    """el reparto congelado en el instante t de la jugada (reloj constante)."""
    js, balon = TM.reparto()
    if solo:
        js = [j for j in js if j["id"] in solo]
    if invisibles:
        for j in js:
            j["aparece"] = 999
    return dict(tipo="jugadores_nfl", modelo=MODELO_JUGADOR, equipos=EQ, jugadores=js, balon=balon if not solo else [],
                reloj=[[0, t], [99, t]], balonAparece=None if not invisibles else 999)


def guardar(T):
    return T.guarda(os.path.join(OUT, T.nombre + ".json"))


def br01():
    """U.S. Bank techado: desde lo alto, bajo el techo translúcido, la cámara BAJA hacia el campo vacío."""
    T = base("br01_techo", desenfoque=2.0)
    T.cam(0, x=0, z=0, y=1, dist=62, incl=54, giro=20, fov=56)       # grúa: baja bajo el techo (y≈64, nunca lo atraviesa)…
    T.cam(14, x=10, z=0, y=1, dist=34, incl=14, giro=75, fov=50)       # …hasta casi el pasto…
    T.cam(28, x=-6, z=0, y=1, dist=58, incl=36, giro=140, fov=54)      # …y vuelve a subir del otro lado
    return guardar(T)


def br02():
    """campo vacío a ras de pasto: la cámara se desliza a 30 cm sobre las briznas, paralela a las yardas."""
    T = base("br02_ras_pasto", desenfoque=3.5)
    T.E["capas"][0]["niebla"] = dict(color="#c9d5df", densidad=.00035)     # menos bruma: grada y techo con luz
    T.E["ambientacion"]["bruma"] = .015
    T.cam(0, x=22, z=-4, y=.75, dist=3.0, incl=-10, giro=180, fov=40)   # dolly largo a ras, MIRANDO HACIA ARRIBA: entran grada y techo con luz
    T.cam(28, x=54, z=-2, y=.75, dist=3.0, incl=-9, giro=196, fov=40)
    return guardar(T)


def br03():
    """zona de anotación con la LÍNEA DE GOL en primer plano: cámara baja sobre la línea, mirando al fondo de la zona."""
    T = base("br03_linea_gol", desenfoque=5.0)
    # vida en cuadro: un árbitro sobre la línea y dos jugadores que trotan de regreso cruzando el fondo (desenfocados)
    js = [jugador("ref", "REF", "", "", "OFF", [[0, 54.0, -6.0], [99, 54.0, -6.0]], poses=[[-9, "erguido"]], mira=[[-9, [40, -6]]], piel="#c79a7a"),
          jugador("j1", "PHI", 62, "", "O", [[0, 55.0, -30.0], [28, 55.0, 26.0]], poses=[[-9, "corre"]], piel="#7a4e33"),
          jugador("j2", "NE", 90, "", "X", [[0, 57.5, 22.0], [28, 57.5, -30.0]], poses=[[-9, "corre"]], piel="#4a2e1e")]
    T.capa(dict(tipo="jugadores_nfl", modelo=MODELO_JUGADOR, equipos=EQ, jugadores=js, balon=[]))
    # viaja por la línea AL PASO de la ficha j1 (z = -30 + 2t): árbitro (z -6) a los ~12 s, j2 cruza en sentido contrario ~11 s
    T.cam(0, x=51.5, z=-28.0, y=.35, dist=6.0, incl=6, giro=280, fov=38)
    T.cam(12, x=51.5, z=-6.5, y=.35, dist=6.5, incl=6, giro=272, fov=38)
    T.cam(28, x=51.5, z=24.0, y=.35, dist=6.0, incl=6, giro=264, fov=38)
    return guardar(T)


def br04():
    """el marcador gigante: PHI 15 – NE 12 · 2ND 0:38 · 4TH & GOAL; empuje lento hacia la pantalla."""
    T = base("br04_marcador", desenfoque=3.0)
    T.capa(dict(tipo="utileria_nfl", items=[marcador([
        ["PHI", "#e9f6f5", .2, .2, .06], ["15", "#ffd34a", .34, .21, .3], ["NE", "#e9f6f5", .2, .2, .56], ["12", "#ffd34a", .34, .21, .8],
        ["2ND   0:38", "#ffffff", .2, .55], ["4TH & GOAL", "#ff7a1a", .22, .82]])]))
    T.cam(0, x=-50, z=0, y=14, dist=60, incl=4, giro=72, fov=40)        # desde el medio campo hacia la pantalla, en arco
    T.cam(14, x=-60, z=0, y=20, dist=42, incl=0, giro=86, fov=40)
    T.cam(28, x=-66, z=0, y=24, dist=35, incl=-4, giro=93, fov=40)
    return guardar(T)


def banda(nombre, z_banda, eq, quien, coach_eq, giro0, giro1):
    T = base(nombre, desenfoque=6.0, sat=1.0)
    js = []
    for i, (id_, num, nom, dx, pose) in enumerate(quien):
        js.append(jugador(id_, eq, num, nom, "X", [[0, -2.0 + dx, z_banda]], poses=[[-99, pose]], mira=[[0, 0 if z_banda < 0 else 180]],
                          piel=["#e0b896", "#7a4e33", "#4a2e1e", "#c79a7a"][i % 4]))
    js.append(jugador("coach", coach_eq, "", "", "COACH", [[0, -3.7, z_banda]], poses=[[-99, "erguido"]],
                      mira=[[0, 0 if z_banda < 0 else 180]], piel="#e0b896", procedural=True))
    T.capa(dict(tipo="jugadores_nfl", modelo=MODELO_JUGADOR, equipos=EQ, jugadores=js, balon=[]))
    T.cam(0, x=-2.5, z=z_banda, y=1.3, dist=9.5, incl=6, giro=giro0, fov=34)      # órbita de ~100° alrededor del grupo
    T.cam(14, x=-2.0, z=z_banda, y=1.3, dist=11.5, incl=8, giro=(giro0 + giro1) / 2, fov=34)
    T.cam(28, x=-1.5, z=z_banda, y=1.3, dist=10.5, incl=7, giro=giro1, fov=34)
    return T


def br05():
    """banda de los Eagles (contraluz): el coach con gorra verde y Foles (#9); siluetas verdes contra el campo soleado."""
    T = banda("br05_banda_phi", -31.5, "PHI", [("qb", 9, "Foles", 0.0, "erguido"), ("p2", 62, "Kelce", 2.2, "manosRodillas"),
                                                ("p3", 86, "Ertz", -3.6, "erguido")], "PHI_COACH", 130, 55)
    T.capa(dict(tipo="holo_nfl", fotos="/videos/nfl_philly_special/atlas/fotos/", items=[dict(tipo="etiqueta", sigue="coach", titulo="DOUG PEDERSON", sub="HEAD COACH", t0=-1, t1=40, color="#5fe3ff", alto=.1)]))
    return guardar(T)


def br06():
    """banda de los Patriots: siluetas de blanco con navy, el staff de azul marino; el campo detrás."""
    T = banda("br06_banda_ne", 31.5, "NE", [("n1", 12, "", 0.0, "erguido"), ("n2", 98, "", 2.4, "manosRodillas"),
                                             ("n3", 21, "", -4.4, "erguido")], "NE_STAFF", 50, 125)
    return guardar(T)


def br07():
    """las dos líneas en el set, plano medio: travelling lateral lento a lo largo de la línea de golpeo."""
    T = base("br07_lineas_set", desenfoque=5.5)
    T.capa(jug_quietos(0.0))
    T.cam(0, x=TM.LOS, z=-1.0, y=1.5, dist=21.0, incl=33, giro=10, fov=36)   # travelling a lo largo de la línea… y grúa arriba
    T.cam(18, x=TM.LOS, z=6.0, y=1.5, dist=15.0, incl=24, giro=-14, fov=36)
    T.cam(28, x=TM.LOS, z=3.0, y=.6, dist=20, incl=48, giro=-40, fov=38)
    return guardar(T)


def br08():
    """el balón girando en cámara lenta con partículas cian (hero shot)."""
    T = base("br08_balon", desenfoque=9.0)
    T.capa(dict(tipo="utileria_nfl", items=[dict(tipo="balon", pos=[46.0, 1.3, 0.0], giroVel=.22, eje=[0, 0, 12], desliza=[.04, 0, 0])]))
    T.capa(dict(tipo="holo_nfl", items=[dict(tipo="chispas", x=46.0 + .04 * t, z=0.0, y=1.3, t0=t, n=140, color=CIAN, semilla=4 + k)
                                        for k, t in enumerate([.3, 5.5, 11.0, 16.5, 22.0])]))
    T.cam(0, x=46.0, z=0.0, y=1.3, dist=1.1, incl=4, giro=60, fov=30)    # órbita completa alrededor del balón
    T.cam(14, x=46.6, z=0.0, y=1.3, dist=.95, incl=10, giro=240, fov=30)
    T.cam(28, x=47.1, z=0.0, y=1.3, dist=1.1, incl=4, giro=420, fov=30)
    return guardar(T)


def br09():
    """confeti verde y blanco cayendo sobre el campo, la cámara mira hacia arriba entre los papelitos."""
    T = base("br09_confeti", desenfoque=6.0)
    T.capa(dict(tipo="utileria_nfl", items=[dict(tipo="confeti", centro=[0, 0, 0], radio=14, alto=22, n=2600,
                                                 colores=["#004c54", "#ffffff", "#a5acaf", "#0a6e78"], caida=1.2)]))
    T.cam(0, x=0, z=0, y=4.0, dist=9.0, incl=-14, giro=30, fov=42)      # gira mirando hacia arriba entre los papelitos
    T.cam(28, x=0, z=0, y=6.0, dist=9.0, incl=-4, giro=170, fov=42)
    return guardar(T)


def br10():
    """el estadio con el marcador final 41-33: plano general alto que gira despacio; confeti sobre el campo."""
    T = base("br10_final", desenfoque=2.5)
    T.capa(dict(tipo="utileria_nfl", items=[
        marcador([["PHI", "#e9f6f5", .2, .2, .06], ["41", "#ffd34a", .34, .21, .3], ["NE", "#e9f6f5", .2, .2, .56], ["33", "#ffd34a", .34, .21, .8],
                  ["FINAL", "#ffffff", .26, .62]]),
        dict(tipo="confeti", centro=[-10, 0, 0], radio=30, alto=28, n=3500, colores=["#004c54", "#ffffff", "#a5acaf"], caida=1.0)]))
    T.cam(0, x=-28, z=0, y=14, dist=64, incl=14, giro=130, fov=44)      # arco largo frente al marcador final
    T.cam(28, x=-38, z=0, y=14, dist=52, incl=10, giro=52, fov=44)
    return guardar(T)


def br11():
    """la línea de gol desde la esquina derecha (pilón), VACÍA: la cámara baja casi al pasto y se acerca."""
    T = base("br11_esquina", desenfoque=5.5)
    T.cam(0, x=50.0, z=26.0, y=.3, dist=9.0, incl=14, giro=20, fov=36)   # grúa en la esquina: baja al pilón y vuelve a subir
    T.cam(13, x=50.0, z=25.2, y=.3, dist=5.0, incl=5, giro=-8, fov=36)
    T.cam(28, x=49.0, z=22.0, y=.3, dist=15, incl=32, giro=-48, fov=38)
    return guardar(T)


def br12():
    """tablero holográfico: el campo vacío como pizarra, la jugada dibujada en O/X y las rutas; cámara cenital que gira."""
    T = base("br12_pizarra", desenfoque=1.5, sat=.9)
    T.capa(jug_quietos(0.0, invisibles=True))
    S = TM.SNAP
    it = TM.marcas_fijas(DUR + 1)
    for k, it_ in enumerate(it):
        it_["t0"] = .6 + k * .22
    it += [dict(tipo="ruta", sigue="rb", de=S + .4, a=S + 1.3, t0=8.1, dur=1.6, color=CIAN, ancho=.28),
           dict(tipo="ruta", sigue="te2", de=S, a=TM.REL, t0=10.44, dur=2.56, color=CIAN, ancho=.34),
           dict(tipo="ruta", sigue="qb", de=.5, a=S + .4, t0=13.0, dur=.95, color=CIAN, ancho=.24, punteada=True),      # primero CAMINA a la línea; luego sale
           dict(tipo="ruta", sigue="qb", de=S + .5, a=TM.ATRAPA, t0=14.04, dur=2.4, color=CIAN, ancho=.42),
           dict(tipo="ruta", sigue="wr2", de=S, a=S + 2.8, t0=17.28, dur=1.6, color=CIAN, ancho=.22, punteada=True),
           dict(tipo="ruta", sigue="wr1", de=S, a=S + 2.6, t0=18.36, dur=1.6, color=CIAN, ancho=.22, punteada=True),
           dict(tipo="arco", de=[42.4, 2.0, 4.2], a=[51.0, 1.25, 9.9], alto=1.6, t0=20.88, dur=1.6, t1=DUR + 1, color="#e9fbff")]
    T.capa(dict(tipo="holo_nfl", items=it))
    T.cam(0, x=47.0, z=1.0, y=1, dist=30, incl=82, giro=-90, fov=40)    # cenital que gira y baja hacia la jugada dibujada
    T.cam(28, x=48.0, z=2.0, y=1, dist=23, incl=62, giro=-10, fov=40)
    return guardar(T)


TODAS = [br01, br02, br03, br04, br05, br06, br07, br08, br09, br10, br11, br12]

if __name__ == "__main__":
    for f in TODAS:
        print(f())
