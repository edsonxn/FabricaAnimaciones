# -*- coding: utf-8 -*-
"""DEMO _atlas_minecraft (13-dic-2026): el Kit Atlas en VOXEL con material DEL JUEGO (Minecraft Java 1.21.10), a la calidad
del piso §8.16 (receta de _ref_forsaken). ~30 s con narración (voz David, cuenta 4). NO se publica.
  python videos/_atlas_minecraft/atlas/tomas.py      → atlas/tomas/A.json, B.json
Toma A (0 → 2,8): el MAPA lleno del juego sobre un piso de tablones gigante, con antorchas, librero, mesa de trabajo, barril
y farol (todo bloques reales); picado que avanza y zoom con desenfoque a la llanura.
Toma B (2,6 → 30): la llanura BROTA del mapa bloque a bloque desde el sitio del cerdo → «un cerdo»: el cerdo aparece →
«alto ⇄ ancho»: el modelo fallido se pone DE PIE → «inquietante… monstruo»: mira a cámara y se disuelve en creeper (texel a
texel) → «así nació el creeper»: contrapicado → «casi no hace ruido»: camina a la casa → «sisear»: mecha (1,5 s de juego en
cámara lenta) → «explote»: ★ explosión en capas (bolas del juego, humo, luz, bloques que vuelan y caen como objetos, cráter,
temblor) → la cámara sube → «Minecraft»: la zona se hunde y el mapa queda con el cráter.
Coordenadas en BLOQUES del mundo (x este, y arriba, z sur); mundo.py hornea los tiempos de la malla (tiempo local de B).
"""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from tiempos import T, A0, A1, B0, B1, loc  # noqa: E402

R = "/videos/_atlas_minecraft/atlas"
W_, H_ = 1920, 1080
GIRO_MAX = 35.0
ZJ = json.load(open(os.path.join(AQUI, "voxel", "zona.json"), encoding="utf-8"))
MP = ZJ["mapa"]
b = MP["bloque"]                                      # 1 bloque = 0,61 del mundo del atlas
Y0 = .002


def uv(x, z):
    return [round(MP["u0"] + x * b / 100, 5), round(MP["v0"] + z * b / 100, 5)]


def yw(y):
    return round(Y0 + y * b, 4)


def cam(t, x, z, y, dist, incl, giro=0, fov=None):
    """llave de cámara de B: mira al bloque (x, y, z) desde `dist` BLOQUES; t global → local de B."""
    q = dict(t=loc(t), u=uv(x, z)[0], v=uv(x, z)[1], y=yw(y), dist=round(dist * b, 3), incl=incl, giro=giro)
    if fov:
        q["fov"] = fov
    return q


