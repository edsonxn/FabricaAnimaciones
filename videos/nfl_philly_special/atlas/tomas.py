# -*- coding: utf-8 -*-
"""Tomas Atlas 3D de nfl_philly_special (Snap Theory, Kit NFL §13 de docs/estilo_atlas3d.md) — Gavilán, 20-dic-2026.

  PYTHONUTF8=1 python videos/nfl_philly_special/atlas/tomas.py      → atlas/tomas/<Tn>.json
Datos de la jugada y fuentes: atlas/investigacion_jugada.md (manda el NFL Gamebook oficial, [F1]).

T1_philly (toma de PRUEBA, §R78): el Philly Special entero a velocidad real (≈ 8 s), REBOBINADO holográfico al instante en que
Burton suelta el balón, y CONGELADO con giro de cámara alrededor de la jugada mientras el holograma la desarma.
Ofensiva = PHI ataca hacia +x; línea de golpeo en la NE 1 (x = 49); su derecha = +z.
Decisiones sin fuente (anotadas en ESTADO.md § Atlas): balón entre hashes (z = 0); los 11 de NE = titulares de [F1] con el
frente/cobertura de gol más probable; posiciones exactas de linieros y defensas por dirección (nadie las publica).
"""
import os
import sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, R)
sys.path.insert(0, os.path.join(R, "nucleo", "atlas3d", "nfl"))
from nucleo.atlas3d.nfl.nfl import Toma, EQUIPOS, jugador, CIAN, NARANJA, MODELO_JUGADOR  # noqa: E402
import nucleo.atlas3d.nfl.nfl as NFL  # noqa: E402
NFL.FOTOS = "/videos/nfl_philly_special/atlas/fotos/"     # 20-dic: globos con foto (Wikimedia Commons, las deja el director)

AQUI = os.path.dirname(os.path.abspath(__file__))
EQ = {"PHI": EQUIPOS["PHI_verde"], "NE": EQUIPOS["NE_blanco"]}
LOS = 49.0                      # línea de golpeo (NE 1)
SNAP = 4.6                      # t de jugada del snap (el «tiempo de jugada» arranca con Foles en escopeta; real 0:38 [F1])
REL = 7.35                      # Burton suelta el balón (instante que se congela)
ATRAPA = 8.25                   # Foles atrapa en la línea de gol, lado derecho [F5]
FIN = 11.0                      # todos quietos en su último punto


def ol(id, num, nombre, z, piel, bloqueo_dz=-1.0):
    """liniero: stance de 3 apoyos y al snap da un paso de bloqueo de carrera hacia la izquierda (vende el barrido)."""
    x0 = LOS - .75
    return jugador(id, "PHI", num, nombre, "OL", [[0, x0, z], [SNAP, x0, z], [SNAP + .45, x0 + .45, z + bloqueo_dz * .5],
                                                  [SNAP + 1.6, x0 + .45, z + bloqueo_dz], [FIN, x0 + .5, z + bloqueo_dz]],
                   poses=[[-9, "stance3"], [SNAP, "bloquea", {"dur": 3, "quieto": True}]], mira=[[-9, 90]], piel=piel)


def dl(id, num, nombre, z, piel, dz=0.0, mano="L"):
    x0 = LOS + .85
    return jugador(id, "NE", num, nombre, "DL", [[0, x0, z], [SNAP, x0, z], [SNAP + .5, x0 - .15, z + dz * .4], [SNAP + 1.8, x0 - .25, z + dz], [FIN, x0 - .3, z + dz]],
                   poses=[[-9, "stance3", {"mano": mano}], [SNAP + .05, "bloquea", {"dur": 3, "quieto": True}]], mira=[[-9, -90]], piel=piel)


