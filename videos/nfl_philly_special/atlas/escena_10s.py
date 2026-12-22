# -*- coding: utf-8 -*-
"""ESCENA DE 10 s «EL BALÓN CAMBIA TRES VECES DE MANOS» [Tlacuache 21-dic-2026] — muestra del Kit NFL v3 «atardecer».
Un solo plano que persigue al balón: snap (Kelce → Clement) · pitch (→ Burton) · pase (→ Foles, touchdown).
Mismo reparto y mismos recorridos con fuente de tomas.py (Gamebook); en pantalla solo nombres, números y el orden 1-2-3: cero cifras.
  PYTHONUTF8=1 python videos/nfl_philly_special/atlas/escena_10s.py   → atlas/tomas/escena_10s.json
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tomas import AQUI, ATRAPA, EQ, REL, SNAP, Toma, reparto  # noqa: E402

BASE = "/videos/nfl_philly_special/atlas/"
ORO = "#ffc24a"
#        escena  jugada
RELOJ = [[0.0, 4.02], [0.7, SNAP], [1.75, SNAP + .42], [2.95, SNAP + 1.22], [3.85, SNAP + 1.54], [5.2, REL], [7.75, ATRAPA], [8.5, ATRAPA + .55], [10.0, ATRAPA + 1.5]]


def escena():
    T = Toma("escena_10s", 0, 10)
    js, balon = reparto()
    for j in js:
        if j["id"] == "qb":           # tras atrapar mira a cámara en 3/4 (solo el giro de la pieza; la ruta es la de siempre)
            j["mira"] = j["mira"][:-1] + [[ATRAPA + .25, 300], [ATRAPA + 1.0, 318]]
    T.capa(Toma.estadio(
        dia=True, tarde=True, pisoVivo=dict(x=[34, 62], z=[-14, 18]),
        pasto=["#3a7a30", "#4c9140"], pastoFuera="#356a2c",
        zonas=dict(der=dict(color="#12418c", color2="rgba(255,255,255,.05)"), izq=dict(color="#00616a", color2="rgba(255,255,255,.05)")),
        publico=dict(densidad=.94, vivo=True, flashes=False, euforia=[[0, .08], [5.2, .15], [7.5, .55], [8.1, 1], [10, 1]]),
        solColor="#ffd09a", solK=7.0, cieloColor="#b9cdf6", sueloColor="#8a7a4a", rellenoK=.95, entornoK=.75,
        niebla=dict(color="#f2d9bd", densidad=.0008), solDirRayos=[62, 52, -70], rayosK=.022, flareK=.9,
        lucesExtra=[[-60, 34, 30, .95, "#cfdcff"]], techoColor=None,
        capasPasto=dict(n=22, alto=.10, dens=40, lejos=44), briznas=dict(n=300000, x=[30, 62], z=[-20, 24]),
        polvoAire=False, camaraViva=dict(mano=.55, golpes=[[.7, .35], [7.75, .8]], alabeo=[[0, 0], [2.3, -1.6], [4.4, 1.8], [6.4, -1.2], [8.2, 0]])))
    T.capa(dict(tipo="jugadores_nfl", pieza="busto", casco=BASE + "modelos/casco_13688.glb", equipos=EQ, jugadores=js, balon=balon, reloj=RELOJ,
                balonNFL=True, estela=False, anillos=False,
                ondas=[dict(x=48.4, z=0, t0=.7, radio=4.5, ancho=.9, fuerza=.9, dur=.8), dict(x=51.0, z=9.9, t0=7.75, radio=13, ancho=1.9, fuerza=1.9, dur=1.5)],
                pintura=[dict(texto="1 SNAP", x=45.2, z=-3.2, giro=288, alto=1.15, t0=.8, t1=2.1),
                         dict(texto="2 PITCH", x=39.95, z=-3.1, giro=243, alto=1.05, t0=2.85, t1=3.85),
                         dict(texto="3 PASS", x=46.2, z=7.6, giro=275, alto=1.35, t0=5.25, t1=6.0)]))
    T.capa(dict(tipo="holo_nfl", items=[
        dict(tipo="hilo", de=SNAP, a=ATRAPA, color=ORO, t0=0, t1=7.78, sale=.35, cola=.4),
        dict(tipo="etiqueta", sigue="rb", titulo="COREY CLEMENT", sub="#30 · RB", t0=1.6, t1=2.65, color="#29d3ff", alto=.115),
        dict(tipo="etiqueta", sigue="te2", titulo="TREY BURTON", sub="#88 · TE", t0=3.75, t1=5.4, color="#29d3ff", alto=.115),
        dict(tipo="etiqueta", sigue="qb", titulo="NICK FOLES", sub="#9 · QB", t0=7.95, t1=11, color=ORO, alto=.115)]))
    T.E["sol"] = [62.0, 52.0, -70.0]            # ~29° de altura, por detrás de la zona de anotación: contraluz y sombras largas
    T.escena(ambientacion=dict(ao=.75, aoRadio=.8, bruma=0, tinte=[1.03, 1.0, .965], sat=1.16, contraste=1.14, vineta=.22, sol=1.0, solTinte=0),
             desenfoque=[[0, 7], [2.5, 6], [4.4, 4], [5.4, 3.5], [6.8, 5], [7.6, 8], [8.6, 7]], focoRango=.16, sombra={"min": 8, "lejos": 60}, bloom=.45, bloomRadio=34, bloomUmbral=.86,
             tonemap=True, dofSano=True, brumaCielo=False, topeBrillo=1.4, dofMip=True, obturador=dict(n=16, angulo=.5, sol=.014))
    # ---------------- CÁMARA: persigue al balón, un solo plano
    T.cam(0.0, x=48.2, z=.2, y=.55, dist=6.6, incl=5, giro=284, fov=34)
    T.cam(0.8, x=47.0, z=.1, y=.8, dist=7.4, incl=11, giro=284, fov=36)
    T.cam(1.7, x=44.2, z=-.4, y=1.0, dist=8.6, incl=18, giro=278, fov=38)
    T.cam(2.9, x=42.5, z=-2.9, y=.95, dist=8.6, incl=27, giro=244, fov=38)
    T.cam(3.8, x=42.2, z=-2.0, y=.95, dist=8.6, incl=25, giro=243, fov=38)
    T.cam(5.2, x=44.0, z=4.6, y=1.35, dist=6.8, incl=9, giro=264, fov=38)
    T.cam(6.5, x=47.6, z=7.7, y=1.75, dist=6.6, incl=8, giro=276, fov=38)
    T.cam(7.75, x=50.8, z=9.7, y=1.25, dist=6.2, incl=5, giro=292, fov=37)
    T.cam(8.9, x=51.5, z=10.0, y=1.75, dist=5.6, incl=-7, giro=315, fov=38)
    T.cam(10.0, x=51.7, z=10.1, y=2.05, dist=6.0, incl=-12, giro=325, fov=39)
    return T.guarda(os.path.join(AQUI, "tomas", "escena_10s.json"))


if __name__ == "__main__":
    print(escena())
