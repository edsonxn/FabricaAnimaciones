# -*- coding: utf-8 -*-
"""«Los verdaderos amos»: prueba de novela de lore de WoW con el Kit Atlas. Cuatro escenarios, un solo reloj (segundos del video).
python toma.py [alto] [muestras]  →  villa.json · entrada.json · trono.json · noche.json   (y tiempos.json para la mezcla)
Fuente de la historia: misiones 4183-4186 («The True Masters»); qué es dramatización: ESTADO.md."""
import json, os, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(A, "../../../../nucleo/atlas3d"))
from novela import Escena, WX
ALTO, MU = int((sys.argv + [1080])[1]), int((sys.argv + [0, 16])[2] if len(sys.argv) > 2 else 16)
V = json.load(open(os.path.join(A, "voz.json"))); GIRO, ANIM, VEL, DESDE, DX = float(os.environ.get("GIRO", 250)), os.environ.get("ANIM", "BattleRoar"), float(os.environ.get("VEL", .9)), float(os.environ.get("DESDE", .43)), float(os.environ.get("DX", .25)); TAM = float(os.environ.get("TAM", .4))
T = dict(o1=4.55, s1=10.75, b1=14.2, p1=16.25, b2=20.35, p2=23.95)                  # cuándo empieza cada línea
FIN = dict(villa=8.6, entrada=10.3, trono=23.5, noche=28.6)
json.dump(dict(voz=T, fin=FIN), open(os.path.join(A, "tiempos.json"), "w"))
voz = lambda *l: [(T[i], V[i]) for i in l]
ESPADA = dict(gltf=WX + "npc_ok/nov_bolvar.glb", nodos="Main-hand")


def pro(exp=1.3, sat=1.0, sombras="#c9d4ff", luces="#fff0dc", vin=.38, ap=3.5, bloom=.5, **n):
    return dict(tipo="pro", muestras=MU, lente=dict(apertura=ap, obturador=.3, sol=.014), bloom=dict(k=bloom, umbral=.85), ao=.6, aoRadio=.3,
                color=dict(exposicion=exp, sat=sat, contraste=1.08, vineta=vin, sombras=sombras, luces=luces), **({"niebla": n} if n else {}))


# ------------------------------------------------------------------------------------------------ 1 · VILLA DEL LAGO
e = Escena(WX + "mundo/crestagrana.glb", [-2320, -2080, -9400, -9160], 64, 0, FIN["villa"])
G, O, S = (-2209.6, -9270.2), (-2207.45, -9270.2), (-2212.4, -9267.2)
e.actor("guardia", "nov_guardia", [(0, G, "orco", dict(reposo="Ready1H"))], altoYd=2.1, prestado=[ESPADA], ve=[[0, "orco"]],
        acciones=[[.25, "Attack1H", 1], [1.98, "Parry1H", 1.1], [2.95, "Special1H", 1.05]])
e.actor("orco", "nov_grunt", [(0, O, "guardia", dict(reposo="Ready1H"))], altoYd=2.35, voz=voz("o1"), sueltaArma=4.0, ve=[[0, "guardia"], [6.3, dict(hacia="guardia", gira=8, baja=-4)]], habla=1.1,
        acciones=[[.45, "Parry1H", 1], [1.1, "Attack1H", 1], [1.82, "Attack2H", 1.05], [3.38, "CombatCritical", 1.5], [3.62, "KneelStart", 2.1, 0, .12], [4.28, "KneelLoop", 1, 30]])
e.actor("solomon", "nov_solomon", [(0, [(0, -2212, -9262.5), (2.6, -2212.2, -9265.2), (3.6, *S)], "orco")], altoYd=2.05, ve=[[0, "orco"], [8.15, dict(hacia="orco", baja=20, gira=-12)]], acciones=[[7.62, "StandWound", .8]])
for t, f in ((.7, .7), (1.55, .7), (2.32, 1.15), (3.42, 1.3)):
    e.capas.append(dict(tipo="chispazo", t=t, entre=["guardia", "orco"], h=.66, fuerza=f, color="#ffb765"))
e.libre(0, -2208.8, -9269.0, 65.7, 17.5, 5.5, 197, 38, hasta=dict(dist=10, incl=4, giro=190, x=-2208.5, z=-9269.6, yg=65.4), luz=dict(contra=None, clave=None))
e.plano(1.75, "orco", "guardia", ang=-74, lejos=4.0, medio=.5, h=.52, alto=.15, fov=40, hasta=dict(ang=-66, lejos=3.6), mano=.012)
e.plano(2.98, "orco", "guardia", ang=-24, lejos=4.0, h=.72, alto=.35, fov=40, hasta=dict(h=.55, lejos=3.6), mano=.012)
e.plano(4.4, "orco", "guardia", ang=-36, lejos=1.75, h=.56, alto=.14, fov=34, hasta=dict(lejos=1.4, ang=-28))
e.plano(7.45, "solomon", "orco", ang=30, lejos=1.8, h=.86, alto=.02, fov=34, hasta=dict(lejos=1.4))
e.capas.append(dict(tipo="motas", u=e.uv(*O)[0], v=e.uv(*O)[1], yg=64.6, radio=6, alto=4, n=46, color="#ffb27a", tam=.035, sube=.25, op=.5))
e.json(os.path.join(A, "villa.json"), alto=ALTO, luzSol=1.05, sol=[-62, 22, -46], fondo="#2b2838", ambientacion=dict(sol=1.25, relleno=.62, solTinte=.5), sombra=dict(min=4),
       luz=dict(clave=dict(color="#ffd3a6", int=.9, ang=50), contra=dict(color="#7fa6ff", int=1.9, ang=205)),
       capas_extra=[dict(tipo="luces_mundo", busca="lamp|lantern|torch", centro=list(e.uv(*O)), radio=45, max=5, int=4, dist=12, llama=.35, halo=.22),
                    dict(tipo="ambiente", cielo=dict(arriba="#26355e", abajo="#d08a63", nubes=True)), pro(exp=1.2, sat=.92, vin=.42)])