def reparto():
    """los 22 del Philly Special (t de JUGADA) + el balón. Lo comparten T1, T2a, T2b, T3a y T3b."""
    js = []
    # ---------------- OFENSIVA (PHI, verde medianoche) — alineación [F5]
    js += [ol("lt", 72, "Vaitai", -2.8, "#5e3b26"), ol("lg", 61, "Wisniewski", -1.4, "#e0b896"),
           ol("rg", 79, "Brooks", 1.4, "#4a2e1e"), ol("rt", 65, "Johnson", 2.8, "#e0b896")]
    # centro Kelce: snap directo a Clement [F2][F4]
    js.append(jugador("c", "PHI", 62, "Kelce", "OL", [[0, LOS - .55, 0], [SNAP, LOS - .55, 0], [SNAP + .5, LOS - .2, -.6], [FIN, LOS + .1, -1.1]],
                      poses=[[-9, "centro"], [SNAP + .12, "bloquea", {"dur": 3, "quieto": True}]], mira=[[-9, 90]], piel="#e0b896"))
    # Foles: escopeta → camina a la línea fingiendo un audible → detrás del RT Lane Johnson [F2][F5]; quieto un instante y sale
    # a la derecha; atrapa en la línea de gol [F5][F7][F9]
    js.append(jugador("qb", "PHI", 9, "Foles", "QB",
                      [[0, 44.5, 0], [.5, 44.5, 0], [3.7, 47.4, 2.6], [SNAP + .55, 47.5, 2.8], [SNAP + 1.5, 48.4, 5.6],
                       [SNAP + 2.6, 49.8, 8.6], [ATRAPA - .25, 50.75, 9.65], [ATRAPA, 51.0, 9.9], [ATRAPA + .5, 51.6, 10.2], [FIN, 52.0, 10.4]],
                      poses=[[-9, "escopeta"], [.5, "corre"], [1.0, "apunta", {"dur": .9}], [2.2, "apunta", {"dur": .9}], [3.6, "erguido"], [3.72, "pitch", {"dur": .6}], [4.35, "erguido"], [SNAP + .55, "corre"],
                             [ATRAPA - .55, "atrapa", {"dur": .95}], [ATRAPA + .55, "celebra", {"dur": 1.2}]],
                      mira=[[-9, 90], [.5, None], [1.0, 70], [2.2, 110], [3.7, [48.25, 2.8]], [4.4, 120], [SNAP + .55, None], [ATRAPA - .7, [42.3, 4.2]], [ATRAPA + .45, None]],
                      piel="#e0b896", alto=1.02))
    # Clement: pistol detrás de Foles [F5][F6]; recibe el snap directo, corre a la izquierda y entrega hacia atrás a Burton [F2][F5]
    js.append(jugador("rb", "PHI", 30, "Clement", "RB",
                      [[0, 42.5, 0], [SNAP + .45, 42.5, 0], [SNAP + .8, 42.6, -1.3], [SNAP + 1.35, 43.1, -3.4], [SNAP + 1.9, 44.0, -5.6], [FIN, 46.5, -9]],
                      poses=[[-9, "manosRodillas"], [SNAP - .2, "escopeta"], [SNAP + .4, "recibe", {"dur": .3}], [SNAP + .6, "corre"],
                             [SNAP + 1.15, "pitch", {"dur": .4}], [SNAP + 1.6, "corre"]],
                      mira=[[-9, 90], [SNAP + .6, None]], piel="#7a4e33"))
    # Burton: en el bunch, detrás de Torrey Smith [F5][F7]; reversa por detrás de la formación hacia la derecha, recibe en la NE 8 [F8]
    # [Neon 21-dic-2026] Ronda 3: mayor separación en el pitch (2.4 yd detrás de Clement) para que el vuelo del balón se lea limpio
    js.append(jugador("te2", "PHI", 88, "Burton", "TE",
                      [[0, 47.0, -7.4], [SNAP, 47.0, -7.4], [SNAP + .7, 43.9, -6.2], [SNAP + 1.45, 41.1, -2.0], [SNAP + 1.95, 41.3, 1.0],
                       [REL - .3, 42.1, 3.6], [REL, 42.3, 4.2], [REL + .6, 42.6, 4.6], [FIN, 42.8, 4.8]],
                      poses=[[-9, "stance2"], [SNAP + .05, "corre"], [SNAP + 1.38, "recibe", {"dur": .3, "mezcla": .15}], [SNAP + 1.58, "corre"],
                             [REL - .55, "lanza", {"dur": 1.1}], [REL + .9, "erguido"]],
                      mira=[[-9, 90], [SNAP + .05, None], [REL - .5, [51.0, 9.9]], [REL + .9, None]], piel="#7a4e33"))
    # Torrey Smith (punta del bunch, en la línea): se cuela detrás de la cobertura, 2.ª lectura [F7]
    js.append(jugador("wr1", "PHI", 82, "Smith", "WR", [[0, LOS - .6, -6.6], [SNAP, LOS - .6, -6.6], [SNAP + 1.2, 52.0, -6.0], [SNAP + 2.6, 55.0, -2.5], [FIN, 56, -1]],
                      poses=[[-9, "stance2"], [SNAP, "corre"]], mira=[[-9, 90], [SNAP, None]], piel="#4a2e1e"))
    # Ertz (bunch): bloqueo [F7]
    js.append(jugador("te1", "PHI", 86, "Ertz", "TE", [[0, 47.7, -5.5], [SNAP, 47.7, -5.5], [SNAP + .6, 48.9, -6.4], [FIN, 49.4, -6.9]],
                      poses=[[-9, "stance2"], [SNAP + .05, "bloquea", {"dur": 3, "quieto": True}]], mira=[[-9, 90], [SNAP + .3, 70]], piel="#e0b896"))
    # Jeffery: solo a la derecha, fuera de la línea [F5][F16]; señuelo que se lleva a su CB [F6][F7]
    js.append(jugador("wr2", "PHI", 17, "Jeffery", "WR", [[0, LOS - 1.4, 16.5], [SNAP, LOS - 1.4, 16.5], [SNAP + 1.3, 51.5, 17.5], [SNAP + 2.8, 56.0, 20.5], [FIN, 57.5, 21.5]],
                      poses=[[-9, "stance2"], [SNAP, "corre"]], mira=[[-9, 90], [SNAP, None]], piel="#4a2e1e", alto=1.04))
    # ---------------- DEFENSA (NE, blanco) — titulares de [F1]; frente de gol y cobertura = dirección (sin fuente)
    js += [dl("de1", 98, "Flowers", 4.4, "#5e3b26", dz=-1.4, mano="R"), dl("dt1", 93, "Guy", 1.0, "#4a2e1e", dz=-.6),
           dl("dt2", 90, "Brown", -1.1, "#5e3b26", dz=-1.0), dl("de2", 92, "Harrison", -4.2, "#4a2e1e", dz=-1.2)]
    # Van Noy (#53): el más cercano a Foles, llega TARDE [F5]: primero muerde la carrera a la izquierda, luego vuelve
    js.append(jugador("lb1", "NE", 53, "Van Noy", "LB",
                      [[0, 51.4, 5.0], [SNAP, 51.4, 5.0], [SNAP + .8, 50.9, 3.2], [SNAP + 1.6, 50.6, 2.4], [REL, 51.3, 3.3], [ATRAPA, 51.2, 4.3], [FIN, 51.0, 5.8]],
                      poses=[[-9, "listo"], [SNAP, "corre"]], mira=[[-9, -90], [SNAP, None], [SNAP + 1.0, [42.3, 4.0]], [REL + .4, None]], piel="#e0b896"))
    # Roberts (#52): sigue a Clement [F5] (el Inquirer escribe «Elandon Brooks»: no existe en NE)
    js.append(jugador("lb2", "NE", 52, "Roberts", "LB",
                      [[0, 51.5, -1.6], [SNAP, 51.5, -1.6], [SNAP + .9, 50.4, -4.6], [SNAP + 1.8, 49.8, -6.8], [FIN, 49.5, -7.5]],
                      poses=[[-9, "listo"], [SNAP, "corre"]], mira=[[-9, -90], [SNAP, None]], piel="#4a2e1e"))
    # Gilmore (#24) con Jeffery (probable: lo cubrió en el 3.º down [F1]); se va con él [F7]
    js.append(jugador("cb1", "NE", 24, "Gilmore", "DB",
                      [[0, 50.6, 16.2], [SNAP, 50.6, 16.2], [SNAP + 1.3, 52.6, 17.4], [SNAP + 2.8, 56.6, 20.0], [FIN, 58, 21]],
                      poses=[[-9, "listo"], [SNAP, "corre"]], mira=[[-9, -90], [SNAP + .7, None]], piel="#4a2e1e"))
    # Rowe (#25) sobre la punta del bunch
    js.append(jugador("cb2", "NE", 25, "Rowe", "DB", [[0, 50.6, -8.0], [SNAP, 50.6, -8.0], [SNAP + 1.0, 51.0, -7.6], [SNAP + 2.6, 52.6, -5.9], [FIN, 53.4, -4.6]],
                      poses=[[-9, "listo"], [SNAP, "corre"]], mira=[[-9, -90], [SNAP + .5, None]], piel="#5e3b26"))
    # Chung (#23) muerde el barrido y vuelve tarde por Burton
    js.append(jugador("s1", "NE", 23, "Chung", "DB", [[0, 51.3, -5.0], [SNAP, 51.3, -5.0], [SNAP + 1.0, 52.4, -3.4], [SNAP + 1.6, 50.6, -3.9], [SNAP + 2.0, 48.4, -4.0], [REL, 46.6, -1.2], [FIN, 45.6, 2.2]],
                      poses=[[-9, "listo"], [SNAP, "corre"]], mira=[[-9, -90], [SNAP, None]], piel="#c79a7a"))
    # McCourty (#32) en el centro de la zona de anotación
    js.append(jugador("s2", "NE", 32, "McCourty", "DB", [[0, 54.0, -2.5], [SNAP, 54.0, -2.5], [SNAP + 1.3, 52.8, -3.4], [REL, 52.4, -.6], [FIN, 52.4, 1.5]],
                      poses=[[-9, "listo"], [SNAP, "corre"]], mira=[[-9, -90], [SNAP, None]], piel="#4a2e1e"))
    # Harmon (#30): lado derecho de la zona, rompe hacia Burton
    js.append(jugador("s3", "NE", 30, "Harmon", "DB", [[0, 53.0, 7.6], [SNAP, 53.0, 7.6], [SNAP + 1.2, 52.5, 5.4], [REL, 52.3, 1.8], [FIN, 51.8, 2.4]],
                      poses=[[-9, "listo"], [SNAP, "corre"]], mira=[[-9, -90], [SNAP, None]], piel="#e0b896"))

    # balón: en manos de Kelce → snap directo a Clement → pitch legible en vuelo corto a Burton → pase a Foles [Neon Ronda 3]
    balon = [dict(t0=-9, t1=SNAP, de="c", mano="dos"),
             dict(t0=SNAP, t1=SNAP + .42, de="c", a="rb", alto=.42, espiral=True, manoDe="dos", manoA="dos"),
             dict(t0=SNAP + .42, t1=SNAP + 1.22, de="rb", mano="dos"),
             dict(t0=SNAP + 1.22, t1=SNAP + 1.54, de="rb", a="te2", alto=.95, espiral=False, manoDe="R", manoA="dos"),
             dict(t0=SNAP + 1.54, t1=REL, de="te2", mano="R"),
             dict(t0=REL, t1=ATRAPA, de="te2", a="qb", alto=2.5, espiral=True, manoDe="R", manoA="dos"),
             dict(t0=ATRAPA, t1=99, de="qb", mano="dos")]
    import encuadre                                            # nadie atraviesa a nadie (22-dic)
    encuadre.separa(js, ("qb", "rb", "te2", "wr2", "lb1"))
    return js, balon


