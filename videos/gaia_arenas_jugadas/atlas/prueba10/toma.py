# -*- coding: utf-8 -*-
"""Prueba de 10 s del kit de arenas (21-dic-2026): 2 contra 2 en las Ruinas de Lordaeron. Jugada INVENTADA para la prueba.
El sanador está detrás de la tumba y no ve a su paladín → el tiempo se detiene y la cámara sube a explicarlo → sale, lo ve y lo salva.
Tiempos de jugadores y hechizos en tiempo de ACCIÓN (a); cámara, visión y rótulos en tiempo de VIDEO (t). a = t hasta 2,4 y a = t − 2,5 desde 5,1."""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "../../../../nucleo/atlas3d"))
from arenas import Arena, MODULOS
A = Arena("lordaeron")
Y0 = float(os.environ.get("Y0", 97.7844))                # altura en el motor del cero del GLB (la imprime luces_mundo)
capas = [
    A.mundo(oculta="fk_plaguebarrel|slimebubbles|web|duskwoodbush03.?obj.?006"), A.luces(max=8, radio=75),
    dict(tipo="reloj", claves=[[0, 0], [2.4, 2.4], [2.62, 2.46], [4.9, 2.48], [5.1, 2.6], [10, 7.5]]),
    A.jugador("paladin", "paladin", "aliado", [(0, 1650.5, 1286)], nombre="PALADÍN", fichaDx=[[1.4, 0], [1.8, 165], [2.5, 185], [2.6, 185], [2.85, 0]], mira="guerrero", vida=[[1.5, 1], [1.56, .74], [1.75, .74], [1.81, .55], [2.28, .55], [2.34, .24], [5.3, .24], [6.3, .93]],
              acciones=[[2.72, "ReadySpellDirected", 1], [5.75, "Attack2H", 1.1]]),
    A.jugador("guerrero", "guerrero", "rival", [(0, 1639.5, 1291.5), (.95, 1648.6, 1288.6)], nombre="GUERRERO", fichaDx=[[.45, 0], [.8, 215], [1.4, 235], [2.2, 290], [2.9, 290], [3.4, 0], [5.9, 0], [6.25, 215], [7.0, 215], [7.35, 0]], fichaDy=[[.45, 0], [.8, 165], [1.5, 235], [2.2, 195], [2.8, 195], [3.3, 0], [5.9, 0], [6.25, 100], [7.0, 100], [7.35, 0]], sobreCabeza=.03, mira="paladin", vida=[[6.42, 1], [6.5, .52]],
              acciones=[[1.03, "Attack2H", 1], [1.84, "Attack1H", 1], [3.45, "Attack1H", 1], [4.5, "Attack2H", 1]]),
    A.jugador("mago", "mago", "rival", [(0, 1656.8, 1291.6)], nombre="MAGO", mira="paladin", reposo="ReadySpellDirected", acciones=[[.55, "SpellCastDirected", 1], [1.65, "ReadySpellDirected", 1, 1.9], [3.6, "SpellCastDirected", 1], [4.7, "ReadySpellDirected", 1, 9]]),
    A.jugador("sacerdote", "sacerdote", "aliado", [(0, 1676, 1281), (2.6, 1676, 1281), (3.55, 1673.8, 1272.8), (4.95, 1660.8, 1272.6)], nombre="SACERDOTE", mira="paladin", acciones=[[5.05, "ChannelCastDirected", 1, 4]]),
    dict(tipo="hechizo", forma="corte", de="guerrero", a="paladin", t=1.5, color="#ff7a4a", fuerza=.8),
    dict(tipo="hechizo", forma="proyectil", de="mago", a="paladin", t=1.0, vuelo=.75, color="#6fc4ff", fuerza=.8),
    dict(tipo="hechizo", forma="corte", de="guerrero", a="paladin", t=2.28, color="#ff5a30", fuerza=1.2, incl=-.35),
    dict(tipo="hechizo", forma="escudo", de="paladin", a="paladin", t=2.85, dur=2.5, color="#ffd45a"),
    dict(tipo="hechizo", forma="corte", de="guerrero", a="paladin", t=3.85, color="#ff7a4a", fuerza=.5),
    dict(tipo="hechizo", forma="proyectil", de="mago", a="paladin", t=4.05, vuelo=.75, color="#6fc4ff", fuerza=.5),
    dict(tipo="hechizo", forma="haz", de="sacerdote", a="paladin", t=5.2, dur=1.2, color="#ffe08a", cura=True, fuerza=.6),
    dict(tipo="hechizo", forma="cura", de="sacerdote", a="paladin", t=5.35, dur=1.5, color="#8dffb0"),
    dict(tipo="hechizo", forma="corte", de="paladin", a="guerrero", t=6.4, color="#ffd76a", fuerza=1.0, incl=.7),
    dict(tipo="vision", de="sacerdote", a="paladin", t0=3.0, t1=4.85, dx=-215, dy=-10), dict(tipo="vision", de="sacerdote", a="paladin", t0=6.95, t1=7.55, dy=120),
    dict(tipo="rotulo", t0=3.2, t1=4.95, texto="SIN VISIÓN NO HAY CURACIÓN", color="#ff4a3d", sub="la tumba le tapa a su compañero"),
    dict(tipo="rotulo", t0=7.7, t1=9.7, x=.2, y=960, texto="SE ASOMA Y LO SALVA", color="#38e06a", sub="de 24 % a 93 % de vida"),
    dict(tipo="etiqueta", a="paladin", t0=5.5, t1=6.85, texto="ESCUDO DIVINO", color="#ffd45a", dx=-250, dy=20),
    dict(tipo="camara_viva"),
    dict(tipo="ambiente", cielo=dict(arriba="#141d38", abajo="#8a6a6e", nubes=True)),
    dict(tipo="pro", muestras=int(os.environ.get("MUESTRAS", 16)), lente=dict(apertura=[[0, 4], [2.4, 5], [3.4, 1.5], [5, 1.5], [8, 3.5], [10, 5]], obturador=.5, sol=.014),
         niebla=dict(densidad=.032, base=round(Y0 + 34.5 * A.e, 3), alto=1.6, max=60, dia=1, grumos=.8, color="#4c4a66", rayo="#ffb877", rayos=1.0),
         bloom=dict(k=.55, umbral=.85), color=dict(exposicion=1.42, sat=1.06, contraste=1.08, vineta=.34, sombras="#c9d4ff", luces="#fff0dc"), ao=.65, aoRadio=.35),
]
cam = [A.cam(0, 1649.5, 1287, 25, 11, 254), A.cam(1.2, 1649.5, 1287, 18, 9, 266, alto=2.5), A.cam(2.4, 1650, 1286.5, 12.5, 10, 280, alto=2.75), A.cam(3.5, 1658.5, 1284.5, 47, 47, 256, 42), A.cam(4.9, 1659, 1284, 45, 48, 268, 42),
       A.cam(6.6, 1657, 1282.5, 29, 27, 279, 42), A.cam(7.9, 1656.5, 1284, 22, 15, 288, 42), A.cam(8.7, 1655.5, 1284.3, 20.5, 13, 291, 42), A.cam(10, 1650.5, 1286.8, 12.5, 14, 299, 40)]
json.dump(dict(ancho=1920, alto=1080, fps=30, de=0, a=10, calidad="aaa", modulos=MODULOS, nearAuto=True, near=.05, fondo="#2a2438", sol=[-62, 30, -46], luz=1.25,
               ambientacion=dict(sol=1.35, relleno=.62, solTinte=.45), sombra=dict(min=5, suelo=round(Y0 + 35 * A.e, 3)), capas=capas, camara=cam), open(AQUI + "/toma.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
