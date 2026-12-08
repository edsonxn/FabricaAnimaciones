# -*- coding: utf-8 -*-
"""PRUEBA (8-dic-2026): PELEA DE FARMEO de 30 s. El acercamiento del mapa termina en el animal que se farmea, exportado de
wow.export con sus animaciones del juego, peleando contra un grunt orco (el jugador); encima, la interfaz del juego en 2D
(placas, barras de vida, números de daño, barra de lanzamiento, rastreador, botín que vuela).
  python videos/wow_oro_60/atlas/_prueba_pelea.py   → atlas/tomas/pelea_devis.json (no entra en _lista.json)
  python nucleo/atlas3d/render.py videos/wow_oro_60/atlas/tomas/pelea_devis.json videos/wow_oro_60/atlas/render/pelea_devis.mp4
  python videos/wow_oro_60/atlas/_montaje_pelea.py  → salida/wow_oro_60_PELEA_PRUEBA.mp4
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "nucleo", "atlas3d"))
from biblioteca import modelos                       # árboles, rocas y utilería DEL JUEGO (U16): nunca procedurales

AQUI = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(AQUI, "tomas.py"), encoding="utf-8").read().splitlines()
exec(compile("\n".join(_src[:227]), "tomas_helpers", "exec"))      # helpers: PAPEL, ZONA, toma, polvo, flecha, off, xyz…

ORO, ROJO = "#ffd27a", "#ff3a24"
(UX0, UY0), (UX1, UY1) = RZM["zonas"]["ungoro"]["rect"]


def MU(fu, fv):
    x, y = UX0 + fu * (UX1 - UX0), UY0 + fv * (UY1 - UY0)
    return [round((x - SX0) / (SX1 - SX0), 4), round((y - SY0) / (SY1 - SY0), 4)]


GRUNT_P = WX + "/npc_ok/grunt_pelea.glb"
DEVIL = WX + "/creature/trex/devilsaurio.glb"

VOLC = MU(.508, .484)
losaU, POLU = ZONA(SR, "ungoro", [(.4, None)], puntos=[VOLC])
VOLC = adentro(POLU, VOLC)
losaU[0].update(brillo="#8be05a", brilloAncho=2.6)
PEL = adentro(POLU, off(VOLC, -2.0, 9.5))           # claro de la selva al sur del volcán: el volcán queda de fondo
DEV = off(PEL, 1.9, 0)                               # el devilsaurio a la derecha (mira al oeste)
GRU = off(PEL, -1.9, 0)                              # el grunt a la izquierda (mira al este)
MED = off(PEL, 0, 0)

c = [PAPEL(SR)] + losaU
# ACERCAMIENTO EN RELIEVE (pedido del usuario, 8-dic): al bajar la cámara, el cráter de Un'Goro crece DESDE el mapa M de zona
# (misma textura que la losa, preparar.py diorama → papel/ungoro_dio_*) con el volcán y los riscos del borde; la pelea arranca
# sobre el terreno con montañas y, a media pelea, el relieve baja y queda otra vez la losa plana (sin corte; ≤ 14 s de 3D grande).
# zocalo 1.7 > elev 1.6 de la losa: el diorama sale de ADENTRO de la losa y el suelo (max de los dos) nunca salta.
CAJA_U = [.6077, .0981, .9036, .6403]
c += [dict(tipo="diorama", caja=CAJA_U, poligono=POLU, textura=f"{R}/atlas/papel/{SR}_losas.jpg",
           altura=f"{R}/atlas/papel/ungoro_dio_alt.png", pintura=f"{R}/atlas/papel/ungoro_dio_pin.png",
           alto=3.6, zocalo=1.7, estratos=1.4, roca="#6b4a34", sueloSuave=True,
           relieve=[[1.8, 0], [2.6, .5], [3.6, 1], [15.2, 1], [16.6, 0]],
           pinturaK=[[1.8, 0], [3.0, .3], [4.0, 1], [15.0, 1], [16.4, 0]],
           op=[[1.4, 0], [1.45, 1], [16.8, 1], [16.85, 0]]),
      dict(tipo="ambiente", niebla=dict(color="#a8bf8a", densidad=[[2.0, 0], [3.6, .008], [15.2, .008], [16.6, 0]])),
      polvo(2.0, 1.4, area=CAJA_U, areaPol=POLU, n=80, trozos=26, tam=2.0, vel=1.8, sube=1.8, color="#8a7a58", semilla=19)]
# el volcán arde de fondo y la selva rodea el claro
c += [dict(tipo="luz", color="#ff7a2a", xyz=xyz(VOLC, 3.6), dist=12, decae=1.4, intensidad=[[1.0, 0], [2.2, 24], [28, 24], [30, 8]]),
      dict(tipo="nova", u=VOLC[0], v=VOLC[1], radio=3.6, t0=1.6, t1=3.6, cada=1.0, color="#ff6a2a", intensidad=24),
      ]


def ovalo(p, ru, rv):
    return [[round(p[0] + ru * math.cos(a) / 100, 4), round(p[1] + rv * math.sin(a) / D_S, 4)] for a in [i * math.pi / 8 for i in range(16)]]


HUECOS = [ovalo(VOLC, 7, 7), ovalo(PEL, 18, 13)]      # el volcán y un claro ancho: nada alto entre la cámara y la pelea
# Un'Goro trae pocos árboles propios (troncos rotos por los dinosaurios): van bajos y pocos; el resto es SU utilería
# (géiseres, cocos, el cadáver de un threshadon; las burbujas de brea NO: quietas parecen bolas negras flotando). Las palmeras de jungla viven en Tuercespina (por exportar).
c += [dict(tipo="arboles", poligono=POLU, huecos=HUECOS, n=14, semilla=23, alto=2.6, crecer=[1.2, 2.8], op=[[1.0, 0], [1.3, 1]],
           modelos=modelos("ungoro", "arbol")),
      dict(tipo="arboles", poligono=POLU, huecos=HUECOS, n=12, semilla=29, alto=.9, crecer=[1.3, 2.9], op=[[1.0, 0], [1.3, 1]],
           modelos=modelos("ungoro", "utileria", incluir="coconut")),
      dict(tipo="arboles", puntos=[[*off(PEL, -14.0, 6.0), 3.2, 0], [*off(PEL, 15.0, 8.0), 2.6, 0]], semilla=8, alto=3.0,
           op=[[1.0, 0], [1.3, 1]], modelos=modelos("ungoro", "utileria", incluir="geyser")),
      dict(tipo="arboles", puntos=[[*off(PEL, -9.5, 3.5), 2.6, 140]], semilla=10, alto=2.6, medida="mayor", op=[[1.0, 0], [1.3, 1]],
           modelos=modelos("ungoro", "utileria", incluir="threshadoncorpse")),
      dict(tipo="arboles", poligono=POLU, huecos=HUECOS, n=26, semilla=41, alto=1.4, crecer=[1.4, 3.0], op=[[1.0, 0], [1.3, 1]],
           modelos=modelos("ungoro", "roca", incluir="crystal|rock")),
      # en el borde del claro: cristales de Un'Goro, un géiser y huellas de T-rex (utilería del juego, a mano)
      dict(tipo="arboles", puntos=[[*off(PEL, -6.5, -4.0), 1.8, 20], [*off(PEL, 7.5, -3.5), 1.5, 200], [*off(PEL, -4.0, 5.5), 1.2, 90]],
           semilla=5, alto=1.6, op=[[1.0, 0], [1.3, 1]], modelos=modelos("ungoro", "roca", incluir="crystal_(green|yellow)")),
      dict(tipo="arboles", puntos=[[*off(DEV, 3.2, .6), 1.3, 100], [*off(DEV, 5.6, -.4), 1.3, 100]], semilla=6, alto=1.3, medida="mayor",
           op=[[1.0, 0], [1.3, 1]], modelos=modelos("ungoro", "utileria", incluir="trexfootprint$"))]

# --- el DEVILSAURIO llega caminando desde el este, ruge, pelea y muere (animaciones del juego)
D0 = off(DEV, 7.5, -1.2)
dev_anims = [[3.4, "Walk"], [6.0, "BattleRoar", 1.4], [8.9, "Stand"], [9.45, "CombatWound"], [10.6, "AttackUnarmed"],
             [12.05, "CombatWound"], [12.6, "AttackUnarmed"], [14.1, "Stand"], [14.25, "CombatWound"], [15.4, "AttackUnarmed"],
             [17.05, "CombatWound"], [18.05, "CombatWound"], [18.95, "CombatCritical"], [19.9, "Death", 1, False]]
GOLPE_D = [9.45, 10.45, 12.05, 14.25, 15.25, 17.05, 18.05, 18.95]
c.append(dict(tipo="modelo", gltf=DEVIL, u=DEV[0], v=DEV[1], alto=3.4, t0=3.4, t1=28.6, entra="escala", anims=dev_anims, fundido=.2,
              camina=[[3.4, *D0], [6.0, *DEV]], golpes=GOLPE_D, golpeColor="#ff8a50", ancla="devil",
              estrella="«devilsaurios» → el animal que se farmea, de wow.export con sus animaciones, pelea contra el grunt → principio 1"))
# --- el GRUNT (el jugador) llega corriendo desde el oeste, pelea, desuella y celebra
G0 = off(GRU, -8.0, 1.4)
GRU2 = off(DEV, -1.6, .25)                           # junto al cadáver, para desollar
gru_anims = [[6.8, "Run"], [8.6, "Ready1H"], [9.0, "Attack1H"], [10.0, "Attack1H"], [10.95, "Parry1H"], [11.6, "Special1H"],
             [12.6, "Ready1H"], [13.2, "CombatWound"], [13.8, "Attack1H"], [14.8, "Attack1H"], [16.0, "CombatWound"],
             [16.6, "Special1H"], [17.6, "Attack1H"], [18.5, "Special1H"], [19.5, "Ready1H"], [20.5, "Walk"], [21.2, "KneelStart", 1.3, False],
             [22.5, "KneelLoop"], [23.4, "KneelEnd", 1.4, False], [24.7, "EmoteCheer"], [27.5, "Stand"]]
GOLPE_G = [13.2, 16.0]
c.append(dict(tipo="modelo", gltf=GRUNT_P, u=GRU[0], v=GRU[1], alto=1.5, t0=6.8, t1=28.6, entra="escala", anims=gru_anims, fundido=.15,
              camina=[[6.8, *G0], [8.6, *GRU], [20.5, *off(GRU, .02, 0)], [21.2, *GRU2]], golpes=GOLPE_G, ancla="grunt"))

# --- impactos: chispa + polvo en cada golpe (dorado = tuyo, rojo = mordida; blanco grande = crítico)
GOLPES_G = [(9.45, 0), (10.45, 0), (12.05, 1), (14.25, 0), (15.25, 0), (17.05, 1), (18.05, 0), (18.95, 1)]
for i, (t, crit) in enumerate(GOLPES_G):
    p = off(DEV, -.9, 0)
    c += [dict(tipo="nova", u=p[0], v=p[1], radio=1.6 if crit else 1.0, t0=t - .02, t1=t + .45, cada=1.0,
               color="#fff2c0" if crit else "#ffc24a", intensidad=30 if crit else 18),
          polvo(t, .6, u=p[0], v=p[1], radio=.006, n=18 if crit else 10, trozos=5, tam=.5, vel=.9, sube=.6, color="#5a4430", semilla=50 + i)]
for i, t in enumerate([11.2, 13.2, 16.0]):            # mordidas (la de 11.2 la PARA)
    p = off(GRU, .4, 0)
    c += [dict(tipo="nova", u=p[0], v=p[1], radio=1.1, t0=t - .02, t1=t + .45, cada=1.0, color="#dfe8ff" if i == 0 else ROJO,
               intensidad=22),
          polvo(t, .6, u=p[0], v=p[1], radio=.006, n=12, trozos=5, tam=.5, vel=.9, sube=.6, color="#5a4430", semilla=80 + i)]
# rugido: onda de polvo en el suelo · muerte: golpe de polvo grande
c += [dict(tipo="nova", u=DEV[0], v=DEV[1], radio=4.5, t0=6.3, t1=8.4, cada=.7, color="#d9c39a", intensidad=12),
      polvo(6.4, 1.4, u=DEV[0], v=DEV[1], radio=.02, n=40, trozos=12, tam=.9, vel=1.4, sube=.5, color="#6a5438", semilla=11),
      polvo(21.0, 1.2, u=DEV[0] + .01, v=DEV[1], radio=.02, n=50, trozos=14, tam=1.1, vel=1.2, sube=.7, color="#5a4430", semilla=12),
      dict(tipo="sello", u=DEV[0], v=DEV[1], radio=2.2, color=ORO, t0=21.3, dur=.5, gira=-4, semilla=88,
           op=[[21.25, 0], [21.3, 1], [24.4, 1], [25.0, 0]])]
# ★ «…y ahí viene su primo»: otro devilsaurio patrulla al fondo cuando la cámara sube
P0, P1 = off(VOLC, 9.0, 4.5), off(VOLC, 3.0, 8.0)
c += [dict(tipo="modelo", gltf=DEVIL, u=P0[0], v=P0[1], alto=3.4, t0=25.4, t1=30, entra="escala", anims=[[25.4, "Walk"]],
           camina=[[25.4, *P0], [30.0, *P1]], aro=ROJO, ancla="primo",
           estrella="«su primo» → el siguiente devilsaurio ya patrulla hacia ti mientras celebras → principio 1")]

cam = [dict(t=0, u=.7, v=.5, dist=66, incl=58, giro=18),
       dict(t=2.0, u=VOLC[0], v=VOLC[1] + .03, dist=40, incl=54, giro=14),
       dict(t=4.2, u=MED[0] + .006, v=MED[1], dist=19, incl=43, giro=12, sobre=1.5),
       dict(t=7.0, u=MED[0] + .004, v=MED[1], dist=16, incl=40, giro=28, sobre=1.5),
       dict(t=9.0, u=MED[0], v=MED[1], dist=15, incl=36, giro=40, sobre=1.5),
       dict(t=13.0, u=MED[0], v=MED[1], dist=14.5, incl=34, giro=78, sobre=1.5),
       dict(t=17.0, u=MED[0], v=MED[1], dist=14.5, incl=35, giro=112, sobre=1.5),
       dict(t=20.4, u=MED[0] + .004, v=MED[1], dist=14, incl=36, giro=128, sobre=1.3),
       dict(t=24.2, u=DEV[0] - .006, v=DEV[1], dist=13, incl=40, giro=146, sobre=1.2),
       dict(t=26.6, u=MED[0] + .02, v=MED[1] - .03, dist=22, incl=46, giro=160),
       dict(t=30.0, u=VOLC[0], v=VOLC[1] + .02, dist=46, incl=54, giro=170)]

toma("pelea_devis", 0, 30, c, cam, sol=[-35, 72, 25], desenfoque=[[0, 8], [4, 5], [26, 5], [30, 8]], focoRango=.25,
     anclas={"pelea": [MED[0], MED[1], 2.0], "volcan": [VOLC[0], VOLC[1], 2.0]})
print("tomas/pelea_devis.json  PEL", PEL, "DEV", DEV, "GRU", GRU)