def estadio_dia(**kw):
    """U.S. Bank Stadium DE DÍA (20-dic, el usuario: «que se vea que es de día… pasto real… sombras»; el partido fue de noche:
    RECREACIÓN, decisión suya). Zona azul marino = la que ataca PHI."""
    return Toma.estadio(dia=True, zonas=dict(der=dict(color="#0b2347", color2="rgba(200,16,46,.07)"), izq=dict(color="#004c54", color2="rgba(165,172,175,.06)")), publico=dict(densidad=.93), **kw)


def luz_dia(T, sat=1.1, desenfoque=3.0):
    """sol alto en ángulo (sombras duras y definidas), relleno de cielo, AO marcada, bruma clara; grado de videojuego moderno."""
    T.E["sol"] = [-56.0, 46.0, 40.0]      # ~34° de altura, de 3/4: sombras largas y duras
    T.escena(ambientacion=dict(ao=.8, bruma=.05, brumaColor="#c9d5df", tinte=[1.03, 1.0, .96], sat=sat, contraste=1.16, vineta=.22),
             desenfoque=desenfoque, focoRango=.14, sombra={"min": 6}, bloom=.6)


def estadio_cinematico(**kw):
    """[Neon 21-dic-2026] U.S. Bank Stadium Nocturno Cinemático (Super Bowl LII / Prime Vision): pasto 3D con franjas de alto contraste,
    LEDs perimetrales animados, focos cenitales volumétricos, flashes del público y utilería 3D de banda."""
    return Toma.estadio(cinematico=True, zonas=dict(der=dict(color="#0a1f3d", color2="rgba(200,16,46,.09)"),
                                                    izq=dict(color="#003d44", color2="rgba(165,172,175,.08)")),
                        publico=dict(densidad=.95, flashes=True), **kw)


def luz_cinematica(T, sat=1.18, desenfoque=3.2, bloom=0.30, focoRango=.13):
    """[Neon 21-dic-2026] Ronda 5: Iluminación dramática nocturna Super Bowl + DoF cinematográfica real."""
    T.E["sol"] = [-46.0, 54.0, 36.0]
    T.escena(ambientacion=dict(ao=.88, bruma=.04, brumaColor="#09111e", tinte=[1.02, 1.0, .98], sat=sat, contraste=1.18, vineta=.28),
             desenfoque=desenfoque, focoRango=focoRango, sombra={"min": 6}, bloom=bloom)