def escribe(nombre, dur, capas, camara, **EX):
    for q in camara:
        assert abs(q.get("giro", 0)) <= GIRO_MAX, q
    EX.setdefault("dofSano", True)
    EX.update(ancho=W_, alto=H_, de=0, a=round(dur, 3), capas=capas, camara=camara)
    os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
    json.dump(EX, open(os.path.join(AQUI, "tomas", nombre + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(nombre, dur, len(capas), "capas")


L = loc                                               # global → local de B
ZC = ZJ["zona"]["centro"]
CERDO = [60.5, 72.5]
PARED = [60.5, 66.6]                                  # donde se detiene el creeper (frente a la puerta de la casa 1)
EXC = ZJ["explosion"]["centro"]
S = 10                                                # primer bloque libre de la llanura (y de los pies)
tB = L(T["boom"])
tV, tM = L(T["vuelta"]), L(T["mapa"])
tSale = L(29.2)

# ================================================================================================== B (2,6 → 30)
c = [dict(tipo="mapa", textura=f"{R}/voxel/mapa_antes.jpg", segs=8, relieve=0, falda=False),
     dict(tipo="calco_mc", textura=f"{R}/voxel/mapa_despues.jpg", dy=.004, op=[[tV, 0], [tV + .9, 1]]),
     dict(tipo="voxel", datos=f"{R}/voxel/zona.json", id="zona", hondo=18, sube0=L(T["zona0"]), hunde=tV, hundeK=.35,
          estrella="la llanura BROTA del mapa bloque a bloque desde el sitio del cerdo")]
# --- el cerdo → de pie → creeper (el error del modelo, contado con el modelo del juego)
dis0, dis1 = L(T["monstruo"] - .15), L(T["monstruo"] + .55)
c.append(dict(tipo="ente_mc", modelo="morfo", rumbo=90, y=S, aparece=L(T["cerdo"]), t0=L(T["cerdo"]) - .01, t1=tB,
              camina=[[L(T["casi"]) + .1, *CERDO], [L(T["acercarse"]) + .3, *PARED]], giraDesde=L(T["casi"]) - .25,
              mira=[L(T["inquietante"]), L(T["monstruo"]) + 1.1],
              morfo=dict(pie=[L(T["alto"]) - .1, L(T["pie"]) + .1], dis=[dis0, dis1]),
              mecha=[L(T["sisear"]), tB], ancla="creeper", anclaPies="creeper_pies",
              estrella="«alto ⇄ ancho» → el modelo del cerdo se pone de pie y se vuelve creeper"))
# --- partículas del juego: brillo del morfo, explosión en capas, llamas de las antorchas, hojas, luciérnagas
G = [dict(clase="brillo", centro=[CERDO[0], S, CERDO[1]], radio=.9, alto=2.2, t0=dis0, dur=dis1 - dis0 + .2, n=60,
          color=[.55, 1, .45], semilla=4),
     dict(clase="explosion", centro=EXC, radio=2.8, t0=tB, dur=.3, n=26, semilla=9),
     dict(clase="explosion", centro=EXC, radio=1.6, t0=tB + .25, dur=.35, n=12, semilla=10),
     dict(clase="humo", centro=EXC, radio=2.4, alto=2.4, t0=tB + .05, dur=.7, n=70, vida=2.4, vel=1.3, tam=1.3, gris=.28,
          semilla=11),
     dict(clase="humo", centro=EXC, radio=1.4, alto=1.0, t0=tB + .8, dur=3.0, n=40, vida=2.6, vel=.7, tam=1.0, gris=.22,
          abre=.3, alfa=.6, semilla=12),
     dict(clase="hoja", area=[28, 50, 46, 68, 0], desde=5, altoR=3, t0=L(T["zona0"]) + 1.5, t1=tV, n=120, semilla=13),
     dict(clase="hoja", area=[50, 64, 74, 84, 0], desde=6, altoR=3, t0=L(T["zona0"]) + 1.5, t1=tV, n=60, semilla=14),
     dict(clase="luciernaga", area=[37, 70, 50, 83, 0], desde=.6, altoR=1.6, t0=L(T["zona0"]) + 1.2, t1=tV, n=50, semilla=15)]
for i, (x, y, z, t0, fuera) in enumerate(ZJ["antorchas"]):
    G.append(dict(clase="llama", fuentes=[[x, y, z]], t0=t0, t1=min(fuera, tV), cada=.2, semilla=20 + i))
c.append(dict(tipo="particulas_mc", grupos=G))
c.append(dict(tipo="vuelan_mc", enteros=.3, semilla=31, op=[[tV, 1], [tV + .5, 0]],
              estrella="«explote» → bloques que vuelan y caen como objetos tirados, cráter real"))
# --- atmósfera: tarde dorada, cielo con gradiente, nubes del juego, niebla del valle
OPC = [[L(T["zona0"]) + 1.1, 0], [L(T["zona0"]) + 1.9, 1], [tV - .3, 1], [tV + .5, 0]]
c.append(dict(tipo="cielo_mc", dir=[-62, 22, 34], solTam=70, nubesY=26, nubesTam=700, pixel=7.3, viento=.0015, op=OPC))
c.append(dict(tipo="ambiente", cielo=dict(arriba="#5f8fe0", abajo="#f2b57a", op=OPC),
              niebla=dict(color="#d9cbb5", densidad=[[L(T["zona0"]) + 1, 0], [L(T["zona0"]) + 2, .006], [tV, .006],
                                                       [tM, 0]])))
# --- luces: antorchas de la puerta (cálidas) y el destello de la explosión
PU = uv(61.5, 66.4)
c.append(dict(tipo="luz", u=PU[0], v=PU[1], dy=yw(12.9), color="#ffb25a", dist=3.2, decae=1.6,
              intensidad=[[L(T["cerdo"]), 0], [L(T["cerdo"]) + .5, 2.2], [tB, 2.2], [tB + .05, 0]]))
EU = uv(EXC[0], EXC[2])
c.append(dict(tipo="luz", u=EU[0], v=EU[1], dy=yw(EXC[1] + 1.2), color="#ffe1b0", dist=14, decae=1.4,
              intensidad=[[tB - .01, 0], [tB + .04, 30], [tB + .35, 10], [tB + 1.3, 0]],
              halo="rgba(255,240,210,.8)", halo2="rgba(255,170,80,0)", haloTam=4, haloMax=60))
c.append(dict(tipo="temblor_mc", t0=tB, dur=1.0, amp=.22, semilla=3))

# ------------------------------------------------------------------------------------------------ cámara
# llega del zoom (borrosa) · baja sobre la llanura que brota · a ras junto al cerdo (perfil, desde el sur) · el modelo se pone
# de pie · se acerca a la cara · contrapicado al creeper · detrás de él mientras camina a la casa · se acerca en la mecha ·
# BUM y retrocede · sube sobre la aldea con el cráter · la zona se hunde y queda el mapa · deriva · sale.
cx, cz = CERDO
camB = [dict(t=0, u=uv(*ZC)[0], v=uv(*ZC)[1] + .01, dist=70, incl=54, giro=-3),
        dict(t=L(3.3), u=uv(*ZC)[0], v=uv(*ZC)[1] + .004, dist=50, incl=50, giro=-2),
        cam(T["zona0"] + .55, cx, cz - 3, S - 2, 70, 40, 4),
        cam(T["cerdo"] + .2, cx, cz, S + .5, 26, 24, 8),
        cam(T["equivoco"], cx, cz, S + .7, 11, 12, 4),
        cam(T["alto"] - .2, cx, cz, S + .9, 9, 9, 0),
        cam(T["pie"] + .3, cx, cz, S + 1.2, 8.2, 8, -3),
        cam(T["inquietante"] + .4, cx, cz, S + 1.4, 6.6, 6, -6),
        cam(T["monstruo"] + .3, cx, cz, S + 1.3, 5.6, 5, -8),
        cam(T["nacio"], cx, cz, S + 1.0, 5.6, -4, 22),
        cam(T["creeper"] + .5, cx, cz, S + 1.0, 5.4, -8, 32),
        cam(T["casi"] + .15, cx, cz - .5, S + 1.2, 8.5, 12, 6),
        cam(T["acercarse"], PARED[0], PARED[1] + .8, S + 1.4, 7.2, 10, -4),
        cam(T["hinche"], PARED[0], PARED[1], S + 1.2, 5.6, 8, -10),
        cam(T["explote"], PARED[0], PARED[1], S + 1.2, 5.4, 8, -11),
        cam(T["boom"] + .35, PARED[0], PARED[1], S + 1.4, 9.5, 12, -13),
        cam(T["boom"] + 1.3, EXC[0], EXC[2], S, 17, 22, -16),
        cam(25.4, ZC[0], ZC[1] + 2, S, 50, 40, -8),
        cam(T["vuelta"] + .2, ZC[0], ZC[1], S - 2, 70, 48, -3)]
pm = uv(EXC[0], EXC[2])
camB += [dict(t=tM, u=pm[0], v=pm[1], y=.1, dist=round(80 * b, 3), incl=52, giro=2),
         dict(t=tSale, u=pm[0] + .002, v=pm[1] + .001, dist=round(86 * b, 3), incl=53, giro=-1),
         dict(t=L(B1), u=pm[0] + .01, v=pm[1], dist=round(120 * b, 3), incl=60, giro=-4)]
DOF = [[0, 16], [L(3.3), 6], [L(4.2), 4], [L(T["equivoco"]), 3], [tB, 3], [tV, 3], [tM, 5], [tSale, 6], [L(B1), 16]]
escribe("B", B1 - B0, c, camB, sol=[-62, 22, 34], fondo="#3b2a1a", ambientacion=dict(sol=1.35, relleno=.5), desenfoque=DOF, focoRango=.16,
        nearAuto=True,
        estrella=["«alto ⇄ ancho» → el modelo del cerdo se pone de pie y se vuelve creeper",
                  "«explote» → explosión en capas con material del juego"],
        anclas=dict(cerdo=[*uv(cx, cz), yw(S + 1.6)], pared=[*uv(*PARED), yw(S + 2)],
                    crater_mapa=[*pm, .3], zona_mapa=[*uv(*ZC), .3]))

# ================================================================================================== A (0 → 2,8)
# el mapa del juego en un piso de tablones gigante (1 bloque = 25 del mundo: el mapa ocupa 4×4 bloques); antorchas con su
# llama, librero al fondo, mesa de trabajo, barril y farol; luz baja de interior.
K, OR = 25, [-75, -25.05, -75]


def bw(x, y, z):
    return [OR[0] + x * K, OR[1] + y * K, OR[2] + z * K]


capasA = [dict(tipo="voxel", datos=f"{R}/voxel/mesa.json", id="mesa", origen=OR, bloque=K),
          dict(tipo="mapa", textura=f"{R}/voxel/mapa_antes.jpg", segs=8, relieve=0, falda=False),
          dict(tipo="particulas_mc", mundo="mesa", grupos=[
              dict(clase="llama", fuentes=[[.5, 1.72, 5.5]], t0=-1, t1=A1 + .2, cada=.16, semilla=1),
              dict(clase="llama", fuentes=[[5.5, 1.72, .5]], t0=-1, t1=A1 + .2, cada=.16, semilla=2)]),
          dict(tipo="luz", xyz=bw(.5, 1.9, 5.5), color="#ffb860", dist=220, decae=1.1, intensidad=900),
          dict(tipo="luz", xyz=bw(5.5, 1.9, .5), color="#ffb860", dist=220, decae=1.1, intensidad=900),
          dict(tipo="luz", xyz=bw(6.5, 1.4, 6.5), color="#ffd090", dist=160, decae=1.1, intensidad=500)]
camA = [dict(t=0.0, u=.50, v=.56, dist=118, incl=34, giro=-4),
        dict(t=1.25, u=.505, v=.54, dist=108, incl=37, giro=-3),
        dict(t=1.9, u=.50, v=.52, dist=55, incl=45, giro=-2),
        dict(t=2.8, u=uv(*ZC)[0], v=uv(*ZC)[1] + .01, dist=18, incl=52, giro=-3)]
escribe("A", A1 - A0, capasA, camA, fondo="#120d08", sol=[-50, 80, 40], noche=[[0, .55], [1.25, .55], [2.4, .15]],
        desenfoque=[[0, 3], [1.25, 4], [1.6, 12], [2.2, 16], [2.8, 18]])