# ------------------------------------------------------------------------------------------------ 2 · VENTORMENTA, LA PUERTA
e = Escena(WX + "mundo/ventormenta_entrada.glb", [-250, 210, -230, 230], 6, FIN["villa"], FIN["entrada"])
E0, E1 = json.load(open(os.path.join(A, "entrada_xz.json"))) if os.path.exists(os.path.join(A, "entrada_xz.json")) else ((177.5, 0), (172, -.2))
e.actor("solomon", "nov_solomon", [(8.6, [(8.3, *E0), (10.8, *E1)], 180)], altoYd=2.05)
# las cinco estatuas del Valle de los Héroes, con la posición y el giro que traen en stormwind.wmo (MODD)
e.adorno(*[(f"{WX}world/generic/human/passivedoodads/statues/statue{n}.glb", p, q, 1) for n, p, q in (
    ("khadgar", (57.04, -11.57, -2.6), (0, 0, .3827, .9239)), ("alleria", (56.14, 13.95, -2.6), (0, 0, -.3827, .9239)), ("turalyon", (18.98, .34, -2.6), (0, 0, .0262, .9997)),
    ("kurdran", (94.02, -12.03, -2.62), (0, 0, .4579, .889)), ("danath", (95.47, 14.87, -2.61), (0, 0, -.5336, .8457)))])
e.libre(8.6, 150, 0, 4.6, 36, 7, 90, 42, hasta=dict(dist=31, incl=5.5, yg=5.4))
e.json(os.path.join(A, "entrada.json"), alto=ALTO, sol=[62, 40, 30], fondo="#7fa3cf", ambientacion=dict(sol=1.35, relleno=.8), sombra=dict(min=6),
       luz=dict(contra=dict(color="#ffe2b0", int=1.2)), capas_extra=[dict(tipo="llano", yg=-12.6, color="#4d8596", brillo=.6, ondas=26), dict(tipo="ambiente", cielo=dict(arriba="#4f86c6", abajo="#b9cde0", nubes=True)), pro(exp=1.15, sat=1.02, vin=.3, ap=.5)])

# ------------------------------------------------------------------------------------------------ 3 · SALÓN DEL TRONO
MT = [-315, -195, -520, -400]
e = Escena(WX + "mundo/ventormenta_trono.glb", MT, 22, FIN["entrada"], FIN["trono"])
B, P, S = (-255, -473.2), (-253.1, -473.0), (-255.2, -469.0)
e.actor("solomon", "nov_solomon", [(0, S, "bolvar")], altoYd=2.02, voz=voz("s1"), ve=[[0, "bolvar"], [16.3, "prestor"], [20.4, "bolvar"], [22.35, dict(hacia="bolvar", baja=30)]],
        acciones=[[10.75, "EmoteTalkExclamation", 1.05], [12.45, "EmoteTalk", 1.1], [14.1, "EmoteTalkQuestion", .5, .8]])
e.actor("bolvar", "nov_bolvar", [(0, B, "solomon")], altoYd=2.16, voz=voz("b1", "b2"), oculta="Main-hand", ve=[[0, "solomon"], [15.3, dict(hacia="solomon", gira=42)], [19.6, dict(hacia="solomon", gira=13)]],
        acciones=[[20.35, "EmoteTalk", .9]])
e.actor("prestor", "nov_prestor", [(0, P, "solomon"), (16.15, [(16.0, *P), (17.5, -253.5, -472.1)], "solomon", dict(andar="Walk", zancada=2.0))], altoYd=1.95, voz=voz("p1"), habla=.55,
        ve=[[0, "solomon"], [15.7, "bolvar"], [16.3, "solomon"], [19.45, dict(hacia="solomon", gira=-24, baja=3)], [20.3, "bolvar"], [21.5, "solomon"]], acciones=[[17.6, "EmoteTalk", .95], [22.3, "EmoteLaugh", .6, 1.2, .2]])