def T1():
    # [Neon 21-dic-2026] Ronda 5: AAA Super Bowl (Jumbotron en cuadro, Bullet-Time Prime Vision con cota 3D, balón limpio, DoF, pirotecnia TD)
    T = Toma("T1_philly", 0, 42.5)
    js, balon = reparto()
    PAUSA = REL + .25                                # balón en el aire, a medio camino (u = 0.278)
    # Speed-ramp energético al salir del freeze (21.55 -> 22.72 catch exacto)
    reloj = [[0, 0], [5.9, .5], [11.3, SNAP], [16.4, REL], [17.4, PAUSA], [21.55, PAUSA], [22.72, ATRAPA], [26.9, 10.6],
             [28.0, .25], [42.5, .25]]
    # Luz teatral en Bullet-Time (baja a 0.34 para resaltar spotlight sobre Foles y balón hero) y estalla en el TD (22.72)
    luz_estadio = [[0, 1.0], [17.1, 1.0], [17.5, .34], [21.5, .34], [22.0, 1.05], [22.72, 1.22], [25.5, 1.08], [42.5, 1.0]]
    T.capa(estadio_cinematico(luz=luz_estadio, tdEn=22.72))
    T.capa(dict(tipo="jugadores_nfl", modelo=MODELO_JUGADOR, equipos=EQ, jugadores=js, balon=balon, reloj=reloj, estelaColor="#ffd25a"))
    # [Neon 21-dic-2026] Ronda 6: Confeti 3D en 3 profundidades (estadio + primer plano grande con bokeh cerca de cámara)
    T.capa(dict(tipo="utileria_nfl", items=[
        dict(tipo="confeti", centro=[51.5, .6, 9.5], radio=12, alto=13, n=2200, colores=["#00e6a8", "#ffd24a", "#ffffff", "#29d3ff"], t0=22.70, caida=2.7),
        dict(tipo="confeti", centro=[47.5, 1.5, 11.2], radio=6.5, alto=8.5, n=420, escala=2.1, colores=["#00e6a8", "#ffd24a", "#ffffff"], t0=22.72, caida=3.3, semilla=77)
    ]))

    # Foles congelado (t de jugada PAUSA) ≈ (49,95, 8,4): objetivo de la órbita
    FX, FZ = 50.25, 9.1
    of = ["lt", "lg", "c", "rg", "rt", "qb", "rb", "te1", "wr1", "te2", "wr2"]
    de = ["de1", "dt1", "dt2", "de2", "lb1", "lb2", "cb1", "cb2", "s1", "s2", "s3"]
    # ---------------- HOLOGRAMA (tiempos de ESCENA; narrativa táctica continua sin segundos muertos)
    it = [
        # Línea de golpeo (LOS) cian + Línea de gol dorada pulsante
        dict(tipo="ruta", puntos=[[LOS, -26.5], [LOS, 26.5]], t0=0.4, dur=.8, t1=16.8, color=CIAN, ancho=.20, flecha=False),
        dict(tipo="ruta", puntos=[[50.1, -26.5], [50.1, 26.5]], t0=0.6, dur=.8, t1=25.5, color="#ffd24a", ancho=.28, flecha=False, op=[[0.6, .85], [22.72, 1.0], [25.5, .3]]),
        # Pre-snap y snap (ondas de choque limpias)
        dict(tipo="zona", sigue="qb", r=1.5, t0=5.9, t1=10.8, color=CIAN, cil=False),
        dict(tipo="zona", sigue="c", r=1.2, t0=11.1, t1=12.6, color=CIAN, cil=False),
        dict(tipo="zona", sigue="rb", r=1.4, t0=11.2, t1=13.4, color=CIAN, cil=False),
        dict(tipo="onda", x=45.0, z=0.0, t0=11.3, t1=12.6, color=CIAN, radio=16, op=[[11.3, .85], [12.5, 0]]),
        # Reversa / Handoff en t=13.55s: pulso dorado limpio (sin puntos amarillos artificiales flotando)
        dict(tipo="onda", x=42.8, z=-2.9, t0=13.55, t1=14.7, color="#ffd24a", radio=14, op=[[13.55, .9], [14.6, 0]]),
        # Narrativa táctica continua 11.7-17.4s (radar AAA + lock-on a Foles + defensa engañada)
        dict(tipo="ruta", sigue="rb", de=SNAP + .4, a=SNAP + 1.8, t0=11.7, dur=1.4, t1=16.8, color=CIAN, ancho=.28),
        dict(tipo="ruta", sigue="te2", de=SNAP, a=REL, t0=13.6, dur=2.6, t1=17.3, color="#ffd24a", ancho=.32),
        dict(tipo="ruta", sigue="qb", de=SNAP + .55, a=ATRAPA, t0=13.9, dur=2.7, t1=22.4, color="#00f0b5", ancho=.38),
        dict(tipo="cono", sigue="te2", radio=16.5, angulo=44, dir=[[13.8, -110], [15.0, -48], [16.4, -36]], t0=14.0, t1=17.4, color="#ffd24a"),
        dict(tipo="lectura", de="te2", a="qb", t0=15.4, t1=17.4, color="#00f0b5"),
        dict(tipo="ruta", sigue="lb2", de=SNAP, a=SNAP + 1.8, t0=13.5, dur=1.1, t1=17.5, color="#ff4d24", ancho=.32),
        dict(tipo="ruta", sigue="s1", de=SNAP, a=SNAP + 1.8, t0=13.9, dur=1.1, t1=17.5, color="#ff4d24", ancho=.30),
        dict(tipo="ruta", sigue="lb1", de=SNAP, a=SNAP + 1.6, t0=14.2, dur=1.0, t1=17.5, color="#ff4d24", ancho=.32),
        # Tarjetas AR compactas con cortes mecánicos limpios (sin ghosting en 13.5s)
        dict(tipo="etiqueta", sigue="qb", titulo="NICK FOLES", sub="#9 QB · FAKE AUDIBLE", t0=6.3, t1=10.6, color=CIAN, alto=.095),
        dict(tipo="etiqueta", sigue="rb", titulo="COREY CLEMENT", sub="#30 RB · DIRECT SNAP", t0=11.55, t1=13.15, color=CIAN, alto=.095),
        dict(tipo="etiqueta", sigue="te2", titulo="TREY BURTON", sub="#88 TE · REVERSE PASS", t0=13.8, t1=16.8, color="#ffd24a", alto=.095),
    ]
    # Bullet-Time Prime Vision (17.4-21.55s): balón SIEMPRE en cuadro, anillos helicoidales, 1.2s AIR sin choque con NICK FOLES, cota láser a #53
    it += [dict(tipo="foco", sigue="qb", t0=17.4, t1=22.0, color="#b8f4ff", rTop=.75, rBot=4.2, luzK=16.5)]
    it += [dict(tipo="marca", sigue=i, simbolo="X", color="#ff4d24", t0=17.6 + k * .04, t1=21.5) for k, i in enumerate(de)]
    it += [dict(tipo="zona", sigue="qb", r=3.1, t0=17.7, t1=22.5, color=CIAN, altoCil=1.05),
           dict(tipo="arco", de=[42.3, 1.35, 4.2], a=[51.0, 1.35, 9.9], alto=1.6, t0=17.5, dur=.70, t1=22.4, color="#ffb830", colorCore="#fff9e0", gapU=0.278, gapR=0.088, espiralU=0.278, tag="1.2s AIR · 18 MPH", tagU=0.21, tagT1=21.35),
           dict(tipo="medida", de="lb1", a="qb", t0=18.0, t1=21.45, color="#00f0b5", texto="4.5 YDS SEPARATION"),
           dict(tipo="etiqueta", sigue="qb", titulo="NICK FOLES", sub="#9 QB · WIDE OPEN", t0=18.0, t1=20.0, color=CIAN, alto=.090, sube=.62),
           dict(tipo="lectura", de="lb1", a="te2", t0=19.0, t1=21.45, color="#ff4d24")]
    # Clímax Touchdown (22.72-25.5s): endzone integrada + chorros de luz + doble onda + chispas GRANDES hacia arriba (cero ruido detrás de #9)
    it += [dict(tipo="endzone_td", t0=22.72, t1=26.2, z=5.2),
           dict(tipo="pilares_td", t0=22.72, t1=26.2, colores=["#00e6a8", "#ffd24a"]),
           dict(tipo="onda", x=51.0, z=9.9, t0=22.72, t1=24.8, color="#ffd24a", radio=28, op=[[22.72, .95], [24.7, 0]]),
           dict(tipo="onda", x=51.0, z=9.9, t0=22.92, t1=25.2, color="#00e6a8", radio=34, op=[[22.92, .85], [25.1, 0]]),
           dict(tipo="chispas", x=51.0, y=1.8, z=9.9, t0=22.74, color="#ffd24a", n=48, tam=.44, semilla=11, sinFlash=True),
           dict(tipo="chispas", x=51.0, y=1.9, z=9.9, t0=22.78, color="#00e6a8", n=38, tam=.40, semilla=23, sinFlash=True)]
    # «player by player»: la formación rebobinada se marca jugador a jugador, luego la defensa
    it += [dict(tipo="marca", sigue=i, simbolo="O", t0=28.4 + k * .42, t1=42.4) for k, i in enumerate(of)]
    it += [dict(tipo="marca", sigue=i, simbolo="X", t0=33.2 + k * .1, t1=42.4) for k, i in enumerate(de)]
    # «to find the exact moment New England lost it» → los recorridos reales se dibujan
    it += [dict(tipo="ruta", sigue="rb", de=SNAP + .4, a=SNAP + 1.3, t0=35.3, dur=.8, color=CIAN, ancho=.28),
           dict(tipo="ruta", sigue="te2", de=SNAP, a=REL, t0=35.9, dur=1.3, color=CIAN, ancho=.34),
           dict(tipo="ruta", sigue="qb", de=SNAP + .5, a=ATRAPA, t0=37.0, dur=1.2, color=CIAN, ancho=.42),
           dict(tipo="ruta", sigue="wr2", de=SNAP, a=SNAP + 2.8, t0=37.6, dur=.9, color=CIAN, ancho=.22, punteada=True),
           dict(tipo="ruta", sigue="lb1", de=SNAP, a=REL, t0=38.4, dur=.9, color=NARANJA, ancho=.26)]
    # «They had run it themselves» → pulso naranja desde la defensa
    it += [dict(tipo="onda", x=52.0, z=0.0, t0=40.0, t1=42.5, color=NARANJA, radio=45, op=[[40.0, .9], [42.5, .2]])]
    T.capa(dict(tipo="holo_nfl", items=it))

    luz_cinematica(T, sat=[[0, 1.18], [17.2, 1.18], [17.6, .74], [21.55, .74], [22.0, 1.26], [26.9, 1.22], [28.0, 1.05]],
                   desenfoque=[[0, 3.8], [16.8, 3.8], [17.7, 8.0], [21.55, 8.0], [22.72, 6.4], [26.4, 4.8], [28.0, 3.2]], bloom=0.30, focoRango=.12)
    # ---------------- CÁMARA (Ronda 6: estadio/LEDs/god rays visibles desde t=10.0s, balón SIEMPRE en cuadro en freeze, Jumbotron íntegro en TD)
    T.cam(0.0, x=49.0, z=3.4, y=1.0, dist=24.0, incl=37, giro=30, fov=38)
    T.cam(5.6, x=46.0, z=1.2, y=.9, dist=16.5, incl=24, giro=-40, fov=38)
    T.cam(9.6, x=46.8, z=-0.6, y=1.45, dist=20.2, incl=18, giro=-132, fov=38)
    # B (11,3-16,4): push-in en el snap + estadio nocturno con LEDs, palcos y haces visibles desde el segundo 10
    T.cam(11.4, x=45.6, z=-1.4, y=1.45, dist=18.2, incl=17, giro=-195, fov=37)
    T.cam(14.4, x=44.8, z=-0.2, y=1.45, dist=17.4, incl=16, giro=-188, fov=37)
    T.cam(16.4, x=46.6, z=3.8, y=1.50, dist=16.5, incl=15, giro=-168, fov=36)
    # C (17,4-21,55): BULLET-TIME Matrix — órbita centrada en el punto medio BALÓN↔FOLES (balón en tercio izq., #9 en tercio der., NUNCA sale de cuadro)
    T.cam(17.6, x=46.8, z=6.6, y=1.60, dist=16.8, incl=15, giro=-148, fov=36)
    T.cam(19.6, x=47.5, z=7.5, y=1.70, dist=14.4, incl=13, giro=-96, fov=36)
    T.cam(21.55, x=48.1, z=7.9, y=1.75, dist=13.4, incl=12, giro=-56, fov=36)
    # D (21,55-26,9): Snap-back push-in al catch (22.72) + hero shot del TD con Jumbotron COMPLETO y pirotecnia detrás del poste
    T.cam(22.72, x=51.4, z=9.4, y=2.15, dist=10.6, incl=9, giro=-12, fov=38)
    T.cam(25.0, x=52.6, z=8.2, y=2.20, dist=11.8, incl=12, giro=36, fov=38)
    T.cam(26.6, x=48.5, z=5.0, y=1.0, dist=22.0, incl=30, giro=-25, fov=36)
    # E (26,9-42,5): vista alta all-22
    T.cam(28.4, x=50.4, z=1.5, y=1.0, dist=29.0, incl=67, giro=-68, fov=40)
    T.cam(33.0, x=50.0, z=1.5, y=1.0, dist=28.0, incl=69, giro=-92, fov=40)
    T.cam(37.5, x=47.2, z=2.0, y=1.0, dist=28.0, incl=46, giro=-118, fov=36)
    T.cam(42.5, x=47.0, z=1.0, y=1.0, dist=40.0, incl=36, giro=-142, fov=40)
    T.E["anclas"] = {}
    return T.guarda(os.path.join(AQUI, "tomas", "T1_philly.json"))


