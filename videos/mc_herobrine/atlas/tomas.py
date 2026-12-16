# -*- coding: utf-8 -*-
"""mc_herobrine · las tomas Atlas VOXEL (docs/estilo_atlas3d.md §11; receta _ref_forsaken §8.16).
  python videos/mc_herobrine/atlas/tomas.py [T1 …]   → atlas/tomas/<T>.json + _lista.json
Coordenadas en BLOQUES del mundo (x este, y arriba, z sur); tiempos amarrados a palabras de la voz (tiempos.w) y pasados a
tiempo local de la toma. Mundos horneados por mundos.py (mismo tomas_def)."""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from tiempos import w, f  # noqa: E402
import tomas_def as TD  # noqa: E402
import mundos as MU  # noqa: E402

R = "/videos/mc_herobrine/atlas"
W_, H_ = 1920, 1080
GIRO_MAX = 35.0
Y0 = .002
N = 128


class Toma:
    def __init__(self, nombre):
        self.n = nombre
        self.t0, self.t1 = TD.TOMAS[nombre]
        self.ZJ = json.load(open(os.path.join(AQUI, "voxel", nombre + ".json"), encoding="utf-8"))
        self.MP = self.ZJ["mapa"]
        self.b = self.MP["bloque"]
        self.A = self.ZJ["alturas"]

    def L(self, t):
        return round(t - self.t0, 3)

    def uv(self, x, z):
        return [round(self.MP["u0"] + x * self.b / 100, 5), round(self.MP["v0"] + z * self.b / 100, 5)]

    def yw(self, y):
        return round(Y0 + y * self.b, 4)

    def suelo(self, x, z):
        return self.A[int(z) * N + int(x)]

    def cam(self, t, x, z, y, dist, incl, giro=0, fov=None):
        """t global; mira al bloque (x, y, z) desde `dist` BLOQUES."""
        u, v = self.uv(x, z)
        q = dict(t=self.L(t), u=u, v=v, y=self.yw(y), dist=round(dist * self.b, 3), incl=incl, giro=giro)
        if fov:
            q["fov"] = fov
        return q

    def alto(self, t, x, z, dist, incl, giro=0):
        """llave sobre el mapa (dist en unidades del atlas, como la entrada de la demo)."""
        u, v = self.uv(x, z)
        return dict(t=self.L(t), u=u, v=v, dist=dist, incl=incl, giro=giro)

    def escribe(self, capas, camara, **EX):
        for q in camara:
            assert abs(q.get("giro", 0)) <= GIRO_MAX, q
        EX.setdefault("dofSano", True)
        for c in capas:     # §R58: Herobrine/Steve son el PROTAGONISTA que la voz vuelve a nombrar (modelo/PNJ, no un efecto)
            if c.get("tipo") == "ente_mc":
                c.setdefault("vuelve", f"{c.get('modelo')}: el protagonista que la voz vuelve a nombrar")
        EX.update(ancho=W_, alto=H_, de=0, a=round(self.t1 - self.t0, 3), capas=capas, camara=camara)
        os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
        json.dump(EX, open(os.path.join(AQUI, "tomas", self.n + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(self.n, round(self.t1 - self.t0, 2), "s", len(capas), "capas", len(camara), "llaves")


def poof(T, x, y, z, t, n=22, semilla=1):
    """el «poof» del juego cuando un ente desaparece: humo blanco que se abre."""
    return dict(clase="humo", centro=[x, y + .9, z], radio=.55, alto=1.6, t0=T.L(t), dur=.25, n=n, vida=1.0, vel=.9,
                tam=.75, gris=.88, semilla=semilla)


# ================================================================================================== T1 · gancho (0 → 37,9)
def T1():
    T = Toma("T1")
    L = T.L
    HX, HZ = MU.Niebla.HERO
    HX, HZ = HX + .5, HZ + .5
    gy = T.suelo(*MU.Niebla.HERO)
    ZC = T.ZJ["zona"]["centro"]
    sube0 = L(w("intro_0", "fog") + .1)
    hunde = L(w("intro_4", "painting", fin=True) + .35)
    t_ojos = w("intro_1", "eyes")
    t_quita = w("intro_2", "removed")
    # las «remociones»: «thirty TIMES», «UPDATE after», «after UPDATE», «2011», «2026»
    sitios = [(50, 58), (78, 60), (70, 72), (58, 68), (76, 46)]
    golpes = [w("intro_2", "thirty"), w("intro_2", "update"), w("intro_2", "update", 2), w("intro_2", "2011"),
              w("intro_2", "2026")]
    c = [dict(tipo="mapa", textura=f"{R}/voxel/T1_mapa.jpg", segs=8, relieve=0, falda=False),
         dict(tipo="voxel", datos=f"{R}/voxel/T1.json", id="zona", hondo=16, sube0=sube0, hunde=hunde, hundeK=.35,
              estrella="«in the FOG of a 2010 Minecraft world» → el mundo de Alpha (texturas de 2010) brota del mapa → principio 1")]
    # --- Herobrine: se materializa al borde del bosque, mira, ojos que se encienden, y Mojang lo «quita»
    ojos = [[0, 0], [L(t_ojos) - .05, 0], [L(t_ojos) + .15, 2.2], [L(t_ojos) + .6, 1],
            [L(w("intro_1", "white")) - .05, 1], [L(w("intro_1", "white")) + .12, 2.4], [L(w("intro_1", "squares")) + .3, 1.1]]
    c.append(dict(tipo="ente_mc", modelo="herobrine", x=HX, z=HZ, rumbo=0, t0=L(w("intro_0", "player") - .4),
                  materializa=[L(w("intro_0", "player") - .4), L(w("intro_0", "stands") + .2)],
                  disuelve=[L(t_quita), L(t_quita) + .45], mira=[L(w("intro_0", "you") - .3), L(t_quita) + .4], ojos=ojos,
                  ancla="hero", anclaPies="hero_pies",
                  estrella="«a PLAYER stands at the edge of a forest» → Herobrine se arma texel a texel → principio 1"))
    # «He looks exactly like YOU»: tu Steve se arma a su lado, igualito… y en «EXCEPT for the eyes» se esfuma (poof)
    t_ex = w("intro_0", "exactly")
    t_exc = w("intro_1", "except")
    c.append(dict(tipo="ente_mc", modelo="steve", x=HX + 1.7, z=HZ + .2, rumbo=-12, t0=L(t_ex - .15),
                  materializa=[L(t_ex - .15), L(t_ex + .35)], disuelve=[L(t_exc), L(t_exc) + .35],
                  mira=[L(t_ex + .4), L(t_exc)],
                  estrella="«looks exactly like YOU» → tu Steve se arma junto a él, gemelos salvo los ojos → principio 2"))
    G = [poof(T, HX, gy, HZ, t_quita + .1, n=30, semilla=2)]
    G.append(poof(T, HX + 1.7, gy, HZ + .2, t_exc + .05, semilla=3))
    for i, ((x, z), t) in enumerate(zip(sitios, golpes)):
        x, z = x + .5, z + .5
        c.append(dict(tipo="ente_mc", modelo="herobrine", x=x, z=z, rumbo=[200, 150, 230, 170, 120][i], t0=L(t - .1),
                      materializa=[L(t - .1), L(t + .15)], disuelve=[L(t + .75), L(t + 1.05)], ojos=1.2))
        G.append(poof(T, x, T.suelo(x, z), z, t + .8, semilla=10 + i))
    # --- atmósfera: tarde gris de Alpha, niebla que se espesa en «only one problem», hojas que caen del bosque
    t_prob = w("intro_3", "problem")
    G += [dict(clase="hoja", area=[44, 28, 84, 52, 0], desde=5, altoR=3, t0=sube0 + 1.5, t1=hunde, n=110, semilla=21),
          dict(clase="luciernaga", area=[52, 40, 74, 54, 0], desde=.6, altoR=2, t0=L(t_prob), t1=hunde, n=40, semilla=22)]
    c.append(dict(tipo="particulas_mc", grupos=G))
    # «He was NEVER in the game»: solo quedan los dos píxeles blancos flotando donde estaba, y se apagan
    tn = w("intro_3", "never")
    tg = w("intro_3", "game", fin=True)
    tp = w("intro_4", "pixels")
    PX, PZ = 60.5, 48.5
    c.append(dict(tipo="destellos_mc", puntos=[
        dict(en=[HX, gy + 1.72, HZ + .3], par=True, sep=.25, tam=1.6, halo=3,
             op=[[L(tn) - .1, 0], [L(tn), 1], [L(tg) - .1, 1], [L(tg) + .25, 0]]),
        dict(en=[PX, T.suelo(60, 48) + 1.7, PZ], par=True, sep=.25, tam=1.4, halo=3.5, parpadeo=7, fijo=L(tp) + .25,
             op=[[L(w("intro_4", "two")) - .1, 0], [L(w("intro_4", "two")), 1], [L(w("intro_4", "painting")) - .2, 1],
                 [L(w("intro_4", "painting")), 0]])],
        estrella="«two white PIXELS» → dos texeles blancos parpadean en el bosque y se quedan quietos como ojos → principio 5"))
    # «and a PAINTING»: el cuadro de Copeland aparece donde estaba él
    c.append(dict(tipo="cuadro_mc", en=[HX, gy, HZ], cara=0, aparece=L(w("intro_4", "painting") - .1),
                  op=[[L(w("intro_4", "painting") - .15), 0], [L(w("intro_4", "painting") - .1), 1]],
                  estrella="«and a PAINTING» → el cuadro del juego con la figura de ojos blancos brota donde estaba → principio 1"))
    OPC = [[sube0 + .8, 0], [sube0 + 1.8, 1], [hunde - .3, 1], [hunde + .5, 0]]
    c.append(dict(tipo="cielo_mc", dir=[-62, 12, 34], solTam=46, nubesY=24, nubesTam=700, pixel=7.3, viento=.0012, op=OPC))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#61748e", abajo="#c4c6bd", op=OPC),
                  niebla=dict(color="#b8bdb6", densidad=[[sube0, 0], [sube0 + 1.2, .010], [L(t_prob) - .5, .010],
                                                         [L(t_prob) + .6, .019], [L(tg) + .3, .019], [L(tg) + 1.5, .011],
                                                         [hunde, .011], [hunde + .8, 0]])))
    # --- cámara: del mapa (borroso) baja al borde del bosque · a ras frente a él · primer plano de la cara en «eyes» ·
    # se abre para ver las remociones por la zona · vuelve al sitio vacío · sube sobre el bosque · el mapa
    cam = [T.alto(0, *ZC, 92, 58, -4),
           T.alto(sube0, *ZC, 74, 52, -3),
           T.cam(w("intro_0", "player"), HX, HZ, gy + 1, 46, 30, -6),
           T.cam(w("intro_0", "edge"), HX, HZ, gy + 1.4, 18, 14, 8),
           T.cam(w("intro_0", "exactly"), HX, HZ, gy + 1.6, 9, 7, 3),
           T.cam(w("intro_0", "you", fin=True), HX, HZ, gy + 1.7, 6.5, 5, 0),
           T.cam(t_ojos + .1, HX, HZ, gy + 1.75, 3.4, 3, -2),
           T.cam(w("intro_1", "white"), HX, HZ, gy + 1.75, 2.5, 2, 2),
           T.cam(w("intro_1", "back", fin=True), HX, HZ, gy + 1.75, 2.2, 1.5, 0),
           T.cam(t_quita - .2, HX, HZ, gy + 1.4, 8, 10, -10),
           T.cam(golpes[0], 64, 59, gy, 30, 28, -14),
           T.cam(golpes[-1] + .4, 64, 59, gy, 38, 33, -6),
           T.cam(t_prob, HX, HZ, gy + 1.4, 14, 9, 5),
           T.cam(tg, HX, HZ, gy + 1.7, 6.5, 4, 0),
           T.cam(w("intro_4", "history"), 62, 52, gy + 2, 26, 24, -8),
           T.cam(w("intro_4", "two"), PX, PZ, T.suelo(60, 48) + 1.5, 12, 10, -12),
           T.cam(w("intro_4", "post"), 61, 52, gy + 1.5, 12, 12, -4),
           T.cam(w("intro_4", "painting") + .25, HX, HZ, gy + 1.0, 7, 8, 2),
           T.alto(T.t0 + hunde + .4, *ZC, 64, 50, 2),
           T.alto(T.t1, *ZC, 92, 57, -2)]
    DOF = [[0, 16], [sube0, 8], [sube0 + 1.4, 4], [L(w("intro_0", "player")), 3], [hunde, 3], [hunde + .6, 7], [L(T.t1), 15]]
    T.escribe(c, cam, sol=[-62, 12, 34], fondo="#2b2a26", ambientacion=dict(sol=1.0, relleno=.6), desenfoque=DOF,
              focoRango=.16, nearAuto=True,
              estrella=["«looks exactly like YOU» → tu Steve se arma junto a él, gemelos salvo los ojos → principio 2",
                        "«a PLAYER stands at the edge of a forest» → Herobrine se arma texel a texel → principio 1",
                        "«EYES… two white squares» → primer plano: los ojos se encienden con destello → principio 4",
                        "«REMOVED him… thirty times» → aparece y se esfuma (poof) por todo el mundo → principio 2"],
              anclas=dict(hero=[*T.uv(HX, HZ), T.yw(gy + 2.2)], zona_mapa=[*T.uv(*ZC), .3]))

# ================================================================================================== T2 · White Eyes (49,6 → 83,0)
def T2():
    T = Toma("T2")
    L = T.L
    CU = MU.Cueva
    bx, bz = CU.BOCA
    fx, fz = CU.FONDO
    GY = CU.GY
    sube0 = L(w("ojos_1", "dark") - .2)
    hunde = L(w("ojos_5", "eyes", fin=True) + .5)
    ZC = T.ZJ["zona"]["centro"]
    MURO = fz - 4.6                                       # cara del muro del fondo de la sala (z)
    c = [dict(tipo="mapa", textura=f"{R}/voxel/T2_mapa.jpg", segs=8, relieve=0, falda=False),
         dict(tipo="voxel", datos=f"{R}/voxel/T2.json", id="zona", hondo=14, sube0=sube0, hunde=hunde, hundeK=.35,
              estrella="«a DARK CAVE» → el cerro de piedra brota del mapa desde la boca de la cueva → principio 1")]
    t_ojos = w("ojos_1", "eyes")
    t_pix = w("ojos_3", "pixels")
    t_we = w("ojos_4", "white")
    t_dots = w("ojos_5", "dots")
    t_side = w("ojos_5", "side")
    t_par = w("ojos_5", "pair")
    # v2 · «A PLAYER LISTENS to disc thirteen, and something with glowing white eyes is WATCHING him» (la historia de 4chan):
    # tu Steve junto a la rocola de la galería, de espaldas al fondo; los ojos siguen ahí
    t_pla = w("ojos_2", "player")
    t_wat = w("ojos_2", "watching")
    c.append(dict(tipo="ente_mc", modelo="steve", x=64.6, y=GY, z=bz - 9.0, rumbo=0, t0=L(t_pla) - .3,   # y: en la galería, no
                                                                                                          # en la cima del cerro
                  materializa=[L(t_pla) - .3, L(t_pla) + .2], disuelve=[L(w("ojos_3", "day")) - .2, L(w("ojos_3", "day")) + .1],
                  estrella="«a PLAYER LISTENS to disc thirteen… something is WATCHING him» → tu Steve junto a la rocola, "
                           "los ojos al fondo detrás de él → principio 4"))
    P = []
    # «something with glowing white eyes is WATCHING him»: un segundo par se enciende en la galería, más cerca, detrás de él
    P.append(dict(en=[62.1, GY + 1.75, bz - 15], par=True, sep=.32, tam=1.7, halo=3,
                  op=[[L(t_wat) - .1, 0], [L(t_wat) + .1, 1], [L(w("ojos_3", "day")) - .3, 1], [L(w("ojos_3", "day")), 0]]))
    # «two white EYES edited into the corner»: el par al fondo, quieto (como el retoque del video del disco 13)
    P.append(dict(en=[fx + .5, GY + 2.6, MURO + .05], par=True, sep=.42, tam=2, halo=3,
                  op=[[L(t_ojos) - .1, 0], [L(t_ojos), 1], [L(w("ojos_3", "day")), 1], [L(w("ojos_3", "day")) + .3, 0]]))
    # «a pair of white PIXELS in the dark, when the CAVE SOUNDS played»: vuelve, parpadea con el sonido y se queda
    P.append(dict(en=[fx - 1.5, GY + 3.1, MURO + .05], par=True, sep=.42, tam=2, halo=3, parpadeo=5, fijo=L(t_pix) + .4,
                  op=[[L(t_pix) - .15, 0], [L(t_pix), 1], [L(w("ojos_3", "sounds")) + .1, 1],
                      [L(w("ojos_3", "played")) + .2, .25], [L(w("ojos_3", "played")) + .5, 1], [L(t_we) + 1.2, 1],
                      [L(t_we) + 1.6, 0]]))
    # «almost NOBODY REMEMBERS»: el par se asoma más cerca, a la altura de una cabeza, y se va
    t_nob = w("ojos_4", "remembers")
    P.append(dict(en=[fx + 2.0, GY + 1.75, MURO + 2.5], par=True, sep=.25, tam=1.6, halo=2.5,
                  op=[[L(t_nob) - .1, 0], [L(t_nob), 1], [L(w("ojos_4", "she")) + .2, 1], [L(w("ojos_4", "she")) + .5, 0]]))
    # «Tiny white DOTS could flicker through the SEAMS between blocks»: puntos en las esquinas de las juntas del muro
    import random as _r
    RR = _r.Random(5)
    for i in range(26):
        x, y = RR.randint(fx - 2, fx + 3), RR.randint(GY + 1, GY + 4)
        P.append(dict(en=[x, y, MURO + .03], tam=1.1, halo=2.5, parpadeo=9 + RR.random() * 6, fase=i * .37,
                      op=[[L(t_dots) - .1 + i * .03, 0], [L(t_dots) + i * .03, 1], [L(t_side) - .2, 1], [L(t_side), 0]]))
    # «Put two of them SIDE BY SIDE … and you get a PAIR OF EYES»: quedan dos, juntos, y se encienden como ojos
    P.append(dict(en=[fx + .5, GY + 2.5, MURO + .05], par=True, sep=.42, tam=1.4, halo=2.5, parpadeo=8,
                  fijo=L(t_side) + .5,
                  op=[[L(t_side) - .1, 0], [L(t_side), 1], [L(t_par) - .1, 1], [L(t_par) + .1, 1]]))
    P.append(dict(en=[fx + .5, GY + 2.5, MURO + .06], par=True, sep=.42, tam=2.2, halo=4,
                  op=[[L(t_par) - .05, 0], [L(t_par) + .1, 1.6], [L(t_par) + .6, 1], [hunde - .5, 1], [hunde - .2, 0]]))
    c.append(dict(tipo="destellos_mc", puntos=P,
                  estrella="«white DOTS flicker through the SEAMS» → puntos de un texel parpadean en las juntas y dos se "
                           "quedan como ojos → principio 5"))
    # antorcha de la boca + polvo en el aire de la galería
    G = [dict(clase="llama", fuentes=[[bx - 2 + .15, GY + 2.72, bz - .5]], t0=sube0 + 1.5, t1=hunde, cada=.18, semilla=40),
         dict(clase="luciernaga", area=[fx - 5, fz - 4, fx + 5, bz, GY], desde=.5, altoR=3, t0=sube0 + 2, t1=hunde, n=60,
              semilla=41)]
    c.append(dict(tipo="particulas_mc", grupos=G))
    TU = T.uv(bx - 1.6, bz - .5)
    c.append(dict(tipo="luz", u=TU[0], v=TU[1], dy=T.yw(GY + 2.8), color="#ffb25a", dist=4.5, decae=1.6,
                  intensidad=[[sube0 + 1.4, 0], [sube0 + 1.9, 2.4], [hunde, 2.4], [hunde + .2, 0]]))
    OPC = [[sube0 + .8, 0], [sube0 + 1.8, 1], [hunde - .3, 1], [hunde + .5, 0]]
    c.append(dict(tipo="cielo_mc", dir=[-40, 18, 50], solTam=50, nubesY=28, nubesTam=700, pixel=7.3, viento=.0012, op=OPC))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#41506a", abajo="#9aa0a0", op=OPC),
                  niebla=dict(color="#20232a", densidad=[[sube0, 0], [sube0 + 1.2, .006], [L(w("ojos_3", "pair")), .006],
                                                         [L(w("ojos_3", "pair")) + .6, .016], [hunde, .016], [hunde + .8, 0]])))
    # la sala del fondo con su antorcha propia: que la piedra se LEA (si no, el muro queda plano y café)
    SU = T.uv(fx - 2.5, fz - 1.5)
    c.append(dict(tipo="luz", u=SU[0], v=SU[1], dy=T.yw(GY + 2.8), color="#ffb25a", dist=5, decae=1.5,
                  intensidad=[[L(w("ojos_3", "later")), 0], [L(w("ojos_3", "talking")), 1.6], [hunde, 1.6], [hunde + .2, 0]]))
    # cámara: del mapa a la boca de la cueva (antorcha) · entra por la galería recta · la sala del fondo, a ras ·
    # pegada al muro en «seams» · se aleja un paso en «pair of eyes» · sale al mapa
    zin = bz - 6
    cam = [T.alto(T.t0, *ZC, 88, 56, 3),
           T.alto(T.t0 + sube0, *ZC, 70, 50, 2),
           T.cam(w("ojos_1", "with"), bx, bz, GY + 2, 24, 18, -8),
           T.cam(t_ojos + .3, bx, bz - 4, GY + 2, 13, 6, -3),
           T.cam(w("ojos_2", "story"), 64, bz - 6, GY + 2, 12, 4, -6),
           T.cam(t_pla + .3, 65.3, bz - 9.6, GY + 1.3, 5.5, 8, -22),       # la rocola y tu Steve, de lado
           T.cam(t_wat, 64.6, bz - 12, GY + 1.8, 5.5, 4, 6),               # por encima del hombro: los ojos al fondo
           T.cam(w("ojos_3", "later"), 64, zin, GY + 2, 9, 2, 0),
           T.cam(w("ojos_3", "talking"), 64, zin - 10, GY + 2.2, 9, 1, 0),
           T.cam(t_pix, fx, MURO + 1, GY + 2.6, 11, 1, 0),
           T.cam(w("ojos_3", "played"), fx - 1, MURO + 1, GY + 2.8, 7, 1, -4),
           T.cam(t_we + .2, fx - 1, MURO + 1, GY + 2.9, 5.5, 0, -2),
           T.cam(w("ojos_4", "remembers"), fx + 1.5, MURO + 2, GY + 2, 5.5, 3, 10),
           T.cam(w("ojos_4", "she"), fx, MURO + 1, GY + 2.6, 7, 2, 6),
           T.cam(w("ojos_5", "rendering"), fx, MURO + 1, GY + 2.5, 5, 2, 14),
           T.cam(t_dots, fx, MURO + 1, GY + 2.5, 4.2, 1, 6),
           T.cam(w("ojos_5", "blocks"), fx, MURO + 1, GY + 2.5, 4.6, 1, -6),
           T.cam(t_side + .2, fx + .5, MURO + 1, GY + 2.5, 4.4, 0, 0),
           T.cam(t_par + .3, fx + .5, MURO + 1, GY + 2.5, 3.0, 0, 0),
           T.alto(T.t0 + hunde + .4, *ZC, 62, 48, 2),
           T.alto(T.t1, *ZC, 86, 56, -2)]
    DOF = [[0, 16], [sube0, 8], [sube0 + 1.4, 4], [L(w("ojos_1", "with")), 3], [hunde, 3], [hunde + .6, 7], [L(T.t1), 15]]
    T.escribe(c, cam, sol=[-40, 18, 50], fondo="#1d1c1a", ambientacion=dict(sol=.9, relleno=.45), desenfoque=DOF,
              focoRango=.16, nearAuto=True,
              noche=[[0, 0], [L(w("ojos_3", "later")), 0], [L(w("ojos_3", "talking")), .4], [hunde - .3, .4], [hunde + .4, 0]],
              estrella=["«white DOTS flicker through the SEAMS» → puntos de un texel parpadean en las juntas y dos se "
                        "quedan como ojos → principio 5",
                        "«a DARK CAVE» → el cerro de piedra brota del mapa desde la boca de la cueva → principio 1"],
              anclas=dict(ojos=[*T.uv(fx + .5, MURO), T.yw(GY + 2.5)], boca=[*T.uv(bx, bz), T.yw(GY + 3)]))

