"""B-roll 2 (20-dic, pedido de Tlacuache por promesas visuales §R33/§R34): br13 estatua de bronce · br14 strip-sack de Graham.
RECREACIONES (sin logos, sin metraje NFL). Salida: atlas/broll/tomas/br13_estatua.json, br14_stripsack.json."""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
sys.path.insert(0, RAIZ)
sys.path.insert(0, AQUI)
from nucleo.atlas3d.nfl.nfl import Toma, jugador, MODELO_JUGADOR  # noqa: E402
import tomas as TM  # noqa: E402
import tomas2 as T2  # noqa: E402

OUT = os.path.join(AQUI, "broll", "tomas")


def br13():
    """estatua de bronce (recreación, no copia de la escultura real): Foles con el casco en la mano y Pederson con gorra,
    cara a cara (la «Philly Philly?» de la banda), sobre pedestal de piedra con placa SIN texto; órbita lenta a contraluz, cielo de día."""
    DUR = 14.0
    T = Toma("br13_estatua", 0, DUR)
    T.capa(TM.estadio_dia(exterior=True, solDir=".31, .46, .83"))
    TM.luz_dia(T, sat=1.05, desenfoque=4.0)
    T.E["sol"] = [15.0, 22.0, 40.0]                      # bajo y DETRÁS de la estatua (la cámara va por −z): contraluz
    H = 1.1
    T.capa(dict(tipo="utileria_nfl", items=[dict(tipo="pedestal", pos=[0, 0], ancho=2.6, fondo=1.5, alto=H, giro=180)]))
    js = [jugador("foles", "PHI", 9, "", "QB", [[0, -.4, 0], [99, -.4, 0]], poses=[[-99, "cascoMano"]], mira=[[-99, [.4, .05]]],
                  y=H, alto=1.12, bronce=True, sinCasco=True, cascoMano=True, piel="#c9967e"),
          jugador("doug", "PHI", 0, "", "COACH", [[0, .42, 0], [99, .42, 0]], poses=[[-99, "platica"]], mira=[[-99, [-.4, -.05]]],
                  y=H, alto=1.08, bronce=True, sinCasco=True, gorraBronce=True, piel="#c9967e")]
    T.capa(dict(tipo="jugadores_nfl", fichas=False, modelo=MODELO_JUGADOR, equipos=dict(TM.EQ), jugadores=js, balon=[], reloj=[[0, 0], [99, 0]]))
    T.cam(0, x=0, z=0, y=2.15, dist=4.6, incl=-5, giro=205, fov=34)       # órbita lenta, cámara baja mirando un poco hacia arriba
    T.cam(7, x=0, z=0, y=2.2, dist=4.0, incl=-3, giro=180, fov=34)
    T.cam(DUR, x=0, z=0, y=2.25, dist=4.4, incl=-2, giro=150, fov=34)
    return T.guarda(os.path.join(OUT, "br13_estatua.json"))