def estilo_congelado(T, sat=.95):
    """campo congelado (pizarra viva): la misma luz de día, color apenas apagado para que el holograma mande."""
    T.capa(estadio_dia())
    luz_dia(T, sat=sat, desenfoque=2.6)


def T2a():
    """formacion 150,0-197,0 (global): el campo congelado se arma pieza por pieza al ritmo de la voz (timeline.json).
    Las tarjetas del director (Kelce, Clement, Burton, Jeffery) van a la DERECHA (x≈.83): la acción va al centro-izquierda."""
    G0 = 150.0
    T = Toma("T2a_formacion", 0, 47.0)
    js, balon = reparto()
    ap = {"lt": 154.9, "lg": 155.05, "c": 155.2, "rg": 155.35, "rt": 155.5,            # «Five linemen»
          "qb": 160.3, "rb": 164.2,                                                  # «Nick Foles…» «Corey Clement…»
          "wr1": 170.1, "te1": 171.2, "te2": 174.5,                                  # «Torrey Smith, Zach Ertz… Trey Burton»
          "wr2": 177.3}                                                              # «Alone on the right…»
    de = ["de1", "dt1", "dt2", "de2", "lb1", "lb2", "cb1", "cb2", "s1", "s2", "s3"]
    for k, i in enumerate(de):
        ap[i] = 179.6 + k * .08                                                      # la defensa entra antes de «Now watch the quarterback»
    for j in js:
        j["aparece"] = ap[j["id"]] - G0
    reloj = [[0, 0], [34.0, 0], [34.4, .5], [38.0, 2.2], [41.8, 3.7], [47.0, 3.85]]   # Foles grita (184,4) y camina a Johnson (189-191,8)
    estilo_congelado(T)
    T.capa(dict(tipo="jugadores_nfl", modelo=MODELO_JUGADOR, equipos=EQ, jugadores=js, balon=balon, reloj=reloj, balonAparece=5.3))
    L = lambda g: g - G0
    it = [dict(tipo="ruta", puntos=[[LOS - .4, -27], [LOS - .4, 27]], t0=1.2, dur=1.6, t1=47, color=CIAN, ancho=.16, punteada=True)]   # la línea de golpeo
    it += [dict(tipo="marca", sigue=i, simbolo="O" if i not in de else "X", t0=ap[i] - G0 + .25, t1=47) for i in ap]
    it += [dict(tipo="zona", sigue="c", r=1.4, t0=L(156.1), t1=L(160.0), color=CIAN),
           dict(tipo="zona", sigue="qb", r=1.4, t0=L(160.5), t1=L(164.1), color=CIAN),
           dict(tipo="zona", sigue="rb", r=1.4, t0=L(164.4), t1=L(167.8), color=CIAN),
           dict(tipo="zona", x=47.4, z=-6.5, r=2.7, t0=L(169.0), t1=L(177.0), color=CIAN),                       # «a tight bunch»
           dict(tipo="zona", sigue="wr2", r=1.6, t0=L(177.5), t1=L(181.3), color=CIAN),
           dict(tipo="ruta", puntos=[[LOS - .2, 3.7], [LOS - .2, 15.5]], t0=L(178.0), dur=.9, t1=L(181.4), color=CIAN, ancho=.12, punteada=True)]  # «alone»
    it += [dict(tipo="etiqueta", sigue="qb", titulo="NICK FOLES", sub="#9 · QB", t0=L(160.6), t1=L(164.0), color=CIAN),
           dict(tipo="etiqueta", sigue="wr1", titulo="TORREY SMITH", sub="#82 · WR", t0=L(170.2), t1=L(174.4), color=CIAN),
           dict(tipo="etiqueta", sigue="te1", titulo="ZACH ERTZ", sub="#86 · TE", t0=L(171.4), t1=L(174.4), color=CIAN),
           dict(tipo="etiqueta", sigue="qb", titulo="NICK FOLES", sub="#9 · QB", t0=L(183.6), t1=L(191.1), color=CIAN, sobre=-.1, guia=.1),
           dict(tipo="etiqueta", sigue="qb", titulo="NICK FOLES", sub="#9 · QB", t0=L(194.2), t1=47, color=CIAN, sobre=-.1, guia=.1),
           dict(tipo="etiqueta", sigue="rt", titulo="LANE JOHNSON", sub="#65 · RT", t0=L(191.4), t1=L(193.9), color=CIAN, sobre=-.1, guia=.1)]
    # «starts shouting and pointing»: ondas cortas que salen de Foles
    it += [dict(tipo="onda", x=44.6, z=.1, t0=L(185.2), t1=L(186.6), color=CIAN, radio=7, op=[[L(185.2), .9], [L(186.6), 0]]),
           dict(tipo="onda", x=45.2, z=.6, t0=L(186.1), t1=L(187.6), color=CIAN, radio=7, op=[[L(186.1), .9], [L(187.6), 0]])]
    T.capa(dict(tipo="holo_nfl", items=it))
    # ---------------- CÁMARA (sujeto al centro-izquierda: el objetivo se corre ~4 yd a la DERECHA de pantalla)
    T.cam(0.0, x=47.0, z=3.0, y=1.0, dist=44.0, incl=62, giro=200, fov=38)
    T.cam(4.6, x=46.0, z=1.5, y=1.0, dist=30.0, incl=46, giro=208, fov=38)
    T.cam(6.2, x=45.8, z=1.6, y=1.0, dist=12.5, incl=28, giro=214, fov=38)
    T.cam(9.8, x=45.5, z=1.6, y=1.0, dist=12.5, incl=26, giro=218, fov=38)
    T.cam(11.0, x=41.8, z=1.6, y=1.0, dist=11.5, incl=24, giro=222, fov=38)
    T.cam(17.6, x=41.6, z=1.4, y=1.0, dist=12.0, incl=23, giro=226, fov=38)
    T.cam(19.4, x=44.8, z=-4.9, y=1.0, dist=13.5, incl=26, giro=205, fov=38)
    T.cam(26.4, x=44.6, z=-4.8, y=1.0, dist=14.0, incl=26, giro=200, fov=38)
    T.cam(28.0, x=45.7, z=18.9, y=1.0, dist=15.0, incl=28, giro=232, fov=38)
    T.cam(31.2, x=45.9, z=18.4, y=1.0, dist=14.0, incl=27, giro=236, fov=38)
    T.cam(33.8, x=44.6, z=2.2, y=1.0, dist=17.0, incl=28, giro=262, fov=38)
    T.cam(38.0, x=45.8, z=2.6, y=1.0, dist=13.0, incl=22, giro=296, fov=38)
    T.cam(41.6, x=47.7, z=2.4, y=1.15, dist=9.6, incl=15, giro=342, fov=38)        # de lado: Foles y Johnson lado a lado (revisor)
    T.cam(47.0, x=47.7, z=2.4, y=1.15, dist=9.0, incl=13, giro=350, fov=38)
    T.E["anclas"] = {}
    return T.guarda(os.path.join(AQUI, "tomas", "T2a_formacion.json"))