# ================================================================================================== T3 · las señales (91,6 → 131,0)
def T3():
    T = Toma("T3")
    L = T.L
    CO = MU.Costa
    sube0 = L(w("relato_2", "spread"))
    t_stop = w("relato_7", "stop")
    hunde = L(t_stop + .9)
    ZC = T.ZJ["zona"]["centro"]
    SX0, SZ0, SX1, SZ1 = 70.5, 83.5, 70.5, 75.5          # Steve camina hacia el norte, solo
    HX, HZ = 66.5, 57.5                                   # Herobrine en el cerro, entre la niebla
    sy = T.suelo(70, 76)
    hy = T.suelo(66, 57)
    t_play = w("relato_2", "player")
    t_some = w("relato_2", "someone")
    t_empty = w("relato_2", "empty")
    t_tun = w("relato_4", "tunnels")
    t_pir = w("relato_5", "pyramids")
    t_gro = w("relato_6", "groves")
    c = [dict(tipo="mapa", textura=f"{R}/voxel/T3_mapa.jpg", segs=8, relieve=0, falda=False),
         dict(tipo="voxel", datos=f"{R}/voxel/T3.json", id="zona", hondo=14, sube0=sube0, hunde=hunde, hundeK=.35,
              estrella="«TWO BY TWO TUNNELS cut through the rocks» → los túneles se cavan solos, bloque a bloque → principio 2",
              _horneados=[[L(t_tun) - .2, "se cava el túnel 1"], [L(t_tun) + .5, "se cava el túnel 2"],
                          [L(w("relato_5", "perfect")) - .4, "sale la pirámide del mar"],
                          [L(w("relato_5", "perfect")) + 1.0, "la pirámide queda completa"],
                          [L(w("relato_6", "leaves")) - .3, "la arboleda pierde las hojas"]])]
    # «A PLAYER alone in his world»: Steve camina hacia el cerro
    c.append(dict(tipo="ente_mc", modelo="steve", rumbo=180, t0=L(t_play - .3), aparece=L(t_play - .3),
                  camina=[[L(t_play), SX0, SZ0], [L(w("relato_2", "fog")) + .4, SX1, SZ1]], t1=hunde,
                  ancla="steve", estrella="«A PLAYER alone in his world» → tu Steve camina solo hacia el cerro → principio 3"))
    # «sees SOMEONE in the fog … EMPTY EYES … no name above his head» → «finding things he never built»: se esfuma
    t_never = w("relato_3", "never")
    c.append(dict(tipo="ente_mc", modelo="herobrine", x=HX, z=HZ, rumbo=10, t0=L(t_some - .2),
                  materializa=[L(t_some - .2), L(t_some) + .5], disuelve=[L(t_never), L(t_never) + .4],
                  ojos=[[0, 0], [L(t_empty) - .05, 0], [L(t_empty) + .15, 2], [L(t_empty) + .6, 1.1]], ancla="hero"))
    # «One word. STOP.»: aparece justo detrás de Steve
    c.append(dict(tipo="ente_mc", modelo="herobrine", x=SX1 + 1.4, z=SZ1 - 2.0, rumbo=-20, t0=L(t_stop - .25),
                  materializa=[L(t_stop - .25), L(t_stop)], ojos=[[L(t_stop), 1], [L(t_stop) + .15, 2.4], [L(t_stop) + .5, 1.3]],
                  t1=hunde + .3,
                  estrella="«One word. STOP.» → Herobrine se arma a un paso detrás de ti → principio 4"))
    G = [poof(T, HX, hy, HZ, t_never + .05, semilla=50),
         dict(clase="humo", centro=[57.5, CO.TY + 1, 77], radio=1.2, alto=1.2, t0=L(t_tun), dur=1.8, n=40, vida=1.2,
              vel=.5, tam=.6, gris=.55, semilla=51),                     # polvo de la roca cavada
         dict(clase="brillo", centro=[CO.PIRAMIDE[0], 12, CO.PIRAMIDE[1]], radio=4, alto=3, t0=L(t_pir) + 1.6, dur=1.4,
              n=50, color=[1, .95, .7], semilla=52),                     # destello al quedar perfecta
         dict(clase="hoja", area=[34, 64, 50, 80, 0], desde=6, altoR=3, t0=L(t_gro), t1=hunde, n=160, semilla=53)]
    c.append(dict(tipo="particulas_mc", grupos=G))
    OPC = [[sube0 + .8, 0], [sube0 + 1.8, 1], [hunde - .3, 1], [hunde + .5, 0]]
    c.append(dict(tipo="cielo_mc", dir=[30, 14, 40], solTam=50, nubesY=26, nubesTam=700, pixel=7.3, viento=.0015, op=OPC))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#6a7d97", abajo="#c9ccc4", op=OPC),
                  niebla=dict(color="#bfc4bd", densidad=[[sube0, 0], [sube0 + 1.2, .008], [L(t_some), .016],
                                                         [L(t_never) + .4, .016], [L(t_tun) - .5, .007], [hunde, .007],
                                                         [hunde + .8, 0]])))
    # cámara: mapa · detrás de Steve (desde el sur) · la figura en el cerro, a través de la niebla · cara de la figura ·
    # la boca de los túneles · el mar con la pirámide · la arboleda pelada · vuelve a Steve: «STOP» detrás de él · mapa
    P = CO.PIRAMIDE
    cam = [T.alto(T.t0, *ZC, 90, 57, -4),
           T.alto(T.t0 + sube0, *ZC, 72, 50, -3),
           T.cam(t_play, SX0, SZ0 - 3, sy + 1, 16, 12, 6),
           T.cam(t_some, SX1, SZ1 - 6, sy + 2, 13, 8, 4),
           T.cam(w("relato_2", "default"), HX, HZ, hy + 1.5, 12, 6, -6),
           T.cam(t_empty + .2, HX, HZ, hy + 1.7, 4.2, 3, -3),
           T.cam(w("relato_2", "head"), HX, HZ, hy + 1.6, 6.5, 6, 5),
           T.cam(t_tun - .4, 59, 74, CO.TY + 1, 16, 14, -10),
           T.cam(w("relato_4", "rocks"), 59, 72, CO.TY + 1, 11, 9, -4),
           T.cam(t_pir, P[0], P[1], 9, 26, 22, 14),
           T.cam(w("relato_5", "ocean"), P[0], P[1], 9, 21, 16, 20),
           T.cam(t_gro, 42, 72, 17, 22, 18, -16),
           T.cam(w("relato_6", "off"), 42, 72, 17, 17, 13, -10),
           T.cam(w("relato_7", "forums"), 52, 70, 16, 36, 30, -6),
           T.cam(w("relato_7", "message"), SX1, SZ1, sy + 1.5, 9, 7, 4),
           T.cam(t_stop - .3, SX1 + .6, SZ1 - 1, sy + 2.1, 8.5, 8, -8),
           T.cam(t_stop + .25, SX1 + .9, SZ1 - 1.4, sy + 2.2, 7.2, 7, -12),
           T.alto(T.t0 + hunde + .4, *ZC, 62, 48, 2),
           T.alto(T.t1, *ZC, 88, 56, -2)]
    DOF = [[0, 16], [sube0, 8], [sube0 + 1.4, 4], [L(t_play), 3], [hunde, 3], [hunde + .6, 7], [L(T.t1), 15]]
    T.escribe(c, cam, sol=[30, 14, 40], fondo="#2b2a26", ambientacion=dict(sol=1.05, relleno=.6), desenfoque=DOF,
              focoRango=.16, nearAuto=True,
              estrella=["«TWO BY TWO TUNNELS cut through the rocks» → los túneles se cavan solos, bloque a bloque → principio 2",
                        "«small, perfect PYRAMIDS of sand out in the ocean» → la pirámide sale del mar capa a capa → principio 2",
                        "«GROVES of trees with all their LEAVES cut off» → la arboleda se queda sin hojas → principio 2",
                        "«One word. STOP.» → Herobrine se arma a un paso detrás de ti → principio 4"],
              anclas=dict(steve=[*T.uv(SX1, SZ1), T.yw(sy + 2.3)], hero=[*T.uv(HX, HZ), T.yw(hy + 2.2)]))

