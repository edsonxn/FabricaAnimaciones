# -*- coding: utf-8 -*-
"""mc_pack_seed · las tomas Atlas VOXEL (docs/estilo_atlas3d.md §11 y §11.5; receta _ref_forsaken §8.16). Gavilán, 23-dic-2026.
  python -X utf8 videos/mc_pack_seed/atlas/tomas.py [T1 …]   → atlas/tomas/<T>.json
La cámara y las capas se escriben en coordenadas REALES del mundo (x este, y altura, z sur) y el MARCO de cada mundo las pasa
al mapa; tiempos amarrados a palabras (tiempos.w)."""
import json, math, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from tiempos import w, f, PROVISIONAL  # noqa: E402
import tomas_def as TD  # noqa: E402
import mundos as MU  # noqa: E402
sys.path.insert(0, os.path.join(MU.RAIZ, "nucleo", "atlas3d", "minecraft"))
import aire as AIRE  # noqa: E402

R = "/videos/mc_pack_seed/atlas"
R0 = R
PRUEBA_FOTO = "--foto" in sys.argv
SEED = R + "/capas_seed.js"
Q = json.load(open(os.path.join(AQUI, "cam_pack.json"), encoding="utf-8"))
OJO = (49.16, Q["y"], .72)                                        # la cámara de pack.png (ajuste_pack.py): mira al este
YAW, PITCH, FOV = math.degrees(Q["yaw"]), math.degrees(Q["pitch"]), Q["fov"]
GIRO0, INCL0 = -YAW, -PITCH                                       # en el marco girado: 23,06° y −7,55°