def T2b():
    """formacion 197,0-235,0 (global): blanco legal · «seven on the line… only six» (el conteo es NUESTRO) · Jeffery señala
    al juez de línea. Arriba (y≈.30) el director pone «ILLEGAL?» en «They lined up wrong» y abajo-izq. el cintillo de Pereira."""
    G0 = 197.0
    T = Toma("T2b_linea", 0, 38.0)
    js, balon = reparto()
    L = lambda g: g - G0
    # Jeffery con reloj PROPIO (la jugada sigue congelada): señala al juez «again and again» (229,2-231,8)
    jef = next(j for j in js if j["id"] == "wr2")
    x0, z0 = jef["ruta"][0][1], jef["ruta"][0][2]
    jef.update(ruta=[[0, x0, z0], [99, x0, z0]], reloj=[[0, 0], [38, 38]],
               poses=[[-9, "stance2"], [L(229.1), "apunta", {"dur": .9}], [L(230.3), "apunta", {"dur": .9}], [L(231.5), "apunta", {"dur": .9}],
                      [L(232.6), "stance2"]],
               mira=[[-9, 90], [L(228.6), [49.0, 28.9]], [L(232.6), 90]])
    # juez de línea (sin número ni nombre: no hay fuente) en la línea de golpeo, banda de Jeffery; asiente con la mano (233,0)
    js.append(jugador("lj", "REF", "", "", "OFF", [[0, 49.0, 28.9], [99, 49.0, 28.9]],
                      poses=[[-9, "erguido"], [L(232.9), "apunta", {"dur": .7}], [L(233.8), "erguido"]],
                      mira=[[-9, [47.6, 16.5]]], reloj=[[0, 0], [38, 38]], aparece=L(227.4), colorAparece="#ffffff", piel="#c79a7a"))
    reloj = [[0, 3.85], [38, 3.85]]
    estilo_congelado(T, sat=.88)
    T.capa(dict(tipo="jugadores_nfl", modelo=MODELO_JUGADOR, equipos=dict(EQ, REF=EQUIPOS["REF"]), jugadores=js, balon=balon, reloj=reloj))
    of = ["lt", "lg", "c", "rg", "rt", "qb", "rb", "te1", "wr1", "te2", "wr2"]
    de = ["de1", "dt1", "dt2", "de2", "lb1", "lb2", "cb1", "cb2", "s1", "s2", "s3"]
    it = [dict(tipo="marca", sigue=i, simbolo="O", t0=.2, t1=38) for i in of]
    it += [dict(tipo="marca", sigue=i, simbolo="X", t0=.2, t1=38) for i in de]
    # «By stepping out of the backfield, he becomes a legal target»
    it += [dict(tipo="zona", x=44.5, z=0.0, r=1.1, t0=L(197.6), t1=L(205.8), color=NARANJA), dict(tipo="zona", sigue="qb", r=1.5, t0=L(202.2), t1=L(206.3), color=CIAN),                          # el backfield que deja
           dict(tipo="ruta", sigue="qb", de=.5, a=3.8, t0=L(200.2), dur=1.6, t1=L(206.0), color=CIAN, ancho=.3),
           dict(tipo="etiqueta", sigue="qb", titulo="LEGAL TARGET", sub="#9 · QB · OFF THE BACKFIELD", t0=L(204.2), t1=L(206.3), color=CIAN)]
    # «seven players on the line… count only six»: la línea y el conteo 1-6 (de la punta del bunch al tackle derecho)
    it += [dict(tipo="ruta", puntos=[[LOS - .4, -12], [LOS - .4, 22]], t0=L(209.0), dur=1.0, t1=L(226.0), color=CIAN, ancho=.16)]
    for k, (i, tt) in enumerate(zip(["wr1", "lt", "lg", "c", "rg", "rt"], [209.6, 209.98, 210.36, 210.74, 211.12, 211.5])):   # el 6 cae en «six» (211,5)
        pass                                                   # los números 1-6 van PINTADOS al pie de cada uno (tomas_v3.T2b)
    # «Jeffery looks a step too far back»
    it += [dict(tipo="etiqueta", sigue="wr2", titulo="7 ?", t0=L(213.5), t1=L(226.0), color=NARANJA, alto=.07),
           dict(tipo="zona", sigue="wr2", r=1.2, t0=L(213.6), t1=L(226.0), color=NARANJA),
           dict(tipo="ruta", puntos=[[x0 + .1, z0 + .9], [LOS - .45, z0 + .9]], t0=L(215.2), dur=.6, t1=L(226.0), color=NARANJA, ancho=.14)]
    # «he pointed at the line judge… and got a nod»
    it += [dict(tipo="etiqueta", sigue="wr2", titulo="ALSHON JEFFERY", sub="#17 · WR", t0=L(228.5), t1=L(233.0), color=CIAN, alto=.1),
           dict(tipo="zona", sigue="wr2", r=1.3, t0=L(228.7), t1=38, color=CIAN),
           dict(tipo="lectura", de="wr2", a="lj", t0=L(228.9), t1=38, color=CIAN),
           dict(tipo="etiqueta", sigue="lj", titulo="LINE JUDGE", t0=L(229.9), t1=38, color="#e9fbff", alto=.11)]
    T.capa(dict(tipo="holo_nfl", items=it))
    # ---------------- CÁMARA
    T.cam(0.0, x=46.0, z=5.6, y=1.0, dist=10.0, incl=15, giro=252, fov=38)
    T.cam(1.6, x=45.5, z=2.0, y=1.0, dist=17.0, incl=38, giro=262, fov=38)
    T.cam(8.0, x=46.0, z=2.5, y=1.0, dist=18.0, incl=40, giro=270, fov=38)
    # a lo largo de la línea desde la banda de Jeffery (z+): la fila se lee de frente y Jeffery queda un paso atrás
    # el conteo: desde detrás de la ofensiva y alto, la fila de la línea cruza la pantalla y los números 1-6 no se enciman
    T.cam(11.6, x=48.0, z=2.0, y=1.0, dist=24.0, incl=40, giro=262, fov=38)
    T.cam(16.0, x=48.2, z=8.5, y=1.0, dist=29.0, incl=36, giro=272, fov=38)      # abre: Jeffery (z 16,5) entra a la derecha
    # «a step too far back»: a ras, de punta a lo largo de la línea desde la banda de Jeffery
    T.cam(19.5, x=50.0, z=9.0, y=1.0, dist=28.5, incl=26, giro=276, fov=38)        # la línea entera + Jeffery a la derecha, bajo «ILLEGAL?»
    T.cam(28.0, x=50.0, z=9.5, y=1.0, dist=27.0, incl=24, giro=280, fov=38)
    # Jeffery (izq.) y el juez (der.) en el mismo cuadro, desde detrás de la ofensiva
    T.cam(30.0, x=48.3, z=22.4, y=1.0, dist=20.0, incl=19, giro=278, fov=38)
    T.cam(33.0, x=48.3, z=22.6, y=1.0, dist=18.5, incl=18, giro=282, fov=38)
    T.cam(38.0, x=48.4, z=22.4, y=1.0, dist=17.0, incl=17, giro=287, fov=38)
    T.E["anclas"] = {}
    return T.guarda(os.path.join(AQUI, "tomas", "T2b_linea.json"))