# ================================================================================================== T4 · el cuadro (176,5 → 198,2)
def T4():
    T = Toma("T4")
    L = T.L
    CA = MU.Casa
    sube0 = L(w("stream_3", "moderators"))
    hunde = L(f("stream_6")[1] + .5)               # v2: sigue con «Why a painting? … doors of wood and iron»
    ZC = T.ZJ["zona"]["centro"]
    HX, HZ = 62.0, CA.Z + 1.45                           # justo frente a la puerta, dentro, mirando al sur (a Copeland)
    gy = CA.SUELO + 1
    t_leg = w("stream_3", "legend")
    t_sec = w("stream_4", "secret")
    t_pai = w("stream_4", "painting")
    t_ret = w("stream_5", "retextured")
    t_gam = w("stream_5", "paintings")
    t_eye = w("stream_5", "eyes")
    t_hal = w("stream_5", "half-built")
    t_off = w("stream_5", "off")
    t_big = w("stream_5", "big")
    c = [dict(tipo="mapa", textura=f"{R}/voxel/T4_mapa.jpg", segs=8, relieve=0, falda=False),
         dict(tipo="voxel", datos=f"{R}/voxel/T4.json", id="zona", hondo=14, sube0=sube0, hunde=hunde, hundeK=.35,
              estrella="«the HALF-BUILT house» → las hiladas que faltaban brotan sobre la casa del directo → principio 1",
              _horneados=[[L(t_hal), "brotan las hiladas de arriba de la casa"]])]
    # Herobrine frente a la puerta: «the LEGEND was already out» → ojos · «That Herobrine was a PAINTING» → se aplana
    c.append(dict(tipo="ente_mc", modelo="herobrine", x=HX, z=HZ, rumbo=0, t0=sube0 + 1.4, t1=L(t_pai) + .45,
                  materializa=[sube0 + 1.4, sube0 + 2.0], aplana=[L(t_pai) - .3, L(t_pai) + .35],
                  ojos=[[0, 0], [L(t_leg) - .05, 0], [L(t_leg) + .15, 2.1], [L(t_leg) + .6, 1.1]], ancla="hero",
                  estrella="«That Herobrine was a PAINTING» → la figura pierde el fondo y queda de papel → principio 4"))
    # el cuadro: queda en su lugar · «one of the GAME'S PAINTINGS» → se abre como puerta y enseña el reverso del cuadro ·
    # «WHITE EYES» → brillan · «OFF CAMERA» → se cierra de espaldas · «the BIG MOMENT» → vuelve de frente
    c.append(dict(tipo="cuadro_mc", en=[HX, gy, HZ - .3], cara=0,
                  op=[[L(t_pai) + .3, 0], [L(t_pai) + .4, 1]],
                  gira=[[L(t_gam) - .4, 0], [L(t_gam) + .3, 120], [L(t_eye) - .5, 120], [L(t_eye), 0],
                        [L(t_off) - .1, 0], [L(t_off) + .5, 180], [L(t_big) - .2, 180], [L(t_big) + .3, 0]],
                  ojos=[[L(t_pai) + .4, .4], [L(t_eye), .4], [L(t_eye) + .15, 2], [L(t_eye) + .6, 1],
                        [L(t_big) + .2, 1], [L(t_big) + .35, 2.4], [L(t_big) + .8, 1.2]],
                  estrella="«one of the GAME'S PAINTINGS» → el cuadro se abre como puerta y enseña el reverso → principio 6"))
    G = [dict(clase="llama", fuentes=[[CA.PUERTA[0] + 3.5, gy + 1.72, CA.Z + 1.15]], t0=sube0 + 1.5, t1=hunde, cada=.18,
              semilla=60),
         dict(clase="brillo", centro=[HX, gy + .9, HZ - .3], radio=.7, alto=2, t0=L(t_pai) + .2, dur=.6, n=40,
              color=[1, 1, 1], semilla=61),
         dict(clase="hoja", area=[44, 42, 80, 78, 0], desde=6, altoR=3, t0=sube0 + 1.5, t1=hunde, n=80, semilla=62)]
    c.append(dict(tipo="particulas_mc", grupos=G))
    TU = T.uv(CA.PUERTA[0] + 3.5, CA.Z + 1.2)
    c.append(dict(tipo="luz", u=TU[0], v=TU[1], dy=T.yw(gy + 1.8), color="#ffb25a", dist=4, decae=1.6,
                  intensidad=[[sube0 + 1.4, 0], [sube0 + 1.9, 2.0], [hunde, 2.0], [hunde + .2, 0]]))
    OPC = [[sube0 + .8, 0], [sube0 + 1.8, 1], [hunde - .3, 1], [hunde + .5, 0]]
    c.append(dict(tipo="cielo_mc", dir=[-50, 30, 40], solTam=60, nubesY=26, nubesTam=700, pixel=7.3, viento=.0015, op=OPC))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#5d87cf", abajo="#d8c9a8", op=OPC),
                  niebla=dict(color="#d3cbb8", densidad=[[sube0, 0], [sube0 + 1.2, .006], [hunde, .006], [hunde + .8, 0]])))
    # cámara: mapa · baja sobre la casa sin techo · a ras desde el muro sur (la hilada baja) frente a él · se va de lado en
    # «secret» · primer plano en «painting» · de perfil al abrirse el cuadro · se aleja para ver la casa crecer ·
    # «off camera» gira lejos · «big moment» de vuelta, cerca · mapa
    cam = [T.alto(T.t0, *ZC, 88, 56, 3),
           T.alto(T.t0 + sube0, *ZC, 70, 50, 2),
           T.cam(w("stream_3", "hoax"), 62, 60, gy, 22, 30, -8),
           T.cam(t_leg, HX, HZ, gy + 1.5, 7.5, 6, -2),
           T.cam(w("stream_3", "out"), HX, HZ, gy + 1.7, 4.2, 3, 0),
           T.cam(t_sec, HX, HZ, gy + 1.4, 5, 6, 24),
           T.cam(t_pai + .3, HX, HZ, gy + 1.2, 3.6, 4, 30),
           T.cam(t_gam + .3, HX, HZ, gy + 1, 4.4, 5, 34),
           T.cam(t_eye + .1, HX, HZ, gy + 1.3, 3.2, 3, 4),
           T.cam(t_hal + .2, 62, 60, gy + 1.5, 15, 20, -6),
           T.cam(t_off + .3, 66, 64, gy + 1, 9, 10, -30),
           T.cam(t_big + .3, HX, HZ, gy + 1.4, 3.4, 3, -2),
           T.cam(w("stream_6", "anywhere"), 62, 61, gy + 2, 13, 34, 25),      # «no paintings ANYWHERE»: muros vacíos desde atrás
           T.cam(w("stream_6", "door") + .2, CA.PUERTA[0] + 1, CA.Z, gy + 1.2, 5.5, 8, -18),   # «A DOOR wouldn't work»: el hueco
           T.cam(w("stream_6", "iron") + .2, CA.PUERTA[0] + 1, CA.Z, gy + 1.4, 8.5, 14, 20),
           T.alto(T.t0 + hunde + .4, *ZC, 62, 48, 2),
           T.alto(T.t1, *ZC, 86, 56, -2)]
    DOF = [[0, 16], [sube0, 8], [sube0 + 1.4, 4], [L(w("stream_3", "hoax")), 3], [hunde, 3], [hunde + .5, 7], [L(T.t1), 15]]
    T.escribe(c, cam, sol=[-50, 30, 40], fondo="#2b2a26", ambientacion=dict(sol=1.2, relleno=.55), desenfoque=DOF,
              focoRango=.16, nearAuto=True,
              estrella=["«That Herobrine was a PAINTING» → la figura pierde el fondo y queda de papel → principio 4",
                        "«one of the GAME'S PAINTINGS» → el cuadro se abre como puerta y enseña el reverso → principio 6",
                        "«the HALF-BUILT house» → las hiladas que faltaban brotan sobre la casa del directo → principio 1"],
              anclas=dict(hero=[*T.uv(HX, HZ), T.yw(gy + 2.3)], casa=[*T.uv(62, 60), T.yw(gy + 4)]))