e.plano(10.3, "bolvar", "solomon", ang=-31, lejos=9.4, medio=.35, h=.95, alto=.6, lado=.45, fov=34, hasta=dict(lejos=7.6, alto=.3, h=.8))
e.plano(11.3, "solomon", "bolvar", ang=28, lejos=2.7, h=.82, alto=.03, fov=36, hasta=dict(lejos=1.45, h=.86), suave=True)
e.plano(14.05, "bolvar", "solomon", ang=-22, lejos=1.45, h=.88, alto=-.04, lado=.1, fov=34, hasta=dict(lejos=1.2))
e.plano(16.15, "prestor", "solomon", ang=-30, lejos=3.0, h=.74, alto=.1, lado=.12, fov=36, sigue=True, suave=True, hasta=dict(lejos=1.25, h=.85, alto=.0, lado=0, ang=-24), hastaT=19.0)
e.plano(20.3, "bolvar", "solomon", ang=-3, lejos=3.5, h=.82, alto=.05, lado=0, fov=30, hasta=dict(lejos=3.1))
e.plano(21.95, "solomon", "bolvar", ang=26, lejos=1.8, h=.80, alto=-.05, fov=36, hasta=dict(lejos=2.3))
d = e.uv(-255.3, -499.2); e.capas.append(dict(tipo="telon", u=d[0], v=d[1], yg=18.9, ancho=6, alto=8.9, puerta=WX + "puerta_ventormenta.png"))
c = e.uv(-255, -471); e.capas.append(dict(tipo="motas", u=c[0], v=c[1], yg=19.2, radio=7, alto=6, n=60, color="#ffe3b0", tam=.022, op=.45))
SALA = dict(alto=ALTO, sombra=dict(min=5))
e.json(os.path.join(A, "trono.json"), **SALA, luzSol=1.25, sol=[-62, 34, -46], fondo="#2a2018", ambientacion=dict(sol=1.35, relleno=.85),
       luz=dict(clave=dict(color="#ffdcae", int=1.25, ang=48), contra=dict(color="#9cc0ff", int=1.7, ang=208)),
       capas_extra=[dict(tipo="ambiente", cielo=dict(arriba="#07080d", abajo="#1d1812", nubes=False)), pro(exp=1.0, sat=1.0, vin=.4)])

# ------------------------------------------------------------------------------------------------ 4 · LA SOMBRA
e = Escena(WX + "mundo/ventormenta_trono.glb", MT, 19, FIN["trono"], FIN["noche"])
P = (-262, -471)
e.actor("prestor", "nov_prestor", [(0, P, (-240, -470))], altoYd=1.95, voz=voz("p2"), habla=.6, ve=[[0, (-250, -468.5, 20.4)], [24.75, (-250, -476.5, 20.7)]],
        acciones=[[25.0, "EmoteTalk", .8]], ojos=dict(color="#ff6a1c", op=[[27.2, 0], [27.75, 1]]))
W = lambda x, z, y: [*e.uv(x, z), y]
e.capas.append(dict(tipo="sombra_viva", luz=W(-247, -469, 19.6), hacia=W(-283, -471.5, 29.5), abre=64, color="#ff9c50", int=[[23.5, 2.2], [27, 3.0]], difumina=.3, negro=.02, figuras=[
    dict(gltf=WX + "npc_ok/nov_prestor.glb", anim="Stand", giro=0, alto=[[24.9, .72], [26.0, 1.05]], y=[[24.9, -.42], [26.0, -.1]], op=[[25.25, 1], [25.75, 0]]),
    dict(gltf=WX + "npc_ok/nov_onyxia.glb", anim=ANIM, vel=VEL, desde=DESDE, giro=GIRO, alto=[[25.0, .22], [26.2, TAM], [28.6, TAM * 1.06]], x=DX, y=[[25.0, -.4], [26.2, TAM - .57]], op=[[25.15, 0], [25.6, 1]])]))
e.plano(23.5, "prestor", ang=24, lejos=2.4, h=.82, alto=-.1, fov=40, hasta=dict(lejos=1.9))
e.plano(24.95, "prestor", ang=12, lejos=3.9, h=1.2, alto=-1.0, fov=56, hasta=dict(lejos=4.8, h=1.42))
e.plano(27.3, "prestor", ang=16, lejos=1.15, h=.88, alto=0, fov=32, hasta=dict(lejos=.92))
e.capas.append(dict(tipo="motas", u=e.uv(*P)[0], v=e.uv(*P)[1], yg=19.2, radio=7, alto=6, n=60, color="#ff9a55", tam=.025, sube=.3, op=.6))
e.json(os.path.join(A, "noche.json"), **SALA, luzSol=.16, sol=[-62, 34, -46], fondo="#0b0d18", ambientacion=dict(sol=.2, relleno=.22),
       luz=dict(clave=dict(color="#ffa763", int=1.5, ang=40, alto=.4), contra=dict(color="#5f86ff", int=2.4, ang=200)),
       capas_extra=[dict(tipo="ambiente", cielo=dict(arriba="#070a16", abajo="#141a30", nubes=False)), pro(exp=1.15, sat=1.0, vin=.5, bloom=.7)])
print("ok", {k: len(json.load(open(os.path.join(A, k + ".json"), encoding="utf-8"))["capas"]) for k in FIN})