OF = ["lt", "lg", "c", "rg", "rt", "qb", "rb", "te1", "wr1", "te2", "wr2"]
DE = ["de1", "dt1", "dt2", "de2", "lb1", "lb2", "cb1", "cb2", "s1", "s2", "s3"]


def marcas_fijas(t1):
    return ([dict(tipo="marca", sigue=i, simbolo="O", t0=.2, t1=t1) for i in OF] +
            [dict(tipo="marca", sigue=i, simbolo="X", t0=.2, t1=t1) for i in DE])


def T3a():
    """jugada 235,0-288,8 (global): cámara lenta con pausas en cada idea. Tarjetas del director (Roberts 52, Van Noy 53)
    a la DERECHA: la acción va al centro-izquierda."""
    G0 = 235.0
    T = Toma("T3a_jugada", 0, 53.8)
    js, balon = reparto()
    L = lambda g: g - G0
    reloj = [[0, 3.85], [L(239.4), 3.85], [L(242.3), 4.45], [L(242.5), SNAP], [L(246.5), SNAP + .42],    # snap directo a Clement
             [L(257.3), SNAP + .42],                                                                    # PAUSA: «the hardest part»
             [L(260.2), 5.25], [L(266.5), 5.68],                                                          # Clement a la izq. + Roberts
             [L(271.6), SNAP + 1.45], [L(273.5), SNAP + 1.45],                                          # la reversa (flip a Burton)
             [L(277.0), 6.6], [53.8, 6.6]]                                                              # la defensa se da la vuelta
    estilo_congelado(T, sat=1.0)
    T.capa(dict(tipo="jugadores_nfl", modelo=MODELO_JUGADOR, equipos=EQ, jugadores=js, balon=balon, reloj=reloj))
    it = marcas_fijas(53.8)
    # «Foles is six foot six. Clement is five ten. And Kelce snaps it hard.»
    it += [dict(tipo="etiqueta", sigue="qb", titulo="6'6\"", sub="NICK FOLES", foto="foles", junto=True, t0=L(250.3), t1=L(257.2), color=CIAN),
           dict(tipo="etiqueta", sigue="rb", titulo="5'10\"", sub="COREY CLEMENT", foto="clement", junto=True, t0=L(252.3), t1=L(257.2), color=CIAN),
           dict(tipo="arco", de=[48.4, .35, 0.0], a=[42.5, 1.0, 0.0], alto=.3, t0=L(254.8), dur=.6, t1=L(257.2), color="#e9fbff")]
    # «Clement runs to his left… Roberts follows him step for step»
    it += [dict(tipo="ruta", sigue="rb", de=SNAP + .42, a=SNAP + 1.3, t0=L(257.5), dur=2.6, t1=L(273.0), color=CIAN, ancho=.3),
           dict(tipo="ruta", sigue="lb2", de=SNAP, a=SNAP + 1.3, t0=L(261.2), dur=1.2, t1=L(273.0), color=NARANJA, ancho=.26),
           dict(tipo="etiqueta", sigue="lb2", titulo="E. ROBERTS", sub="#52 · LB", t0=L(261.6), t1=L(266.4), color=NARANJA, alto=.085),
           dict(tipo="lectura", de="lb2", a="rb", t0=L(263.9), t1=L(266.4), color=NARANJA)]
    # «Burton is running the other way. Clement flips him the ball. A reverse.»
    it += [dict(tipo="zona", sigue="c", r=1.1, t0=L(241.5), t1=L(244.0), color=CIAN), dict(tipo="zona", sigue="rb", r=1.1, t0=L(241.6), t1=L(244.0), color=CIAN)]  # el snap
    it += [dict(tipo="ruta", sigue="te2", de=SNAP, a=SNAP + 1.45, t0=L(266.8), dur=1.6, t1=L(288.8), color=CIAN, ancho=.32),
           dict(tipo="ruta", sigue="te2", de=SNAP + 1.45, a=REL, t0=L(272.3), dur=.8, t1=L(288.8), color=CIAN, ancho=.22, punteada=True),
           dict(tipo="etiqueta", sigue="te2", titulo="TREY BURTON", sub="#88 · TE", t0=L(269.8), t1=L(280.0), color=CIAN)]
    # «Now the whole defense has to turn around»: la persecución que viene (punteada, naranja)
    for k, i in enumerate(["de2", "lb2", "s1", "dt2", "s2", "lb1", "s3"]):
        it.append(dict(tipo="ruta", sigue=i, de=6.6, a=REL, t0=L(277.4) + k * .12, dur=.6, t1=L(282.0), color=NARANJA, ancho=.16, punteada=True))
    # «Jeffery drags his cornerback out of the picture. Torrey Smith slips behind the coverage. He's open too.»
    it += [dict(tipo="ruta", sigue="wr2", de=SNAP, a=7.4, t0=L(281.6), dur=1.0, t1=L(288.8), color=CIAN, ancho=.22),
           dict(tipo="etiqueta", sigue="wr2", titulo="ALSHON JEFFERY", sub="#17 · WR", t0=L(280.6), t1=L(284.6), color=CIAN, alto=.09),
           dict(tipo="ruta", sigue="cb1", de=SNAP, a=7.4, t0=L(282.6), dur=1.0, t1=L(288.8), color=NARANJA, ancho=.2, punteada=True),
           dict(tipo="ruta", sigue="wr1", de=SNAP, a=7.2, t0=L(285.1), dur=1.0, t1=L(288.8), color=CIAN, ancho=.22),
           dict(tipo="zona", sigue="wr1", r=1.6, t0=L(287.0), t1=L(288.8), color=CIAN),
           dict(tipo="etiqueta", sigue="wr1", titulo="TORREY SMITH", sub="#82 · OPEN", t0=L(287.4), t1=L(288.8), color=CIAN)]
    T.capa(dict(tipo="holo_nfl", items=it))
    # ---------------- CÁMARA
    T.cam(0.0, x=45.0, z=2.0, y=1.0, dist=30.0, incl=40, giro=250, fov=38)
    T.cam(L(239.4), x=46.5, z=2.5, y=1.0, dist=16.0, incl=22, giro=225, fov=38)
    T.cam(L(242.5), x=46.0, z=.5, y=1.0, dist=14.0, incl=18, giro=200, fov=38)          # de lado: el snap va 6 yd hacia atrás
    T.cam(L(246.5), x=45.3, z=0.0, y=1.0, dist=12.0, incl=14, giro=188, fov=38)
    T.cam(L(250.0), x=44.95, z=1.3, y=.9, dist=10.5, incl=5, giro=332, fov=38)            # a ras y PERPENDICULAR a Foles-Clement: las dos estaturas
    T.cam(L(256.4), x=44.95, z=1.3, y=.9, dist=10.0, incl=6, giro=322, fov=38)
    T.cam(L(258.8), x=44.0, z=-2.0, y=1.0, dist=16.0, incl=28, giro=262, fov=38)        # Clement a la izq. (acción al centro-izq.)
    T.cam(L(261.0), x=46.6, z=-3.0, y=1.0, dist=16.0, incl=45, giro=208, fov=38)
    T.cam(L(264.8), x=46.4, z=-3.6, y=1.0, dist=15.5, incl=45, giro=204, fov=38)
    T.cam(L(267.4), x=41.0, z=0.0, y=1.0, dist=20.0, incl=34, giro=250, fov=38)         # detrás de la formación: la reversa
    T.cam(L(271.6), x=41.5, z=2.0, y=1.0, dist=18.0, incl=32, giro=246, fov=38)
    T.cam(L(273.5), x=43.0, z=1.0, y=1.0, dist=22.0, incl=40, giro=240, fov=38)
    T.cam(L(277.0), x=45.0, z=1.0, y=1.0, dist=30.0, incl=48, giro=268, fov=38)         # alto: toda la defensa da la vuelta
    T.cam(L(280.4), x=52.6, z=17.4, y=1.0, dist=15.0, incl=24, giro=346, fov=38)
    T.cam(L(284.0), x=54.2, z=18.6, y=1.0, dist=14.0, incl=22, giro=338, fov=38)        # lado lejano: Jeffery y su CB
    T.cam(L(286.4), x=52.6, z=-2.2, y=1.0, dist=17.0, incl=36, giro=282, fov=38)        # Torrey Smith detrás de la cobertura
    T.cam(53.8, x=52.6, z=-1.8, y=1.0, dist=16.5, incl=33, giro=276, fov=38)
    T.E["anclas"] = {}
    return T.guarda(os.path.join(AQUI, "tomas", "T3a_jugada.json"))