# ================================================================================================== T5 · Removed Herobrine ×33
def T5():
    T = Toma("T5")
    L = T.L
    PR = MU.Pradera
    sube0 = L(w("removido_0", "perfect"))
    hunde = L(w("removido_9", "exist", fin=True) + .4)
    ZC = T.ZJ["zona"]["centro"]
    import math as _m
    import random as _r
    RR = _r.Random(33)
    sitios = []
    while len(sitios) < 40:                                       # puestos en el claro, lejos del estanque y del cerezo
        x, z = RR.uniform(52, 76), RR.uniform(52, 76)
        if _m.hypot(x - 64, z - 64) > 12.5 or _m.hypot(x - PR.ESTANQUE[0], z - PR.ESTANQUE[1]) < 7.5 \
                or _m.hypot(x - PR.CEREZO[0], z - PR.CEREZO[1]) < 3.5 or any(_m.hypot(x - a, z - b) < 1.6 for a, b in sitios):
            continue
        sitios.append((round(x, 1) + .0, round(z, 1)))
    c = [dict(tipo="mapa", textura=f"{R}/voxel/T5_mapa.jpg", segs=8, relieve=0, falda=False),
         dict(tipo="voxel", datos=f"{R}/voxel/T5.json", id="zona", hondo=14, sube0=sube0, hunde=hunde, hundeK=.35,
              estrella="«came back with Trails and TALES» → el cerezo de 1.20 brota en el claro → principio 1",
              _horneados=[[L(w("removido_7", "trails")), "brota el cerezo"]])]
    G = []
    k = [0]

    def hero(ta, tp, i, escala=1, poof_=True, rumbo=None, dis=.3):
        x, z = sitios[i]
        c.append(dict(tipo="ente_mc", modelo="herobrine", x=x, z=z, rumbo=rumbo if rumbo is not None else RR.choice(
            (-20, -10, 0, 10, 20, 160, 200)), t0=L(ta), materializa=[L(ta), L(ta) + .25], disuelve=[L(tp), L(tp) + dis],
                      escala=escala, ojos=1.2))
        if poof_:
            G.append(poof(T, x, T.suelo(x, z), z, tp + .05, n=int(22 * escala) + 6, semilla=100 + k[0]))
        k[0] += 1

    # una aparición por cada «Removed Herobrine» que nombra la voz
    rem = w("removido_0", "removed")
    hero(rem - 1.4, rem + .1, 0, rumbo=0)                                           # Beta 1.6.6
    hero(w("removido_1", "1.7") - .5, w("removido_1", "1.7") + .3, 1)               # Beta 1.7
    hero(w("removido_1", "1.8") - .5, w("removido_1", "1.8") + .3, 2)               # Beta 1.8
    hero(w("removido_1", "1.0") - .5, w("removido_1", "1.0") + .3, 3)               # 1.0
    hero(w("removido_1", "update") - .3, w("removido_1", "update") + .4, 4)         # «update…
    hero(w("removido_1", "update", 2) - .3, w("removido_1", "update", 2) + .4, 5)   # …after update»
    hero(w("removido_1", "removed") - .5, w("removido_1", "removed") + .2, 6)
    # 2012: «removed all GHOST ENTITIES under the command of LORD HEROBRINE»: tres a la vez, luego uno gigante
    for j in (7, 8, 9):
        hero(w("removido_4", "further") - .2 + (j - 7) * .12, w("removido_4", "removed") + (j - 7) * .1, j)
    hero(w("removido_4", "lord") - .3, w("removido_4", "herobrine", fin=True) + .3, 10, escala=2.2, rumbo=0)
    hero(w("removido_5", "xbox") - .2, w("removido_5", "removed") + .1, 11)         # Xbox 360 Edition
    hero(w("removido_5", "scrolls") - .2, w("removido_5", "removed", 2) + .1, 12)   # Scrolls
    t_tr = w("removido_7", "trails")
    hero(t_tr + .3, w("removido_7", "tales", fin=True) + .2, 13, rumbo=0)           # Trails and Tales
    # «you get THIRTY-THREE»: las 33 a la vez por todo el claro, y se van en cascada
    t33 = w("removido_8", "thirty-three")
    for j in range(33):
        hero(w("removido_8", "count") + j * .09, t33 + .8 + j * .035, 14 + j if 14 + j < len(sitios) else j % len(sitios),
             poof_=j % 2 == 0)
    # «Removed BABY Herobrine» (2026)
    hero(w("removido_8", "baby") - .4, w("removido_8", "herobrine", fin=True) + .3, 0, escala=.55, rumbo=0)
    # «because Herobrine DOESN'T EXIST»: el último se deshace texel a texel, sin «poof»
    hero(w("removido_9", "remove") - .3, w("removido_9", "doesn't"), 3, poof_=False, rumbo=0, dis=.6)
    # la noche de los «tres años de silencio» con luciérnagas
    t_q0, t_q1 = w("removido_7", "joke"), w("removido_7", "then")
    G += [dict(clase="luciernaga", area=[50, 50, 78, 78, 0], desde=.5, altoR=2.5, t0=L(t_q0), t1=L(t_q1) + 1, n=90, semilla=140),
          dict(clase="hoja", area=[44, 44, 84, 84, 0], desde=6, altoR=3, t0=sube0 + 1.5, t1=hunde, n=90, semilla=141),
          dict(clase="brillo", centro=[PR.CEREZO[0] + .5, 17, PR.CEREZO[1] + .5], radio=2.5, alto=3, t0=L(t_tr) + .4, dur=1.4,
               n=60, color=[1, .75, .85], semilla=142)]
    c.append(dict(tipo="particulas_mc", grupos=G))
    OPC = [[sube0 + .8, 0], [sube0 + 1.8, 1], [hunde - .3, 1], [hunde + .5, 0]]
    c.append(dict(tipo="cielo_mc", dir=[-40, 35, 45], solTam=60, nubesY=26, nubesTam=700, pixel=7.3, viento=.002, op=OPC))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#4f86e0", abajo="#cfe0ea", op=OPC),
                  niebla=dict(color="#d6e0e4", densidad=[[sube0, 0], [sube0 + 1.2, .005], [hunde, .005], [hunde + .8, 0]])))
    s0 = sitios[0]
    cam = [T.alto(T.t0, *ZC, 90, 57, 3),
           T.alto(T.t0 + sube0, *ZC, 72, 50, 2),
           T.cam(w("removido_0", "may"), 64, 64, 13, 40, 34, -10),
           T.cam(rem - 1.6, s0[0], s0[1], 13.5, 11, 9, -4),
           T.cam(rem + .4, s0[0], s0[1], 13.5, 8, 7, 3),
           T.cam(w("removido_1", "1.7"), 64, 64, 13, 26, 22, 10),
           T.cam(w("removido_1", "removed"), 64, 64, 13, 30, 24, -12),
           T.cam(w("removido_4", "lord") - .4, *sitios[10], 15, 22, 14, 0),
           T.cam(w("removido_4", "herobrine", fin=True) + .2, *sitios[10], 16, 20, 11, 6),
           T.cam(w("removido_5", "scrolls"), 64, 64, 13, 26, 20, 16),
           T.cam(t_q0, 64, 64, 13, 40, 36, 8),
           T.cam(t_tr, *PR.CEREZO, 16, 15, 10, -14),
           T.cam(w("removido_8", "count"), 64, 64, 13, 34, 30, -4),
           T.cam(t33 + .6, 64, 64, 13, 46, 38, 4),
           T.cam(w("removido_8", "baby") - .5, s0[0], s0[1], T.suelo(*map(int, s0)) + 1.3, 5, 12, -6),
           T.cam(w("removido_8", "herobrine", fin=True), s0[0], s0[1], T.suelo(*map(int, s0)) + 1.2, 4, 10, 0),
           T.cam(w("removido_9", "remove"), *sitios[3], T.suelo(*map(int, sitios[3])) + 1.5, 7, 9, 4),
           T.cam(w("removido_9", "exist"), *sitios[3], T.suelo(*map(int, sitios[3])) + 1.6, 4.5, 7, 0),
           T.alto(T.t0 + hunde + .4, *ZC, 62, 48, 2),
           T.alto(T.t1, *ZC, 86, 56, -2)]
    DOF = [[0, 16], [sube0, 8], [sube0 + 1.4, 4], [L(w("removido_0", "may")), 3], [hunde, 3], [hunde + .5, 7], [L(T.t1), 15]]
    T.escribe(c, cam, sol=[-40, 35, 45], fondo="#2b2a26", ambientacion=dict(sol=1.25, relleno=.6), desenfoque=DOF,
              focoRango=.16, nearAuto=True,
              noche=[[0, 0], [L(t_q0) - .2, 0], [L(t_q0) + .8, .75], [L(t_q1) - .2, .75], [L(t_q1) + .8, 0]],
              estrella=["«you get THIRTY-THREE» → las 33 remociones a la vez por todo el claro y se van en cascada → principio 2",
                        "«LORD Herobrine» → uno gigante se arma y se esfuma → principio 4",
                        "«Removed BABY Herobrine» → un Herobrine bebé, y fuera → principio 4",
                        "«came back with Trails and TALES» → el cerezo de 1.20 brota en el claro → principio 1"],
              anclas=dict(claro=[*T.uv(64, 64), T.yw(16)], uno=[*T.uv(*s0), T.yw(15)]))