def br14():
    """strip-sack (recreación): Brandon Graham (#55 PHI) entra por dentro y le arranca el balón a Brady (#12 NE, blanco de
    visitante) en el pocket; el balón queda suelto en el pasto. Cámara lenta en el golpe, partículas de pasto."""
    DUR = 12.0
    LOS, d, SN = 0.0, -1, 1.0                               # NE ataca hacia −x (como en la T5)
    C = SN + 2.7                                            # el golpe (t de la jugada)
    js = T2.linea_of("NE", LOS, d, SN, [71, 69, 60, 62, 77], pase=True, prefijo="o")
    js += [j for j in T2.linea_de("PHI", LOS, d, SN, [56, 98, 91, 96], prefijo="e") if j["num"] != 98]   # el hueco de Graham
    js += [jugador("qb", "NE", 12, "Brady", "QB",
                   [[0, LOS + 4.8, 0], [SN, LOS + 4.8, 0], [SN + 1.2, LOS + 6.6, .2], [C, LOS + 6.5, .1], [C + .7, LOS + 6.9, .9], [C + 9, LOS + 7.1, 1.0]],
                   poses=[[-9, "escopeta"], [SN, "recibe", {"dur": .3}], [SN + .5, "corre"], [SN + 1.4, "lanza", {"dur": 2.6}], [C + .08, "erguido"]],
                   mira=[[-9, -90], [C + .3, [LOS + 7.6, -1.9]]], piel="#e0b896", alto=1.03),
           jugador("bg", "PHI", 55, "Graham", "DL",
                   [[0, LOS - 1.0, -1.7], [SN, LOS - 1.0, -1.7], [SN + 1.2, LOS + 2.6, -2.5], [C - .2, LOS + 5.6, -1.0], [C + .5, LOS + 5.3, -.1], [C + 9, LOS + 4.9, .5]],
                   poses=[[-9, "stance3"], [SN, "corre"], [C - .35, "apunta", {"dur": .4}], [C + .5, "corre"], [C + 1.4, "erguido"]],
                   mira=[[-9, 90], [SN, None], [C - .6, [LOS + 6.5, .1]], [C + 1.4, [LOS + 7.6, -1.9]]], piel="#4a2e1e", talla="linea")]
    js += [T2.corredor("rb", "NE", 28, "", "RB", [[0, LOS + 4.8, -1.8], [SN + 1.0, LOS + 4.0, -3.4], [SN + 9, LOS + 3.6, -3.8]], SN, pose0="escopeta", piel="#4a2e1e", mira0=-90),
           T2.corredor("lb", "PHI", 53, "", "LB", [[0, LOS - 4.5, 2.0], [SN + 1.5, LOS - 2.5, 1.0], [SN + 9, LOS - 1.5, .5]], SN, pose0="listo", piel="#e0b896", mira0=90)]
    balon = [dict(t0=-9, t1=SN, de="ol2", mano="dos"),
             dict(t0=SN, t1=SN + .4, de="ol2", a="qb", alto=.35, espiral=True, manoDe="dos", manoA="dos"),
             dict(t0=SN + .4, t1=SN + 1.4, de="qb", mano="dos"),
             dict(t0=SN + 1.4, t1=C, de="qb", mano="R"),
             dict(t0=C, t1=C + 1.4, de="qb", cae=[LOS + 7.6, -1.9]),            # se lo arranca: cae, rebota y queda suelto
             dict(t0=C + 1.4, t1=99, suelo=[LOS + 7.6, -1.9])]
    # RELOJ: normal hasta que Brady arma → CÁMARA LENTA en el golpe (≈ ¼) → el balón rueda y queda suelto
    reloj = [[0, 0], [3.0, SN + 1.9], [8.0, SN + 3.1], [DUR, SN + 4.6]]
    tg = 3.0 + (C - SN - 1.9) / 1.2 * 5.0                                       # el golpe en segundos de la toma (≈ 6,3)
    T = Toma("br14_stripsack", 0, DUR)
    T.capa(TM.estadio_dia())
    T2.cap_jug(T, js, balon, reloj, dict(TM.EQ))
    T.capa(dict(tipo="holo_nfl", items=[dict(tipo="etiqueta", sigue="bg", titulo="BRANDON GRAHAM", sub="#55 · DE", t0=1.0, t1=5.2, color="#5fe3ff", alto=.1),
                                        dict(tipo="chispas", x=LOS + 6.2, z=-.5, y=.25, t0=tg, n=220, color="#5f8f3a", semilla=3, pasto=True, tam=.06),
                                        dict(tipo="chispas", x=LOS + 7.6, z=-1.9, y=.1, t0=tg + 1.7, n=120, color="#6b4a2a", semilla=6, pasto=True, tam=.045)]))
    TM.luz_dia(T, sat=[[0, 1.1], [tg - 1.0, 1.1], [tg, .95], [DUR, 1.0]], desenfoque=[[0, 3.0], [tg - 1.5, 3.0], [tg, 6.5], [DUR, 5.0]])
    T.cam(0, x=LOS + 3.0, z=-.5, y=1.0, dist=16, incl=18, giro=-118, fov=38)    # desde el lado de la defensa: el pocket entero
    T.cam(4.0, x=LOS + 5.6, z=-.6, y=1.0, dist=9.0, incl=15, giro=100, fov=36)     # del lado +z: Brady de frente-perfil, Graham llega por su derecha
    T.cam(tg, x=LOS + 6.1, z=-.4, y=1.0, dist=5.8, incl=13, giro=122, fov=34)      # el golpe, de cerca y bajo
    T.cam(9.0, x=LOS + 6.9, z=-1.0, y=.5, dist=5.4, incl=16, giro=150, fov=34)   # el balón suelto en el pasto
    T.cam(DUR, x=LOS + 7.0, z=-1.2, y=.45, dist=5.6, incl=18, giro=172, fov=34)
    return T.guarda(os.path.join(OUT, "br14_stripsack.json"))


if __name__ == "__main__":
    print(br13())
    print(br14())