class Toma:
    def __init__(self, n, mundo=None, marco=None, b=None):
        self.n, self.m = n, marco
        self.t0, self.t1 = TD.TOMAS[n]
        if mundo == "-":                                           # toma sin voxel (solo islas): papel de 128
            self.b, self.MP, self.m = 100 * 25 / 4096, dict(u0=448 / 4096, v0=448 / 4096), marco
            if b:                                                  # tamaño de bloque a mano, centrado: 160 bloques de lado con b = .5
                self.b, self.MP = b, dict(u0=.5 - 80 * b / 100, v0=.5 - 80 * b / 100)
            self.marcoMC = dict(b=self.b, O=[(self.MP["u0"] - .5) * 100, .002, (self.MP["v0"] - .5) * 100])
            return
        self.ZJ = json.load(open(os.path.join(AQUI, "voxel", (mundo or n) + ".json"), encoding="utf-8"))
        self.MP, self.A, self.N = self.ZJ["mapa"], self.ZJ["alturas"], self.ZJ["n"]
        self.b = self.MP["bloque"]
        if marco is None:
            k = self.ZJ["marco"]
            self.m = MU.Marco(k["x0"], k["z0"], k["n"], k["girado"], k["base"])

    def L(self, t):
        return round(t - self.t0, 3)

    def p(self, x, y, z):                                         # real → punto del mapa (bloques)
        return [round(q, 3) for q in self.m.pto(x, y, z)]

    def sobre(self, x, z, dy=0):                                  # punto del mapa sobre el suelo real de (x, z)
        a, y, c = self.m.pto(x, 0, z)
        return [round(a, 3), self.A[int(c) * self.N + int(a)] + dy, round(c, 3)]

    def camP(self, t, q, dist, incl, giro=0, fov=35):             # q = punto del MAPA en bloques
        d = dict(t=self.L(t), u=round(self.MP["u0"] + q[0] * self.b / 100, 5), v=round(self.MP["v0"] + q[2] * self.b / 100, 5),
                 y=round(.002 + q[1] * self.b, 4), dist=round(dist * self.b, 3), incl=incl, giro=giro, fov=fov)
        assert abs(giro) <= 35, d
        return d

    def cam(self, t, x, y, z, dist, incl, giro=0, fov=35):
        return self.camP(t, self.p(x, y, z), dist, incl, giro, fov)

    def camOjo(self, t, fov, dist=77, ojo=OJO, giro=GIRO0, incl=INCL0):   # la cámara clavada en `ojo` mirando con giro/incl
        a, y, c = self.m.pto(*ojo)
        ri, rg = math.radians(incl), math.radians(giro)
        q = [a - dist * math.cos(ri) * math.sin(rg), y - dist * math.sin(ri), c - dist * math.cos(ri) * math.cos(rg)]
        return self.camP(t, q, dist, incl, giro, fov)

    def escribe(self, capas, camara, hora="dia", vida=True, aire=None, **EX):
        EX.setdefault("dofSano", True); EX.setdefault("nearAuto", True); EX.setdefault("focoRango", .2)
        EX.setdefault("ambientacion", dict(sol=1.3))
        EX["modulos"] = [SEED]
        camara.sort(key=lambda q: q["t"])
        EX.update(ancho=1920, alto=1080, de=0, a=round(self.t1 - self.t0, 3), capas=capas, camara=camara)
        EX = AIRE.pon(EX, hora=hora, vida=vida, **(aire or {}))
        os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
        json.dump(EX, open(os.path.join(AQUI, "tomas", self.n + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(self.n, round(self.t1 - self.t0, 2), "s", len(EX["capas"]), "capas", len(camara), "llaves")


def mapa(id_):
    return dict(tipo="mapa", textura=f"{R}/voxel/{id_}_mapa.jpg", segs=8, relieve=0, falda=False)


def zona(id_, estrella, horneados, hondo=40, **k):
    return dict(tipo="voxel", datos=f"{R}/voxel/{id_}.json", id=k.pop("id", "zona"), hondo=hondo, estrella=estrella, _horneados=horneados, **k)


# ================================================================================================== T1 · GANCHO (intro_0-2)
def T1():
    T = Toma("T1"); L = T.L
    i0, i1, i2 = "intro_0", "intro_1", "intro_2"
    t_pic = w(i0, "picture") - .12
    t_wh, t_no, t_wat, t_pig = w(i2, "where"), w(i2, "nobody"), w(i0, "waterfall"), w(i0, "pig")
    hunde = L(t_no) - .5
    c = [mapa("T1"),
         zona("T1", "«A GRASSY HILL» → los píxeles del icono salen volando y detrás está la colina REAL de esa semilla, en el mismo encuadre → principio 1",
              [[L(t_pic), "la colina brota detrás del icono"], [L(t_wat) - .6, "cae la cascada"], [hunde, "el mundo se hunde en el papel en blanco"]],
              hondo=44, hunde=hunde, hundeK=.28, sube0=0),
         dict(tipo="icono_cubos", png="pa:misc/unknown_pack.png", ojo=T.p(*OJO), giro=round(GIRO0, 3), incl=round(INCL0, 3), dist=12,
              medio=round(math.tan(math.radians(FOV / 2)), 5), relieve=[[.25, 0], [1.5, .55], [2.3, .35], [t_pic, 1]], tv=L(t_pic), dur=1.35, t0=0,
              estrella="«you've seen this PICTURE» → el icono de 128 px, hecho de 16 384 cubos, se hincha y revienta hacia la cámara → principio 2")]
    # --- cerdo en la playa (en el mismo sitio en que sale en el icono: 95, −25)
    pg = T.sobre(95.5, -24.5)
    c.append(dict(tipo="ente_mc", modelo="cerdo", x=pg[0], z=pg[2], rumbo=38, t0=0, camina=[[L(t_pig) + .3, pg[0], pg[2]], [L(t_pig) + 1.8, pg[0] + .9, pg[2] + .25]],
                  mira=[L(t_pig) - .3, L(t_pig) + .8], t1=hunde + .2, ancla="cerdo", vuelve="el cerdo del icono: sale en la foto y la voz lo nombra"))
    # --- la lista de servidores: renglones del juego que se levantan sobre el agua; cada uno con el mismo icono
    t_sv, t_rp, t_cae = w(i1, "sat") - .1, w(i1, "resource") - .25, w(i2, "almost") + .1
    SA, SC = 118, 126                                              # agua abierta al sureste de la playa (mapa)
    serv = [("Minecraft Server", "A Minecraft Server", "0/20", 5), ("Survival with friends", "A Minecraft Server", "4/20", 5), ("Creative", "A Minecraft Server", "11/20", 4),
            ("Minecraft Server", "A Minecraft Server", "2/10", 3), ("SMP season 2", "A Minecraft Server", "7/20", 5), ("Minecraft Server", "A Minecraft Server", "0/20", 4)]
    for i, (a, b, g, pi) in enumerate(serv):
        c.append(dict(tipo="lista_servidores_mc", clase="servidor", titulo=a, sub=b, gente=g, ping=pi, en=[SA, 17 + i * 5.2, SC], ancho=36, giro=10, t0=(L(w(i1, "default")) - .15) if i == 0 else L(t_sv) + i * .2, t1=L(t_cae) + (5 - i) * .06,
                      **(dict(estrella="«it sat on every SERVER LIST» → los renglones de la lista de servidores se levantan sobre el mar, todos con el mismo icono → principio 1", ancla="lista")
                         if i == 0 else dict(vuelve="renglón de la misma lista"))))
    rp = [("Default", "The default look and feel", "of Minecraft"), ("My texture pack", "Made it in Paint", ""), ("New pack (2)", "Medieval, 16x", ""), ("Old textures", "The default look", "of Minecraft"), ("test", "do not use", ""),
          ("My texture pack FINAL", "Made it in Paint", "")]
    for i, (a, b, d) in enumerate(rp):
        c.append(dict(tipo="lista_paquetes_mc", clase="paquete", titulo=a, sub=b, sub2=d, en=[SA + 39, 17 + i * 5.2, SC + 1], ancho=36, giro=-12, t0=L(t_rp) + i * .13, t1=L(t_cae) + (5 - i) * .06 + .1,
                      canto="#3a2d1e", **(dict(estrella="«and every RESOURCE PACK» → la segunda lista, la de paquetes, brota al lado con la misma foto → principio 1", ancla="paquetes")
                                          if i == 0 else dict(vuelve="renglón de la misma lista"))))
    # --- «nobody on Earth knew WHERE it was»: el mundo se hunde, queda el mapa en blanco, la brújula gira loca
    c.append(dict(tipo="brujula_mc", en=[96, 40, 70], tam=46, t0=L(t_no) + .85, aguja=[[L(t_no), 0], [L(t_wh), 1.6], [L(T.t1), 5.2]], incl=-18, ancla="brujula",
                  estrella="«NOBODY on Earth knew where it was» → la brújula del juego gira sin encontrar nada sobre un mapa en blanco → principio 2"))
    c.append(AIRE.texto("WHERE?", en=[96, 2, 122], t0=L(t_wh) - .35, tam=3.4, bloque="gold_block", reparte=.55, cae=11,
                        estrella="«knew WHERE» → la pregunta cae escrita en bloques de oro sobre el papel → principio 1"))
    # --- espuma de la cascada
    pie = T.p(110.5, 68.3, -30.5)
    c.append(dict(tipo="particulas_mc", grupos=[dict(clase="humo", centro=pie, radio=1.1, alto=.6, t0=L(t_wat) + .2, dur=hunde - L(t_wat) - .5, n=46, vida=1.5, vel=.35, abre=.6, tam=.9, gris=.92, alfa=.45, semilla=3)]))
    # niebla del color del horizonte: tapa el borde del mundo a ras; se quita de noche y al subir al mapa
    ty = w(i1, "years")
    c.append(dict(tipo="ambiente", niebla=dict(color="#b4cff8", color2="#a97d76", mezcla=[[0, 0], [L(ty) - .7, 0], [L(ty) - .1, 1]], densidad=[[0, .0045], [L(ty) + .05, .0045], [L(ty) + .4, 0], [L(T.t1), 0]])))
    casc = (114, 72.5, -30.5)
    cam = [T.camOjo(0, 47), T.camOjo(1.4, 41), T.camOjo(t_pic - .1, 36.5), T.camOjo(t_pic + .75, 37), T.camOjo(w(i0, "hill", fin=True), 38.5),
           T.cam(t_wat + .35, *casc, 30, -4, 20, 34), T.cam(w(i0, "waterfall", fin=True) + .15, *casc, 24, 2, 15, 34),
           T.cam(t_pig - .15, 95.5, 65.9, -24.5, 8.5, 9, 26, 33), T.cam(t_pig + .75, 95.6, 65.8, -24.8, 6.8, 7, 30, 33),
           T.camP(w(i1, "default") + .35, [SA + 1, 25, SC - 2], 50, 3, 18), T.camP(w(i1, "game"), [SA + 1, 23, SC - 1], 45, 4, 16), T.camP(t_sv + .2, [SA + 1, 21, SC], 40, 6, 14), T.camP(w(i1, "list"), [SA + 2, 32, SC], 62, 4, 8),
           T.camP(w(i1, "pack") + .1, [SA + 18.5, 31, SC], 85, 5, 7), T.camP(w(i1, "years", fin=True), [SA + 19, 31, SC - 6], 92, 10, 6),
           T.camP(t_no - .2, [92, 18, 92], 172, 40, -6), T.camP(t_no + 1.3, [96, 10, 96], 215, 50, 2),
           T.camP(t_wh + .35, [96, 20, 96], 190, 33, 5), T.camP(T.t1, [96, 22, 96], 178, 30, 7)]
    DOF = [[0, 0], [L(w(i0, "hill")), 0], [L(t_wat), 2.5], [L(t_pig), 5], [L(t_sv), 3], [L(T.t1), 3]]
    T.escribe(c, cam, hora=[[0, "dia"], [L(ty) - .7, "dia"], [L(ty) - .1, "dorada"], [L(ty) + .4, "noche"], [L(ty) + 1.0, "noche"], [L(ty) + 1.7, "dia"]],
              sol=[-62, 58, 46], desenfoque=DOF, aire=dict(nubesY=56))



# ================================================================================================== T2 · (intro_3-5)
def T2():
    T = Toma("T2"); L = T.L
    i3, i4, i5 = "intro_3", "intro_4", "intro_5"
    c = [dict(mapa("T2"), op=[[0, 1], [L(w(i4, "two")) - .3, 1], [L(w(i4, "two")) + .7, 0]]),
         zona("T2", "«To FIND it» → del mapa en blanco brota la primera isla: un mundo → principio 1", [[L(w(i4, "find")), "la isla brota"]], hondo=30, sube0=0)]
    # --- «Not the PLAYERS. Not even the people who MADE the game»
    P, t_p, t_h, t_v = [(50, 84), (58, 88), (66, 86), (74, 89), (82, 84)], w(i3, "players") - .3, w(i3, "people") + .1, w(i4, "find") - .75
    G = []
    for i, (x, z) in enumerate(P):
        c.append(dict(tipo="ente_mc", modelo="steve", x=x, z=z, y=0, rumbo=[-14, 8, -4, 12, 6][i], escala=2.4, t0=round(L(t_p) + i * .09, 3), aparece=round(L(t_p) + i * .09, 3), t1=L(t_v) + i * .04,
                      mira=[L(t_p) + .5, L(t_v)], **(dict(estrella="«Not the PLAYERS» → cinco jugadores aparecen sobre el mapa en blanco, sin saber → principio 1", ancla="jugadores") if i == 0 else {})))
        G += [dict(clase="humo", centro=[x, 3, z], radio=1.6, alto=4, t0=L(q) + i * .06, dur=.2, n=16, vida=.8, vel=1.4, tam=1.9, gris=.88, semilla=i + 3) for q in (t_p, t_v)]
    c.append(dict(tipo="logo_mc", png="gui/title/minecraft.png", recorte=[1024, 176], en=[66, 0, 62], ancho=76, giro=4, grosor=4, t0=L(w(i3, "made")) - .45, t1=L(t_v) + .1, cae=50, ancla="logo",
                  estrella="«the people who MADE the game» → el logotipo del propio juego cae detrás de ellos → principio 1"))
    c.append(dict(tipo="particulas_mc", grupos=G))
    # --- la rejilla de mundos
    PASO, t_g, t_uno = 54, w(i4, "strangers") - .1, w(i4, "worlds") + .75
    orden = [(-2, 0), (-2, -1), (-1, -2), (0, -2), (1, -2), (2, -1), (2, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1), (1, 0)]   # espiral hacia adentro: la caja siempre cabe
    fin = w(i5, "showed") - .05
    ts = [t_uno + (fin - t_uno) * (k / len(orden)) ** .8 for k in range(len(orden) + 1)]
    S2 = (2, -2)                                                   # la isla de la semilla del panorama
    c.append(dict(tipo="islas_mc", datos=f"{R}/voxel/islas.json", en=[64, 0, 64], paso=PASO, radio=30, cerca=5, altR=9, t0=L(t_g), vel=11, sinCentro=True, tipos=[2, 3, 4, 6, 7, 8, 9, 10, 11], semilla=3, oroK=.3,
                  fijas=[[S2[0], S2[1], 1, L(w(i5, "seed")) - .1]], descarta=[[a, b, round(L(ts[k]) + .1, 3)] for k, (a, b) in enumerate(orden)], caen=[[2, j, round(L(w(i5, "famous")) + .1 + .12 * j, 3)] for j in (-1, 0, 1, 2)] + [[i, j, round(L(w(i5, "famous")) + .5, 3)] for i in (1, 3) for j in (-1, 0, 1) if (i, j) != (1, 1)] + [[i, j, round(L(fin) + .1 + .07 * abs(i) + .1 * (j - 1), 3)] for i in (-1, 0, 1) for j in (1, 2)], ancla="islas",
                  puntos=[dict(t=round(L(t_g) + d / 11, 2), que=f"anillo {d} de mundos") for d in (5, 12, 20, 28)] + [dict(t=round(L(q), 2), que="mundo descartado") for q in ts[:-1]],
                  estrella="«two hundred eighty-one TRILLION worlds» → el mismo sitio en miles de semillas: islas distintas hasta el horizonte (terreno real de 10 semillas) → principio 2"))
    c.append(dict(tipo="caja_mc", tam=[46, 58, 46], grosor=1.1, saltos=[[round(L(ts[k]), 3), 64 + a * PASO, 24, 64 + b * PASO] for k, (a, b) in enumerate(orden)] + [[round(L(fin), 3), 64, 24, 64]],
                  color2=[round(L(fin) + .12, 3), "#ffd34d"], op=[[L(fin) + .7, 1], [L(fin) + 1.0, 0]], ancla="caja",
                  estrella="«ONE by ONE» → la caja de selección salta de mundo en mundo; cada descartado se apaga en gris → principio 2"))
    pico = T.p(121.5, 84, -33)
    c.append(dict(tipo="haz_mc", en=pico, alto=260, ancho=2.2, t0=L(w(i5, "showed")) + .15, op=[[L(w(i5, "seed")) + 1.5, 1], [L(w(i5, "place")), .5]], ancla="haz",
                  estrella="«The ANSWER showed up» → el faro del juego se enciende en la isla buena → principio 1"))
    X2, Z2 = 64 + S2[0] * PASO, 64 + S2[1] * PASO
    c.append(dict(tipo="haz_mc", en=[X2, 26, Z2], alto=260, ancho=2.2, color="#7fd4ff", t0=L(w(i5, "seed")), ancla="haz2", vuelve="el segundo faro: la otra semilla famosa que nombra la voz"))
    c.append(dict(tipo="casilla_semilla_mc", clase="semilla", en=[X2 - 2, 1, Z2 + 44], ancho=104, espesor=3, giro=0, t0=L(w(i5, "empty")) - .55, ancla="campo", canto="#1b1410",
                  estrella="«an EMPTY TEXT BOX» → la casilla de la semilla, vacía y con el cursor parpadeando, se levanta delante del mundo que escondía → principio 1"))
    c.append(dict(tipo="ambiente", niebla=dict(color="#b4cff8", densidad=[[0, 0], [L(w(i4, "two")), .0006], [L(T.t1), .0011]])))
    e = 100 * 3200 / 192 / 4096 / T.b                                # escala del papel de T1 → T2 (mismo encuadre en el empalme)
    ig = lambda t, x, y, z, d, i, g=0, fov=35: T.camP(t, [x, y, z], d, i, g, fov)  # noqa: E731
    cam = [ig(T.t0, 64, 22 * e, 64, 178 * e, 30, 7), ig(w(i3, "players") + .1, 66, 4, 84, 58, 14, 8), ig(w(i3, "people"), 66, 5, 80, 66, 11, 3), ig(w(i3, "game"), 66, 9, 72, 92, 12, -5),
           ig(w(i4, "find") + .3, 64, 14, 64, 118, 26, -8), ig(w(i4, "strangers"), 64, 14, 64, 128, 30, -10), ig(w(i4, "two"), 64, 8, 40, 260, 26, -6), ig(w(i4, "trillion"), 64, 0, -60, 560, 19, 4),
           ig(w(i4, "worlds"), 64, 0, -90, 640, 17, 8), ig(w(i4, "one"), 64, 12, 62, 285, 33, 8), ig(w(i5, "showed") - .2, 64, 18, 64, 222, 30, 2), ig(w(i5, "showed") + 1.0, 64, 24, 64, 92, 16, 22),
           ig(w(i5, "years") - .3, 64, 25, 64, 84, 13, -14), ig(w(i5, "famous") + .2, X2 - 20, 26, Z2 + 20, 170, 20, -4), ig(w(i5, "hiding"), X2, 24, Z2, 100, 13, 14),
           ig(w(i5, "looked"), X2, 22, Z2 + 10, 104, 9, 8), ig(w(i5, "empty") + .1, X2 - 2, 16, Z2 + 44, 116, 6, 2), ig(T.t1, X2 - 2, 15, Z2 + 44, 106, 5, -4)]
    T.escribe(c, cam, sol=[-62, 58, 46], desenfoque=[[0, 3], [L(w(i4, "two")), 1.5], [L(w(i4, "worlds")), 0], [L(w(i5, "showed")) + 1, 3.5], [L(T.t1), 3]], aire=dict(nubesY=75, nubesDe=[10, 30]), far=4000, vida=dict(sombraNube=.1))



# ================================================================================================== T4 · (dificil_2-3)
def T4():
    import random
    T = Toma("T4", "-"); L = T.L; d2, d3 = "dificil_2", "dificil_3"
    R = random.Random(8); PASO = 54
    esp = sorted(((i, j) for i in range(-26, 27) for j in range(-26, 27) if math.hypot(i, j) <= 26), key=lambda q: math.hypot(*q) + .3 * math.sin(3 * math.atan2(*q)))
    t_d, t_igual, t_solo = L(w(d2, "that")) - .1, L(w(d3, "build")) - .1, L(w(d3, "only")) - .1
    dobl = (L(w(d2, "worlds")) - t_d) / math.log2(len(esp))
    A, B2 = [], []
    ORO = {(-1, -1): L(w(d3, "two")), (1, -2): L(w(d3, "two")) + .35}
    for k, (i, j) in enumerate(esp):
        d = math.hypot(i, j); x, z = 64 + i * PASO, 64 + j * PASO; y = 0 if k == 0 else round((R.random() - .5) * 9, 2)
        cae = t_igual + d * .075; fina = d < 6.2
        A.append(dict(x=x, y=y, z=z, tipo=R.choice((2, 3, 4, 6, 7, 8, 9, 10, 11)) if k else 7, rot=R.randrange(4), t0=round(t_d + dobl * math.log2(k + 1), 3) if k else -5, fuera=round(cae, 3), fina=fina))
        B2.append(dict(x=x, y=y, z=z, tipo=1, rot=0, t0=round(cae + .22, 3), fina=fina, **(dict(oro=round(ORO[i, j], 3)) if (i, j) in ORO else dict(gris=round(t_solo + d * .03, 3)))))
    c = [dict(mapa("T2"), op=[[0, 0], [1, 0]]),
         dict(tipo="voxel", datos=f"{R0}/voxel/T2.json", id="zona", bloque=T.b, origen=T.marcoMC["O"], op=[[0, 0], [1, 0]], hondo=30, vuelve="invisible: solo da la escala a las partículas"),
         dict(tipo="islas_mc", datos=f"{R0}/voxel/islas.json", lista=A, t0=0, semilla=5, oroK=.3, vuelve="los mundos de T2, que la voz vuelve a contar; aquí se DUPLICAN de 1 a miles", puntos=[dict(t=round(t_d + dobl * k, 2), que=f"{2 ** k} mundos") for k in range(1, 12)], ancla="islas",
              estrella="«two to the FORTY-EIGHTH power» → de 1 isla salen 2, 4, 8, 16…: los mundos se DUPLICAN hasta el horizonte → principio 2"),
         dict(tipo="islas_mc", datos=f"{R0}/voxel/islas.json", lista=B2, t0=t_igual + .2, semilla=6, oroK=.3, vuelve="los mismos huecos: ahora todos con la MISMA isla",
              puntos=[dict(t=round(q, 3), que="isla dorada") for q in ORO.values()],
              estrella="«build the EXACT SAME old world» → todas caen y en su lugar brota la MISMA isla, idéntica, en cada hueco → principio 2"),
         dict(tipo="ambiente", niebla=dict(color="#b4cff8", densidad=[[0, .0011], [L(T.t1), .0011]]))]
    c.append(dict(tipo="particulas_mc", grupos=[dict(clase="brillo", centro=[64 + i * PASO, 14, 64 + j * PASO], radio=17, alto=30, t0=round(tt + q, 3), dur=.9, n=90, color=[1, .85, .35], tamK=5, semilla=int(q * 10) + i + 3)
                                               for (i, j), tt in ORO.items() for q in (0, .9, 1.8)]))
    g = lambda t, x, y, z, d, i, gi=0, fov=35: T.camP(t, [x, y, z], d, i, gi, fov)  # noqa: E731
    cam = [g(T.t0, 64, 14, 64, 96, 26, -22), g(w(d2, "leaves"), 64, 14, 64, 110, 28, -18), g(w(d2, "forty-eighth"), 64, 10, 44, 230, 34, -8), g(w(d2, "eighty-one"), 64, 0, 0, 470, 32, 6), g(w(d2, "worlds", fin=True), 64, 0, -70, 640, 27, 16),
           g(w(d3, "stranger"), 64, 0, -40, 560, 26, 22), g(w(d3, "different"), 64, 12, 40, 250, 27, 10), g(w(d3, "exact"), 64, 14, 40, 215, 29, 0), g(w(d3, "world"), 64, 14, 30, 230, 28, -12),
           g(w(d3, "two") + .5, 70, 12, -10, 215, 27, -16), g(T.t1, 64, 14, -14, 196, 26, -8)]
    T.escribe(c, cam, sol=[-62, 58, 46], desenfoque=[[0, 3], [L(w(d2, "forty-eighth")), 0], [L(w(d3, "exact")), 1.5], [L(T.t1), 2.5]], aire=dict(nubesY=170), far=4000, marcoMC=T.marcoMC, vida=False)


# ================================================================================================== T7 · (pack_2-4) la cámara a 75 bloques
def T7():
    T = Toma("T7"); L = T.L; p2, p3, p4 = "pack_2", "pack_3", "pack_4"
    ojo = T.p(*OJO); G0 = YAW + 90 - 180                             # norte arriba: mira al este (+x) y un poco al norte
    # convención del atlas: la cámara está en +(sin g, cos g) del objetivo; mirar hacia (cos yaw, sen yaw) → g = atan2(−cos, −sin)
    gi = math.degrees(math.atan2(-math.cos(math.radians(YAW)), -math.sin(math.radians(YAW))))
    t_m, t_fit, t_st, t_n, t_v = w(p2, "math") - .1, w(p2, "exact"), w(p3, "photographer") - .15, w(p3, "about") - .1, w(p4, "hill")
    c = [mapa("T7"),
         zona("T7", "«REBUILT the hill BLOCK BY BLOCK» → la colina se arma bloque a bloque sobre el mapa, de la playa a la cima → principio 1",
              [[L(w(p2, "rebuilt")), "la colina se arma por hiladas"], [L(w(p2, "math")), "los árboles"], [L(w(p4, "waterfall")), "cae la cascada"]], sube0=0),
         dict(tipo="cono_mc", png="pa:misc/unknown_pack.png", color="#ffe066", grosor=.5,
              ojo=[[L(t_m), ojo[0] + 9, ojo[1] + 5, ojo[2] - 26], [L(t_m) + .6, ojo[0] - 6, ojo[1] + 9, ojo[2] + 12], [L(t_m) + 1.15, ojo[0] + 5, ojo[1] - 1, ojo[2] - 7], [L(t_fit) + .35, *ojo]],
              giro=[[L(t_m), gi - 24], [L(t_m) + .6, gi + 15], [L(t_m) + 1.15, gi - 7], [L(t_fit) + .35, gi]], incl=[[L(t_m), 6], [L(t_m) + .6, -16], [L(t_fit) + .35, INCL0]],
              fov=[[L(t_m), 52], [L(t_m) + .7, 28], [L(t_fit) + .35, FOV]], dist=[[0, 62], [L(t_n), 62]], imgOp=[[0, .8], [L(t_fit) + .5, .8], [L(w(p3, "mid-august")), .45], [L(t_st), .12]], op=[[L(t_m) - .15, 0], [L(t_m) + .1, 1], [L(t_v) - .3, 1], [L(t_v) + .3, 0]], ancla="cono",
              estrella="«used MATH to fit the EXACT ANGLE of the camera» → el cono de visión con la foto al fondo prueba posturas hasta que encaja con la colina → principio 2", t0=round(L(t_m), 3))]
    st = T.p(49.16, 0, .72); sy = T.A[int(st[2]) * T.N + int(st[0])]
    c.append(dict(tipo="ente_mc", modelo="steve", x=st[0], z=st[2], rumbo=113, t0=round(L(t_st), 3), aparece=round(L(t_st), 3), escala=1.35, ancla="steve", vuelve="el jugador del juego: aquí es el fotógrafo del que habla la voz",
                  estrella="«where the PHOTOGRAPHER stood» → un jugador aparece en el islote, justo en la punta del cono → principio 1"))
    c.append(dict(tipo="particulas_mc", grupos=[dict(clase="humo", centro=[st[0], sy + 1, st[2]], radio=.8, alto=2, t0=L(t_st), dur=.2, n=20, vida=.9, vel=1, tam=1, gris=.9)]))
    # --- 75 bloques contados, de la colina a la cámara
    a, b = T.p(115.5, 0, -30.5), [st[0], 0, st[2]]; n = 74; t_a, t_b = L(t_n), L(w(p3, "away")) + .15
    pts = [[round(a[0] + (b[0] - a[0]) * k / n, 2), 17.4, round(a[2] + (b[2] - a[2]) * k / n, 2), round(t_a + (t_b - t_a) * k / n, 3)] for k in range(3, n - 1)]
    for q in pts:                                                    # sigue el terreno cerca de la colina
        q[1] = max(17.0, T.A[int(q[2]) * T.N + int(q[0])]) + .6
    c.append(dict(tipo="medida_mc", puntos=pts, bloque="gold_block", tam=.8, brillo=.25, t0=t_a, ancla="hilera", estrella="«about SEVENTY-FIVE blocks away» → una fila de bloques de oro mide la distancia, de la colina a la cámara → principio 1"))
    c.append(dict(tipo="ambiente", niebla=dict(color="#b4cff8", densidad=[[0, 0], [L(p_ := t_st) - 1, .0005], [p_ - T.t0 + .6, .006], [L(t_n) + .4, .002], [L(T.t1), .004]])))
    bo = T.p(115.5, 76.5, -30.5)
    c.append(dict(tipo="caja_mc", tam=[2.4, 2.4, 2.4], grosor=.22, color="#ffd34d", saltos=[[round(L(w(p4, "waterfall")) - .35, 3), bo[0], bo[1], bo[2]]], op=[[L(T.t1), 1]], ancla="boca", vuelve="la caja de selección del juego: aquí marca UN bloque, la boca de la cascada (116, −31)"))
    c.append(dict(tipo="particulas_mc", grupos=[dict(clase="humo", centro=T.p(110.5, 68.3, -30.5), radio=1.1, alto=.6, t0=L(w(p4, "waterfall")) + .4, dur=4, n=40, vida=1.5, vel=.35, abre=.6, tam=.9, gris=.92, alfa=.45, semilla=3)]))
    q = T.cam
    cam = [q(T.t0, 90, 56, -14, 215, 62, 0), q(w(p2, "rebuilt"), 104, 62, -24, 120, 38, -12), q(w(p2, "block", n=2), 106, 72, -26, 96, 27, -20), q(t_m + .3, 86, 70, -14, 132, 40, -14), q(t_fit + .3, 84, 70, -14, 128, 36, -6),
           q(w(p3, "mid-august"), 82, 68, -12, 136, 44, 2), q(t_st - .1, 54, 66, -1, 40, 24, -26), q(t_st + 1.0, 51, 66, 0, 22, 14, -32), q(w(p3, "hill"), 100, 74, -24, 66, 24, -10),
           q(t_n + .4, 100, 70, -22, 74, 40, 0), q(w(p3, "away"), 70, 64, -8, 84, 52, 4), q(w(p3, "zero"), 55, 64, -2, 62, 50, -4), q(w(p4, "hill") + .2, 92, 70, -20, 100, 40, -10), q(w(p4, "waterfall"), 112, 76.5, -30.5, 50, 16, -24), q(w(p4, "sixteen"), 112, 77.5, -30.5, 52, 14, -18), q(T.t1, 108, 73, -27, 92, 28, -8)]
    T.escribe(c, cam, sol=[-62, 58, 46], desenfoque=[[0, 6], [1.5, 3], [L(t_st), 4], [L(w(p3, "hill")), 3], [L(T.t1), 4]], aire=dict(nubesY=52),
              anclas=dict(foto=[*[round(v, 5) for v in (T.MP["u0"] + st[0] * T.b / 100, T.MP["v0"] + st[2] * T.b / 100)], round((sy + 3) * T.b, 3)]))



# ================================================================================================== T8 · (pack_5-7) el dungeon que no era
def T8():
    import numpy as np
    import random
    T = Toma("T8"); L = T.L; p5, p6, p7 = "pack_5", "pack_6", "pack_7"
    X, Z = TD.FOSO; t_sube, t_bug, t_baja = w(p6, "hidden") - .25, w(p6, "bug"), w(p6, "own") - .1
    c = [mapa("T8"),
         zona("T8", "«a hidden DUNGEON underground» → debajo del cerro había un foso con la mazmorra del juego, generador incluido → principio 1",
              [[L(w(p7, "under")), "el agua se retira del fondo"]], sube0=0, popAdelanto=0),
         dict(tipo="voxel", datos=f"{R}/voxel/T8tapa.json", id="tapa", hondo=40, sube0=0,
              mueve=dict(y=[[0, 0], [L(t_sube), 0], [L(t_sube) + 1.0, 46], [L(t_baja), 47], [L(t_baja) + .55, 0]], x=[[L(t_sube), 0], [L(t_sube) + 1.1, 34], [L(t_baja), 34], [L(t_baja) + .5, 0]]),
              _horneados=[[L(t_sube), "el cerro se levanta como tapa"], [L(t_baja) + .5, "la tapa cae"]],
              estrella="«a hidden dungeon UNDERGROUND» → el cerro entero se levanta como una tapa y, cuando resulta ser un bug, vuelve a caer → principio 2")]
    PT = np.load(os.path.join(MU.SAL, "_pack.npy"))                  # el suelo de verdad (T.sobre daría el fondo del foso)
    # primera búsqueda: cascada y árboles, marcados uno a uno; «NOTHING» = rojo
    marcas = [(w(p5, "waterfall") - .1, (113.5, 73, -30.5))] + [(w(p5, "trees") - .2 + i * .3, (x + .5, int(np.nonzero(PT[x, z + 128])[0][-1]) + h - .5, z + .5)) for i, (x, z, h) in enumerate([MU.ARBOLES["cima2"], MU.ARBOLES["cima1"], MU.ARBOLES["inf1"]])]
    c.append(dict(tipo="caja_mc", tam=[7, 9, 7], grosor=.35, saltos=[[round(L(a), 3), *T.p(*q)] for a, q in marcas], puntos=[dict(t=round(L(a), 3), que="marca") for a, q in marcas], color="#ffffff", color2=[L(w(p5, "nothing")) - .05, "#ff3b30"], op=[[L(w(p5, "nothing")) + .7, 1], [L(w(p5, "nothing")) + 1.1, 0]], ancla="caja",
                  estrella="«built from the WATERFALL and the TREES» → la caja de selección marca la cascada y tres árboles, y se pone roja en «nothing» → principio 1"))
    gen = T.p(X + .5, T.m.base + 9.6, Z + .5)
    c.append(dict(tipo="particulas_mc", grupos=[dict(clase="llama", fuentes=[[gen[0] + a, gen[1] + b, gen[2] + d] for a, b, d in ((-.3, 0, .2), (.3, .2, -.2), (0, .5, 0), (.2, -.3, .4))], t0=L(t_sube) + .3, t1=L(t_baja), cada=.12),
                                                dict(clase="humo", centro=[gen[0], gen[1] + 18, gen[2]], radio=15, alto=5, t0=L(t_sube), dur=.35, n=26, vida=.8, vel=2.2, tam=1.5, gris=.3, semilla=4),
                                                dict(clase="humo", centro=[gen[0], gen[1] + 20, gen[2]], radio=17, alto=3, t0=L(t_baja) + .5, dur=.25, n=90, vida=1, vel=3, tam=2.2, gris=.5, semilla=8)]))
    # «the numbers SCRAMBLED»: los dados del generador, cubos de 6 colores que saltan fuera de la mazmorra
    RR = random.Random(3)
    for k, bl in enumerate(("lime_wool", "light_blue_wool", "magenta_wool")):
        c.append(dict(tipo="revuelto_mc", revuelto=True, bloque=bl, tam=1.1, cae=-9, t0=L(w(p6, "scrambled")) - .1, t1=L(t_baja) - .25, puntos=[[round(gen[0] + RR.uniform(-9, 9), 2), round(gen[1] + RR.uniform(6, 20), 2), round(gen[2] + RR.uniform(-9, 9), 2), round(L(w(p6, "scrambled")) - .1 + RR.random() * .7, 3)] for _ in range(16)],
                      **(dict(estrella="«it had SCRAMBLED the random numbers» → bloques de colores saltan revueltos de la mazmorra → principio 2", ancla="dados") if k == 0 else dict(vuelve="otro color del mismo revoltijo"))))
    # la playa y el fondo: los bloques REALES del fondo saltan según su clase
    P = np.load(os.path.join(MU.SAL, "_pack.npy")); S = {12: [], 3: []}
    t_s, t_d = L(w(p7, "sand")) - .1, L(w(p7, "dirt")) - .1
    for x in range(88, 105):
        for z in range(-18, -3):
            col = P[x, z + 128]; y = int(np.nonzero((col != 0) & (col != 9))[0][-1])
            if int(col[y]) in S and y < 63:
                S[int(col[y])].append((x, y, z))
    for idb, tt, dy, bl in ((12, t_s, 5.4, "sand"), (3, t_d, 2.6, "dirt")):
        pts = [[*[round(v, 2) for v in T.p(x + .5, y + .5 + dy + (62 - y), z + .5)], round(tt + abs(x - 96) * .03 + abs(z + 11) * .02, 3)] for x, y, z in S[idb]]
        c.append(dict(tipo="lecho_mc", bloque=bl, pa=bl == "sand", tam=.86, cae=-7, t0=round(tt, 3), t1=L(w(p7, "under")) - .55, puntos=pts, ancla=bl,
                      **(dict(estrella="«the way SAND and DIRT mix» → los bloques de arena y de tierra que hay DE VERDAD en ese fondo saltan, cada clase a su nivel: se ve la mezcla → principio 2") if idb == 12 else dict(vuelve="la otra mitad de la misma mezcla"))))
    print("   T8 fondo:", {k: len(v) for k, v in S.items()})
    c.append(dict(tipo="ambiente", niebla=dict(color="#b4cff8", densidad=[[0, .003], [L(T.t1), .003]])))
    q = T.cam
    cam = [q(T.t0, 114, 72, -32, 62, 20, 24), q(w(p5, "waterfall"), 115, 78.5, -33, 60, 16, 20), q(w(p5, "nothing"), 116, 77, -36, 64, 22, 8),
           q(w(p6, "blamed"), 126, 72, -32, 92, 38, 2), q(t_sube + .9, X, 64, Z, 74, 55, -6), q(w(p6, "underground"), X, 60, Z, 38, 58, -10), q(w(p6, "scrambled"), X, 63, Z, 48, 54, -18), q(t_bug, X, 64, Z, 64, 50, -14),
           q(t_baja + .5, 126, 70, -30, 104, 36, 0), q(w(p7, "switched"), 108, 66, -20, 74, 34, 14), q(w(p7, "way"), 97, 64, -12, 48, 36, 20), q(w(p7, "mix"), 97, 65, -12, 36, 30, 12),
           q(w(p7, "beach"), 98, 64, -14, 42, 34, 2), q(w(p7, "water"), 96, 61, -11, 27, 36, -8), q(T.t1, 96, 61, -11, 25, 33, -14)]
    T.escribe(c, cam, sol=[-62, 58, 46], desenfoque=[[0, 4], [L(t_sube), 2.5], [L(T.t1), 4]], aire=dict(nubesY=46))


# ================================================================================================== T9 · (pack_11-14) la alarma y el cerdo
def T9():
    T = Toma("T9", "T1"); L = T.L; a1, a2, a3, a4 = "pack_11", "pack_12", "pack_13", "pack_14"
    al, vivo, pig = w(a2, "alarm") - .1, w(a4, "real") - .3, w(a4, "pig")
    c = [mapa("T1"),
         zona("T1", "«THREE DAYS, nothing matched» → tres días y tres noches pasan sobre la colina que nadie encuentra → principio 2", [], sube0=-100, popAdelanto=1e6, desfase=-200)]
    top = T.p(115.5, 77, -30.5)
    ce = T.sobre(118, -31)
    c.append(dict(tipo="onda_mc", centro=[int(ce[0]), int(ce[2])], pulsos=[round(L(al) + k * .62, 3) for k in range(8)], vel=46, hasta=70, bloque="redstone_block", t0=L(al), puntos=[dict(t=round(L(al) + k * .62, 3), que="otro anillo") for k in range(8)], ancla="alarma",
                  estrella="«the ALARM went off» → anillos de bloques de redstone encendidos recorren la colina de noche, como sirena → principio 1"))
    fu = [dict(clase="chispa", centro=[top[0] + dx, top[1] + 12 + dy * .6, top[2] + dz], t0=round(L(vivo) + k * .28, 3), n=130, vel=13, tamK=4.6, semilla=k) for k, (dx, dy, dz) in enumerate([(-14, 4, 0), (12, 9, -6), (0, 15, 4), (-24, 10, -10), (22, 3, 2)])]
    c.append(dict(tipo="particulas_mc", grupos=fu))
    # el cerdo del icono se deshace; luego otros cerdos salen en sitios distintos cada vez, con el mismo cerro
    P = T.sobre(95.5, -24.5)
    c.append(dict(tipo="ente_mc", modelo="cerdo", x=P[0], z=P[2], rumbo=34, t0=0, mira=[L(w(a4, "recreated")), L(pig) + .2], disuelve=[L(pig) + .25, L(pig) + 1.15], vuelve="el cerdo del icono (T1), que la voz vuelve a nombrar", t1=L(pig) + 1.2, ancla="cerdo",
                  estrella="«the PIG» → el cerdo del icono se deshace píxel por píxel → principio 2"))
    c.append(dict(tipo="particulas_mc", grupos=[dict(clase="brillo", centro=[P[0], P[1] + .2, P[2]], radio=.9, alto=1.2, t0=L(pig) + .3, dur=.9, n=70, color=[1, .6, .7], tamK=1.2)]))
    lug = [[(98.5, -22.5), (96.5, -28.5)], [(101.5, -27.5), (91.5, -27.5), (97.5, -20.5)], [(94.5, -31.5), (103.5, -24.5)]]
    t0 = w(a4, "version") - .1; dt = (T.t1 - .1 - t0) / 3
    for k, g in enumerate(lug):
        for j, (x, z) in enumerate(g):
            if (x, z) and T.sobre(x, z)[1] <= 15.5:
                x, z = x + 3, z
            s = T.sobre(x, z)
            c.append(dict(tipo="ente_mc", modelo="cerdo", x=s[0], z=s[2], rumbo=[34, -38, 62][(k + j) % 3], t0=round(L(t0 + k * dt) + j * .08, 3), aparece=round(L(t0 + k * dt) + j * .08, 3), t1=round(L(t0 + (k + 1) * dt) - .02, 3) if k < 2 else 99,
                          vuelve="cerdos del mismo reparto al azar", **(dict(estrella="«animals don't DEPEND on the seed» → misma playa, y cada vez salen cerdos en otro sitio → principio 2", ancla="azar") if k == j == 0 else {})))
    c.append(dict(tipo="ambiente", niebla=dict(color="#b4cff8", densidad=[[0, 0], [L(w(a3, "search")), 0], [L(vivo) - .6, .0045], [L(T.t1), .0045]])))
    hora, t = [[0, "dia"]], .4                                       # tres vueltas de día y noche antes de la alarma
    paso = (L(w(a2, "then")) - .4) / 3
    for k in range(3):
        for h, q in (("dorada", .2), ("noche", .42), ("noche", .68), ("dia", .92)):
            hora.append([round(t + (k + q) * paso, 3), h])
    hora[-1] = [L(w(a2, "then")) + .3, "noche"]
    hora += [[L(w(a3, "search")) - .2, "noche"], [L(vivo) - .4, "dorada"], [L(vivo) + .7, "dia"]]
    q = T.cam
    cam = [q(T.t0, 112, 70, -32, 122, 24, 28), q(w(a1, "matched"), 112, 70, -34, 112, 20, 14), q(w(a1, "coordinates"), 114, 72, -36, 104, 17, -8), q(w(a2, "5th"), 115, 74, -32, 96, 13, -20),
           q(al, 116, 82, -31, 76, 8, -16), q(w(a3, "last"), 116, 84, -31, 88, 10, -4), T.camOjo(vivo - .35, 52), T.camOjo(vivo + .9, 37), T.camOjo(w(a4, "one"), 35),
           q(w(a4, "recreated"), 95.5, 66.2, -24.5, 11, 12, 22, 33), q(pig + .3, 95.5, 65.8, -24.5, 6.6, 9, 14, 33), q(pig + 1.2, 95.8, 65.8, -25, 8.5, 12, 4, 33), q(w(a4, "animals"), 97, 65.6, -25.5, 20, 24, -6), q(T.t1, 97, 65.6, -25.5, 24, 28, -14)]
    T.escribe(c, cam, hora=sorted(hora), sol=[-62, 58, 46], desenfoque=[[0, 5], [L(al), 3], [L(vivo), 0], [L(w(a4, "one")), 0], [L(pig), 5], [L(T.t1), 3.5]], aire=dict(nubesY=40))


# ================================================================================================== T11 · (herobrine_2-6) árboles y UNA hoja
def T11():
    import random
    T = Toma("T11"); L = T.L; h2, h3, h4, h5, h6 = (f"herobrine_{k}" for k in (2, 3, 4, 5, 6))
    HJ = json.load(open(os.path.join(MU.SAL, "T11_hojas.json"), encoding="utf-8")); R5 = random.Random(12)
    G, CH = TD.GRANDES, TD.CHICOS
    alt = lambda x, z: T.A[z * T.N + x]  # noqa: E731
    c = [mapa("T11"),
         zona("T11", "«Just a FOGGY hill, two BIG trees, eight SMALL ones» → la colina sale de la niebla y los árboles brotan contados → principio 1",
              [[L(w(h2, "foggy")), "la colina"], [L(w(h2, "two")), "2 árboles grandes"], [L(w(h2, "eight")), "8 chicos"], [L(w(h6, "world")) - .2, "el resto del mundo brota"]], sube0=0)]
    c.append(dict(zona("T1", "", [], sube0=0, popAdelanto=1e6, desfase=-200, hunde=200 + L(w(h2, "no")) - .1, hundeK=.015, id="pack"), estrella="«there was NO waterfall and NO beach» → la colina de pack.png, con su cascada y su playa, se hunde y deja el mapa vacío → principio 1"))
    # cada posible chunk: la caja de 16×16 se corre de bloque en bloque sobre los árboles
    ta, tb = w(h3, "ran") - .1, w(h3, "position", fin=True) + .2
    n = 20; pos = [(56 + (k * 5) % 16 - 8 + 8, 50 + (k * 3) % 16 - 4) for k in range(n)]
    c.append(dict(tipo="caja_mc", tam=[16, 30, 16], grosor=.4, color="#7fd4ff", saltos=[[round(L(ta + (tb - ta) * k / n), 3), a, 22, b] for k, (a, b) in enumerate(pos)], puntos=[dict(t=round(L(ta + (tb - ta) * k / n), 3), que="otra posición") for k in range(0, n, 4)], op=[[L(tb), 1], [L(tb) + .4, 0]], ancla="chunk",
                  estrella="«every possible CHUNK POSITION» → el chunk de 16×16 se corre bloque a bloque sobre los árboles, probando cada posición → principio 2"))
    # las hojas, una por una; en «five computers» cinco cajas a la vez
    H1 = sorted(HJ["hojas"], key=lambda q: (-q[2], q[1], q[0])); fr = [q for q in H1 if q[2] >= G[0][1] + 1] or H1
    R5.shuffle(fr)
    ml = [round((min(q[i] for q in HJ["hojas"]) + max(q[i] for q in HJ["hojas"])) / 2, 2) for i in range(3)]
    MALA = min(H1, key=lambda q: abs(q[0] - ml[0] - 1) + abs(q[1] - ml[1]) * 1.2 - q[2] * 1.5)
    t1, t5, t6 = w(h4, "leaves") - .1, w(h4, "five") - .1, w(h5, "reason") - .2
    def caja(k, de, a, paso, col, **ex):
        s = []; t = de
        while t < a:
            q = fr[(len(s) * 7 + k * 13) % len(fr)]; s.append([round(L(t), 3), q[0] + .5, q[1] + .5, q[2] + .5]); t += paso
        c.append(dict(tipo="caja_mc", tam=[1.08, 1.08, 1.08], grosor=.11, color=col, saltos=s, puntos=[dict(t=q[0], que="otra hoja") for q in s[::8]], op=[[L(a), 1], [L(a) + .25, 0]], **ex))
    caja(0, t1, t6, .19, "#ffffff", ancla="hoja", estrella="«the leaves were checked ONE BY ONE» → la caja de selección del juego salta de hoja en hoja → principio 2")
    for k, col in enumerate(("#7dff6b", "#ffd34d", "#7fd4ff", "#ff9bf0")):
        caja(k + 1, t5 + k * .12, t6, .17 + k * .02, col, vuelve="otra de las cinco computadoras, revisando a la vez")
    # la hoja mal leída
    tm = w(h5, "leaf") - .15
    c.append(dict(tipo="hoja_mala_mc", late=True, bloque="redstone_block", tam=1.12, brillo=.9, cae=0, t0=L(tm), t1=L(w(h5, "wrong")) + .75, puntos=[[MALA[0] + .5, MALA[1] + .5, MALA[2] + .5, L(tm)]], ancla="mala",
                  estrella="«ONE SINGLE LEAF had been read wrong» → de todo el árbol, un bloque se pone rojo → principio 1"))
    c.append(dict(tipo="particulas_mc", grupos=[dict(clase="humo", centro=[MALA[0] + .5, MALA[1] + .3, MALA[2] + .8], radio=.5, alto=.8, t0=L(w(h5, "wrong")) + .8, dur=.2, n=22, vida=.8, vel=.8, tam=.7, gris=.85),
                                                dict(clase="hoja", area=[40, 44, 86, 70, 26], altoR=6, t0=0, t1=L(T.t1), n=26, semilla=6)]))
    ho = [[0, "dia"], [L(w(h5, "for")) - .1, "dia"]]; t = L(w(h5, "for"))   # «For MONTHS»: dos noches pasan
    for h, q in (("noche", .35), ("dia", .75), ("noche", 1.15), ("dia", 1.6)):
        ho.append([round(t + q, 3), h])
    c.append(dict(tipo="ambiente", niebla=dict(color="#16203a", color2="#c3d3e6", mezcla=[[0, 1]] + [[round(t + q, 3), k] for q, k in ((-.1, 1), (.35, .12), (.75, 1), (1.15, .12), (1.6, 1))], densidad=[[0, .006], [L(w(h2, "no")) + .6, .006], [L(w(h2, "foggy")) - .4, .02], [L(w(h2, "foggy")) + .6, .02], [L(w(h2, "small")), .008], [L(tb), .006], [L(tm), .012], [L(w(h6, "cracked")), .012], [L(w(h6, "world")) + .4, .0025]])))
    g = lambda t, x, y, z, d, i, gi=0, fov=35: T.camP(t, [x, y, z], d, i, gi, fov)  # noqa: E731
    lf = [MALA[0] + .5, MALA[1] + .5, MALA[2] + .5]
    cam = [g(T.t0, 64, 14, 62, 104, 24, 22), g(w(h2, "waterfall"), 63, 13, 62, 92, 26, 12), g(w(h2, "beach"), 62, 15, 56, 88, 24, -8), g(w(h2, "two") - .1, 62, 22, 54, 74, 14, -6), g(w(h2, "small"), 62, 24, 52, 76, 13, 8), g(w(h2, "leaves"), 56, 27, 56, 46, 10, 16),
           g(ta + .5, 60, 22, 54, 92, 36, 14), g(w(h3, "every"), 60, 20, 54, 84, 42, -4), g(tb, 58, 22, 56, 66, 32, -14), g(t1 + .5, ml[0], ml[1], ml[2], 24, 10, -20), g(t5, ml[0], ml[1], ml[2], 20, 8, -4),
           g(w(h4, "once"), ml[0], ml[1], ml[2], 24, 12, 12), g(w(h5, "nothing"), 60, 24, 54, 78, 16, 22), g(w(h5, "single") - .1, *lf, 22, 8, 10), g(tm + .5, *lf, 7.5, 5, 2), g(w(h5, "wrong") + .5, *lf, 6.6, 4, -6),
           g(w(h6, "kminster"), 62, 24, 54, 70, 14, -14), g(w(h6, "cracked") + .3, 63, 26, 52, 78, 12, -4), g(w(h6, "herobrine"), 64, 14, 60, 158, 32, 8), g(T.t1, 64, 12, 62, 178, 38, 14)]
    T.escribe(c, cam, hora=ho, sol=[-62, 58, 46], desenfoque=[[0, 4], [L(tb), 3], [L(tm), 6], [L(w(h6, "cracked")), 3], [L(T.t1), 3]], aire=dict(nubesY=52))



# ================================================================================================== T5 · (dificil_5-8) cómo se lee una foto
def T5():
    T = Toma("T5"); L = T.L; a, b, g, h = (f"dificil_{k}" for k in (5, 6, 7, 8))
    t_im, t_al = w(a, "original") - .35, w(a, "line") + .1
    c = [mapa("T5"),
         zona("T5", "«REBUILT every VISIBLE block» → los bloques aparecen del frente al fondo, justo los que ve la cámara de la foto → principio 1",
              [[L(w(a, "rebuilt")), "los bloques visibles"], [L(w(a, "block")), "el fondo"]], sube0=0),
         dict(tipo="lamina_mc", png="pa:misc/unknown_pack.png", ojo=T.p(*OJO), giro=round(GIRO0, 3), incl=round(INCL0, 3), dist=14, medio=round(math.tan(math.radians(FOV / 2)), 5), marco="#ffd34d", ancla="lamina",
              sube=[[L(t_im), 1.5], [L(t_im) + .7, .06], [L(t_al) - .35, .06], [L(t_al), 0]], op=[[L(t_im) - .05, 0], [L(t_im) + .15, 1], [L(w(a, "over")), .9], [L(t_al) - .1, .8], [L(t_al) + .5, .5], [L(t_al) + 1.0, 0]], t0=round(L(t_im), 3),
              estrella="«LAID the original image OVER the game» → la foto baja como una lámina de vidrio y encaja con los bloques, línea con línea → principio 1")]
    # la nube y su regla
    N0 = T.p(150, 0, 6); N0 = [52, 74, 60]; tn = w(b, "clouds") - .1
    suelo = T.A[int(N0[2] + 19) * T.N + int(N0[0] + .6 * (w(b, "picture") - .1 - tn))]
    c.append(dict(tipo="nube_regla_mc", en=N0, vel=.6, largo=60, t0=L(tn), tl=round(L(w(b, "picture")) - .1, 3), suelo=max(suelo, 15), op=[[L(w(g, "even")) + .2, 1], [L(w(g, "even")) + .7, 0]], ancla="nube",
                  puntos=[dict(t=round(L(w(b, "picture")) - .1, 3), que="cae la plomada")],
                  estrella="«the CLOUDS in a picture can give away a COORDINATE» → una nube resbala sobre una regla y deja caer una plomada de oro al sitio exacto → principio 2"))
    # pasto: cinco bloques del prado saltan y giran por cuartos de vuelta, cada uno se queda en su postura (el MG 2D va encima)
    PR = [135.5, 16, 72.5]; t_ps = w(g, "each") - .1
    c.append(dict(tipo="pasto_mc", color="#91BD59", puntos=[[PR[0] + i, PR[1], PR[2] + k, round(L(t_ps) + n * .42, 3), v] for n, (i, k, v) in enumerate([(-2, 1, 3), (0, -1, 1), (2, 1, 2), (-2, -3, 5), (2, -3, 6)])], paso=.5, baja=round(L(w(h, "trees")) - 1.2, 3), ancla="pasto",
                  estrella="«each block's TEXTURE is ROTATED according to its position» → cinco bloques del prado se levantan y giran por cuartos de vuelta hasta su postura → principio 1"))
    # el árbol que se vuelve números
    x, z, alt = MU.ARBOLES["cima1"]; p = T.sobre(x + .5, z + .5); ce = [p[0], T.sobre(x, z)[1] - 1, p[2]]   # sobre() ya cuenta el tronco
    c.append(dict(tipo="numeros_mc", texto="3257840388504953787", centro=ce, radio=4.4, n=56, reparte=1.5, tam=1.45, en=[ce[0], ce[1] + 10.4, ce[2] + 1], t0=round(L(w(h, "shapes")) + .5, 3), tj=round(L(w(h, "backwards")) - .75, 3), ancla="cifras",
                  puntos=[dict(t=round(L(w(h, "backwards")) - .75, 3), que="las cifras forman la semilla")],
                  estrella="«straight from the RANDOM NUMBERS… work BACKWARDS toward the seed» → de las hojas salen cifras que se acomodan solas hasta formar la semilla → principio 2"))
    c.append(dict(tipo="particulas_mc", grupos=[dict(clase="hoja", area=[ce[0] - 5, ce[2] - 5, ce[0] + 5, ce[2] + 5, ce[1]], altoR=3, t0=L(w(h, "trees")) - 1, t1=L(T.t1), n=40, semilla=3)]))
    c.append(dict(tipo="ambiente", niebla=dict(color="#b4cff8", densidad=[[0, .0045], [L(T.t1), .0035]])))
    q, P = T.cam, T.camP
    cam = [q(T.t0, 100, 72, -30, 150, 30, -4), q(w(a, "rebuilt") + .5, 104, 72, -30, 112, 16, 10), T.camOjo(t_im - .25, 44), T.camOjo(t_im + .8, 41), T.camOjo(t_al + .6, 38.5),
           P(tn - .15, [90, 40, 80], 130, 4, 16), P(w(b, "drift") + .1, [92, 62, 72], 96, -9, 8, 40), P(w(b, "second"), [82, 60, 74], 88, -7, -4, 40), P(w(b, "picture") + .3, [76, 46, 78], 118, 6, -8, 40), P(w(b, "coordinate"), [68, 34, 82], 104, 14, -2, 38),
           P(w(g, "grass"), PR, 19, 34, 12), P(w(g, "position"), [PR[0], PR[1], PR[2] - .5], 11, 40, 4), P(w(g, "standing"), [PR[0], PR[1], PR[2] - .5], 12, 36, -10), P(w(h, "trees") - .1, [ce[0], ce[1] + 2.4, ce[2]], 27, 10, -18, 34), P(w(h, "random"), [ce[0], ce[1] + 2.6, ce[2]], 25, 5, -6, 34),
           P(w(h, "backwards"), [ce[0], ce[1] + 5.6, ce[2]], 32, 5, 4, 34), P(T.t1, [ce[0], ce[1] + 6.4, ce[2]], 34, 4, 7, 34)]
    T.escribe(c, cam, sol=[-62, 58, 46], desenfoque=[[0, 3], [L(t_im), 0], [L(t_al) + .6, 0], [L(tn), 1.5], [L(w(g, "grass")), 5], [L(T.t1), 5]], aire=dict(nubesY=58, nubes=.55))


# ================================================================================================== T10 · (cuadro_0-3) atravesar el cuadro
def T10():
    T = Toma("T10"); L = T.L; a, b, k, s = (f"cuadro_{q}" for q in range(4))
    X, Z = TD.CRANEO; ce = [64, 9, 96.2]                              # centro del hueco 4×4 (y local 7–11)
    t_ab, t_se, t_cr = w(b, "original") - .15, w(b, "sent"), w(s, "seed") - .1
    suelo = lambda x, z: T.A[int(z) * T.N + int(x)]  # noqa: E731
    c = [mapa("T10"),
         zona("T10", "«the PAINTING… his original SCREENSHOT from 2010» → detrás del cuadro está el prado de noche de donde salió → principio 2",
              [[L(w(k, "player")), "libreros"], [L(w(k, "code")), "bloques de comandos"], [L(t_cr), "el cráneo se arma"], [L(t_cr) + 1.1, "arde"]], sube0=-100, hondo=30),
         dict(tipo="voxel", datos=f"{R}/voxel/T10p.json", id="pared", hondo=30, sube0=0, desfase=-200, hunde=round(200 + L(w(k, "but")), 3), hundeK=.2),
         dict(tipo="cuadro_grande_mc", png="painting/burning_skull.png", en=[ce[0], ce[1], 97.12], lado=[4, 4], aparece=[-1, -.5], disuelve=[L(t_ab), L(t_ab) + 1.2], ancla="cuadro", t0=.25, puntos=[dict(t=round(L(t_ab), 3), que="el cuadro se deshace")],
              estrella="«Next came the PAINTING» → el cuadro del juego colgado en su pared; con «his original screenshot» se deshace y se vuelve ventana → principio 1"),
         dict(tipo="luna_mc", dir=[-.30, .26, -.92], tam=62)]
    c.append(dict(tipo="fuego_mc", puntos=[[q[0], suelo(*q), q[1]] for q in [(X - 5 + i * 1.05, Z - 1 - (i * 5) % 7) for i in range(12)]] + [[X - 2, 11.2, Z - .6], [X + 3, 11.2, Z - .6]], tam=3, t0=round(L(t_cr) + 1.1, 3), t1=99, ancla="fuego",
                  estrella="«set it on FIRE» → el cráneo arde con el fuego del propio juego → principio 1"))
    # el artista mira su cuadro; al «sent it to them» el papel sale volando por el hueco
    c.append(dict(tipo="ente_mc", modelo="steve", x=60.2, z=100.6, y=5, rumbo=165, t0=0, t1=L(t_ab) + 1.6, vuelve="un visitante delante del cuadro: da la escala"))
    for i, (x, z, r) in enumerate([(67.6, 101.2, 200), (69.4, 100.2, 215)]):
        tt = round(L(w(a, "team")) - .1 + i * .3, 3)
        c.append(dict(tipo="ente_mc", modelo="steve", x=x, z=z, y=5, rumbo=r, t0=tt, aparece=tt, t1=L(t_ab) + 1.6, vuelve="«the team contacted…»: el equipo llega a ver el cuadro"))
    if not PRUEBA_FOTO:                                              # la captura sale de esta misma escena (python tomas.py T10 --foto → cuadro 8.6 → foto_zet.py)
        c.append(dict(tipo="cuadro_grande_mc", png=f"{R}/voxel/foto_zet.png", en=[64, 8.9, 95.2], lado=[3.3, 2.06], aparece=[L(t_ab) + .95, L(t_ab) + 1.5], disuelve=[L(t_se) + .3, L(t_se) + .75], t0=round(L(t_ab) + .95, 3), ancla="foto", vuelve="no es el cuadro: es la captura guardada, que ocupa su lugar",
                      estrella="«his ORIGINAL SCREENSHOT from 2010… he SENT it to them» → la captura guardada aparece colgada en el hueco donde estaba el cuadro y se manda deshecha en píxeles → principio 1"))
    c.append(dict(tipo="ente_mc", modelo="steve", x=54.2, z=80.5, rumbo=-70, t0=round(L(w(k, "player")) - .2, 3), aparece=round(L(w(k, "player")) - .2, 3), t1=L(t_cr) + .6, camina=[[L(w(k, "player")) + .4, 54.2, 80.5], [L(w(k, "quietly")) + .6, 52.4, 80]], ancla="kminster", vuelve="el jugador del juego: aquí es Kminster, junto a su torre de código"))
    c.append(dict(tipo="particulas_mc", grupos=[dict(clase="llama", fuentes=[[57.5, 7.85, 97.4], [70.5, 7.85, 97.4]], t0=0, t1=L(t_se) + 1, cada=.18),
                                                dict(clase="llama", fuentes=[[X - 5 + i * 1.05, 20 + (i % 3) * .6, Z - 1 - (i * 5) % 7] for i in range(12)] + [[X - 3, 13.5, Z + .3], [X + 4, 13.5, Z + .3]], t0=L(t_cr) + 1.2, t1=L(T.t1), cada=.09),
                                                dict(clase="humo", centro=[X, 21, Z - 4], radio=5, alto=2, t0=L(t_cr) + 1.2, dur=3, n=70, vida=1.6, vel=1.6, tam=1.6, gris=.18, semilla=5),
                                                dict(clase="brillo", centro=[50, 7, 78.8], radio=2.2, alto=5, t0=L(w(k, "code")), dur=2.4, n=80, color=[1, .6, .25], tamK=1.4)]))
    c.append(dict(tipo="ambiente", niebla=dict(color="#0c1a3a", densidad=[[0, .006], [L(T.t1), .006]])))
    P = T.camP
    cam = [P(T.t0, [64, 9.5, 97], 24, 5, -16), P(w(a, "painting"), [64, 8.6, 97], 17.5, 3, -6), P(w(a, "zetterstrand"), [63.6, 8.3, 97], 17, 3, 8), P(t_ab, [64, 8.7, 97], 13, 1, 3), P(t_ab + 1.3, [64, 9, 96], 8.5, 0, 0),
           P(t_se + .5, [64.4, 9.6, 90], 9.5, 0, -2), P(w(k, "but") - .1, [64, 10, 78], 14, 1, -8), P(w(k, "kminster"), [52, 7.6, 78.5], 17, 6, 12), P(w(k, "code") + .1, [51.4, 7.8, 78.5], 16, 6, 20), P(w(k, "research"), [51.2, 8, 78.5], 17, 7, 26),
           P(w(s, "september"), [54, 9, 77], 26, 6, 14), P(w(s, "pack"), [60, 11.5, 74], 36, 4, 0), P(t_cr + .5, [X - 2, 13.5, Z], 40, 1, -8), P(w(s, "fire"), [X - 3, 13.5, Z], 34, -1, -2), P(T.t1, [X - 3.4, 13.8, Z], 36, -2, 3)]
    T.escribe(c, cam, hora="noche", sol=[-46, 60, 60], desenfoque=[[0, 4], [L(t_ab), 2.5], [L(w(k, "kminster")), 4], [L(w(s, "september")), 2.5], [L(T.t1), 2.5]], aire=dict(nubesY=70, nubes=.2, solTam=.01, solK=1.5, rellenoK=1.9))


# ================================================================================================== T12 · (tradicion_2-3) una semilla, dos mundos
def T12():
    T = Toma("T12", "-", b=.5); L = T.L; a, m = "tradicion_2", "tradicion_3"
    O = T.marcoMC["O"]; en = lambda x, z: [round(O[0] + x * .5, 4), .002, round(O[2] + z * .5, 4)]  # noqa: E731
    IZ, DE = en(6, 46), en(90, 46); CI, CD = [38, 0, 78], [122, 0, 78]
    t18, tcr, t11, tj, tm = T.t0 + .35, w(a, "cracked") - .3, w(a, "2011") - .75, w(m, "old") - .2, w(m, "built") - .1
    fuera = L(w(m, "mojang")) + .15
    V = lambda id_, dat, o, **k: dict(tipo="voxel", datos=f"{R}/voxel/{dat}.json", id=id_, bloque=.5, origen=o, hondo=60, popAdelanto=0, **k)  # noqa: E731
    c = [mapa("T1"),
         V("zona", "T12b", IZ, desfase=round(L(t11), 3), _horneados=[[L(t11), "el mundo de 2011"]], estrella="«the same seed as 2011» → el terreno REAL del menú de 2011 brota al lado del de 1.18 → principio 2"),
         V("m118", "T12m", DE, desfase=round(L(t18), 3), hunde=round(fuera - L(t18), 3), hundeK=.35, _horneados=[[L(t18), "la montaña de 1.18"]], estrella="«the new 1.18 PANORAMA» → una montaña nevada rompe el papel → principio 1"),
         V("gemelo", "T12b", DE, desfase=round(L(w(m, "same")) - .95, 3), hunde=round(L(tm) - L(w(m, "same")) + .95, 3), hundeK=.25, _horneados=[[L(w(m, "same")) - .9, "la misma semilla otra vez"]]),
         V("m118b", "T12m", DE, desfase=round(L(tm) + .25, 3), _horneados=[[L(tm) + .3, "el generador nuevo levanta otra cosa"]], estrella="«the new terrain generator BUILT a completely different world» → el gemelo se hunde y de la misma semilla sale la montaña → principio 2")]
    c.append(dict(tipo="casilla_semilla_mc", clase="semilla", texto="2151901553968352745", en=[122, 4, 116], ancho=62, espesor=2, giro=0, t0=round(L(tcr), 3), t1=round(L(t11) - .15, 3), ancla="semilla", canto="#1b1410",
                  vuelve="la casilla vacía de T2: ahora sí trae la semilla escrita"))
    c.append(dict(tipo="casilla_semilla_mc", clase="semilla", texto="2151901553968352745", en=[80, 0, 124], ancho=84, espesor=2, giro=0, t0=round(L(t11) + .55, 3), canto="#ffd34d", vuelve="la misma semilla, ahora de los dos mundos"))
    c.append(dict(tipo="particulas_mc", grupos=[dict(clase="humo", centro=[CD[0], 8, CD[2] - 8 * i], radio=26 - 4 * i, alto=10, t0=L(q), dur=.4, n=170 - 80 * i, vida=1.3 - .3 * i, vel=4 - 1.5 * i, tam=4.5 - 1.5 * i, gris=.85, semilla=i) for i, q in enumerate((t18 + .1, tm + .1))]))
    c.append(dict(tipo="ambiente", niebla=dict(color="#b4cff8", densidad=[[0, .0015], [L(T.t1), .0015]])))
    P = T.camP
    cam = [P(T.t0, [118, 8, 82], 150, 38, 16), P(t18 + .3, [120, 31, 78], 176, 21, 12), P(w(a, "panorama") + .3, [120, 32, 76], 170, 14, -4), P(tcr + .5, [122, 37, 90], 164, 13, -14), P(t11 - .1, [118, 34, 90], 162, 16, -10),
           P(t11 + 1.2, [74, 24, 86], 198, 24, 5), P(w(m, "mojang") + .3, [80, 20, 88], 198, 28, 10), P(w(m, "purpose"), [80, 14, 100], 168, 30, 2), P(w(m, "same") + .5, [80, 12, 92], 176, 34, -8), P(tm, [96, 18, 88], 176, 27, -14), P(tm + 1.4, [82, 26, 86], 208, 20, -6), P(T.t1, [80, 26, 88], 200, 17, 2)]
    T.escribe(c, cam, sol=[-62, 58, 46], desenfoque=[[0, 4], [L(t18), 2.5], [L(T.t1), 3]], aire=dict(nubesY=62), marcoMC=T.marcoMC, vida=False)


# ================================================================================================== T14 · (cierre_0-1) sabana y vuelta a la colina
def T14():
    T = Toma("T14", "T1"); L = T.L; a, b = "cierre_0", "cierre_1"
    t_no, t_sab, t_drop, t_re = w(a, "places") - .35, w(a, "generator") - .1, w(a, "drops") - .1, w(b, "real") - .25
    n0 = T.p(49.16, 0, .72)
    c = [mapa("T1"),
         zona("T1", "«you WON'T FIND any of these places» → la colina se hunde y deja el papel vacío → principio 1", [[L(t_no), "se hunde"]], sube0=0, popAdelanto=1e6, desfase=-300, hunde=round(300 + L(t_no), 3), hundeK=.015),
         dict(tipo="voxel", datos=f"{R}/voxel/T14.json", id="sabana", hondo=40, sube0=0, desfase=round(L(t_sab), 3), hunde=round(L(t_re) - L(t_sab) - .35, 3), hundeK=.12, hondoHunde=75, _horneados=[[L(t_sab), "la sabana"]],
              estrella="«on Bedrock, the pack.png seed drops you in a SAVANNA» → de la misma semilla brota una sabana de acacias → principio 1"),
         dict(tipo="voxel", datos=f"{R}/voxel/T5.json", id="real", hondo=44, sube0=0, desfase=round(L(t_re), 3), hondoHunde=40, _horneados=[[L(t_re) + .3, "la colina de verdad vuelve"], [L(t_re) + 2.6, "cae la cascada"]], op=[[L(t_re) - .02, 0], [L(t_re), 1]],
              estrella="«the REAL hill only exists in the OLD versions» → la colina vuelve a armarse del frente al fondo → principio 2")]
    SA = json.load(open(os.path.join(AQUI, "voxel", "T14.json"), encoding="utf-8"))["alturas"]
    ys = SA[102 * T.N + 98]
    c.append(dict(tipo="ente_mc", modelo="steve", mundo="sabana", x=98, z=102, rumbo=20, escala=1.3, t0=round(L(t_drop) - .25, 3), t1=L(t_re) - .3, yk=[[L(t_drop) - .25, ys + 46], [L(t_drop) + .45, ys + 10], [L(t_drop) + .62, ys]], mira=[L(t_drop) + .9, L(t_re) - .3], ancla="cae",
                  vuelve="el jugador: aquí CAE del cielo en la sabana («drops you»)"))
    # los desconocidos: aparecen por montones en la playa del frente, todos mirando la colina
    GE, tg = [], w(b, "that") - .1
    import random
    RR = random.Random(9); puestos = []
    while len(puestos) < 26:
        x, z = RR.uniform(84, 104), RR.uniform(-42, -20); s = T.sobre(x, z)
        if 15.9 < s[1] < 19 and all(math.hypot(s[0] - q[0], s[2] - q[2]) > 2.1 for q in puestos): puestos.append(s)
    for i, s in enumerate(puestos):
        tt = round(L(tg) + i * .1, 3)
        c.append(dict(tipo="ente_mc", modelo="steve", mundo="real", x=s[0], z=s[2], y=s[1], rumbo=180 + RR.uniform(-30, 30), t0=tt, aparece=tt, vuelve="los desconocidos que buscaron: una multitud frente a la colina"))
    c.append(dict(tipo="particulas_mc", grupos=[dict(clase="humo", centro=[98, ys, 102], radio=1.8, alto=.2, t0=L(t_drop) + .52, dur=.12, n=34, vida=.6, vel=1.5, tam=1.0, gris=.75)]))
    c.append(dict(tipo="ambiente", niebla=dict(color="#b4cff8", densidad=[[0, .002], [L(t_re) + 1.5, .002], [L(T.t1), .0045]])))
    P = T.camP
    cam = [T.camP(T.t0, [92, 20, 92], 120, 26, 12), P(w(a, "modern"), [92, 24, 90], 124, 28, 18), P(w(a, "places"), [94, 18, 94], 162, 38, 8), P(w(a, "bedrock") - .4, [96, 14, 98], 150, 34, -4), P(t_drop - .1, [97, 34, 102], 74, 14, -14), P(t_drop + .75, [98, ys + 3, 102], 30, 10, -20), P(w(a, "savanna", fin=True) + .1, [98, ys + 6, 100], 58, 14, -28),
           P(t_re + .3, [94, 18, 92], 128, 26, -6), T.camOjo(w(b, "exists") + .3, 50), T.camOjo(w(b, "blocks"), 42), T.cam(w(b, "water"), 100, 68, -28, 70, 14, 26), T.cam(w(b, "months"), 98, 72, -29, 68, 13, 10), T.cam(w(b, "strangers"), 98, 72.5, -30, 64, 11, -6), T.cam(T.t1, 104, 71, -31, 64, 9, -14)]
    T.escribe(c, cam, sol=[-62, 58, 46], desenfoque=[[0, 4], [L(t_drop), 3], [L(w(b, "exists")), 0], [L(w(b, "blocks")), 0], [L(T.t1), 3]], aire=dict(nubesY=58))


# ================================================================================================== T3 · (imagenes_1-4) las cuatro imágenes
def T3():
    A, N_, C, P_ = Toma("T3"), Toma("T3", "T10"), Toma("T3", "T1"), Toma("T3", "T6"); L = A.L
    a, b, k, s = (f"imagenes_{q}" for q in (1, 2, 3, 4))
    V = lambda id_, dat, t0, t1=None, **q: dict(tipo="voxel", datos=f"{R}/voxel/{dat}.json", id=id_, sube0=q.pop("sube0", 0), popAdelanto=1e6, desfase=round(t0, 3), hundeK=q.pop("hundeK", .25), **(dict(hunde=round(t1 - t0, 3)) if t1 is not None else {}), **q)  # noqa: E731
    t_he, t_oc, t_fo, t_cu, t_nv, t_co, t_me, t_ca = L(w(a, "herobrine")), L(w(b, "october")) - .35, L(w(b, "screenshot")), L(w(b, "one")) - .5, L(w(k, "november")) - .3, L(w(k, "hill")) - 1.7, L(w(s, "beta")) - .55, L(w(s, "dirt")) + .25
    t_ga = L(w(k, "alpha")) - .6                                   # la galería aguanta llena hasta que entran los archivos (antes: pared vacía 1,5 s)
    c = [mapa("T1"),
         V("niebla", "T3", -300, t_oc, hondo=30, _horneados=[[t_he - .3, "la niebla se abre y ahí está"]], estrella="«HEROBRINE standing in the FOG» → un prado con niebla cerrada y, al fondo, la figura quieta mirando → principio 1"),
         V("noche", "T10n", t_oc + .15, t_cu + .15, hondo=40, _horneados=[[t_oc + .3, "su mundo de noche, con la calavera"]], estrella="«in his own WORLD… turned it into a PAINTING» → la foto se congela y se vuelve cuadro de píxeles en el aire → principio 2"),
         V("galeria", "T3g", t_cu, t_ga + .15, hondo=34, hundeK=.1, _horneados=[[t_cu + .2, "la pared de la galería"]], estrella="«one of the paintings you can HANG in the game» → la pared sube detrás de la foto y la deja colgada entre los demás cuadros → principio 1"),
         V("colina", "T5", t_co, t_me + .1, hondo=44, _horneados=[[t_co + .2, "la colina de la foto"]]),
         V("menu", "T6", t_ca + .1, hondo=44, _horneados=[[t_ca + .3, "el paisaje del menú de 2011"]], estrella="«REPLACED the plain dirt menu with a slowly SPINNING view» → el muro de tierra se derrumba y detrás gira el paisaje real → principio 2")]
    HX, HZ = 51, 22                                                # el humo es ralo y se acaba antes de la noche: que SE VEA la figura
    hy = A.A[HZ * A.N + HX]
    c.append(dict(tipo="ente_mc", mundo="niebla", modelo="herobrine", x=HX + .5, z=HZ + .5, y=hy, rumbo=0, t0=0, mira=[0, t_oc], t1=t_oc + .1, ancla="herobrine", vuelve="Herobrine, que aquí la voz nombra: figura lejana en la niebla"))
    c.append(dict(tipo="particulas_mc", mundo="niebla", grupos=[dict(clase="humo", centro=[HX - 14 + i * 9, hy + 2, HZ + 14 + (i % 2) * 9], radio=6, alto=1, t0=.1 + i * .2, dur=t_oc - 3.8, n=26, vida=2.8, vel=.4, tam=2.2, gris=.86, alfa=.12, semilla=i + 2) for i in range(4)]))
    # --- la noche, la foto y el cuadro
    X, Z = TD.CRANEO; EY = [70, 12.8, 109.13]; MED = .25
    c.append(dict(tipo="luna_mc", dir=[-.32, .27, -.92], tam=62, op=[[t_oc + .5, 0], [t_oc + .9, 1], [t_cu, 1], [t_cu + .4, 0]], vuelve="la misma luna del cuadro: esta es la escena que se pintó"))
    c.append(dict(tipo="particulas_mc", mundo="noche", grupos=[dict(clase="llama", fuentes=[[X - 5 + i * 1.05, 20 + (i % 3) * .6, Z - 1 - (i * 5) % 7] for i in range(12)], t0=t_oc + 1.1, t1=L(w(b, "painting")) - .3, cada=.09)]))
    c.append(dict(tipo="fuego_mc", mundo="noche", puntos=[[q[0], (lambda x, z: N_.A[int(z) * N_.N + int(x)])(*q), q[1]] for q in [(X - 5 + i * 1.05, Z - 1 - (i * 5) % 7) for i in range(12)]] + [[X - 2, 11.2, Z - .6], [X + 3, 11.2, Z - .6]], tam=3, t0=round(t_oc + 1.0, 3), t1=round(L(w(b, "painting")) + .05, 3), vuelve="el fuego de la calavera de T10: es la foto del cuadro"))
    c.append(dict(tipo="lamina_mc", mundo="noche", png="painting/burning_skull.png", ojo=EY, giro=0, incl=0, dist=8, medio=MED, marco="#ffffff", t0=round(t_fo, 3), bordeOp=[[t_fo - .02, 0], [t_fo, 1]],
                  op=[[t_fo - .02, 0], [t_fo, .02], [L(w(b, "turned")), .02], [L(w(b, "painting")) + .2, 1], [t_cu + .85, 1], [t_cu + .9, 0]], ancla="foto", puntos=[dict(t=round(L(w(b, "turned")), 3), que="la foto se vuelve pintura")],
                  vuelve="la lámina de T5, aquí es el marco de la captura que se vuelve cuadro"))
    c.append(dict(tipo="cuadro_grande_mc", mundo="galeria", png="painting/burning_skull.png", en=[70, 12.8, 101.13], lado=[4, 4], aparece=[t_cu + .4, t_cu + .8], t0=round(t_cu + .4, 3), disuelve=[t_ga - .1, t_ga + .35], vuelve="el mismo cuadro: aquí se ve nacer y en T10 se atraviesa"))
    OTROS = [("wither", 59.5, 11, 2, 2), ("bust", 59.5, 14.5, 2, 2), ("pigscene", 73, 12, 4, 4), ("fighters", 66, 17.5, 4, 2), ("pointer", 79.5, 12.5, 4, 4), ("skull_and_roses", 54, 11, 2, 2), ("stage", 54, 14.5, 2, 2), ("sea", 73, 17, 2, 1), ("match", 79.5, 17.5, 2, 2), ("graham", 50.5, 12, 1, 2), ("void", 62, 17.5, 2, 2)]
    for i, (n, x, y, lx, ly) in enumerate(OTROS):
        q = round(L(w(b, "hang")) - .15 + i * .09, 3)
        c.append(dict(tipo="cuadro_grande_mc", mundo="galeria", png=f"painting/{n}.png", en=[x + 4, y, 101.13], lado=[lx, ly], aparece=[q, q + .3], t0=q, disuelve=[t_ga - .1, t_ga + .35], vuelve="los demás cuadros de la misma pared"))
    # --- los archivos del juego y el nuevo
    c.append(dict(tipo="archivos_mc", mundo="colina", en=[96, 1, 96], cols=19, filas=9, paso=8, t0=round(L(w(k, "alpha")) - .1, 3), tn=round(L(w(k, "tiny")) - .15, 3), ts=round(L(w(k, "pack")) - .1, 3), sube=30, crece=4.2, nueva=dict(png="pa:misc/unknown_pack.png", i=9, j=5), t1=round(t_co, 3), ancla="archivo",
                  pngs=["block/dirt.png"] + [f"pa:block/{q}.png" for q in ("stone", "cobblestone", "oak_planks", "sand", "gravel", "gold_ore", "iron_ore", "coal_ore", "bricks", "bookshelf", "mossy_cobblestone", "obsidian", "diamond_ore", "tnt_side", "glass", "sponge", "crafting_table_front", "furnace_front", "gold_block")],
                  puntos=[dict(t=round(L(w(k, "tiny")) - .15, 3), que="cae el archivo nuevo"), dict(t=round(L(w(k, "pack")) - .1, 3), que="pack.png sube y crece")],
                  estrella="«a TINY new FILE in its game data» → las texturas del juego en filas, como los archivos que son, y una fotito nueva que se cuela → principio 1"))
    # --- el menú de tierra
    v = P_.p(*TD.VISTA)
    c.append(dict(tipo="menu_tierra_mc", mundo="menu", en=[v[0], v[1] - 5.6, v[2] - 10], cols=22, filas=12, t0=round(t_me, 3), tc=round(t_ca, 3), ancla="tierra",
                  estrella="«the plain DIRT MENU» → el menú viejo es un muro de tierra de verdad, con sus botones → principio 1"))
    gl = math.radians(24); c.append(dict(tipo="logo_mc", mundo="menu", png="gui/title/minecraft.png", recorte=[1024, 176], en=[v[0] - 9 * math.sin(gl), v[1] + 1.7, v[2] - 9 * math.cos(gl)], ancho=8.6, giro=24, grosor=.45, cae=6, t0=round(L(w(s, "title")) - .25, 3), ancla="titulo",
                  vuelve="el logotipo de T2, aquí en su sitio: la PANTALLA DE TÍTULO"))
    c.append(dict(tipo="ambiente", niebla=dict(color="#0c1a3a", color2="#b7c9de", mezcla=[[0, 1], [t_oc, 1], [t_oc + .6, 0], [t_cu + .2, 0], [t_cu + 1, 1]],
                                               densidad=[[0, .030], [t_he - .3, .030], [t_he + .8, .024], [t_oc - .2, .034], [t_oc + .6, .005], [t_nv, .001], [t_co, .001], [t_co + 1, .003], [L(A.t1), .003]])))
    a1, n1, c1, p1 = A.camP, N_.camP, C.camP, P_.camP; t = lambda q: q + A.t0  # noqa: E731
    F2 = lambda q, fov=38.0: n1(q, [EY[0], EY[1], EY[2] - 44], 44, 0, 0, fov)  # noqa: E731
    giro = lambda q, g, fov=58, inc=2: P_.camOjo(q, fov, dist=30, ojo=TD.VISTA, giro=g, incl=inc)  # noqa: E731
    cam = [a1(A.t0, [51, 11, 60], 26, 9, 14), a1(w(a, "august"), [51, 10.5, 52], 24, 6, 6), a1(t(t_he), [51.5, 9.6, 32], 18, 3, -3), a1(t(t_oc) - .15, [51.5, 9.2, 25], 13, 2, -5),
           n1(t(t_oc) + 1.2, [70, 13, 72], 44, 7, 12), n1(w(b, "took") - .1, [69, 12.5, 72], 42, 3, 5), F2(t(t_fo) - .1, 40), F2(t(t_cu), 37), F2(t(t_cu) + .9, 37), n1(w(b, "hang") + .4, [70, 13, 101], 24, 3, -9), n1(t(t_ga) - .1, [71, 13, 101], 31, 5, -14),
           c1(w(k, "alpha") + .5, [96, 4, 100], 120, 30, 10), c1(w(k, "tiny"), [96, 4, 104], 66, 42, 4), c1(w(k, "file") + .2, [96, 5, 105], 46, 40, -2), c1(w(k, "pack") + .9, [96, 32, 106], 78, 6, -6),
           C.cam(w(k, "waterfall"), 110, 73, -30, 74, 5, 14), C.cam(t(t_me) - .2, 111, 74, -30, 62, 3, 20), giro(t(t_me) + .7, 0, 60, 0), giro(t(t_ca), 0, 58, 0), giro(t(t_ca) + .7, -4, 58), giro(A.t1, 35, 58)]
    A.escribe(c, cam, hora=[[0, "dia"], [t_oc + .1, "dia"], [t_oc + .7, "noche"], [t_cu + .1, "noche"], [t_cu + .9, "dia"]], sol=[-46, 60, 60],
              desenfoque=[[0, 2], [t_oc, 2], [t_fo - .3, 0], [t_cu, 0], [t_nv, 2.5], [L(w(k, "tiny")), 5], [t_co, 2.5], [t_me, 0], [L(A.t1), 0]], aire=dict(nubesY=62, nubes=.6, solTam=.01, solK=1.15))


# ================================================================================================== T6 · (panorama_2-7) del menú a la coordenada
def T6caras():
    """las seis fotos de 90° desde la coordenada real (como las hizo el juego); las usa el cubo de T6. Orden: N E S O arriba abajo."""
    T = Toma("T6"); T.n = "T6caras"; o = T.p(*TD.VISTA); cam = []
    for i, (g, inc) in enumerate(((0, 0), (-90, 0), (180, 0), (90, 0), (0, -89.5), (0, 89.5))):
        ri, rg, d = math.radians(inc), math.radians(g), 20
        q = [o[0] - d * math.cos(ri) * math.sin(rg), o[1] - d * math.sin(ri), o[2] - d * math.cos(ri) * math.cos(rg)]
        k = T.camP(T.t0 + i * 2, q, d, inc, 0, 90); k["giro"] = g; cam += [k, dict(k, t=k["t"] + .5)]
    c = [mapa("T6"), zona("T6", "caras del panorama", [], sube0=-100, desfase=-200), dict(tipo="ambiente", niebla=dict(color="#b4cff8", densidad=[[0, .004], [40, .004]]))]
    T.escribe(c, cam, sol=[-62, 58, 46], desenfoque=0, aire=dict(nubesY=48))


def T6():
    T = Toma("T6"); L = T.L; a, b, k, s, d, e = (f"panorama_{q}" for q in range(2, 8)); v = T.p(*TD.VISTA); V0 = [v[0], v[1], v[2]]
    t_cu, t_la, t_bi, t_pc, t_mas, t_num, t_vi = L(w(a, "panorama")) - .1, L(w(b, "clouds")) - .1, L(w(b, "grass")) - .15, L(w(k, "one")) - .25, L(w(s, "hundred")) - .45, L(w(s, "number")) - .15, L(w(e, "view")) - .15
    t_zo = t_la - 2.6
    CEN = [96, 24, 96]
    c = [mapa("T6"),
         zona("T6", "«a lot of GRASS» → bajo las seis fotos brota el terreno entero de donde salieron → principio 2", [[t_zo, "el terreno brota"]], desfase=round(t_zo, 3), hondo=40),
         dict(tipo="cubo_pano_mc", caras=[f"/videos/mc_pack_seed/previews/atlas/T6caras/a3d_T6caras_{q:05.2f}.jpg" for q in (.2, 2.2, 4.2, 6.2, 8.2, 10.2)], en=[96, 44, 96], lado=30, t0=round(t_cu, 3), ta=round(L(w(a, "six")) - .2, 3), t1=round(t_la - .35, 3), gira=[[t_cu, .5], [L(w(a, "six")), -.5]], ancla="cubo",
              puntos=[dict(t=round(L(w(a, "six")) - .2, 3), que="el cubo se abre en seis vistas")], estrella="«SIX wide VIEWS» → el panorama es un cubo de seis fotos: se abre en cruz en el aire → principio 1")]
    # de norte a sur
    c.append(dict(tipo="hoja_luz_mc", eje="z", largo=196, alto=46, centro=[96, 24, 0], pos=[[t_la + .6, 6], [L(w(b, "north")) - .1, 28], [L(w(b, "south")) + .1, 170], [L(w(b, "camera")), V0[2]]], op=[[t_la + .5, 0], [t_la + .9, 1], [t_bi + 1.6, 1], [t_bi + 2.1, 0]], t0=round(t_la + .5, 3), ancla="franja",
                  puntos=[dict(t=round(L(w(b, "camera")), 3), que="la hoja se clava en la franja")], estrella="«how far NORTH or SOUTH the camera stood» → una hoja de luz barre el terreno de norte a sur y se clava en su franja → principio 2"))
    c.append(dict(tipo="biomas_mc", datos=f"{R}/voxel/T6_biomas.json", centro=[V0[0], V0[2]], t0=round(t_bi + .15, 3), vel=62, op=[[t_pc - .1, 1], [t_pc + .5, 0]], ancla="biomas",
                  estrella="«from the grass COLORS, they worked out the BIOMES» → el mapa real de biomas de la semilla se pinta en losetas desde la cámara → principio 2"))
    # las tarjetas gráficas: una sola PC sobre el terreno y luego 231 (21 × 11)
    PZ = 112
    c.append(dict(tipo="pantallas_mc", cols=21, filas=11, lado=5.4, en=[96, 34, PZ], t0=round(t_pc, 3), tn=round(t_mas, 3), dur=1.5, tv=round(t_num, 3), t1=round(t_vi, 3), imagen="/videos/mc_pack_seed/previews/atlas/T6caras/a3d_T6caras_00.20.jpg", texto="2151901553968352745", ancla="pantallas",
                  puntos=[dict(t=round(t_mas + .3 * q, 3), que="se suman tarjetas") for q in range(5)] + [dict(t=round(t_num, 3), que="la semilla aparece entre todas las pantallas")],
                  estrella="«231 GRAPHICS CARDS joined in» → a una sola computadora se le suman 230 hasta formar un muro, y entre todas enseñan el paisaje y su número → principio 2"))
    # los voluntarios: uno por uno llegan por el pasto con su computadora
    import random
    RR = random.Random(4); t_v, n = L(w(k, "launched")) - .1, 0
    for i in range(400):
        x, z = RR.uniform(46, 150), RR.uniform(118, 168); y = T.A[int(z) * T.N + int(x)]
        if y < 16 or y > 26 or n >= 18: continue
        q = round(t_v + n * .36, 3); n += 1
        c.append(dict(tipo="ente_mc", modelo="steve", x=round(x, 1), z=round(z, 1), y=y, escala=1.6, rumbo=180 + RR.uniform(-25, 25), t0=q, aparece=q, t1=t_vi, vuelve="los voluntarios que prestan su tarjeta gráfica: llegan de uno en uno"))
    # la vista: alguien parado en el punto exacto y la cámara gira desde sus ojos
    c.append(dict(tipo="ente_mc", modelo="steve", x=V0[0], z=V0[2] + .5, y=27, rumbo=0, t0=round(t_vi + .1, 3), aparece=round(t_vi + .1, 3), ancla="punto", camina=[[L(w(e, "walk")) - .3, V0[0], V0[2] + .5], [L(T.t1) - .1, V0[0] + 1.5, V0[2] - 7.5]], vuelve="el que por fin se para en 61, 75, −69"))
    c.append(dict(tipo="particulas_mc", grupos=[dict(clase="brillo", centro=[V0[0], 28, V0[2] + .5], radio=1.6, alto=6, t0=t_vi + .1, dur=1.6, n=90, color=[1, .85, .35], tamK=2)]))
    c.append(dict(tipo="ambiente", niebla=dict(color="#b4cff8", densidad=[[0, .001], [t_vi, .001], [t_vi + 1.5, .003], [L(T.t1), .003]])))
    P = T.camP; q = lambda x: x + T.t0  # noqa: E731
    # «ninety-three DAYS … into twenty-four HOURS»: el sol da vueltas, cada vez más aprisa
    dd = L(w(d, "about")); horas = [[0, "dia"], [dd - .3, "dia"]]; x = dd - .3; paso = 1.0
    while x + paso * 2 < t_vi - .4:
        horas += [[round(x + paso * .5, 3), "dorada"], [round(x + paso, 3), "noche"], [round(x + paso * 1.5, 3), "dorada"], [round(x + paso * 2, 3), "dia"]]; x += paso * 2; paso *= .82
    horas.append([round(max(x + .1, t_vi - .2), 3), "dia"])
    cam = [P(T.t0, [96, 30, 96], 190, 34, 8), P(w(a, "had"), [96, 42, 96], 92, 10, 14), P(w(a, "six") + 1.0, [98, 44, 96], 150, 8, -4), P(q(t_zo) + .8, [96, 38, 96], 176, 22, -10), P(q(t_la) + .6, CEN, 200, 30, -14),
           P(w(b, "north"), CEN, 178, 27, -28), P(w(b, "camera") + .2, CEN, 150, 24, -22), P(w(b, "colors"), [96, 14, 92], 190, 52, -8), P(w(b, "biomes") + .4, [96, 14, 94], 178, 56, 4),
           P(q(t_pc) + .4, [96, 63.5, PZ], 19, 4, 10), P(w(k, "launched"), [96, 62, PZ], 30, 6, 4), P(w(k, "boinc"), [98, 26, 138], 74, 14, -10), P(w(k, "lend"), [94, 24, 142], 56, 9, -16), P(q(t_mas), [96, 50, PZ], 110, 5, -10), P(w(s, "joined") + .4, [96, 62, PZ], 158, 1, -14),
           P(q(t_num) - .4, [96, 63, PZ], 128, 0, 6), P(q(t_num) + 1.2, [96, 63.5, PZ], 112, -2, 2), P(w(d, "days") + .3, [96, 56, PZ], 150, 7, -12), P(w(d, "hours"), [96, 48, 110], 176, 14, -18),
           P(q(t_vi) + .5, [V0[0], 29, V0[2]], 60, 16, -10), P(w(e, "minus"), [V0[0], 28.4, V0[2]], 13, 8, 16), P(w(e, "minus") + .9, [V0[0], 28.6, V0[2]], 10, 5, 10), P(w(e, "walk"), [V0[0], 29.5, V0[2] - 4], 20, 5, -6), P(T.t1, [V0[0], 31, V0[2] - 10], 46, 9, -24)]
    T.escribe(c, cam, hora=horas, sol=[-62, 58, 46], desenfoque=[[0, 2], [t_la, 2], [t_num - .5, 1], [t_vi, 2], [L(w(e, "minus")), 5], [L(T.t1), 3.5]], aire=dict(nubesY=90, nubes=.7))


# ================================================================================================== T15 · (tradicion_9-10) la cámara enterrada
def T15():
    T = Toma("T15"); L = T.L; a, b = "tradicion_9", "tradicion_10"; F = json.load(open(os.path.join(AQUI, "voxel", "T15_focos.json"), encoding="utf-8"))
    t_ab, t_ox, t_sem, t_oro = L(w(a, "underground")) - .55, L(w(b, "copper")) - .75, L(w(b, "seed")) - .1, L(w(b, "arrangements")) - .5
    c = [mapa("T15"),
         zona("T15", "«the camera was UNDERGROUND, inside a TRIAL CHAMBER» → un prado cualquiera se abre en el centro y abajo está la cámara de toba y cobre → principio 2", [[.05, "un prado cualquiera"], [t_ab, "el techo se abre"]], hondo=30, sube0=-.3, hunde=round(t_sem + .55, 3), hundeK=.1)]
    c.append(dict(tipo="focos_mc", puntos=F, t0=round(t_ox, 3), de=round(t_ab, 3), paso=.55, op=1, t1=round(t_sem + .55, 3), ancla="focos", estrella="«how much the COPPER BULBS on the walls had OXIDIZED» → los focos pasan de naranja a verde, cada uno hasta donde le toca → principio 2"))
    c.append(dict(tipo="particulas_mc", grupos=[dict(clase="llama", fuentes=[[62.6, 7.2, 62.6], [65.4, 7.2, 65.4], [62.6, 7.2, 65.4], [65.4, 7.2, 62.6]], t0=t_ab + .3, t1=t_sem, cada=.16),
                                                dict(clase="brillo", centro=[64, 7, 64], radio=2, alto=3, t0=round(L(w(a, "inside")) + .3, 3), dur=2.5, n=120, color=[1, .55, .2], tamK=1.6), dict(clase="humo", centro=[64, 22, 64], radio=18, alto=3, t0=t_ab, dur=.8, n=130, vida=1.3, vel=2.2, tam=2.6, gris=.6)]))
    c.append(dict(tipo="planos_mc", en=[64, 0, 66], n=26, cols=7, paso=15, t0=round(t_sem + .95, 3), tb=round(t_oro, 3), buena=17, ancla="plano",
                  puntos=[dict(t=round(L(w(b, "layout")) + .2, 3), que="se llenan los planos"), dict(t=round(t_oro, 3), que="una de las 26 se enciende")], estrella="«one of TWENTY-SIX possible arrangements» → 26 maquetas de la misma cámara, cada una con otra distribución, y una sola se vuelve de oro → principio 2"))
    c.append(dict(tipo="ambiente", niebla=dict(color="#b4cff8", densidad=[[0, .0012], [L(T.t1), .0012]])))
    P = T.camP
    cam = [P(T.t0, [64, 22, 64], 120, 22, -14), P(w(a, "trick"), [64, 24, 64], 92, 28, -4), P(w(a, "camera"), [64, 22, 64], 78, 46, 6), P(w(a, "underground") + .5, [64, 14, 64], 64, 50, 12), P(w(a, "chamber") + .1, [64, 8, 61], 20, 32, 16), P(w(b, "coordinates"), [64, 9, 56], 22, 14, 8),
           P(w(b, "copper"), [62, 10.5, 46], 17, 3, 10), P(w(b, "oxidized"), [66, 10.5, 45], 15, 1, -10), P(w(b, "seed") - .1, [66, 10.5, 45], 18, 5, -16), P(w(b, "seed") + .45, [65, 10, 50], 40, 32, -14), P(w(b, "layout") + .5, [64, 2, 68], 116, 44, -8), P(w(b, "twenty-six") + .1, [64, 2, 68], 104, 40, 6), P(T.t1, [66, 3, 69], 98, 38, 12)]
    T.escribe(c, cam, sol=[-52, 74, 40], desenfoque=[[0, 3], [t_ab, 3], [L(w(b, "copper")), 5], [t_sem + .5, 3], [L(T.t1), 3]], aire=dict(nubesY=58), vida=False)


# ================================================================================================== T13 · (vacia_1-2) la cueva de hielo y los 320 km
def T13():
    T = Toma("T13"); L = T.L; a, b = "vacia_1", "vacia_2"; CX, CZ = 44, 88
    t_hu, t_em, t_km = L(w(a, "hunter")) - .2, L(w(a, "emerald")) - .3, L(w(b, "three")) - .25
    ES = TD.MENA                                                   # empotrada en la pared del fondo, junto a la boca
    c = [mapa("T13"),
         zona("T13", "«a frozen CAVE full of ICE» → la cámara nace dentro de la cueva helada, entre carámbanos → principio 1", [[L(w(a, "frozen")) - .3, "los carámbanos crecen del techo"], [L(w(a, "ice")), "más hielo"]] + [[L(w(a, "three")) - .6 + i * .2, f"témpano {i + 1}"] for i in range(3)], hondo=30, sube0=-100),
         dict(tipo="ente_mc", modelo="steve", x=46, z=80, y=12, rumbo=160, t0=round(t_hu, 3), aparece=round(t_hu, 3), camina=[[t_hu + .5, 46, 80], [L(w(a, "three")) - .4, 51, 69]], ancla="cazador", vuelve="«a hunter called Pavloh»: el cazador entra a la cueva"),
         dict(tipo="lecho_mc", puntos=[[ES[0] + .5, ES[1] + .5, ES[2] + .52, round(t_em, 3)]], bloque="emerald_ore", tam=1.04, brillo=1, t0=round(t_em, 3), ancla="esmeralda", vuelve="un bloque suelto encendido, como los de la hilera de T8, pero aquí es UNO y es la pista", estrella="«a single EMERALD ORE» → en toda la escena solo hay un bloque verde, y se enciende → principio 1"),
         dict(tipo="fila_mapas_mc", en=[123, .4, 64], dir=[1, -.5], n=320, lado=13, t0=round(t_km, 3), dur=2.1, ancla="fila",
              puntos=[dict(t=round(t_km + q, 3), que="kilómetros") for q in (0, .7, 1.4)], estrella="«320 KILOMETERS from spawn» → 320 mapas, uno por kilómetro, tendidos en fila hasta perderse → principio 2")]
    c.append(dict(tipo="particulas_mc", grupos=[dict(clase="brillo", centro=[CX, 20, CZ], radio=15, alto=18, t0=0, dur=t_em, n=170, color=[.75, .92, 1], tamK=1.1), dict(clase="brillo", centro=[ES[0] + .5, ES[1], ES[2] + 1.4], radio=1, alto=2, t0=t_em, dur=2, n=60, color=[.3, 1, .5], tamK=1.4)]))
    c.append(dict(tipo="ambiente", niebla=dict(color="#a9d4f2", densidad=[[0, .010], [t_em, .006], [t_km, .0022], [L(T.t1), .0016]])))
    P = T.camP
    EM, FU = [ES[0] + .5, ES[1] + .7, ES[2] + 1], [50, 22, 30]       # la mena · los tres témpanos por la boca
    cam = [P(T.t0, [43, 19, 84], 14, -5, -14, 52), P(w(a, "panorama") + .3, [43, 19, 82], 14, -4, 6, 52), P(w(a, "ice"), [46, 18, 79], 16, -1, 18, 48), P(w(a, "hunter"), [46, 15.5, 78], 14, 4, 6, 44), P(w(a, "tracked") + .3, [49.5, 14.6, 69], 17, 7, 2, 46), P(w(a, "three") + .1, FU, 33, 1, 1, 61), P(w(a, "icebergs") + .6, FU, 33, 1, 1, 61),
           P(t_em + T.t0 + .3, EM, 13, 4, 10), P(w(a, "ore", fin=True) + .3, EM, 9.5, 3, -4), P(t_km + T.t0 - .1, EM, 9, 3, -5), P(t_km + T.t0 + .25, [48, 13, 80], 40, 22, -8), P(t_km + T.t0 + .9, [80, 6, 70], 150, 32, -14), P(w(b, "kilometers") + .3, [120, 6, 40], 270, 27, -18), P(T.t1, [140, 6, 24], 350, 24, -18)]
    T.escribe(c, cam, sol=[-62, 58, 46], desenfoque=[[0, 3], [t_em - .4, 3], [t_em, 6], [t_km, 2], [L(T.t1), 1.5]], aire=dict(nubesY=60), far=4000)


TOMAS = {"T1": T1, "T2": T2, "T3": T3, "T4": T4, "T5": T5, "T6caras": T6caras, "T6": T6, "T7": T7, "T8": T8, "T9": T9, "T10": T10, "T11": T11, "T12": T12, "T13": T13, "T14": T14, "T15": T15}


if __name__ == "__main__":
    for t in [a for a in sys.argv[1:] if a in TOMAS] or list(TOMAS):
        TOMAS[t]()