# ================================================================================================== T6 · estatua y altar (331,5 → 352,9)
def T6():
    # MODS (v2, 15-dic): «I Love You» (10-dic-2010): el altar se arma al nombrarlo, Herobrine responde, se teletransporta
    # detrás de tu Steve, pone antorchas de redstone por el claro y abre el túnel de escalones hasta los diamantes… y la grava
    T = Toma("T6")
    L = T.L
    AL = MU.Altar
    cx, cz = AL.C
    y = AL.SUELO
    sube0 = L(w("mods_0", "players"))
    hunde = L(f("mods_4")[1] + .5)
    ZC = T.ZJ["zona"]["centro"]
    sx, sz = cx + .5, cz + 5.5                                     # tu Steve, de cara al altar
    ex, ez = AL.ESCALERA
    t_mod = w("mods_1", "mod")
    t_alt = w("mods_2", "altar")
    t_gold = w("mods_2", "gold")
    t_net = w("mods_2", "netherrack")
    t_red = w("mods_2", "redstone")
    t_light = w("mods_2", "light")
    t_ans = w("mods_2", "answers")
    t_dun = w("mods_3", "dungeons")
    t_cam = w("mods_3", "redstone")
    t_tel = w("mods_3", "teleported")
    t_beh = w("mods_3", "behind")
    t_tun = w("mods_4", "tunnel")
    t_dia = w("mods_4", "diamonds")
    t_fol = w("mods_4", "follow")
    t_suf = w("mods_4", "suffocate")
    c = [dict(tipo="mapa", textura=f"{R}/voxel/T6_mapa.jpg", segs=8, relieve=0, falda=False),
         dict(tipo="voxel", datos=f"{R}/voxel/T6.json", id="zona", hondo=14, sube0=sube0, hunde=hunde, hundeK=.35,
              estrella="«GOLD blocks, NETHERRACK on top, REDSTONE torches» → el altar se arma pieza a pieza al nombrarla → principio 2",
              _horneados=[[L(t_gold), "bloques de oro"], [L(t_net), "netherrack encima"], [L(t_red), "antorchas del altar"],
                          [L(t_light) + .3, "fuego"], [L(t_cam), "antorchas por el claro"], [L(t_tun), "túnel de escalones"],
                          [L(t_dia), "diamantes"], [L(t_suf) - .2, "la grava tapa el túnel"]])]
    # tu Steve llega al claro con el mod recién instalado; al final camina hacia la boca del túnel
    c.append(dict(tipo="ente_mc", modelo="steve", x=sx, z=sz, rumbo=180, t0=L(t_mod) - .3,
                  materializa=[L(t_mod) - .3, L(t_mod) + .2],
                  camina=[[L(t_fol) - .1, sx, sz], [L(t_suf) - .3, ex - .4, ez + 1]], giraDesde=L(t_fol) - .5, t1=hunde + .3,
                  estrella="«FOLLOW it» → tu Steve camina a la boca del túnel justo cuando cae la grava → principio 3"))
    # «he ANSWERS»: se arma detrás del altar con los ojos encendidos; en «TELEPORTED» se esfuma…
    c.append(dict(tipo="ente_mc", modelo="herobrine", x=cx + .5, z=cz - 2.5, rumbo=0, t0=L(t_ans) - .45,
                  materializa=[L(t_ans) - .45, L(t_ans) + .1], disuelve=[L(t_tel) - .1, L(t_tel) + .2],
                  ojos=[[L(t_ans) - .1, 0], [L(t_ans) + .1, 2.6], [L(t_ans) + .5, 1.3]], ancla="hero"))
    # …y aparece «right BEHIND you», pegado a la espalda de tu Steve
    c.append(dict(tipo="ente_mc", modelo="herobrine", x=sx + .2, z=sz + 1.6, rumbo=0, t0=L(t_beh) - .25,
                  materializa=[L(t_beh) - .25, L(t_beh) + .05], disuelve=[hunde - .3, hunde], ojos=1.6, ancla="detras",
                  estrella="«teleported right BEHIND you» → se esfuma del altar y se arma a la espalda de tu Steve → principio 4"))
    G = [dict(clase="brillo", centro=[cx + .5, y + 1, cz + .5], radio=1.6, alto=1.2, t0=L(t_gold) + .2, dur=1.0, n=50,
              color=[1, .85, .3], semilla=161),
         dict(clase="llama", fuentes=[[cx + .5, y + 3.2, cz + .5]], t0=L(t_light) + .35, t1=hunde, cada=.1, semilla=162),
         dict(clase="humo", centro=[cx + .5, y + 3.6, cz + .5], radio=.3, alto=.6, t0=L(t_light) + .5, dur=3, n=40, vida=2,
              vel=.6, tam=.5, gris=.3, semilla=163),
         dict(clase="explosion", centro=[cx + .5, y + 1.5, cz - 2], radio=1.2, t0=L(t_ans) - .4, dur=.25, n=10, semilla=164),
         poof(T, cx + .5, y + 1, cz - 2.5, t_tel, n=36, semilla=165),
         poof(T, sx + .2, y + 1, sz + 1.6, t_beh - .2, n=36, semilla=166),
         dict(clase="brillo", centro=[ex + AL.PASOS + .5, y - AL.PASOS, ez + 1], radio=1.4, alto=1.0, t0=L(t_dia) + .1, dur=1.4,
              n=40, color=[.5, 1, 1], semilla=167),
         dict(clase="humo", centro=[ex + 4, y + .5, ez + 1], radio=2.5, alto=.8, t0=L(t_suf), dur=1.6, n=60, vida=1.4,
              vel=.5, tam=.7, gris=.55, semilla=168)]
    c.append(dict(tipo="particulas_mc", grupos=G))
    FU = T.uv(cx + .5, cz + .5)
    c.append(dict(tipo="luz", u=FU[0], v=FU[1], dy=T.yw(y + 3.5), color="#ff8a3a", dist=6, decae=1.5,
                  intensidad=[[L(t_light) + .3, 0], [L(t_light) + .5, 3.5], [hunde, 3.5], [hunde + .2, 0]]))
    c.append(dict(tipo="luz", u=FU[0], v=FU[1], dy=T.yw(y + 1.6), color="#ff3a2a", dist=3, decae=1.6,
                  intensidad=[[L(t_red), 0], [L(t_red) + .5, 1.4], [hunde, 1.4], [hunde + .2, 0]]))
    DU = T.uv(ex + AL.PASOS + .5, ez + 1)
    c.append(dict(tipo="luz", u=DU[0], v=DU[1], dy=T.yw(y - AL.PASOS + 1), color="#7ff6ff", dist=4, decae=1.6,
                  intensidad=[[L(t_dia), 0], [L(t_dia) + .4, 2.2], [L(t_suf), 2.2], [L(t_suf) + .8, 0]]))
    OPC = [[sube0 + .8, 0], [sube0 + 1.8, 1], [hunde - .3, 1], [hunde + .5, 0]]
    c.append(dict(tipo="cielo_mc", dir=[-55, 8, 30], solTam=60, nubesY=26, nubesTam=700, pixel=7.3, viento=.0015, op=OPC))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#2f3c63", abajo="#e0915a", op=OPC),
                  niebla=dict(color="#a77e66", densidad=[[sube0, 0], [sube0 + 1.2, .007], [hunde, .007], [hunde + .8, 0]])))
    cam = [T.alto(T.t0, *ZC, 88, 56, -3),
           T.alto(T.t0 + sube0, *ZC, 70, 50, -2),
           T.cam(t_mod, sx, sz, y + 1.6, 14, 18, 20),
           T.cam(t_alt, cx + .5, cz + .5, y + 1, 12, 22, -4),
           T.cam(t_gold + .2, cx + .5, cz + .5, y + .5, 6, 32, 6),
           T.cam(t_net + .2, cx + .5, cz + .5, y + 1.5, 5, 18, 32),
           T.cam(t_red + .3, cx + .5, cz + .5, y + 1.2, 5.2, 14, -32),
           T.cam(t_light + .4, cx + .5, cz + .5, y + 2.5, 6, 10, 30),
           T.cam(t_ans + .2, cx + .5, cz - 1, y + 2, 8, 16, -30),
           T.cam(t_dun, cx + .5, cz + 2, y + 1, 20, 30, 30),
           T.cam(t_cam + .3, cx + .5, cz + 4, y + 1, 22, 38, 34),
           T.cam(t_tel + .2, sx, sz, y + 1.7, 7.5, 8, 0),
           T.cam(t_beh + .3, sx, sz + .8, y + 1.9, 6.5, 14, -14),
           T.cam(t_tun - 1.0, sx, sz, y + 1.5, 12, 45, 0),
           T.cam(t_tun + .2, ex + 4, ez + 1.5, y - 2, 22, 55, 10),
           T.cam(t_dia + .2, ex + AL.PASOS - 1, ez + 1.5, y - AL.PASOS + 3, 19, 62, 4),
           T.cam(t_fol + .2, ex - 1, ez + 1, y + 1, 10, 30, -25),
           T.cam(t_suf + .4, ex + 3, ez + 1, y, 11, 46, 25),
           T.alto(T.t0 + hunde + .4, *ZC, 62, 48, 2),
           T.alto(T.t1, *ZC, 86, 56, -2)]
    DOF = [[0, 16], [sube0, 8], [sube0 + 1.4, 4], [L(t_mod), 3], [hunde, 3], [hunde + .5, 7], [L(T.t1), 15]]
    T.escribe(c, cam, sol=[-55, 8, 30], fondo="#2b2a26", ambientacion=dict(sol=1.1, relleno=.5), desenfoque=DOF,
              focoRango=.16, nearAuto=True,
              noche=[[0, 0], [L(t_light), .1], [L(t_light) + .8, .45], [hunde, .45], [hunde + .5, 0]],
              estrella=["«GOLD blocks, NETHERRACK on top, REDSTONE torches» → el altar se arma pieza a pieza al nombrarla → principio 2",
                        "«teleported right BEHIND you» → se esfuma del altar y se arma a la espalda de tu Steve → principio 4",
                        "«a TUNNEL with stairs down to DIAMONDS… he'd SUFFOCATE you» → el túnel se cava, brillan los diamantes y la grava lo tapa → principio 2"],
              anclas=dict(altar=[*T.uv(cx + .5, cz + .5), T.yw(y + 3)], tunel=[*T.uv(ex + 4, ez + 1), T.yw(y + 1)]))


