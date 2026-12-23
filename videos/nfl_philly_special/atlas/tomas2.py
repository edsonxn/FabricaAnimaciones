# -*- coding: utf-8 -*-
"""Tomas Atlas 3D restantes del Philly Special (Gavilán, 20-dic-2026): T6 contexto (wheel a Clement), T4a la servilleta,
T4b Bears-Vikings (RECREACIÓN, mismo estadio y misma zona), T5 el «Brady drop». Mismo look de día que T1 (luz_dia, GLB).
Tiempos atados a la voz (timeline.json, palabra a palabra). Datos: investigacion.md + atlas/investigacion_jugada.md.
uso: python videos/nfl_philly_special/atlas/tomas2.py  → atlas/tomas/T6_wheel.json, T4a_servilleta.json, T4b_bears.json, T5_brady.json"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..", "..", "..")))
sys.path.insert(0, AQUI)
from nucleo.atlas3d.nfl.nfl import Toma, EQUIPOS, jugador, CIAN, NARANJA, MODELO_JUGADOR  # noqa: E402
import tomas as TM  # noqa: E402
from nucleo.atlas3d.nfl import encuadre  # noqa: E402

PIEL = ["#5e3b26", "#e0b896", "#4a2e1e", "#7a4e33", "#c79a7a", "#8a5a3c", "#e0b896", "#4a2e1e", "#5e3b26", "#a87454", "#e0b896"]
# Bears de VISITA (blanco) y Vikings de LOCAL (morado), 1-ene-2017 — colores sin fuente del día (decisión en ESTADO.md); sin logos
EQUIPOS_EXTRA = {
    "CHI": dict(camiseta="#f4f5f2", numero="#0b162a", contorno="#c83803", franjaManga="#0b162a", pantalon="#0b162a",
                casco="#0b162a", cascoMetal=.35, mascara="#9aa0a6", medias="#0b162a", guantes="#f0f0f0", tacos="#0e0e0e",
                acento="#0b162a", pantalonFranja="#c83803"),
    "MIN": dict(camiseta="#4f2683", numero="#ffffff", contorno="#ffc62f", franjaManga="#ffc62f", pantalon="#f2f2f2",
                casco="#4f2683", cascoMetal=.4, mascara="#161616", medias="#4f2683", guantes="#f0f0f0", tacos="#0e0e0e",
                acento="#ffc62f", pantalonFranja="#4f2683", camisetaK=1.25),
}


def guarda(T, nombre):
    T.E["anclas"] = {}
    return T.guarda(os.path.join(AQUI, "tomas", nombre + ".json"))


def cap_jug(T, js, balon, reloj, eqs, **kw):
    T.capa(dict(tipo="jugadores_nfl", modelo=MODELO_JUGADOR, equipos=eqs, jugadores=js, balon=balon, reloj=reloj, **kw))


# ------------------------------------------------------------------------------------------------ piezas genéricas
def linea_of(eq, los, d, snap, nums, pase=True, prefijo="o"):
    """5 linieros (stance de 3) de la ofensiva que ataca en la dirección d (+1 = +x). pase=True: retroceden a proteger."""
    out = []
    for k, (z, n) in enumerate(zip([-2.8, -1.4, 0.0, 1.4, 2.8], nums)):
        x0 = los - d * (.55 if z == 0 else .75)
        atras = -d * (1.3 if pase else -.5)
        out.append(jugador(f"{prefijo}l{k}", eq, n, "", "OL", [[0, x0, z], [snap, x0, z], [snap + .8, x0 + atras, z * 1.12], [snap + 9, x0 + atras * 1.1, z * 1.15]],
                           poses=[[-9, "centro" if z == 0 else "stance3"], [snap + .1, "bloquea", {"dur": 3, "quieto": True}]],
                           mira=[[-9, 90 if d > 0 else -90]], piel=PIEL[k * 2 % 11]))
    return out


def linea_de(eq, los, d, snap, nums, prefijo="d"):
    """4 linieros defensivos frente a una ofensiva que ataca hacia d: empujan hacia el QB."""
    out = []
    for k, (z, n) in enumerate(zip([-4.2, -1.1, 1.0, 4.4], nums)):
        x0 = los + d * .85
        out.append(jugador(f"{prefijo}l{k}", eq, n, "", "DL", [[0, x0, z], [snap, x0, z], [snap + .9, x0 - d * 1.0, z * .9], [snap + 9, x0 - d * 1.3, z * .85]],
                           poses=[[-9, "stance3", {"mano": "L" if k % 2 else "R"}], [snap + .05, "bloquea", {"dur": 3, "quieto": True}]],
                           mira=[[-9, -90 if d > 0 else 90]], piel=PIEL[(k * 3 + 1) % 11]))
    return out


def espejo_z(T):
    """voltea la toma de banda a banda (z → −z): jugadores, balón, letreros y cámara."""
    ang = lambda m: 180 - m if isinstance(m, (int, float)) else [m[0], -m[1]] if isinstance(m, list) else m  # noqa: E731
    for c in T.E["capas"]:
        for j in c.get("jugadores", []):
            j["ruta"] = [[p[0], p[1], -p[2]] for p in j["ruta"]]
            j["mira"] = [[t, ang(m)] for t, m in j.get("mira", [])]
        for b in c.get("balon", []):
            for k in ("mano", "manoDe", "manoA"):
                b[k] = {"L": "R", "R": "L"}.get(b[k], b[k]) if k in b else None
                if b[k] is None:
                    b.pop(k)
            for k in ("cae", "suelo"):
                if k in b:
                    b[k] = [b[k][0], -b[k][1]]
        for i in c.get("items", []):
            if "z" in i:
                i["z"] = -i["z"]
            if "puntos" in i:
                i["puntos"] = [[p[0], -p[1]] for p in i["puntos"]]
            if i.get("tipo") == "arco":
                i["de"], i["a"] = [[p[0], p[1], -p[2]] for p in (i["de"], i["a"])]
    for k in T.E["camara"]:
        k["v"], k["giro"] = round(1 - k["v"], 5), 180 - k["giro"]


def corredor(id, eq, num, nombre, pos, pts, snap, pose0="stance2", piel="#4a2e1e", mira0=90, **kw):
    """jugador que corre una ruta: pts = [[t, x, z], …] desde el snap (el primero = su lugar en la formación)."""
    ruta = [[0, pts[0][1], pts[0][2]], [snap, pts[0][1], pts[0][2]]] + [p for p in pts[1:]]
    return jugador(id, eq, num, nombre, pos, ruta, poses=[[-9, pose0], [snap, "corre"]], mira=[[-9, mira0], [snap, None]], piel=piel, **kw)


# ================================================================================================ T6 · wheel a Clement
def T6():
    """contexto 79,24-88,36 (global): «…Foles found rookie Corey Clement on a wheel route for fifty-five yards». 3.ª y 3 en la
    PHI 37 → Clement 55 yd a la NE 8 [investigacion.md, ESPN-PBP]; lo cubría el safety Jordan Richards (#37) hombre a hombre
    (Benoit, SI). Lado de la ruta y alineación: SIN FUENTE (wheel por la derecha; decisión en ESTADO.md)."""
    G0, DUR = 79.24, 9.12
    LOS, SN = -13.0, 2.65                                  # PHI 37; snap (t de jugada = t de escena). 20-dic: el pase vuela en «fifty-five yards» (85,3-86)
    TH, CAT = SN + 2.35, SN + 4.15                         # Foles suelta · Clement atrapa (≈ «Clement» 84,9 = 5,7 local)
    js = linea_of("PHI", LOS, 1, SN, [72, 61, 62, 79, 65])
    js += [jugador("qb", "PHI", 9, "Foles", "QB", [[0, LOS - 5, 0], [SN, LOS - 5, 0], [SN + .9, LOS - 7.2, -.2], [TH, LOS - 7.4, -.1], [SN + 9, LOS - 7.2, .5]],
                   poses=[[-9, "escopeta"], [SN + .1, "corre"], [TH - .55, "lanza", {"dur": 1.1}], [TH + .8, "erguido"]],
                   mira=[[-9, 90], [TH - .9, [LOS + 31, 17.4]], [TH + 1.0, 60]], piel="#e0b896", alto=1.02)]
    # Clement: de junto a Foles sale a la banda derecha y gira hacia arriba (wheel); atrapa a ~31 yd y corre hasta la NE 8
    js.append(jugador("rb", "PHI", 30, "Clement", "RB",
                      [[0, LOS - 5, 1.4], [SN, LOS - 5, 1.4], [SN + .55, LOS - 3.6, 4.6], [SN + 1.35, LOS + 1, 11.0], [SN + 2.1, LOS + 7, 15.4],
                       [SN + 3.1, LOS + 17, 17.4], [CAT, LOS + 31, 17.6], [CAT + 1.0, LOS + 41.5, 16.6], [CAT + 1.8, LOS + 50, 15.2], [CAT + 2.3, LOS + 54.4, 14.4], [CAT + 9, LOS + 55, 14.2]],
                      poses=[[-9, "escopeta"], [SN, "corre"], [CAT - .45, "atrapa", {"dur": .7}], [CAT + .3, "corre"], [CAT + 3.3, "erguido"]],
                      mira=[[-9, 90], [SN, None]], piel="#7a4e33"))
    js += [corredor("wr1", "PHI", 17, "", "WR", [[0, LOS - 1.4, -16.5], [SN + 1.6, LOS + 12, -16.0], [SN + 3.4, LOS + 24, -14.0], [SN + 9, LOS + 30, -12]], SN),
           corredor("wr2", "PHI", 13, "", "WR", [[0, LOS - .6, 9.5], [SN + 1.5, LOS + 12, 8.6], [SN + 3.2, LOS + 22, 4.0], [SN + 9, LOS + 26, 1.0]], SN, piel="#7a4e33"),
           corredor("te1", "PHI", 86, "", "TE", [[0, LOS - .9, -4.3], [SN + 1.4, LOS + 7, -5.5], [SN + 3.0, LOS + 12, -2.0], [SN + 9, LOS + 14, 0]], SN, piel="#e0b896"),
           corredor("wr3", "PHI", 10, "", "WR", [[0, LOS - 1.2, -11.0], [SN + 1.5, LOS + 10, -9.5], [SN + 3.3, LOS + 18, -4.5], [SN + 9, LOS + 21, -2]], SN, piel="#4a2e1e")]
    # defensa NE: 4 DL, 2 LB, 2 CB, 3 S (dime: Richards en el lugar de un LB) — cobertura de dirección
    js += linea_de("NE", LOS, 1, SN, [98, 93, 90, 92])   # dorsales de los que jugaron: gamebook oficial NFL (22-dic)
    js.append(jugador("richards", "NE", 37, "Richards", "DB",
                      [[0, LOS + 5.5, 2.5], [SN, LOS + 5.5, 2.5], [SN + .7, LOS + 4.8, 6.0], [SN + 1.5, LOS + 4.5, 11.5], [SN + 2.3, LOS + 8.5, 15.0],
                       [SN + 3.3, LOS + 16, 16.4], [CAT, LOS + 28.5, 16.3], [CAT + 1.0, LOS + 39.3, 15.6], [CAT + 1.8, LOS + 48.2, 14.5], [CAT + 2.3, LOS + 53.0, 13.7], [CAT + 9, LOS + 53.6, 13.6]],
                      poses=[[-9, "listo"], [SN, "corre"], [CAT + 3.15, "bloquea", {"dur": 1, "quieto": True}]],
                      mira=[[-9, -90], [SN, None]], piel="#4a2e1e"))
    js += [corredor("lb1", "NE", 53, "", "LB", [[0, LOS + 5, -1.5], [SN + 1, LOS + 7, -3], [SN + 9, LOS + 10, -1]], SN, pose0="listo", piel="#e0b896", mira0=-90),
           corredor("cb1", "NE", 24, "", "DB", [[0, LOS + 6, -16.0], [SN + 1.6, LOS + 13, -15.5], [SN + 3.4, LOS + 23, -13.6], [SN + 9, LOS + 29, -11.5]], SN, pose0="listo", piel="#4a2e1e", mira0=-90),
           corredor("cb2", "NE", 25, "", "DB", [[0, LOS + 6, 10.0], [SN + 1.5, LOS + 12, 9.0], [SN + 3.2, LOS + 21, 5.0], [SN + 9, LOS + 26, 2.0]], SN, pose0="listo", piel="#5e3b26", mira0=-90),
           corredor("s1", "NE", 23, "", "DB", [[0, LOS + 12, -6.0], [SN + 2, LOS + 16, -4.0], [SN + 4.5, LOS + 24, 4.0], [SN + 7, LOS + 37, 9.5], [SN + 9, LOS + 41, 11]], SN, pose0="listo", piel="#c79a7a", mira0=-90),
           corredor("s2", "NE", 32, "", "DB", [[0, LOS + 14, 4.0], [SN + 2, LOS + 18, 6.5], [SN + 4.5, LOS + 30, 11.0], [SN + 7, LOS + 45, 13.0], [SN + 9, LOS + 48, 13.5]], SN, pose0="listo", piel="#4a2e1e", mira0=-90),
           corredor("s3", "NE", 30, "", "DB", [[0, LOS + 7, -9.5], [SN + 1.5, LOS + 11, -8.5], [SN + 3.3, LOS + 17, -4.5], [SN + 9, LOS + 20, -2.5]], SN, pose0="listo", piel="#7a4e33", mira0=-90)]
    balon = [dict(t0=-9, t1=SN, de="ol2", mano="dos"),
             dict(t0=SN, t1=SN + .4, de="ol2", a="qb", alto=.4, espiral=True, manoDe="dos", manoA="dos"),
             dict(t0=SN + .4, t1=TH, de="qb", mano="R"),
             dict(t0=TH, t1=CAT, de="qb", a="rb", alto=5.5, espiral=True, manoDe="R", manoA="dos"),
             dict(t0=CAT, t1=99, de="rb", mano="L")]
    T = Toma("T6_wheel", 0, DUR)
    T.capa(TM.estadio_dia())
    cap_jug(T, js, balon, [[0, 0], [DUR, DUR]], dict(TM.EQ))
    L = lambda g: g - G0
    it = [dict(tipo="etiqueta", sigue="qb", titulo="NICK FOLES", sub="#9 · QB", t0=L(83.2), t1=L(84.6), color=CIAN, alto=.1),
          dict(tipo="arco", de=[LOS - 7.4, 2.1, -.1], a=[LOS + 31, 1.3, 17.6], alto=5.5, t0=TH, dur=CAT - TH, t1=DUR, color="#e9fbff"),
          dict(tipo="etiqueta", sigue="rb", titulo="COREY CLEMENT", sub="#30 · RB · ROOKIE", t0=L(84.6), t1=L(88.2), color=CIAN, alto=.11),
          dict(tipo="ruta", sigue="rb", de=SN, a=CAT, t0=L(85.75), dur=.8, t1=DUR, color=CIAN, ancho=.3),           # «wheel route»
          dict(tipo="ruta", sigue="rb", de=CAT, a=CAT + 3.2, t0=L(86.6), dur=1.0, t1=DUR, color=CIAN, ancho=.3, punteada=True),
          dict(tipo="marca", sigue="richards", simbolo="X", t0=L(85.9), t1=DUR, color=NARANJA, tam=.8)]
    T.capa(dict(tipo="holo_nfl", items=it))
    TM.luz_dia(T, sat=1.1, desenfoque=[[0, 3.2], [4.0, 4.5], [9.1, 5.5]])
    # cámara: detrás de la ofensiva → sigue el balón por la banda derecha → baja a ras cuando lo derriban en la NE 8
    T.cam(0.0, x=LOS - 2, z=2.0, y=1.0, dist=21, incl=30, giro=-100, fov=38)
    T.cam(2.6, x=LOS - 1, z=3.0, y=1.0, dist=22, incl=30, giro=-102, fov=38)
    T.cam(4.8, x=LOS + 8, z=9.0, y=1.0, dist=26, incl=29, giro=-114, fov=38)
    T.cam(6.8, x=LOS + 30, z=15.0, y=1.0, dist=18, incl=24, giro=-128, fov=36)
    T.cam(8.2, x=LOS + 45, z=14.5, y=1.0, dist=15, incl=21, giro=-140, fov=36)
    T.cam(DUR, x=LOS + 53.0, z=14.6, y=1.2, dist=13, incl=17, giro=-150, fov=36)   # va CON Clement (22-dic: se le salía del cuadro)
    return guarda(T, "T6_wheel")


# ================================================================================================ T4a · la servilleta
def T4a():
    """origen 338,05-380,0 (global): de dónde salió la jugada: «A napkin.» La servilleta cae al campo congelado del U.S. Bank y la
    jugada se DIBUJA a mano (tinta azul) al ritmo de la voz: Detroit (Gray Military Academy 2011, «D for direct snap») → Clemson
    2012 (Morris la dibujó en una servilleta; Hopkins le lanza la de 2 al QB) → Westlake «Money 5» (la prepa de Foles)
    [SI/MMQB Klemko 21-feb-2018]. Sin logos ni escudos (Clemson, Westlake): solo texto a mano."""
    G0, DUR = 338.05, 41.95
    L = lambda g: round(g - G0, 2)
    tr = [dict(tipo="linea", pts=[[.07, .52], [.93, .52]], punteada=True, t0=L(341.4), dur=.7)]                 # línea de golpeo
    ol = [.38, .44, .5, .56, .62]
    tr += [dict(tipo="O", x=x, y=.585, r=.022, t0=L(341.9) + k * .14, dur=.25) for k, x in enumerate(ol)]
    tr += [dict(tipo="O", x=.7, y=.6, r=.024, t0=L(342.9), dur=.3),                                             # QB junto al RT
           dict(tipo="O", x=.5, y=.75, r=.024, t0=L(343.3), dur=.3),                                            # RB
           dict(tipo="O", x=.2, y=.57, r=.022, t0=L(343.8), dur=.25), dict(tipo="O", x=.255, y=.625, r=.022, t0=L(344.0), dur=.25),
           dict(tipo="O", x=.2, y=.675, r=.022, t0=L(344.2), dur=.25), dict(tipo="O", x=.9, y=.6, r=.022, t0=L(344.5), dur=.25)]
    xs = [(.36, .47), (.46, .47), (.56, .47), (.66, .47), (.42, .38), (.7, .38), (.18, .45), (.9, .45), (.3, .28), (.55, .24), (.92, .27)]   # la X de la esquina FUERA del aro del QB (+2)
    tr += [dict(tipo="X", x=x, y=y, r=.017, t0=L(345.0) + k * .2, dur=.25) for k, (x, y) in enumerate(xs)]
    # «Hunter Spivey drew it up»: el engaño completo
    tr += [dict(tipo="linea", pts=[[.5, .78], [.42, .8], [.34, .79]], flecha=True, t0=L(348.0), dur=.6),          # RB a la izquierda
           dict(tipo="linea", pts=[[.255, .65], [.3, .78], [.4, .83], [.55, .84]], flecha=True, t0=L(348.6), dur=.8),   # reversa del TE
           dict(tipo="linea", pts=[[.7, .625], [.75, .5], [.79, .36]], flecha=True, t0=L(349.3), dur=.6),           # el QB se escapa
           dict(tipo="linea", pts=[[.55, .82], [.62, .62], [.72, .45], [.78, .33]], punteada=True, t0=L(349.9), dur=.7)]  # el pase al QB
    tr += [dict(tipo="texto", x=.08, y=.12, txt="DETROIT", tam=.085, t0=L(350.85), dur=.7),
           dict(tipo="linea", pts=[[.5, .6], [.5, .72]], flecha=True, t0=L(352.0), dur=.4),                         # D = snap directo
           dict(tipo="texto", x=.535, y=.665, txt="D", tam=.07, t0=L(352.05), dur=.3),
           dict(tipo="texto", x=.08, y=.205, txt="'11", tam=.05, t0=L(343.0), dur=.4)]
    tr += [dict(tipo="texto", x=.55, y=.93, txt="CLEMSON  '12", tam=.05, t0=L(356.35), dur=.8),
           dict(tipo="linea", pts=[[.55, .965], [.86, .962]], t0=L(361.5), dur=.6)]                                 # «Morris drew it… right there»
    tr += [dict(tipo="aro", x=.79, y=.32, r=.065, t0=L(367.4), dur=.6), dict(tipo="texto", x=.885, y=.32, txt="+2", tam=.06, t0=L(367.9), dur=.4),
           dict(tipo="tacha", x=.075, y=.12, w=.4, t0=L(374.3), dur=.4),
           dict(tipo="texto", x=.6, y=.12, txt="MONEY 5", tam=.075, t0=L(374.6), dur=.6),
           dict(tipo="texto", x=.74, y=.69, txt="FOLES", tam=.05, t0=L(378.1), dur=.5),
           dict(tipo="linea", pts=[[.79, .66], [.75, .63]], flecha=True, t0=L(378.6), dur=.3)]
    T = Toma("T4a_servilleta", 0, DUR)
    T.capa(TM.estadio_dia())
    AN = 12.0
    T.capa(dict(tipo="utileria_nfl", items=[dict(tipo="servilleta", pos=[0, 0], ancho=AN, giro=0, cae=[.2, 2.6, 13.0], trazos=tr)]))
    TM.luz_dia(T, sat=1.05, desenfoque=[[0, 3.0], [6.0, 5.0], [DUR, 5.0]])
    w = lambda u, v: ((u - .5) * AN, (v - .5) * AN)                     # papel → campo (arriba del papel = −z)
    tx, tz = w(.27, .07)
    dx, dz = w(.5, .66)
    qx, qz = w(.79, .32)
    fx, fz = w(.76, .62)
    T.cam(0.0, x=0, z=0, y=4.0, dist=30, incl=62, giro=-14, fov=42)      # la servilleta cae revoloteando
    T.cam(3.2, x=0, z=0, y=.5, dist=17, incl=74, giro=-6, fov=40)
    T.cam(L(347.0), x=0, z=2.2, y=0, dist=14.0, incl=76, giro=4, fov=40)   # reversa (abajo del papel) ARRIBA de la franja del árbol (y>.74)
    T.cam(L(350.0), x=0, z=2.2, y=0, dist=14.0, incl=76, giro=4, fov=40)   # sostenida mientras se dibuja el engaño
    T.cam(L(350.6), x=tx, z=tz, y=0, dist=8.0, incl=64, giro=2, fov=40)        # «Detroit»
    T.cam(L(351.7), x=tx + .2, z=tz, y=0, dist=8.0, incl=64, giro=0, fov=40)   # sostenida: DETROIT se lee entero
    T.cam(L(352.0), x=dx, z=dz, y=0, dist=7.5, incl=66, giro=-4, fov=40)       # «D, for direct snap»
    T.cam(L(355.5), x=w(.72, .9)[0], z=w(.72, .9)[1], y=0, dist=10.0, incl=68, giro=-8, fov=40)    # Clemson '12 al centro (árbol abajo)
    T.cam(L(361.3), x=1.5, z=4.2, y=0, dist=11.5, incl=50, giro=-20, fov=40)   # «drew it on a napkin»: rasante, se ve el papel
    T.cam(L(364.2), x=1.2, z=1.5, y=0, dist=15.0, incl=64, giro=-14, fov=40)   # «Clemson ran it…»: papel entero, CLEMSON se lee
    T.cam(L(367.0), x=1.2, z=1.3, y=0, dist=14.6, incl=64, giro=-12, fov=40)
    T.cam(L(368.0), x=qx, z=qz, y=0, dist=8.0, incl=64, giro=-8, fov=40)       # el QB atrapa la de 2
    T.cam(L(371.0), x=0, z=0, y=0, dist=16.0, incl=72, giro=6, fov=40)
    T.cam(L(374.2), x=w(.55, .14)[0], z=w(.55, .14)[1], y=0, dist=9.0, incl=63, giro=2, fov=40)   # «Money 5» (sostenida: se lee entero)
    T.cam(L(376.7), x=w(.56, .15)[0], z=w(.56, .15)[1], y=0, dist=9.0, incl=63, giro=4, fov=40)
    T.cam(L(377.8), x=fx, z=fz + .9, y=0, dist=8.0, incl=60, giro=8, fov=40)        # «Nick Foles's high school»
    T.cam(DUR, x=fx - 1, z=fz + 1.2, y=0, dist=10.5, incl=58, giro=12, fov=40)
    return guarda(T, "T4a_servilleta")


# ================================================================================================ T4b · Bears 2017
def T4b():
    """origen 380,15-409,01 (global): Bears en Vikings, 1-ene-2017, U.S. Bank Stadium, 3.ª y gol en la 2: «Clemson Special»,
    Meredith le lanza el TD a Barkley [SI/MMQB · NBC Sports Philadelphia (Zangaro): Langford en movimiento, Meredith recibe la
    reversa y lanza, Barkley solo; Jeffery de señuelo arriba de la pantalla; papeles espejo de los de PHI]. RECREACIÓN: la
    alineación copia la de PHI (las fuentes dicen que es la misma jugada) desde la 2; lado y lugar de la atrapada sin fuente."""
    G0, DUR = 380.15, 31.75                          # 20-dic: hasta 411,9 (cola sin globos; antes 409,01)
    L = lambda g: round(g - G0, 2)
    js, balon = TM.reparto()
    papel = {"qb": (12, "Barkley"), "rb": (33, "Langford"), "te2": (81, "Meredith"), "wr2": (17, "Jeffery"), "wr1": (14, "Thompson"),
             "te1": (85, ""), "lt": (72, ""), "lg": (71, ""), "c": (65, ""), "rg": (62, ""), "rt": (70, "")}
    dnum = {"de1": 96, "dt1": 98, "dt2": 93, "de2": 97, "lb1": 55, "lb2": 54, "cb1": 29, "cb2": 26, "s1": 22, "s2": 41, "s3": 24}
    for j in js:
        if j["id"] in papel:
            j["eq"], (j["num"], j["nombre"]) = "CHI", papel[j["id"]]
        else:
            j["eq"], j["num"], j["nombre"] = "MIN", dnum[j["id"]], ""
        j["ruta"] = [[t, x - 1.0, z] for t, x, z in j["ruta"]]          # desde la 2 (LOS 48) en vez de la 1
        if j.get("mira"):
            j["mira"] = [[t, [m[0] - 1.0, m[1]] if isinstance(m, list) else m] for t, m in j["mira"]]
    S, R, A, F = TM.SNAP, TM.REL, TM.ATRAPA, TM.FIN
    # RELOJ: formación congelada en la fecha → «ran it against the Vikings» = snap → TD con «caught» → queda; «And the decoy…»
    # REBOBINA al snap y lo repite LENTO mirando a Jeffery
    reloj = [[0, 3.6], [L(383.4), 3.6], [L(384.2), S], [L(386.3), R], [L(387.3), A], [L(390.0), F], [L(401.2), F],
             [L(401.9), S - .2], [L(403.3), S], [DUR, S + 2.9]]
    T = Toma("T4b_bears", 0, DUR)
    T.capa(TM.estadio_dia())
    cap_jug(T, js, balon, reloj, dict(EQUIPOS_EXTRA), ofensiva="CHI")
    bx, bz = encuadre.pos(next(j for j in js if j["id"] == "qb")["ruta"], F)      # donde Barkley está parado (arco y aro van a ÉL)
    CX, CZ = 50.0, 9.9                                   # donde atrapa Barkley (espejo de Foles, sin fuente del punto)
    it = [dict(tipo="etiqueta", sigue="te2", titulo="CAMERON MEREDITH", sub="#81 · WR", t0=L(385.1), t1=L(386.9), color=CIAN, alto=.1),
          dict(tipo="etiqueta", sigue="qb", titulo="MATT BARKLEY", sub="#12 · QB", t0=L(387.2), t1=L(391.6), color=CIAN, alto=.11),
          dict(tipo="chispas", sigue="qb", t0=L(387.35), color=CIAN, n=110),
          # «the same end zone as the Super Bowl»: el pase de Foles (13 meses después) se dibuja encima del de Barkley
          dict(tipo="zona", x=bx, z=bz, r=2.2, t0=L(396.9), t1=L(401.0), color=CIAN),
          dict(tipo="arco", de=[42.4, 2.0, 4.2], a=[bx, 1.3, bz], alto=1.7, t0=L(397.6), dur=.9, t1=L(401.0), color=CIAN),
          # el señuelo: Jeffery
          dict(tipo="etiqueta", sigue="wr2", titulo="ALSHON JEFFERY", sub="#17 · WR · DECOY", t0=L(403.4), t1=L(408.5), color=CIAN, alto=.1),
          dict(tipo="zona", sigue="wr2", r=2.2, t0=L(406.4), t1=DUR, color=CIAN),
          dict(tipo="lectura", de="cb1", a="wr2", t0=L(404.6), t1=DUR, color=NARANJA),
          dict(tipo="ruta", sigue="wr2", de=S, a=S + 2.9, t0=L(403.4), dur=DUR - L(403.4), t1=DUR, color=CIAN, ancho=.24, punteada=True)]
    T.capa(dict(tipo="holo_nfl", items=it))
    TM.luz_dia(T, sat=[[0, 1.1], [L(401.0), 1.1], [L(401.6), .92]], desenfoque=[[0, 4.0], [L(392.0), 2.2], [L(396.5), 4.5], [L(401.2), 4.0]])
    # cámara: a ras, la formación en la 2 → sigue la reversa → Barkley solo → «Look at where that happened»: sube y abre el
    # estadio entero (techo, gradas, la misma zona) → baja a la zona → «decoy»: va a la banda derecha con Jeffery
    T.cam(0.0, x=46.0, z=-2.0, y=1.0, dist=19, incl=22, giro=-62, fov=38)
    T.cam(L(384.2), x=43.9, z=5.1, y=1.0, dist=20, incl=27, giro=-100, fov=38)   # Barkley a la izquierda (tarjeta 2014 al centro)
    T.cam(L(386.4), x=42.3, z=7.0, y=1.0, dist=19, incl=26, giro=-140, fov=38)   # Barkley a x≤.40: libre de la tarjeta 2014 del árbol
    T.cam(L(388.4), x=CX - 1.3, z=CZ - .45, y=1.1, dist=11, incl=16, giro=-200, fov=36)
    T.cam(L(391.6), x=CX - 2, z=CZ - 3, y=1.0, dist=16, incl=26, giro=-185, fov=38)
    T.cam(L(394.6), x=30.0, z=0.0, y=1.0, dist=92, incl=27, giro=-250, fov=46)      # «U.S. Bank Stadium»: el estadio entero
    T.cam(L(397.4), x=CX - 1, z=CZ - 2, y=1.0, dist=22, incl=40, giro=-205, fov=40)   # «the same end zone» (de este lado de los postes)
    T.cam(L(400.6), x=CX - 1, z=CZ - 1, y=1.0, dist=20, incl=36, giro=-192, fov=40)
    T.cam(L(402.2), x=48.0, z=11.0, y=1.0, dist=22, incl=30, giro=-170, fov=38)
    T.cam(L(405.0), x=50.0, z=16.5, y=1.0, dist=15, incl=24, giro=-140, fov=38)       # Jeffery «alone on the right»
    T.cam(DUR, x=52.5, z=18.0, y=1.0, dist=14, incl=22, giro=-125, fov=38)
    return guarda(T, "T4b_bears")


# ================================================================================================ T5 · el Brady drop
def T5():
    """brady 444,03-468,61 (global): 2.º cuarto, 12:04, 3.ª y 5 en la PHI 35: Brady entrega a James White (#28), pitch a Danny
    Amendola (#80), que le lanza a Brady, SOLO… y se le cae; en 4.ª NE va por ella y falla [ESPN-PBP · CBS «gator arms» ·
    The Ringer]. NE ataca hacia −x (la zona verde de PHI). Alineación, lado y punto del pase: SIN FUENTE (decisión en ESTADO.md)."""
    G0, DUR = 444.03, 24.58
    L = lambda g: round(g - G0, 2)
    LOS, d = -15.0, -1                                      # PHI 35; NE ataca hacia −x
    SN = 2.0                                               # t de jugada del snap
    HO, PI, TH, CA = SN + .8, SN + 1.7, SN + 2.9, SN + 4.2   # entrega a White · pitch a Amendola · Amendola lanza · le llega a Brady
    BX, BZ = LOS - 14.0, 15.5                              # Brady solo, por la banda derecha de NE (z+ mirando a −x es su izquierda… da igual: sin fuente)
    js = linea_of("NE", LOS, d, SN, [77, 62, 60, 69, 71], pase=False, prefijo="o")
    js += [jugador("qb", "NE", 12, "Brady", "QB",
                   [[0, LOS + 4.8, 0], [SN, LOS + 4.8, 0], [HO, LOS + 4.2, -1.2], [SN + 1.6, LOS + 3.2, 1.5], [SN + 2.6, LOS - 1.5, 8.0],
                    [CA - .3, BX + 1.4, BZ - .6], [CA, BX, BZ], [CA + .8, BX - 1.6, BZ + .4], [CA + 9, BX - 2.0, BZ + .5]],
                   poses=[[-9, "escopeta"], [HO - .2, "pitch", {"dur": .5}], [SN + 1.3, "corre"], [CA - .55, "atrapa", {"dur": .9}], [CA + .45, "erguido"]],
                   mira=[[-9, -90], [HO - .3, [LOS + 4.4, -2.4]], [SN + 1.3, None], [CA - 1.2, [LOS + 6.5, 4.0]], [CA + .5, None]],
                   piel="#e0b896", alto=1.03),
           jugador("rb", "NE", 28, "White", "RB",
                   [[0, LOS + 5.2, -1.6], [SN, LOS + 5.2, -1.6], [HO, LOS + 4.6, -3.0], [PI, LOS + 3.6, -6.0], [PI + .35, LOS + 2.7, -7.8], [PI + .8, LOS + .8, -9.8], [SN + 9, LOS - 1.0, -11]],
                   poses=[[-9, "escopeta"], [SN, "corre"], [HO - .1, "recibe", {"dur": .3}], [PI - .35, "pitch", {"dur": .45}], [PI + .2, "corre"]],
                   mira=[[-9, -90], [SN, None]], piel="#4a2e1e"),
           jugador("wr", "NE", 80, "Amendola", "WR",
                   [[0, LOS + .8, -10.0], [SN, LOS + .8, -10.0], [SN + .9, LOS + 4.0, -9.4], [PI, LOS + 5.9, -7.4], [TH - .3, LOS + 6.0, -3.4],
                    [TH, LOS + 5.4, -2.2], [TH + .8, LOS + 5.3, -1.6], [SN + 9, LOS + 5.0, -1.2]],
                   poses=[[-9, "stance2"], [SN, "corre"], [PI - .05, "recibe", {"dur": .3, "mezcla": .15}], [PI + .2, "corre"], [TH - .55, "lanza", {"dur": 1.1}], [TH + .9, "erguido"]],
                   mira=[[-9, -90], [SN, None], [TH - .5, [BX, BZ]], [TH + .9, None]], piel="#e0b896")]
    js += [corredor("wr2", "NE", 87, "", "TE", [[0, LOS + .9, 5.4], [SN + 1.5, LOS - 4, 5.2], [SN + 3.2, LOS - 9, -1.0], [SN + 9, LOS - 12, -5]], SN, piel="#e0b896", mira0=-90),
           corredor("wr4", "NE", 13, "", "WR", [[0, LOS + 1.4, 9.0], [SN + 1.5, LOS - 8, 6.5], [SN + 3.2, LOS - 13, -3.5], [SN + 9, LOS - 18, -12]], SN, piel="#7a4e33", mira0=-90),   # el 11.º (Dorsett; faltaba)
           corredor("wr3", "NE", 15, "", "WR", [[0, LOS + 1.2, 13.0], [SN + 1.5, LOS - 7, 12.5], [SN + 3.2, LOS - 15, 8.0], [SN + 9, LOS - 20, 4]], SN, piel="#c79a7a", mira0=-90)]
    js += linea_de("PHI", LOS, d, SN, [75, 93, 91, 55], prefijo="e")
    js += [corredor("dlb1", "PHI", 53, "", "LB", [[0, LOS - 4.5, -2.0], [SN + 1.0, LOS - 3.0, -5.0], [SN + 3.0, LOS + .5, -8.0], [SN + 9, LOS + 2, -9]], SN, pose0="listo", piel="#4a2e1e", mira0=90),
           corredor("dlb2", "PHI", 95, "", "LB", [[0, LOS - 4.5, 2.5], [SN + 1.0, LOS - 3.0, -1.5], [SN + 3.0, LOS - .5, -5.5], [SN + 9, LOS + 1, -7]], SN, pose0="listo", piel="#e0b896", mira0=90),
           corredor("dcb1", "PHI", 41, "", "DB", [[0, LOS - 6, -10.5], [SN + 1.5, LOS - 4, -8.5], [SN + 3.2, LOS - 1, -6.0], [SN + 9, LOS + 1, -4]], SN, pose0="listo", piel="#4a2e1e", mira0=90),
           corredor("dcb2", "PHI", 31, "", "DB", [[0, LOS - 6, 13.0], [SN + 1.5, LOS - 9, 12.0], [SN + 3.2, LOS - 16, 8.5], [SN + 9, LOS - 21, 5]], SN, pose0="listo", piel="#5e3b26", mira0=90),
           corredor("ds1", "PHI", 23, "", "DB", [[0, LOS - 12, -4.0], [SN + 1.5, LOS - 10, -5.5], [SN + 3.2, LOS - 6, -6.5], [SN + 9, LOS - 4, -6]], SN, pose0="listo", piel="#7a4e33", mira0=90),
           corredor("ds2", "PHI", 27, "", "DB", [[0, LOS - 13, 5.0], [SN + 1.5, LOS - 12, 3.0], [SN + 3.2, LOS - 10, -1.0], [SN + 9, LOS - 9, -2]], SN, pose0="listo", piel="#c79a7a", mira0=90),
           corredor("dnb", "PHI", 21, "", "DB", [[0, LOS - 5, 5.5], [SN + 1.5, LOS - 5, 3.0], [SN + 3.2, LOS - 2.5, -1.0], [SN + 9, LOS - 1, -3]], SN, pose0="listo", piel="#4a2e1e", mira0=90)]
    balon = [dict(t0=-9, t1=SN, de="ol2", mano="dos"),
             dict(t0=SN, t1=SN + .4, de="ol2", a="qb", alto=.35, espiral=True, manoDe="dos", manoA="dos"),
             dict(t0=SN + .4, t1=HO, de="qb", mano="dos"),
             dict(t0=HO, t1=HO + .12, de="qb", a="rb", alto=.03, espiral=False, manoDe="dos", manoA="dos"),
             dict(t0=HO + .12, t1=PI, de="rb", mano="R"),
             dict(t0=PI, t1=PI + .3, de="rb", a="wr", alto=.15, espiral=False, manoDe="R", manoA="dos"),
             dict(t0=PI + .3, t1=TH, de="wr", mano="R"),
             dict(t0=TH, t1=CA, de="wr", a="qb", alto=2.6, espiral=True, manoDe="R", manoA="dos"),
             dict(t0=CA, t1=CA + 1.3, de="qb", cae=[BX - 1.3, BZ + 1.4]),
             dict(t0=CA + 1.3, t1=99, suelo=[BX - 1.3, BZ + 1.4])]
    # RELOJ: formación (3.ª y 5) → «hands off» = snap → normal hasta que Amendola lanza → el balón vuela LENTO con Brady solo
    # («Wide open») → «through Brady's hands» se le cae → «fourth down… failed»: rebobina a la formación (la 4.ª)
    reloj = [[0, 0], [L(449.9), 1.6], [L(450.6), SN], [L(451.3), SN + .4], [L(452.6), HO + .1], [L(453.9), HO + .3], [L(455.2), PI + .1], [L(456.0), PI + .35], [L(457.6), TH], [L(459.3), TH + .7],
             [L(461.0), CA - .15], [L(461.7), CA + .08], [L(463.2), CA + .75], [L(464.4), CA + 1.6], [L(465.0), 0], [DUR, .3]]
    T = Toma("T5_brady", 0, DUR)
    T.capa(TM.estadio_dia())
    cap_jug(T, js, balon, reloj, dict(TM.EQ))
    it = [dict(tipo="etiqueta", sigue="qb", titulo="TOM BRADY", sub="#12 · QB", t0=L(446.4), t1=L(452.4), color=NARANJA, alto=.1, sobre=-.08),
          dict(tipo="ruta", puntos=[[LOS, -27], [LOS, 27]], t0=L(448.0), dur=1.0, t1=L(451.6), color=CIAN, ancho=.16, punteada=True),
          dict(tipo="ruta", puntos=[[LOS - 5, -27], [LOS - 5, 27]], t0=L(448.6), dur=1.0, t1=L(451.6), color="#ffd34a", ancho=.16),   # 1.ª y 10 (a 5)
          dict(tipo="etiqueta", sigue="rb", titulo="JAMES WHITE", sub="#28 · RB", foto="sinfoto",   # white.jpg trae «PATRIOTS» en el casco → círculo con el 28
          t0=L(452.7), t1=L(454.8), color=NARANJA, alto=.1),
          dict(tipo="etiqueta", sigue="wr", titulo="DANNY AMENDOLA", sobre=-.08, guia=.92, sub="#80 · WR", t0=L(455.1), t1=L(457.2), color=NARANJA, alto=.1),
          dict(tipo="arco", de=[LOS + 5.4, 2.0, -2.2], a=[BX, 1.25, BZ], alto=2.6, t0=L(457.4), dur=.9, t1=L(464.4), color="#e9fbff"),
          dict(tipo="zona", sigue="qb", r=3.2, t0=L(459.3), t1=L(462.4), color=NARANJA),                                      # «Wide open»
          dict(tipo="etiqueta", sigue="qb", titulo="TOM BRADY", sub="WIDE OPEN", t0=L(459.4), t1=L(460.6), color=NARANJA, alto=.11),
          dict(tipo="onda", x=LOS - 2, z=0.0, t0=L(467.6), t1=DUR, color=NARANJA, radio=40, op=[[L(467.6), .9], [DUR, .3]])]       # «And failed.»
    it += [dict(tipo="marca", sigue=i, simbolo="O", t0=L(465.2) + k * .05, t1=DUR, color=NARANJA) for k, i in enumerate(["ol0", "ol1", "ol2", "ol3", "ol4", "qb", "rb", "wr", "wr2", "wr3", "wr4"])]
    T.capa(dict(tipo="holo_nfl", items=it))
    TM.luz_dia(T, sat=[[0, 1.1], [L(459.0), 1.1], [L(459.4), .9], [L(462.4), .9], [L(463.0), 1.1]],
               desenfoque=[[0, 3.5], [L(458.8), 3.5], [L(459.4), 7.5], [L(463.6), 7.5], [L(464.6), 3.0]])
    # cámara: detrás de NE (desde +x, mira a −x) → sigue la entrega y la reversa → el pase a Brady solo, de frente → se le cae, a ras
    # → la 4.ª: sube alta
    T.cam(0.0, x=LOS + 2, z=-1.0, y=1.0, dist=30, incl=34, giro=60, fov=40)
    T.cam(L(449.6), x=LOS, z=0.0, y=1.0, dist=24, incl=30, giro=82, fov=40)
    T.cam(L(452.0), x=LOS + 4.4, z=-2.6, y=1.0, dist=14, incl=27, giro=78, fov=38)
    T.cam(L(455.4), x=LOS + 4.6, z=-5.4, y=1.0, dist=13, incl=26, giro=66, fov=38)
    T.cam(L(457.0), x=LOS + 0.0, z=1.6, y=1.0, dist=27, incl=29, giro=48, fov=38)
    T.cam(L(459.3), x=BX + 2.0, z=BZ - 2.0, y=1.0, dist=14, incl=20, giro=-20, fov=36)
    T.cam(L(461.6), x=BX - .6, z=BZ + .1, y=1.0, dist=7.5, incl=8, giro=135, fov=34)    # 3/4 de FRENTE, a ras: manos, casco y balón
    T.cam(L(463.8), x=BX - 1.3, z=BZ + .2, y=.6, dist=7.0, incl=10, giro=150, fov=34)   # el balón en el pasto, dentro de cuadro
    T.cam(L(465.4), x=LOS + 1.0, z=0.0, y=1.0, dist=30, incl=52, giro=70, fov=40)
    T.cam(DUR, x=LOS + 1.0, z=0.0, y=1.0, dist=34, incl=56, giro=84, fov=40)
    espejo_z(T)                                              # acta oficial: «D.Amendola pass incomplete short RIGHT to T.Brady» → derecha de NE = −z
    return guarda(T, "T5_brady")


TODAS = [T6, T4a, T4b, T5]

if __name__ == "__main__":
    for f in TODAS:
        print(f())