def T3b():
    """jugada 288,8-337,5 (global): Foles a la esquina · Van Noy tarde · las 4 opciones de Burton · el pase suave · TD · Chung.
    SIN placa de marcador (el director hace el flip 15→22 abajo y «TOUCHDOWN» arriba); lecturas RUN/RUN/RUN/PASS del director
    a la IZQUIERDA (x≈.24) en 297-315: Burton va al centro-derecha."""
    G0 = 288.8
    T = Toma("T3b_pase", 0, 48.7)
    js, balon = reparto()
    L = lambda g: g - G0
    reloj = [[0, 6.6], [L(293.1), 6.6], [L(296.3), 7.1], [L(297.4), 7.1], [L(301.3), REL - .05],   # Foles a la esquina · Van Noy
             [L(316.1), REL - .05], [L(316.9), REL + .02],                                        # PAUSA larga: las 4 opciones
             [L(323.9), ATRAPA],                                                                  # «like a butterfly with sore feet»
             [L(329.8), 9.8], [48.7, 10.6]]
    estilo_congelado(T, sat=1.0)
    T.capa(dict(tipo="jugadores_nfl", modelo=MODELO_JUGADOR, equipos=EQ, jugadores=js, balon=balon, reloj=reloj))
    it = marcas_fijas(L(329.0))
    # «He waited a beat after the snap… drifted into the end zone, toward the right corner»
    it += [dict(tipo="ruta", sigue="qb", de=SNAP, a=6.6, t0=L(290.0), dur=1.2, t1=L(306.5), color=CIAN, ancho=.32),
           dict(tipo="ruta", sigue="qb", de=6.6, a=ATRAPA, t0=L(294.0), dur=1.0, t1=L(306.5), color=CIAN, ancho=.22, punteada=True),
           dict(tipo="zona", x=51.0, z=9.9, r=1.6, t0=L(295.5), t1=L(323.8), color=CIAN)]
    # «Van Noy… reacts. Too late.»
    it += [dict(tipo="ruta", sigue="lb1", de=SNAP, a=REL, t0=L(299.0), dur=1.2, t1=L(316.0), color=NARANJA, ancho=.26),
           dict(tipo="lectura", de="lb1", a="te2", t0=L(300.2), t1=L(303.0), color=NARANJA),
           dict(tipo="lectura", de="lb1", a="qb", t0=L(301.3), t1=L(303.0), color=NARANJA)]
    # las 4 opciones de Burton: tres carreras (se sellan) y el pase
    ops = [[[42.3, 4.2], [44.6, 7.4], [47.6, 9.6]], [[42.3, 4.2], [45.0, 6.0], [48.6, 7.0]], [[42.3, 4.2], [44.9, 4.6], [48.5, 4.8]]]
    for k, (pts, tt) in enumerate(zip(ops, [308.9, 309.3, 309.6])):
        it.append(dict(tipo="ruta", puntos=pts, t0=L(tt), dur=.7, t1=L(316.2), color=CIAN, ancho=.22))
        it.append(dict(tipo="marca", x=pts[-1][0], z=pts[-1][1], simbolo="X", t0=L(315.0) + k * .15, t1=L(316.6), color=NARANJA))
    it += [dict(tipo="arco", de=[42.4, 2.0, 4.2], a=[49.9, 1.25, 8.8], alto=2.5, t0=L(311.5), dur=1.0, t1=L(324.0), color="#e9fbff")]
    # atrapa · TD · Chung
    it += [dict(tipo="chispas", sigue="qb", t0=L(323.92), color=CIAN, n=140),
           dict(tipo="onda", x=51.0, z=9.9, t0=L(327.3), t1=L(330.5), color=CIAN, radio=40, op=[[L(327.3), .9], [L(330.5), 0]]),
           dict(tipo="etiqueta", sigue="s1", titulo="PATRICK CHUNG", sub="#23 · S", t0=L(331.6), t1=48.7, color=NARANJA)]
    T.capa(dict(tipo="holo_nfl", items=it))
    # ---------------- CÁMARA
    T.cam(0.0, x=47.0, z=4.0, y=1.0, dist=20.0, incl=30, giro=230, fov=38)
    T.cam(L(293.1), x=48.5, z=6.0, y=1.0, dist=14.0, incl=20, giro=215, fov=38)
    T.cam(L(296.3), x=50.0, z=8.5, y=1.0, dist=12.0, incl=16, giro=200, fov=38)
    T.cam(L(298.4), x=48.8, z=5.6, y=1.0, dist=13.5, incl=24, giro=78, fov=38)        # dentro de la zona (el poste queda detrás)
    T.cam(L(302.2), x=48.6, z=5.6, y=1.0, dist=13.0, incl=22, giro=70, fov=38)
    T.cam(L(305.6), x=43.6, z=1.8, y=1.0, dist=17.0, incl=34, giro=250, fov=38)        # Burton al centro-derecha (lista del director a la izq.)
    T.cam(L(314.8), x=44.5, z=3.5, y=1.0, dist=20.0, incl=36, giro=245, fov=38)
    T.cam(L(316.9), x=45.0, z=5.0, y=1.0, dist=22.0, incl=32, giro=230, fov=38)
    T.cam(L(320.5), x=47.5, z=7.2, y=1.0, dist=18.0, incl=24, giro=215, fov=38)        # sigue al balón que flota
    T.cam(L(323.9), x=51.0, z=9.9, y=1.0, dist=9.0, incl=12, giro=60, fov=38)       # desde la esquina: Foles solo, el campo detrás
    T.cam(L(327.3), x=50.8, z=9.5, y=1.0, dist=8.5, incl=11, giro=30, fov=38)
    T.cam(L(330.5), x=47.0, z=3.0, y=1.0, dist=7.5, incl=12, giro=230, fov=38)         # Chung
    T.cam(48.7, x=47.2, z=3.6, y=1.0, dist=11.0, incl=15, giro=245, fov=38)
    T.E["anclas"] = {}
    return T.guarda(os.path.join(AQUI, "tomas", "T3b_pase.json"))


if __name__ == "__main__":
    for f in (T1, T2a, T2b, T3a, T3b):
        print(f())