# ================================================================================================== T7 · la semilla (375,1 → 392,4)
def T7():
    T = Toma("T7")
    L = T.L
    NI = MU.Niebla
    sube0 = L(w("hallado_2", "rebuilt"))
    hunde = L(w("hallado_4", "alpha") + .3)               # v2: sigue hasta el launcher («removed Herobrine. From that exact Alpha version»)
    ZC = T.ZJ["zona"]["centro"]
    HX, HZ = NI.HERO[0] + .5, NI.HERO[1] + .5
    t_not = w("hallado_4", "noticed")
    t_rmv = w("hallado_4", "removed")
    gy = T.suelo(*NI.HERO)
    hy = T.suelo(int(HX + 3.5), int(HZ - 5))             # 15-dic: él pisa la loma (3 bloques más alta): apuntar a SU cara
    cx, cz = NI.COLINA
    t_st = w("hallado_3", "stand")
    c = [dict(tipo="mapa", textura=f"{R}/voxel/T7_mapa.jpg", segs=8, relieve=0, falda=False),
         dict(tipo="voxel", datos=f"{R}/voxel/T7.json", id="zona", hondo=16, sube0=sube0, hunde=hunde, hundeK=.35,
              estrella="«rebuilt the terrain in the picture, BLOCK BY BLOCK» → la colina se levanta columna a columna, "
                       "despacio, desde la cima → principio 2",
              _horneados=[[sube0 + 2.2, "llega la ladera del bosque"], [sube0 + 4.4, "llega el lago"],
                          [sube0 + 6.2, "se cierra el borde de la zona"]])]
    # «you can STAND exactly where HE STOOD»: tu Steve se arma justo donde estaba él
    c.append(dict(tipo="ente_mc", modelo="steve", x=HX, z=HZ, rumbo=0, t0=L(t_st) - .3, materializa=[L(t_st) - .3, L(t_st) + .3],
                  estrella="«stand exactly where HE STOOD» → tu Steve se arma en el sitio exacto → principio 3", ancla="steve"))
    # «Mojang NOTICED… one fix read: REMOVED Herobrine»: él se arma en la linde del bosque, mirando a tu Steve, y lo «quitan»
    c.append(dict(tipo="ente_mc", modelo="herobrine", x=HX + 3.5, z=HZ - 5, rumbo=0, t0=L(t_not) - .3,
                  materializa=[L(t_not) - .3, L(t_not) + .2], disuelve=[L(t_rmv) + .1, L(t_rmv) + .45], ojos=1.4,
                  estrella="«one fix read: REMOVED Herobrine» → aparece junto a tu Steve en la colina de la foto y el parche lo borra → principio 4"))
    G = [dict(clase="brillo", centro=[HX, gy, HZ], radio=.9, alto=2.2, t0=L(t_st) - .3, dur=.7, n=50, color=[.8, .95, 1],
              semilla=170),
         poof(T, HX + 3.5, gy + 1, HZ - 5, t_rmv + .1, n=44, semilla=172),
         dict(clase="hoja", area=[44, 28, 84, 52, 0], desde=5, altoR=3, t0=sube0 + 4, t1=hunde, n=80, semilla=171)]
    c.append(dict(tipo="particulas_mc", grupos=G))
    OPC = [[sube0 + .5, 0], [sube0 + 1.5, 1], [hunde - .3, 1], [hunde + .5, 0]]
    c.append(dict(tipo="cielo_mc", dir=[-60, 30, 40], solTam=60, nubesY=26, nubesTam=700, pixel=7.3, viento=.0015, op=OPC))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#5a8be0", abajo="#d6e4ee", op=OPC),
                  niebla=dict(color="#dde6ea", densidad=[[sube0, 0], [sube0 + 1.2, .004], [hunde, .004], [hunde + .8, 0]])))
    cam = [T.alto(T.t0, *ZC, 86, 56, 3),
           T.alto(w("hallado_2", "rebuilt"), *ZC, 60, 44, 2),
           T.cam(w("hallado_2", "block"), cx, cz, 20, 46, 30, -12),
           T.cam(w("hallado_2", "seed"), cx, cz, 18, 42, 22, -6),
           T.cam(w("hallado_3", "hill"), cx, cz + 4, 16, 34, 9, 0),
           T.cam(w("hallado_3", "alpha"), HX, HZ, gy + 1, 16, 7, 6),
           T.cam(t_st + .4, HX, HZ, gy + 1.6, 6, 4, 0),
           T.cam(t_not + .2, HX + 2, HZ - 3, (gy + hy) / 2 + 1.8, 10, 8, 10),
           T.cam(w("hallado_4", "launcher"), HX + 3.5, HZ - 5, hy + 1.8, 6, 6, 15),
           T.cam(t_rmv + .5, HX + 2, HZ - 3, (gy + hy) / 2 + 1.5, 11, 12, 5),
           T.alto(T.t0 + hunde + .4, *ZC, 62, 48, 2),
           T.alto(T.t1, *ZC, 86, 56, -2)]
    DOF = [[0, 16], [sube0, 8], [sube0 + 1.6, 4], [L(w("hallado_2", "block")), 3], [hunde, 3], [hunde + .5, 7], [L(T.t1), 15]]
    T.escribe(c, cam, sol=[-60, 30, 40], fondo="#2b2a26", ambientacion=dict(sol=1.25, relleno=.6), desenfoque=DOF,
              focoRango=.16, nearAuto=True,
              estrella=["«rebuilt the terrain in the picture, BLOCK BY BLOCK» → la colina se levanta columna a columna, "
                        "despacio, desde la cima → principio 2",
                        "«stand exactly where HE STOOD» → tu Steve se arma en el sitio exacto → principio 3",
                        "«one fix read: REMOVED Herobrine» → aparece junto a tu Steve en la colina de la foto y el parche lo borra → principio 4"],
              anclas=dict(colina=[*T.uv(cx, cz), T.yw(26)], steve=[*T.uv(HX, HZ), T.yw(gy + 2.3)]))


# ================================================================================================== T9 · el mundo de Copeland (v2)
def T9():
    # «Copeland's world SURVIVED too… you can WALK INTO the same HALF-BUILT house»: la casa del directo brota de noche,
    # completa, y tu Steve cruza el hueco de la puerta donde estuvo el cuadro
    T = Toma("T9")
    L = T.L
    CA = MU.Casa
    sube0 = L(w("hallado_5", "world"))
    hunde = L(f("hallado_5")[1] + .3)
    ZC = T.ZJ["zona"]["centro"]
    gy = CA.SUELO + 1
    PX = CA.PUERTA[0] + 1.0
    t_pub = w("hallado_5", "published")
    t_sed = w("hallado_5", "seed")
    t_wlk = w("hallado_5", "walk")
    t_hal = w("hallado_5", "half-built")
    c = [dict(tipo="mapa", textura=f"{R}/voxel/T9_mapa.jpg", segs=8, relieve=0, falda=False),
         dict(tipo="voxel", datos=f"{R}/voxel/T9.json", id="zona", hondo=14, sube0=sube0, hunde=hunde, hundeK=.35,
              estrella="«Copeland's world SURVIVED» → su mundo brota de noche con la casa del directo ya levantada → principio 1",
              _horneados=[[sube0 + 1.2, "la casa completa"]])]
    c.append(dict(tipo="ente_mc", modelo="steve", rumbo=0, t0=L(t_pub) - .3, materializa=[L(t_pub) - .3, L(t_pub) + .2],
                  camina=[[L(t_wlk) - .3, PX, CA.Z - 4.5], [L(t_hal) + 1.2, PX, CA.Z + 3]], t1=hunde + .3,
                  estrella="«WALK INTO the same half-built house» → tu Steve cruza el hueco de la puerta donde estuvo el cuadro → principio 3"))
    G = [dict(clase="luciernaga", area=[50, 46, 74, 70, 0], desde=.5, altoR=3, t0=sube0 + 1, t1=hunde, n=50, semilla=91),
         dict(clase="llama", fuentes=[[CA.PUERTA[0] + 3.5, gy + 1.72, CA.Z + 1.15]], t0=sube0 + 1.2, t1=hunde, cada=.18,
              semilla=92)]
    c.append(dict(tipo="particulas_mc", grupos=G))
    TU = T.uv(CA.PUERTA[0] + 3.5, CA.Z + 1.2)
    c.append(dict(tipo="luz", u=TU[0], v=TU[1], dy=T.yw(gy + 1.8), color="#ffb060", dist=7, decae=1.4,
                  intensidad=[[sube0 + 1, 0], [sube0 + 1.5, 2.4], [hunde, 2.4], [hunde + .2, 0]]))
    OPC = [[sube0 + .5, 0], [sube0 + 1.5, 1], [hunde - .3, 1], [hunde + .5, 0]]
    c.append(dict(tipo="cielo_mc", dir=[30, 20, -40], solTam=40, nubesY=26, nubesTam=700, pixel=7.3, viento=.0015, op=OPC))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#0d1430", abajo="#2a3358", op=OPC),
                  niebla=dict(color="#1c2440", densidad=[[sube0, 0], [sube0 + 1.2, .006], [hunde, .006], [hunde + .8, 0]])))
    cam = [T.alto(T.t0, *ZC, 88, 56, -8),
           T.alto(T.t0 + sube0, *ZC, 66, 48, -4),
           T.cam(t_pub, 62, 60, gy + 2, 24, 34, 22),
           T.cam(t_sed, 62, 60, gy + 1, 16, 22, -12),
           T.cam(t_wlk, PX, CA.Z + .5, gy + 1.6, 6.5, 6, 0),               # desde dentro: tu Steve llega al hueco de la puerta
           T.cam(t_hal + .3, PX, CA.Z + 2, gy + 1.7, 5, 8, 15),            # ya dentro, en la casa a medio hacer
           T.alto(T.t0 + hunde + .4, *ZC, 62, 48, 2),
           T.alto(T.t1, *ZC, 86, 56, -2)]
    DOF = [[0, 16], [sube0, 8], [sube0 + 1.4, 4], [L(t_pub), 3], [hunde, 3], [hunde + .5, 7], [L(T.t1), 15]]
    T.escribe(c, cam, sol=[30, 20, -40], fondo="#121628", ambientacion=dict(sol=.6, relleno=.45), desenfoque=DOF,
              focoRango=.16, nearAuto=True, noche=[[0, .2], [sube0 + 1, .7], [hunde, .7], [hunde + .5, .2]],
              estrella=["«Copeland's world SURVIVED» → su mundo brota de noche con la casa del directo ya levantada → principio 1",
                        "«WALK INTO the same half-built house» → tu Steve cruza el hueco de la puerta donde estuvo el cuadro → principio 3"],
              anclas=dict(casa=[*T.uv(62, 60), T.yw(gy + 4)]))


