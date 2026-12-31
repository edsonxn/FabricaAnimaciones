# -*- coding: utf-8 -*-
"""PRUEBA DEL CAMAROTE (no es toma final): python toma_camarote.py [alto] [muestras] → toma/prueba_camarote.json. 15.0 s, siete planos, tiempos supuestos (sin voces)."""
import json, math, os, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(A, "../../nucleo/atlas3d"), A]
import novela; from novela import Escena; from dado import cuaternion, UNI, DEC
novela.MODULOS = [f"/nucleo/atlas3d/{m}.js" for m in ("capas_accion",)] + ["/videos/novela_vancleef/capas_vancleef.js", "/nucleo/atlas3d/capas_pro.js", "/nucleo/atlas3d/materiales_novela.js"]
ALTO, MU = int((sys.argv + [1080])[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 16
U = "/videos/novela_vancleef/"; ESPADA = "/videos/novela_ermitano/wx_local/item/objectcomponents/weapon/sword_1h_long_a_01_tx.glb"; FIN = 15.0
piso = lambda z: max(.21, .67 + (z - .04) * .0774); DENTRO = .79      # DENTRO = piso del ropero
e = Escena(U + "set/camarote.glb", [-60, 60, -60, 60], .5, 0, FIN)
def cam(t, C0, M0, fov=36, C1=None, M1=None, fov1=None, **k):
    """cámara libre de C (x, y, z) hacia M, con empuje hasta C1 → M1"""
    def q(C, M): d = [C[i] - M[i] for i in range(3)]; l = math.dist(C, M); return l, math.degrees(math.asin(d[1] / l)), math.degrees(math.atan2(d[0], d[2]))
    l, i, g = q(C0, M0); C1, M1 = C1 or C0, M1 or M0; l1, i1, g1 = q(C1, M1); g1 += 360 * round((g - g1) / 360)
    e.libre(t, M0[0], M0[2], M0[1], l, i, g, fov, hasta=dict(x=M1[0], z=M1[2], yg=M1[1], dist=l1, incl=i1, giro=g1, fov=fov1 or fov), **k)
esp = lambda mano, de=0, a=99: dict(gltf=ESPADA, esc=.95, de=de, a=a, agarra=dict(modo="puno", mano=mano, punto=[0, 0, 0], eje=[1, 0, 0], cara=[0, -1, 0]))
# ---- tiempos
P2, P3, P4, P5, P5B, P6 = 1.9, 4.2, 6.5, 9.7, 11.7, 12.8; CIERRA = (4.4, 5.1); PANO = 5.4      # PANO = la mano le tapa la boca y ahí aparece el pañuelo (Edson/Tlacuache, 26-dic: con su hija va a cara descubierta)
NIN = (.6, -5.92); FR = (.6, -5.26)
# ---- puertas y dados (antes que los actores: las manos los buscan)
ab = [[P3 - .01, 104], [P3, 66], [P3 + .2, 62], [CIERRA[1] - .12, 19], [CIERRA[1], 15]]      # quedan entornadas 15°: la rendija mide ~.12 yd
hoja = lambda n, x, y, abre, eje: dict(gltf=U + f"set/puerta_{n}.glb", **dict(zip("uv", e.uv(x, -5.468))), yg=y, abre=abre, eje=eje, op=ab)
e.capas.append(dict(tipo="puertas", id="ropero", giro=-90, esc=.95, hojas=[hoja("i", -.03, .784, -1, [.11, 2.44, .06]), hoja("d", 1.233, .769, 1, [.11, 2.49, -.07])]))
dado = lambda n, cara, t0, t1, a, b, giro, fase: dict(gltf=U + f"set/dado_{n}.glb", r=.085, t0=t0, t1=t1, va=[list(e.uv(*a)), list(e.uv(*b))], q=cuaternion(cara, giro), yg=.4, brinca=.2, fase=fase, desde=P5 - .016)
D0, D1 = (.42, -4.98), (.68, -5.06)
e.capas.append(dict(tipo="dados", id="dados", lista=[dado("dec", DEC.index("90"), P5 - .25, P5 + 1.0, (1.5, -1.2), D0, 14, 0), dado("uni", UNI.index("8"), P5 - .15, P5 + 1.28, (1.1, -1.0), D1, -12, .7)]))
# ---- la niña
e.actor("nina", U + "npc/nina.glb", [(0, [(-.3, 1.95, -.55), (P2 - .05, .72, -4.35)], (.6, -9), dict(andar="Run", zancada=1.5)), (P2, NIN, (.6, 9), dict(fijo=DENTRO)), (P3, NIN, 0, dict(oculto=True)), (P5, (.565, -5.86), (.6, 9), dict(fijo=DENTRO)), (P6, (.575, -5.83), (.6, 9), dict(fijo=DENTRO))],
        ve=[[0, None], [P2, "edwin"], [P5, (.6, -4.9, .5)], [P5 + 1.2, (.75, -4.3, 1.2)], [P5B, (.62, -4.4, 1.85)], [P6, (.62, -4.4, 1.85)], [P6 + 1.0, (.8, -3.6, 2.1)]], altoYd=1.28, contacto=.8, cuello=dict(abajo=30, lado=40))
# ---- Edwin
COMBATE = [(P4, [(P4, -.2, -2.9), (P4 + .9, 1.0, -2.7), (P4 + 1.9, 1.0, -2.45), (P4 + 3.1, .92, -2.3)], "marda", dict(reposo="Ready1H", zancada=1.4))]
e.actor("edwin", U + "npc/edwin.glb", [(0, [(-.3, 2.35, .0), (P2 - .05, .9, -3.62)], (.6, -9), dict(andar="Run", zancada=2.6)), (P2, FR, NIN), (P3, (.6, -4.75), (.6, -6)), (PANO + .42, [(PANO + .42, .6, -4.75), (P4, .3, -3.9)], (-.3, -2), dict(zancada=1.6))] + COMBATE + [(P5, (0, 0), 0, dict(oculto=True))],
        ve=[[0, "nina"], [P2, "nina"], [P3, (.6, -5.9, 1.85)], [P4, "marda"], [P4 + 1.7, "otro"], [P4 + 2.4, "marda"]], oculta="Main-hand|Off-hand", altoYd=2.05, adjuntos=json.load(open(A + "/exp/npc/v_edwin.adj.json")), prenda=[["Head_Item", PANO]], cara="seria",
        acciones=[[P4, "Attack1H", 1.15], [P4 + .75, "AttackOff", 1.15], [P4 + 1.5, "Parry1H", 1.0], [P4 + 2.05, "Attack1HPierce", 1.1], [P4 + 2.75, "Attack1H", 1.1]],
        toca=[dict(mano="L", a="nina", hueso="SpineUp", corre=[-.1, .1, 0], palma=.06, op=[[0, 1], [P2 - .01, 1], [P2, 0]]),
              dict(mano="R", a="nina", hueso="Neck", corre=[.10, -.13, -.13], palma=.13, apunta=[-.75, .5, .45], cierra=.25, op=[[P2 - .01, 0], [P2, .55], [P2 + .4, 1], [P2 + .95, 1], [P2 + 1.15, .9], [P2 + 1.4, 1], [P3 - .3, 1], [P3 - .01, .6], [P3, 0]]),
              dict(mano="R", puerta=["ropero", 0, .36], palma=.12, apunta=[.9, .4, 0], cierra=.3, op=[[P3 - .01, 0], [P3, .85], [CIERRA[0], 1], [CIERRA[1] - .12, 1], [CIERRA[1] + .1, 0]]),
              dict(mano="R", a="edwin", hueso="Head", corre=[.18, -.12, .05], palma=.09, apunta=[0, .08, -1], cierra=.2, op=[[CIERRA[1], 0], [PANO - .06, 1], [PANO + .05, 1], [PANO + .27, 0]]), dict(mano="L", puerta=["ropero", 1, .36], palma=.12, apunta=[.9, .4, 0], cierra=.3, op=[[P3 - .01, 0], [P3, .85], [CIERRA[0], 1], [CIERRA[1] - .12, 1], [CIERRA[1] + .15, 0]])],
        lleva=[esp("R", P4), esp("L", P4)])
# ---- Marda y otro mercenario
KN = (1.1, -4.56)
e.actor("marda", U + "npc/marda.glb", [(0, (1.3, -1.35), "edwin", dict(oculto=True)), (P4, [(P4, 1.7, -1.5), (P4 + .9, .35, -1.3), (P4 + 2.0, .12, -1.3), (P4 + 3.1, .5, -1.1)], "edwin", dict(reposo="Ready1H", zancada=1.3)), (P5, [(P5 - .2, 1.75, -1.5), (P5 + 1.05, *KN)], (.6, -5.6), dict(zancada=2.1)), (P5 + 1.1, KN, (.6, -5.6), dict(reposo="KneelLoop"))],
        ve=[[0, "edwin"], [P5, (.6, -5.0, .4)]], oculta="Main-hand|Off-hand|Head_Item|Shoulder", altoYd=1.95, acciones=[[P4 + .25, "Parry1H", 1.0], [P4 + .95, "Attack1H", 1.1], [P4 + 2.2, "Parry1H", 1.0], [P4 + 2.75, "Attack1HPierce", 1.1]],
        toca=[dict(mano="L", dado=["dados", 1], corre=[-.05, .11, .08], palma=.12, cierra=.35, op=[[P5 + 1.45, 0], [P5 + 1.95, .55], [P6, .6], [P6 + .5, 0]])], lleva=[esp("R", P4, P5)])
e.actor("otro", U + "npc/otro.glb", [(0, (-1.6, -1), 0, dict(oculto=True)), (P4, [(P4, -1.9, -.9), (P4 + 1.2, -.7, -1.5), (P4 + 2.2, -.35, -1.75), (P4 + 3.1, -.9, -1.5)], "edwin", dict(reposo="Ready1H", zancada=1.3)), (P5, (0, 0), 0, dict(oculto=True))],
        ve=[[0, "edwin"]], oculta="Main-hand|Off-hand", altoYd=1.98, adjuntos=json.load(open(A + "/exp/npc/v_marda_a.adj.json")), acciones=[[P4 + 1.35, "Attack1H", 1.1], [P4 + 2.3, "Attack1HPierce", 1.1]], lleva=[esp("R", P4, P5)])
for t, a, b in ((P4 + .5, "edwin", "marda"), (P4 + 1.75, "edwin", "otro"), (P4 + 2.5, "edwin", "marda")): e.capas.append(dict(tipo="chispazo", t=t, entre=[a, b], h=.66, fuerza=.8, sacude=0))
# ---- planos
VELA, LUNA = "#ffc793", "#6a8cff"
cam(0, (-2.3, 1.75, -4.3), (1.6, 1.55, -.6), 40, (-1.6, 1.95, -3.3), (.75, 1.55, -4.1), 38, luz=dict(clave=dict(color=VELA, int=2.8, ang=48, alto=1.6, lejos=4, abre=48), contra=dict(color=LUNA, int=1.0, ang=200)))
cam(P2, (-.02, 2.55, -4.82), (.68, 1.80, -5.9), 34, (.05, 2.47, -4.95), (.67, 1.82, -5.92), 32, luz=dict(clave=dict(color=VELA, int=1.7, ang=0, alto=.7, lejos=.95, abre=60), contra=dict(color=LUNA, int=.5, ang=205)))
cam(P3, (.565, 1.93, -5.98), (.565, 2.02, -4.9), 50, (.56, 1.97, -5.60), (.565, 2.08, -4.9), 40, luz=dict(clave=dict(color=VELA, int=1.5, ang=10, alto=.25, lejos=.48, abre=70), contra=dict(color=VELA, int=.9, ang=170, alto=1.6, lejos=4)))
cam(P4, (.53, 1.92, -5.52), (.70, 1.75, -2.2), 40, (.595, 1.9, -5.50), (.44, 1.7, -2.2), 40, luz=dict(clave=dict(color=VELA, int=2.8, ang=60, alto=1.6, lejos=3, abre=60), contra=dict(color=LUNA, int=2.4, ang=150, alto=2.2, lejos=4)))
cam(P5, (-1.35, .62, -4.55), (.75, .78, -4.72), 40, (-1.0, .72, -4.42), (.8, .88, -4.80), 44, luz=dict(clave=dict(color=VELA, int=1.8, ang=60, alto=1.5, lejos=3.5, abre=50), contra=dict(color=LUNA, int=.8, ang=210)))
cam(P5B, (.55, 1.32, -4.62), (.55, .36, -5.02), 30, (.545, 1.18, -4.70), (.545, .37, -5.02), 28, luz=dict(clave=dict(color=VELA, int=1.6, ang=-70, alto=1.4, lejos=2.6, abre=50), contra=None))
cam(P6, (.585, 1.86, -4.68), (.567, 1.88, -5.7), 22, (.567, 1.87, -4.86), (.567, 1.89, -5.7), 22, luz=dict(clave=dict(color=VELA, int=1.5, ang=8, alto=.05, lejos=.2, abre=70), contra=dict(color=VELA, int=.35, ang=30, alto=.6, lejos=1.8)))
e.capas.append(dict(tipo="motas", t1=P6, u=e.uv(.6, -3)[0], v=e.uv(.6, -3)[1], yg=.6, radio=3, alto=2.6, n=36, color="#ffc98a", tam=.014, op=.35))
def pro(exp=1.9, vin=.45): return dict(tipo="pro", muestras=MU, lente=dict(apertura=4, obturador=.3, sol=.014), bloom=dict(k=.5, umbral=.85), ao=.6, aoRadio=.3, color=dict(exposicion=exp, sat=.95, contraste=1.1, vineta=vin, sombras="#c9d4ff", luces="#fff0dc"))
r = os.path.join(A, "toma/prueba_camarote.json")
e.json(r, alto=ALTO, luzSol=.10, sol=[-30, 34, 46], fondo="#05070d", ambientacion=dict(sol=.16, relleno=.5, solTinte=.4), sombra=dict(min=4), luz=dict(clave=dict(color=VELA, int=1.6, ang=42)),
       capas_extra=[dict(tipo="luces_mundo", busca="farol_", centro=list(e.uv(1, -3)), radio=20, max=2, int=1.5, dist=9, llama=.05, halo=.16, y=.5, color="#ff9a45"), dict(tipo="ambiente", cielo=dict(arriba="#020307", abajo="#05080f", nubes=False)), pro()])
d = json.load(open(r, encoding="utf8")); d["piernas"] = d["manos"] = d["mate"] = True; d["capas"].append(dict(tipo="materiales", contra=1.0)); json.dump(d, open(r, "w", encoding="utf8"), ensure_ascii=False); print(r, len(d["capas"]), "capas")