# ================================================================================================== T10 · lo oficial: MINECON (v2)
def T10():
    # «Doesn't exist. And yet he keeps SHOWING UP»: la plaza de MINECON brota; él se asoma tras una columna («hiding
    # behind»), la estatua se arma en su pedestal, el fan gana, y el aviso de consola «4J removed him… not too sure»
    T = Toma("T10")
    L = T.L
    EX = MU.Expo
    y = EX.SUELO
    px, pz = EX.C[0] + .5, EX.C[1] + .5
    kx, kz = EX.COLUMNA
    sube0 = L(w("oficial_0", "exist"))
    hunde = L(f("oficial_4")[1] + .4)
    ZC = T.ZJ["zona"]["centro"]
    t_sho = w("oficial_0", "showing")
    t_hid = w("oficial_1", "hiding")
    t_min = w("oficial_2", "minecon")
    t_sta = w("oficial_2", "statue")
    t_fan = w("oficial_2", "fan")
    t_rem = w("oficial_3", "removed")
    t_sur = w("oficial_3", "sure")
    t_ski = w("oficial_4", "skin")
    t_out = w("oficial_4", "out")
    c = [dict(tipo="mapa", textura=f"{R}/voxel/T10_mapa.jpg", segs=8, relieve=0, falda=False),
         dict(tipo="voxel", datos=f"{R}/voxel/T10.json", id="zona", hondo=14, sube0=sube0, hunde=hunde, hundeK=.35,
              estrella="«MINECON 2011… a Herobrine STATUE» → la plaza y el pedestal brotan y la estatua se arma encima → principio 1",
              _horneados=[[sube0 + 1.2, "la plaza de la convención"], [L(t_min), "el pedestal"]])]
    # «keeps SHOWING UP» / «HIDING behind»: se asoma tras la columna del escenario y se esconde otra vez
    c.append(dict(tipo="ente_mc", modelo="herobrine", x=kx + 1.1, z=kz - .9, rumbo=0, t0=L(t_sho) - .3,
                  materializa=[L(t_sho) - .3, L(t_sho)], disuelve=[L(t_min) - .3, L(t_min)], ojos=1.3, ancla="asoma",
                  estrella="«HIDING behind» → se asoma tras la columna del escenario y se esfuma → principio 4"))
    # la estatua: grande, quieta, sobre el pedestal; «REMOVED… not too SURE»: se esfuma y en «sure» vuelven sus ojos
    c.append(dict(tipo="ente_mc", modelo="herobrine", x=px, z=pz, y=y + 3, rumbo=0, escala=1.6, t0=L(t_sta) - .3,
                  materializa=[L(t_sta) - .3, L(t_sta) + .3], disuelve=[L(t_rem), L(t_rem) + .35], ojos=.9))
    c.append(dict(tipo="ente_mc", modelo="herobrine", x=px, z=pz, y=y + 3, rumbo=0, escala=1.6, t0=L(t_ski) - .3,
                  materializa=[L(t_ski) - .3, L(t_ski) + .2], disuelve=[L(t_out), L(t_out) + .35], ojos=1.1,
                  estrella="«his SKIN in their first skin pack… took it OUT» → vuelve al pedestal y lo vuelven a quitar → principio 4"))
    # «One FAN won it»: un Steve llega por la alfombra roja hasta el pedestal
    c.append(dict(tipo="ente_mc", modelo="steve", rumbo=0, t0=L(t_fan) - .3, materializa=[L(t_fan) - .3, L(t_fan) + .2],
                  camina=[[L(t_fan), 64.5, 70], [L(w("oficial_2", "games")) + .4, 64.5, pz + 2.4]], t1=L(t_rem) + .4))
    c.append(dict(tipo="destellos_mc", puntos=[
        dict(en=[px, y + 3 + 1.6 * 1.75, pz + .05 + .5 * 1.6], par=True, sep=.4, tam=1.4, halo=2.8,
             op=[[L(t_sur) - .1, 0], [L(t_sur), 1], [L(t_ski) - .4, 1], [L(t_ski) - .2, 0]])]))
    G = [dict(clase="brillo", centro=[px, y + 3, pz], radio=1.2, alto=3.2, t0=L(t_sta) - .3, dur=.8, n=60, color=[.9, .95, 1],
              semilla=180),
         poof(T, px, y + 4, pz, t_rem, n=40, semilla=181),
         poof(T, px, y + 4, pz, t_out, n=40, semilla=182),
         dict(clase="hoja", area=[44, 40, 84, 80, 0], desde=6, altoR=3, t0=sube0 + 1.5, t1=hunde, n=70, semilla=183)]
    c.append(dict(tipo="particulas_mc", grupos=G))
    for (x, z) in ((52, 49), (76, 49), (52, 69), (76, 69)):
        U = T.uv(x + .5, z + .5)
        c.append(dict(tipo="luz", u=U[0], v=U[1], dy=T.yw(y + 2.5), color="#ffc070", dist=6, decae=1.5,
                      intensidad=[[sube0 + 1.2, 0], [sube0 + 1.7, 1.6], [hunde, 1.6], [hunde + .2, 0]]))
    OPC = [[sube0 + .8, 0], [sube0 + 1.8, 1], [hunde - .3, 1], [hunde + .5, 0]]
    c.append(dict(tipo="cielo_mc", dir=[-50, 14, 35], solTam=60, nubesY=26, nubesTam=700, pixel=7.3, viento=.0015, op=OPC))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#3b4f86", abajo="#f0a36a", op=OPC),
                  niebla=dict(color="#c99a7c", densidad=[[sube0, 0], [sube0 + 1.2, .005], [hunde, .005], [hunde + .8, 0]])))
    cam = [T.alto(T.t0, *ZC, 88, 56, 4),
           T.alto(T.t0 + sube0, *ZC, 66, 46, 2),
           T.cam(t_sho, kx, kz, y + 2, 12, 12, 15),
           T.cam(t_hid + .2, kx, kz, y + 2.2, 6, 6, 25),
           T.cam(t_min, 64, 60, y + 2, 26, 30, 0),
           T.cam(t_sta + .3, px, pz, y + 4, 10, 6, -10),
           T.cam(t_fan, px, pz + 4, y + 2.5, 12, 14, 10),
           T.cam(w("oficial_2", "games"), px, pz, y + 4.5, 6, -6, 6),
           T.cam(t_rem, px, pz, y + 4, 8.5, 4, -16),
           T.cam(t_sur, px, pz, y + 5.5, 4.5, 0, 0),
           T.cam(t_ski + .2, px, pz, y + 4, 9, 10, 20),
           T.cam(t_out + .3, 64, 60, y + 2, 20, 26, 8),
           T.alto(T.t0 + hunde + .4, *ZC, 62, 48, 2),
           T.alto(T.t1, *ZC, 86, 56, -2)]
    DOF = [[0, 16], [sube0, 8], [sube0 + 1.4, 4], [L(t_sho), 3], [hunde, 3], [hunde + .5, 7], [L(T.t1), 15]]
    T.escribe(c, cam, sol=[-50, 14, 35], fondo="#2b2a26", ambientacion=dict(sol=1.15, relleno=.55), desenfoque=DOF,
              focoRango=.16, nearAuto=True,
              estrella=["«MINECON 2011… a Herobrine STATUE» → la plaza y el pedestal brotan y la estatua se arma encima → principio 1",
                        "«HIDING behind» → se asoma tras la columna del escenario y se esfuma → principio 4",
                        "«his SKIN in their first skin pack… took it OUT» → vuelve al pedestal y lo vuelven a quitar → principio 4"],
              anclas=dict(estatua=[*T.uv(px, pz), T.yw(y + 7)], asoma=[*T.uv(kx + .5, kz - .9), T.yw(y + 3)]))


# ================================================================================================== T8 · cierre (412,0 → 438,75)
def T8():
    T = Toma("T8")
    L = T.L
    NI = MU.Niebla
    sube0 = L(w("cierre_2", "maybe"))
    hunde = L(w("cierre_4", "walking", fin=True) + .5)
    ZC = T.ZJ["zona"]["centro"]
    PX, PZ = NI.PELADA
    SX0, SZ0, SX1, SZ1 = 78.5, 90.5, 70.5, 98.5           # Steve se va hacia el suroeste, de espaldas a la arboleda (claro)
    sy = T.suelo(78, 90)
    t_pix = w("cierre_2", "pixels")
    t_pai = w("cierre_2", "painting")
    t_rem = w("cierre_2", "removing")
    t_lv = w("cierre_4", "leaves")
    t_walk = w("cierre_4", "keep")
    HX, HZ = PX - 5.5, PZ + 12.5                          # en el claro, al pie de la arboleda
    hy = T.suelo(PX - 6, PZ + 12)
    c = [dict(tipo="mapa", textura=f"{R}/voxel/T8_mapa.jpg", segs=8, relieve=0, falda=False),
         dict(tipo="voxel", datos=f"{R}/voxel/T8.json", id="zona", hondo=14, sube0=sube0, hunde=hunde, hundeK=.35,
              estrella="«a grove of trees with NO LEAVES» → la arboleda se pela delante de ti → principio 2",
              _horneados=[[L(t_lv) - .2, "la arboleda pierde las hojas"]])]
    # el resumen: «two white PIXELS» · «a PAINTING» · «Mojang has been REMOVING him»
    c.append(dict(tipo="destellos_mc", puntos=[
        dict(en=[HX, hy + 1.7, HZ], par=True, sep=.25, tam=1.5, halo=3, parpadeo=6, fijo=L(t_pix) + .3,
             op=[[L(w("cierre_2", "two")) - .1, 0], [L(w("cierre_2", "two")), 1], [L(t_pai) - .3, 1], [L(t_pai), 0]])]))
    c.append(dict(tipo="cuadro_mc", en=[HX, hy, HZ], cara=0, aparece=L(t_pai) - .1,
                  op=[[L(t_pai) - .15, 0], [L(t_pai) - .1, 1], [L(t_rem) - .5, 1], [L(t_rem) - .3, 0]], ojos=1))
    c.append(dict(tipo="ente_mc", modelo="herobrine", x=HX, z=HZ, rumbo=0, t0=L(t_rem) - .5,
                  materializa=[L(t_rem) - .5, L(t_rem) - .2], disuelve=[L(w("cierre_2", "years")), L(w("cierre_2", "years")) + .3],
                  ojos=1.2))
    # «just KEEP WALKING»: Steve se da la vuelta y se va; al fondo, entre los troncos pelados, dos puntos blancos
    c.append(dict(tipo="ente_mc", modelo="steve", rumbo=0, t0=L(w("cierre_4", "next")) - .3,
                  materializa=[L(w("cierre_4", "next")) - .3, L(w("cierre_4", "next")) + .2],
                  camina=[[L(t_walk) - .2, SX0, SZ0], [hunde + 1, SX1, SZ1]], giraDesde=L(t_walk) - .6, t1=hunde + .3,
                  estrella="«just KEEP WALKING» → tu Steve da media vuelta y se va de la arboleda → principio 3"))
    c.append(dict(tipo="destellos_mc", puntos=[
        dict(en=[PX + 2.5, T.suelo(PX + 2, PZ) + 1.7, PZ + .5], par=True, sep=.25, tam=1.3, halo=2.5,
             op=[[L(w("cierre_4", "walking")) - .1, 0], [L(w("cierre_4", "walking")), 1], [hunde - .1, 1], [hunde + .1, 0]])]))
    G = [poof(T, HX, hy, HZ, w("cierre_2", "years") + .05, semilla=180),
         dict(clase="hoja", area=[PX - 12, PZ - 12, PX + 12, PZ + 12, 0], desde=6, altoR=3, t0=L(t_lv) - .2, t1=hunde, n=220,
              semilla=181),
         dict(clase="luciernaga", area=[66, 66, 92, 92, 0], desde=.5, altoR=2.5, t0=sube0 + 2, t1=hunde, n=60, semilla=182)]
    c.append(dict(tipo="particulas_mc", grupos=G))
    OPC = [[sube0 + .8, 0], [sube0 + 1.8, 1], [hunde - .3, 1], [hunde + .5, 0]]
    c.append(dict(tipo="cielo_mc", dir=[60, 6, 20], solTam=70, nubesY=26, nubesTam=700, pixel=7.3, viento=.0012, op=OPC))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#3b3f66", abajo="#f0a060", op=OPC),
                  niebla=dict(color="#c49a7c", densidad=[[sube0, 0], [sube0 + 1.2, .008], [L(t_lv), .008], [L(t_lv) + 1, .014],
                                                         [hunde, .014], [hunde + .8, 0]])))
    cam = [T.alto(T.t0, *ZC, 88, 56, -3),
           T.alto(T.t0 + sube0, *ZC, 70, 50, -2),
           T.cam(t_pix, HX, HZ, hy + 1.6, 7, 7, -6),
           T.cam(t_pai + .3, HX, HZ, hy + 1.2, 6, 8, 4),
           T.cam(t_rem + .2, HX, HZ, hy + 1.4, 8, 10, -2),
           T.cam(w("cierre_3", "subscribe"), PX, PZ, 15, 34, 32, -14),
           T.cam(w("cierre_3", "strangest"), PX, PZ, 15, 30, 26, 8),
           T.cam(w("cierre_4", "next"), SX0, SZ0 - 3, sy + 1.5, 12, 12, -4),
           T.cam(t_lv + .4, PX, PZ + 2, 16, 18, 12, 0),
           T.cam(t_walk, SX0, SZ0, sy + 1.5, 9, 9, 6),
           T.cam(w("cierre_4", "walking", fin=True), (SX0 + SX1) / 2, (SZ0 + SZ1) / 2, sy + 1.5, 12, 10, 10),
           T.alto(T.t0 + hunde + .4, *ZC, 62, 48, 2),
           T.alto(T.t1, *ZC, 90, 58, -2)]
    DOF = [[0, 16], [sube0, 8], [sube0 + 1.4, 4], [L(t_pix), 3], [hunde, 3], [hunde + .5, 7], [L(T.t1), 15]]
    T.escribe(c, cam, sol=[60, 6, 20], fondo="#2b2a26", ambientacion=dict(sol=1.0, relleno=.55), desenfoque=DOF,
              focoRango=.16, nearAuto=True,
              estrella=["«a grove of trees with NO LEAVES» → la arboleda se pela delante de ti → principio 2",
                        "«just KEEP WALKING» → tu Steve da media vuelta y se va de la arboleda → principio 3"],
              anclas=dict(arboleda=[*T.uv(PX, PZ), T.yw(20)], steve=[*T.uv(SX0, SZ0), T.yw(sy + 2.3)]))


# lo que la capa 2D (montaje2d.py) mete encima de cada toma, en segundos del VIDEO: chequeo.py lo cuenta como «entra»
EV2D = {
    "T1": [[w("intro_1", "white"), "la cara 8×8 de la piel: los píxeles de los ojos se vuelven blancos"],
           [w("intro_4", "herobrine"), "título HEROBRINE con letra del juego"],
           [w("intro_4", "forum"), "aviso: 1 FORUM POST · 2010"]],
    "T2": [[w("ojos_2", "story"), "toast 4chan -> forum"], [w("ojos_2", "thirteen") - .3, "la rocola con el disco 13"],
           [w("ojos_2", "listens"), "Now Playing: C418 - 13"], [w("ojos_2", "watching"), "otro par de ojos en la galería"],
           [w("ojos_3", "day"), "fecha con letra del juego: AUG 1, 2010"],
           [w("ojos_5", "rendering"), "etiqueta: RENDERING BUG"],
           [w("ojos_3", "talking"), "foro oficial: hilo «white eyes» con fecha 1-ago-2010"],
           [w("ojos_3", "cave"), "subtítulo del juego: Cave noises"],
           [w("ojos_4", "white"), "nombre WHITE EYES con letra del juego"],
           [w("ojos_4", "she"), "etiqueta: «she»"]],
    "T3": [[w("relato_2", "posted"), "aviso: AUG 31, 2010 · el relato"],
           [w("relato_2", "name"), "nombre «Player» sobre Steve; sobre él, nada"],
           [w("relato_7", "threads"), "hilos del foro que se borran"],
           [w("relato_7", "private"), "mensaje privado (sobre cerrado)"],
           [w("relato_7", "herobrine"), "remitente: Herobrine"],
           [w("relato_7", "stop"), "STOP. con letra del juego"]],
    "T4": [[w("stream_3", "deleted"), "hilo del foro tachado: HOAX"],
           [w("stream_6", "paintings"), "0 PAINTINGS"], [w("stream_6", "door"), "toast puertas: wood + iron"],
           [w("stream_4", "secret"), "aviso: THE SECRET"],
           [w("stream_5", "retextured"), "la textura del cuadro del juego: la figura de ojos blancos se pinta encima"],
           [w("stream_7", "didn't"), "«didn't tell anyone · ~1 year»"]],
    # T5: el changelog de cada versión (letra del juego) + el contador de remociones que sube con cada «poof»
    "T5": [[w("removido_0", "may"), "fecha: MAY 31, 2011"], [w("removido_0", "beta"), "changelog Beta 1.6.6"],
           [w("removido_0", "removed"), "línea «Removed Herobrine» + contador 1"],
           [w("removido_1", "1.7"), "Beta 1.7 · contador 2"], [w("removido_1", "1.8"), "Beta 1.8 · 3"],
           [w("removido_1", "1.0"), "1.0 · 4"], [w("removido_2", "composer"), "toast C418: SFX borrados"], [w("removido_2", "deleted"), "sello DELETED"], [w("removido_3", "suggested"), "toast Name Tag"],
           [w("removido_3", "griddlebraf"), "GRIDDLEBRAF"], [w("removido_4", "pre-release"), "1.2.5 pre-release · Mar 2012"],
           [w("removido_4", "lord"), "«Lord Herobrine»"], [w("removido_5", "xbox"), "Xbox 360 Edition"],
           [w("removido_5", "scrolls"), "Scrolls"], [w("removido_6", "april"), "changelog April Fools"],
           [w("removido_6", "digitalized"), "«Digitalized Herobrine»"], [w("removido_6", "removed"), "«Removed Herobrine» (mismo changelog)"],
           [w("removido_7", "1.16.2"), "1.16.2 … reloj de 3 años"],
           [w("removido_7", "three"), "los años pasan: 2021 · 2022 · 2023"],
           [w("removido_7", "trails"), "1.20 Trails & Tales"], [w("removido_8", "thirty-three"), "contador 33"],
           [w("removido_8", "2026"), "2026"], [w("removido_9", "developer"), "cita del desarrollador de Mojang"]],
    "T6": [[w("mods_1", "december"), "fecha DEC 10, 2010"], [w("mods_1", "called"), "toast Mod: I Love You"], [w("mods_2", "gold"), "receta del altar"],
           [w("mods_4", "diamonds"), "DIAMONDS"]],
    "T7": [[w("hallado_2", "screenshot"), "la captura de 2010 junto al mapa"],
           [w("hallado_2", "seed"), "semilla 478868574082066804 con letra del juego"],
           [w("hallado_3", "alpha"), "Alpha 1.0.16_02"], [w("hallado_4", "fix"), "changelog del launcher 2021"]],
    "T9": [[w("hallado_5", "published"), "toast Copeland's world"]],
    "T10": [[w("oficial_0", "exist"), "DOESN'T EXIST."], [w("oficial_1", "appeared"), "arte oficial real: Wedding Weekend"],
            [w("oficial_1", "official"), "toast arte oficial"], [w("oficial_2", "minecon"), "MINECON 2011 · LAS VEGAS"], [w("oficial_2", "fable"), "«How many Fable games are there?»"],
            [w("oficial_3", "tip"), "consejo de carga de consola"]],
    "T8": [[w("cierre_2", "forum"), "aviso: 1 FORUM POST"], [w("cierre_2", "fifteen"), "contador: 15 años"],
           [w("cierre_3", "subscribe"), "botón SUBSCRIBE con letra del juego"],
           [w("cierre_3", "comments"), "pregunta para los comentarios"]],
}

TODAS = {"T1": T1, "T2": T2, "T3": T3, "T4": T4, "T5": T5, "T6": T6, "T7": T7, "T8": T8, "T9": T9, "T10": T10}

if __name__ == "__main__":
    for n in sys.argv[1:] or list(TODAS):
        TODAS[n]()
    lista = {n: list(TD.TOMAS[n]) for n in TD.TOMAS if os.path.exists(os.path.join(AQUI, "tomas", n + ".json"))}
    json.dump(lista, open(os.path.join(AQUI, "tomas", "_lista.json"), "w", encoding="utf-8"), indent=1)
    json.dump(dict(_tiempos="global", **{k: v for k, v in EV2D.items() if k in lista}),
              open(os.path.join(AQUI, "tomas", "_eventos2d.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
