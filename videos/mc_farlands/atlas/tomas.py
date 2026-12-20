# -*- coding: utf-8 -*-
"""mc_farlands · las tomas Atlas VOXEL (docs/estilo_atlas3d.md §11; receta _ref_forsaken §8.16). Gavilán, 19-dic-2026.
  python videos/mc_farlands/atlas/tomas.py [T1 …]   → atlas/tomas/<T>.json
Coordenadas en BLOQUES del mundo REAL (x este, y arriba, z sur; el muro de las Far Lands al NORTE, z < 46; el camino en x = 66
hacia el norte); tiempos amarrados a palabras de la voz (tiempos.w) y pasados a tiempo local de la toma. Mundos horneados por
mundos.py (mismo tomas_def). Zona libre de 3D que tape: esquina sup. izq. (F3) y tercio superior centrado (/title) los pone
mc-video en 2D."""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from tiempos import w, f, PROVISIONAL  # noqa: E402
import tomas_def as TD  # noqa: E402
import mundos as MU  # noqa: E402

R = "/videos/mc_farlands/atlas"
W_, H_ = 1920, 1080
GIRO_MAX = 35.0
Y0 = .002
N = 128
B = MU.Borde
PX = B.CAMINO_Z + .0                    # el camino ocupa x 65-66: su eje en x = 66,0


class Toma:
    def __init__(self, nombre, archivo=None):
        self.n = nombre
        self.t0, self.t1 = TD.TOMAS[nombre]
        self.ZJ = json.load(open(os.path.join(AQUI, "voxel", (archivo or nombre) + ".json"), encoding="utf-8"))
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
        for c in capas:     # §R58: Steve y Wolfie son los PROTAGONISTAS que la voz vuelve a nombrar (modelo/PNJ, no un efecto)
            if c.get("tipo") == "ente_mc":
                c.setdefault("vuelve", f"{c.get('modelo')}: el protagonista que la voz vuelve a nombrar")
        if PROVISIONAL:
            EX["provisional"] = "tiempos de los wav (sin timeline.json): rehacer al salir `tiempo`"
        EX.update(ancho=W_, alto=H_, de=0, a=round(self.t1 - self.t0, 3), capas=capas, camara=camara)
        os.makedirs(os.path.join(AQUI, "tomas"), exist_ok=True)
        json.dump(EX, open(os.path.join(AQUI, "tomas", self.n + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(self.n, round(self.t1 - self.t0, 2), "s", len(capas), "capas", len(camara), "llaves")


def poof(T, x, y, z, t, n=22, semilla=1):
    """el «poof» del juego cuando un ente aparece o se va: humo blanco que se abre."""
    return dict(clase="humo", centro=[x, y + .9, z], radio=.55, alto=1.6, t0=T.L(t), dur=.25, n=n, vida=1.0, vel=.9,
                tam=.75, gris=.88, semilla=semilla)


# ================================================================================================== T1 · gancho (intro_0-5)
def T1():
    T = Toma("T1")
    L = T.L
    K = TD.T1_tiempos()
    M = json.load(open(os.path.join(AQUI, "voxel", "T1m.json"), encoding="utf-8"))
    CAS = sorted(M["cascadas"], key=lambda q: abs(q[0] - PX))          # [(x, y del hueco, z de la cara)]
    g = lambda x, z: T.suelo(x, z)                                      # noqa: E731
    gy = g(66, 90)
    FACE = B.BORDE - .5                                                 # cara del muro (z)
    t_fin = T.t1
    hunde_fin = L(w("intro_5", "edge")) - .6                            # «the broken EDGE»: todo vuelve al mapa (limpio antes del corte)
    t_then = L(w("intro_4", "then"))
    t_back = L(w("intro_4", "put") - .35)                                # 19-dic: brota ya en «PUT» (antes «back»: 1,5 s vacíos)
    sube_muro = K["t_muro"] - 2.2                                       # tomas_def._T1m (ZonaMuro.t0)
    desf = round(t_back - sube_muro, 3)                                 # la misma malla del muro vuelve a brotar en «BACK»
    c = [dict(tipo="mapa", textura=f"{R}/voxel/T1_mapa.jpg", segs=8, relieve=0, falda=False),
         dict(tipo="voxel", datos=f"{R}/voxel/T1.json", id="zona", hondo=16, sube0=K["t0"], hunde=hunde_fin, hundeK=.25,
              _horneados=[[round(K["t0"] + 1.5, 2), "chunks que cargan delante"], [round(K["t0"] + 3.5, 2), "chunks"],
                          [round(K["t0"] + 5.5, 2), "el frente llega al borde"],
                          [K["t_anios"], "los árboles crecen junto al camino"],
                          [hunde_fin, "«the broken EDGE»: el mundo se hunde de vuelta en el mapa"]],
              estrella="«WALK in a STRAIGHT LINE» → el mundo CARGA por chunks delante del que camina, a lo largo del camino "
                       "→ principio 1"),
         dict(tipo="voxel", datos=f"{R}/voxel/T1m.json", id="muro", hondo=16, sube0=sube_muro, hunde=t_then, hundeK=.2,
              hondoHunde=100,
              _horneados=[[K["t_muro"], "la pared sube fila a fila"], [K["t_casc"], "caen las cascadas"],
                          [t_then, "la pared se hunde"]],
              estrella="«a WALL of stone RISES to the top of the SKY» → la pared sube fila a fila hasta el techo del mundo "
                       "→ principio 1"),
         dict(tipo="voxel", datos=f"{R}/voxel/T1m.json", id="muro2", hondo=95, sube0=sube_muro, desfase=desf, popAdelanto=1e6,
              hunde=round(hunde_fin - desf, 3), hundeK=.2,
              _horneados=[[t_back, "la pared vuelve a brotar en columnas"]],
              estrella="«Mojang quietly PUT the bug BACK» → la pared se hundió en el mapa y vuelve a BROTAR en columnas desde "
                       "el camino hacia los lados → principio 2")]
    # --- Steve: aparece en «He was WRONG» (poof) lejos en el camino; Wolfie a su lado en «STARTED»; caminan al norte
    t_wrong = w("intro_2", "wrong")
    t_ini = w("intro_3", "walking") - .2
    t_para = w("intro_4", "then") + .6
    z0, z1 = 100.5, 64.5
    SX, LX = 65.6, 67.7                                                 # Wolfie a 2 bloques y un paso adelante: su letrero no tapa a Steve
    def zs(t):                                                          # noqa: E306
        k = min(1, max(0, (t - t_ini) / (t_para - t_ini)))
        return z0 + (z1 - z0) * k
    c.append(dict(tipo="ente_mc", modelo="steve", x=SX, z=z0, rumbo=0, giraDesde=L(t_ini) - .35,       # de frente a cámara,
                  t0=L(t_wrong) - .05, aparece=L(t_wrong) - .05,                                       # gira al echar a andar
                  camina=[[L(t_ini), SX, z0], [L(t_para), SX, z1]], ancla="steve", anclaPies="steve_pies", t1=hunde_fin + .3,
                  mira=[L(t_wrong) + .5, L(t_ini) + .2],                       # voltea a la cámara (se le ve la cara) antes de andar
                  estrella="«He was WRONG» → un jugador aparece de golpe en el camino vacío → principio 2"))
    t_lobo = w("intro_3", "started") - .1
    c.append(dict(tipo="ente_mc", modelo="lobo_manso", nombre="Wolfie", nombreTam=.04, x=LX, z=z0 - 1, rumbo=180,
                  t0=L(t_lobo), aparece=L(t_lobo), camina=[[L(t_ini) + .15, LX, z0 - 1], [L(t_para) + .1, LX, z1 - 1]], t1=hunde_fin + .3,
                  ancla="wolfie",
                  estrella="«one player STARTED WALKING» → Wolfie salta a su lado con su nametag y echan a andar → principio 2"))
    # --- el libro de Notch: «the man who created the game WROTE that nobody would ever walk there»
    t_wrote = w("intro_2", "wrote") - .1
    BK = (PX, gy + 2.6, 60.5)
    c.append(dict(tipo="item_mc", png="item/writable_book.png", en=list(BK), tam=1.3, flota=True, aparece=L(t_wrote),
                  op=[[L(t_wrote) - .1, 0], [L(t_wrote), 1], [L(t_wrong) - .75, 1], [L(t_wrong) - .6, 0]],
                  estrella="«he WROTE» → el libro y pluma del juego brota flotando sobre el camino, frente al muro → principio 1"))
    G = [poof(T, SX, g(65, 100), z0, t_wrong, n=26, semilla=2),
         poof(T, LX, g(66, 99), z0 - 1, t_lobo, n=10, semilla=3),
         poof(T, BK[0], BK[1] - 1.2, BK[2], t_wrong - .65, n=14, semilla=4)]          # el libro se va ANTES que aparezca Steve
    # --- «raised more than half a million DOLLARS for charity ON THE WAY»: esmeraldas (la moneda del juego) brotan por el
    # camino ya andado, de Steve hacia atrás
    t_dol = w("intro_3", "dollars") - .15
    zd = zs(t_dol)
    for i in range(16):
        z = zd + 2.2 + i * 1.5
        c.append(dict(tipo="item_mc", png="item/emerald.png", en=[PX - .5 + (.45 if i % 2 else -.45), g(65, int(z)) + .6, z],
                      tam=1.15, flota=True, fase=i * .7, aparece=L(t_dol) + i * .05,
                      op=[[L(t_dol) - .1, 0], [L(t_dol) + i * .06, 1], [t_then - .2, 1], [t_then + .2, 0]],
                      **({"estrella": "«half a million DOLLARS for charity ON THE WAY» → una estela de esmeraldas brota en el "
                                      "camino que ya anduvieron → principio 1"} if i == 0 else {})))
    # --- bruma blanca al pie de cada cascada (donde el agua cae a la charca)
    for i, (x, y, zc) in enumerate(CAS):
        G.append(dict(clase="humo", centro=[x + 1, B.MAR + .4, zc + 1.6], radio=1.2, alto=.6, t0=K["t_casc"] + .8,
                      dur=L(w("intro_2", "nobody")) - K["t_casc"] - .8, n=50, vida=1.6, vel=.35, abre=.6, tam=1.3, gris=.92, alfa=.45,
                      semilla=30 + i))
    c.append(dict(tipo="particulas_mc", grupos=G))
    OPC = [[K["t0"] + .6, 0], [K["t0"] + 1.6, 1], [hunde_fin - .3, 1], [hunde_fin + .6, 0]]
    c.append(dict(tipo="cielo_mc", dir=[35, 50, 70], solTam=46, nubesY=95, nubesTam=900, pixel=7.3, viento=.0012, op=OPC))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#6f8fd0", abajo="#c9d8e6", op=OPC),
                  niebla=dict(color="#c4d2de", densidad=[[K["t0"], 0], [K["t0"] + 1.2, .004], [hunde_fin, .004],
                                                         [hunde_fin + .8, 0]])))
    # --- cámara
    # intro_0: del mapa baja al camino y AVANZA detrás del frente de chunks que cargan · «stops making SENSE»: se frena donde
    # el mundo se acaba (el papel del mapa) · intro_1: a ras, sube la vista con la pared hasta el techo · «full of HOLES»: de
    # lado por la cara · «WATERFALLS»: a la cascada · intro_2: el libro · «NOBODY would ever walk there»: vista aérea del camino
    # vacío · «WRONG»: Steve aparece · intro_3: al lado de los dos, caminando · «YEARS»: se abre (los árboles crecen) ·
    # «DOLLARS»: la estela · intro_4: plano general, la pared se hunde y vuelve · intro_5: sube sobre la pared → el mapa
    ca = CAS[0] if CAS else (60, 40, B.BORDE - 1)
    cam = [T.alto(0, 64, 70, 92, 58, -4),
           T.alto(w("intro_0", "walk") + .05, 66, 96, 74, 50, -2),
           T.cam(w("intro_0", "straight"), PX, 112, gy + 2, 24, 18, 0),
           T.cam(w("intro_0", "old"), PX, 100, gy + 1.8, 12, 7, 0),
           T.cam(w("intro_0", "twelve"), PX, 80, gy + 1.8, 11, 5, 0),
           T.cam(w("intro_0", "stops"), PX, 54, gy + 1.8, 12, 5, 0),
           T.cam(w("intro_0", "sense", fin=True) + .2, PX, 40, 13, 20, 9, 4),
           T.cam(w("intro_1", "rises") - .1, PX, B.BORDE, 18, 40, 6, 3),
           T.cam(w("intro_1", "sky", fin=True) + .1, PX, B.BORDE, 60, 50, -30, 0),
           T.cam(w("intro_1", "holes"), 48, B.BORDE, 40, 30, 4, -28),
           T.cam(w("intro_1", "waterfalls") + .3, ca[0] + .5, ca[2], ca[1] - 8, 26, 4, 10),
           T.cam(w("intro_1", "nowhere", fin=True), ca[0] + .5, ca[2], ca[1] - 12, 34, 10, 16),
           T.cam(w("intro_2", "created"), BK[0], BK[2], BK[1], 16, 12, 18),
           T.cam(w("intro_2", "wrote") + .4, BK[0], BK[2], BK[1], 6, 8, 10),
           T.cam(w("intro_2", "nobody") + .2, PX, 80, gy, 64, 46, 0),
           T.cam(w("intro_2", "wrong", fin=True) + .3, PX, 96, gy, 40, 36, 2),
           T.cam(t_lobo + .4, SX + .6, z0 - 1.5, gy + 1.3, 8, 8, 22),                   # a ras, 3/4: Steve mira a cámara
           T.cam(t_ini + .3, SX + .6, zs(t_ini) - 2, gy + 1.2, 11, 12, 26),
           T.cam(w("intro_3", "years"), PX, zs(w("intro_3", "years")) + 4, gy + 2, 24, 20, 30),
           T.cam(w("intro_3", "dollars") + .2, PX, zs(w("intro_3", "dollars")) + 3, gy + 1, 22, 42, 4),     # desde arriba del
           T.cam(w("intro_3", "way", fin=True), SX, zs(w("intro_3", "way")) + 2, gy + 1, 24, 40, -8),      # camino: sin copas
           T.cam(w("intro_4", "then"), PX, 60, 12, 66, 46, -10),                     # el mapa llena el cuadro
           T.cam(w("intro_4", "back") + 1.0, PX, 46, 38, 84, 16, -8),
           T.cam(w("intro_5", "history"), 64, 34, 50, 80, 34, 6),
           T.cam(w("intro_5", "lands", fin=True), 64, 40, 30, 120, 48, 4),
           T.alto(T.t0 + hunde_fin + .9, 64, 70, 80, 54, 0),
           T.alto(T.t1, 64, 70, 92, 57, -2)]
    DOF = [[0, 16], [K["t0"], 8], [K["t0"] + 1.4, 4], [L(w("intro_0", "straight")), 3], [hunde_fin, 3], [hunde_fin + .6, 7],
           [L(t_fin), 15]]
    T.escribe(c, cam, sol=[35, 50, 70], fondo="#2b2a26", ambientacion=dict(sol=1.1, relleno=.6), desenfoque=DOF,
              focoRango=.2, nearAuto=True,
              estrella=["«with WATERFALLS pouring out of NOWHERE» → el agua cae de los huecos de la cara (horneado) → principio 1",
                        "«fourteen and a half YEARS later» → los árboles crecen a lo largo del camino detrás de ellos "
                        "(horneado) → principio 1"],
              anclas=dict(muro=[*T.uv(PX, B.BORDE), T.yw(60)], zona_mapa=[*T.uv(64, 70), .3]))



# ================================================================================================== T2 · ruido_1-9 (95 s)
def T2():
    T = Toma("T2")
    L = T.L
    K = TD.T2_tiempos()
    J = {n: json.load(open(os.path.join(AQUI, "voxel", n + ".json"), encoding="utf-8")) for n in ("T2e", "T2p")}
    RU = MU.Ruido
    HX, HZ, HR = RU.HOJAS
    TX, TY, TL = J["T2e"]["tunel"]
    BASES = J["T2p"]["capas_pila"]
    PZ = (15, 22)
    hunde_fin = L(w("ruido_9", "blocks") + .3)
    sub = -1e8                                                          # piezas que no brotan del papel: solo «pop»
    c = [dict(tipo="mapa", textura=f"{R}/voxel/T2_mapa.jpg", segs=8, relieve=0, falda=False),
         dict(tipo="voxel", datos=f"{R}/voxel/T2.json", id="zona", hondo=16, sube0=K["t_suelo"], hunde=hunde_fin, hundeK=.25,
              _horneados=[[K["t_suelo"] + 1.5, "la llanura de Infdev brota"],
                          [hunde_fin, "todo se hunde de vuelta en el mapa"]],
              estrella="«the TERRAIN comes from noise» → la llanura de Infdev brota del mapa → principio 1"),
         dict(tipo="voxel", datos=f"{R}/voxel/T2h.json", id="hojas", hondo=16, sube0=sub,
              _horneados=[[K["t_hojas"] + i * 4 * K["hojas_paso"], f"lámina de ruido {4 * i + 1}"] for i in range(4)],
              estrella="«SIXTEEN LAYERS of it, called octaves, STACKED» → 16 láminas de ruido en lana (blanco alto, negro "
                       "bajo) se apilan una sobre otra, de grano grueso a fino → principio 1"),
         dict(tipo="voxel", datos=f"{R}/voxel/T2c.json", id="cubo", hondo=16, sube0=sub,
              _horneados=[[K["t_cubo"], "el barrido baja por el cubo"], [K["t_cubo"] + 13 * K["cubo_paso"], "piedra o aire"]],
              estrella="«for every POINT the game asks: STONE, or AIR?» → un plano barre un cubo de vidrio de arriba abajo y "
                       "cada celda se queda piedra o se va → principio 4"),
         dict(tipo="voxel", datos=f"{R}/voxel/T2b.json", id="barras", hondo=16, sube0=sub,
              _horneados=[[K["t_barras"], "barras que crecen"], [K["t_barras"] + 2.5, "barras"], [K["t_techo"], "el techo"],
                          [K["t_lin_z"], "la frontera z se dibuja"], [K["t_regla"], "la regla baja del techo al bedrock"],
                          [K["t_lin_x"], "la frontera x: la esquina"], [K["t_lin_y"], "la tercera frontera, hacia arriba"]],
              estrella="«the further you walk, the BIGGER the numbers… a hard CEILING» → columnas de oro crecen hacia el "
                       "norte y se aplastan contra una losa de bedrock → principio 3"),
         dict(tipo="voxel", datos=f"{R}/voxel/T2e.json", id="edge", hondo=16, sube0=sub, hunde=hunde_fin, hundeK=.1,
              _horneados=[[K["t_perfil"], "el perfil de la frontera"], [K["t_ext"], "se copia hacia el norte"],
                          [K["t_ext"] + 1.6, "la copia llega al horizonte"],
                          [K["t_queso"], "agujeros de queso"], [K["t_antorchas"], "antorchas en el túnel"],
                          [K["t_orilla"], "árboles en la orilla"]],
              estrella="«the same noise REPEATS, STRETCHED in one direction FOREVER» → el perfil de la frontera se copia "
                       "rebanada a rebanada hacia el norte hasta el horizonte → principio 2"),
         dict(tipo="voxel", datos=f"{R}/voxel/T2p.json", id="pila", hondo=-60, sube0=K["t_pila"], hunde=hunde_fin, hundeK=.1,
              _horneados=[[K["t_pila"], "caen las capas"], [K["t_agua"], "capas inundadas"], [K["t_pozo"], "el abismo"]],
              estrella="«five to seven LAYERS of land PILED on top of each other» → seis capas de tierra caen del cielo y se "
                       "apilan hasta el techo → principio 2"),
         dict(tipo="voxel", datos=f"{R}/voxel/T2r.json", id="relleno", hondo=16, sube0=sub, hunde=hunde_fin, hundeK=.1,
              _horneados=[[K["t_relleno"], "el mundo se llena de piedra"],
                          [K["t_relleno"] + 1.6, "la piedra llega al sur"]],
              estrella="«turned the whole world into SOLID STONE» → pilares de piedra llenan el aire del sur, chunk a chunk "
                       "→ principio 2")]
    # «right after that MARCH 2010 rewrite»: el reloj del juego flota sobre la llanura (el tiempo de la historia)
    t_mar = L(w("ruido_9", "march") - .1)
    c.append(dict(tipo="item_mc", png="item/clock_00.png", en=[78.5, 46, 70.5], tam=9, flota=True, aparece=t_mar,
                  op=[[t_mar - .1, 0], [t_mar, 1], [K["t_relleno"] - .2, 1], [K["t_relleno"] + .2, 0]],
                  estrella="«right after that MARCH 2010 rewrite» → el reloj del juego brota y gira sobre la llanura → "
                           "principio 1"))
    # «effectively IMPOSSIBLE to reach»: el ícono de la barrera del juego flota sobre el pozo
    t_imp = L(w("ruido_8", "impossible") - .1)
    c.append(dict(tipo="item_mc", png="item/barrier.png", mundo="pila", en=[PZ[0] + .5, RU.TECHO - 4, PZ[1] + .5], tam=9,
                  flota=True, aparece=t_imp, op=[[t_imp - .1, 0], [t_imp, 1], [hunde_fin - .3, 1], [hunde_fin, 0]],
                  estrella="«effectively IMPOSSIBLE to reach» → el ícono de la barrera del juego brota sobre el abismo → "
                           "principio 1"))
    G = []
    for i, (qx, qy) in enumerate(J["T2e"]["quesos"]):                   # polvo al abrirse cada agujero
        G.append(dict(clase="humo", centro=[qx + 1, qy, RU.BORDE + .3], radio=.8, alto=1.4, t0=K["t_queso"] + i * .08,
                      dur=.15, n=10, vida=.9, vel=.6, tam=.8, gris=.62, semilla=40 + i))
    for i in range(6):                                                  # cada capa del Stack levanta polvo al caer
        G.append(dict(clase="humo", centro=[15, BASES[i] + 2, 22], radio=12, alto=2, t0=K["t_pila"] + i * K["pila_paso"] + .55,
                      dur=.2, n=40, vida=1.3, vel=.8, abre=1.4, tam=1.6, gris=.7, alfa=.6, semilla=60 + i))
    G.append(dict(clase="humo", centro=[PZ[0], 4, PZ[1]], radio=4, alto=60, t0=K["t_pozo"], dur=1.2, n=70, vida=1.6,
                  vel=.5, tam=1.6, gris=.25, alfa=.7, semilla=80))
    c.append(dict(tipo="particulas_mc", mundo="edge", grupos=G))
    for k in (2, 12, 22, 32):                                           # las antorchas del túnel alumbran de verdad
        if k < TL:
            u, v = T.uv(TX + .5, RU.BORDE - 1 - k + .5)
            tk = K["t_antorchas"] + (k - 2) // 5 * .22
            c.append(dict(tipo="luz", u=u, v=v, dy=T.yw(TY + .8), color="#ffb25a", dist=5, decae=1.6,
                          intensidad=[[tk, 0], [tk + .2, 2.2], [hunde_fin, 2.2], [hunde_fin + .2, 0]]))
    OPC = [[K["t_suelo"] + .6, 0], [K["t_suelo"] + 1.6, 1], [hunde_fin - .3, 1], [hunde_fin + .6, 0]]
    c.append(dict(tipo="cielo_mc", dir=[35, 50, 70], solTam=46, nubesY=95, nubesTam=900, pixel=7.3, viento=.0012, op=OPC))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#6f8fd0", abajo="#c9d8e6", op=OPC),
                  niebla=dict(color="#c4d2de", densidad=[[K["t_suelo"], 0], [K["t_suelo"] + 1.2, .004], [hunde_fin, .004],
                                                         [hunde_fin + .8, 0]])))
    # --- cámara (siempre mirando al norte, giro ≤ 35°): la llanura · las láminas · el cubo · las barras hacia el norte ·
    # la frontera, la extrusión al horizonte · la cara de arriba abajo · los agujeros · dentro del túnel · arriba, la orilla ·
    # en diagonal a la esquina: el Stack · el abismo desde arriba · plano general: el mundo se llena de piedra · el mapa
    cam = [T.alto(T.t0, 90, 92, 92, 58, -4),
           T.alto(w("ruido_1", "rewrite") + .1, 94, 94, 74, 52, -6),
           T.cam(w("ruido_1", "terrain"), HX, HZ, 20, 52, 30, -12),
           T.cam(w("ruido_1", "sixteen"), HX, HZ, 30, 62, 20, -20),
           T.cam(w("ruido_1", "other", fin=True), HX, HZ, 40, 66, 22, -16),
           T.cam(w("ruido_2", "density"), HX, HZ, 30, 56, 22, 12),
           T.cam(w("ruido_2", "question"), HX, HZ, 29, 48, 20, 16),
           T.cam(w("ruido_2", "air", fin=True), HX, HZ, 26, 40, 18, 10),
           T.cam(w("ruido_3", "bigger"), RU.BARRA_X, 98, 18, 52, 18, 26),
           T.cam(w("ruido_3", "ceiling") + .3, RU.BARRA_X, 84, 32, 58, 14, 30),
           T.cam(w("ruido_4", "center"), RU.BARRA_X, 60, 24, 64, 22, 12),
           T.cam(w("ruido_4", "ceiling") + .4, 76, RU.BORDE, 40, 74, 8, 0),
           T.cam(w("ruido_4", "repeats"), 76, RU.BORDE - 6, 40, 80, 16, -8),
           T.cam(w("ruido_4", "forever", fin=True) + .2, 76, 22, 40, 96, 32, -18),
           T.cam(w("ruido_5", "edge"), 76, RU.BORDE, 46, 76, 4, 6),
           T.cam(w("ruido_5", "top"), 76, RU.BORDE, 76, 66, -6, 4),
           T.cam(w("ruido_5", "bedrock"), 76, RU.BORDE, 14, 50, 12, 2),
           T.cam(w("ruido_5", "swiss") + .3, 80, RU.BORDE, 44, 60, 6, -6),
           T.cam(w("ruido_6", "inside") - .1, TX + .5, RU.BORDE + 1, TY + .5, 14, 6, 4),
           T.cam(w("ruido_6", "tunnels"), TX + .5, RU.BORDE - 14, TY + .6, 9, 3, 0),
           T.cam(w("ruido_6", "tunnels", fin=True) + .2, TX + .5, RU.BORDE - 22, TY + .6, 9, 3, 0),
           T.cam(w("ruido_6", "top"), TX + .5, RU.BORDE + 3, TY + 1, 10, 4, 0),       # sale del túnel por la boca (sin atravesar roca)
           T.cam(w("ruido_6", "surface"), 80, 40, 70, 52, 36, 10),
           T.cam(w("ruido_6", "rim", fin=True), 84, 42, 70, 38, 22, -12),
           T.cam(w("ruido_7", "diagonal"), 40, 36, 36, 74, 26, -24),
           T.cam(w("ruido_7", "corner"), 18, 24, 24, 80, 20, -24),             # las capas caen dentro del cuadro
           T.cam(w("ruido_7", "five"), 15, 22, 40, 78, 20, -26),
           T.cam(w("ruido_7", "limit", fin=True), 15, 22, 44, 82, 18, -18),
           T.cam(w("ruido_7", "dry"), 14, 34, BASES[2] + 7, 30, 14, -26),
           T.cam(w("ruido_7", "flooded", fin=True), 16, 30, BASES[4] + 6, 60, 22, -20),
           T.cam(w("ruido_8", "third"), 29, 46, 40, 92, 18, -10),               # la 3.ª frontera sube por la esquina
           T.cam(w("ruido_8", "abyss") + .4, PZ[0], PZ[1], 74, 48, 62, -6),     # por ENCIMA de la pila: el pozo
           T.cam(w("ruido_8", "impossible") + .2, PZ[0], PZ[1], RU.TECHO - 6, 46, 40, -12),   # la barrera al centro
           T.cam(w("ruido_9", "rewrite"), 70, 64, 30, 150, 46, -8),
           T.cam(w("ruido_9", "solid") + .2, 82, 92, 30, 120, 34, 6),
           T.cam(w("ruido_9", "blocks") - .1, 80, 90, 40, 128, 40, 4),
           T.alto(T.t0 + hunde_fin + .8, 80, 84, 82, 54, 0),
           T.alto(T.t1, 80, 84, 92, 57, -2)]
    DOF = [[0, 16], [K["t_suelo"], 8], [K["t_suelo"] + 1.4, 4], [L(w("ruido_1", "terrain")), 3], [hunde_fin, 3],
           [hunde_fin + .6, 7], [L(T.t1), 15]]
    T.escribe(c, cam, sol=[35, 50, 70], fondo="#2b2a26", ambientacion=dict(sol=1.1, relleno=.6), desenfoque=DOF,
              focoRango=.2, nearAuto=True,
              estrella=["«twelve million five hundred fifty thousand blocks from the CENTER» → una línea de piedra "
                        "luminosa se dibuja en el suelo donde el número se desborda (horneado) → principio 1",
                        "«from the TOP of the map all the way DOWN to BEDROCK» → una regla de lana baja del techo del mundo "
                        "al suelo frente a la cara (horneado) → principio 3",
                        "«BOTH directions break at once» → la segunda frontera se dibuja y cierra la esquina (horneado) → "
                        "principio 1",
                        "«all THREE directions break» → la tercera frontera sube vertical desde la esquina hasta el techo "
                        "(horneado) → principio 1",
                        "«Players call it the SWISS CHEESE WALL» → se abren agujeros de lado a lado y se ve el cielo a "
                        "través (horneado) → principio 2",
                        "«Inside, long DARK TUNNELS» → la cámara entra al túnel y las antorchas se encienden una tras otra "
                        "(horneado) → principio 4",
                        "«TREES growing right on the RIM» → crecen árboles en la orilla de arriba (horneado) → principio 1",
                        "«Some are completely FLOODED» → el agua llena dos de las capas (horneado) → principio 1",
                        "«the ABYSS» → un pozo se abre de arriba abajo a través de todas las capas (horneado) → principio 2"],
              anclas=dict(edge=[*T.uv(76, RU.BORDE), T.yw(60)], stack=[*T.uv(15, 22), T.yw(50)], zona_mapa=[*T.uv(80, 84), .3]))


# ================================================================================================== T5 · raro_1-3 (23 s)
def T5():
    T = Toma("T5")
    L = T.L
    K = TD.T5_tiempos()
    J = json.load(open(os.path.join(AQUI, "voxel", "T5.json"), encoding="utf-8"))
    CI = MU.Cima
    RX, RY, RZ = J["rayo"]
    hunde_fin = L(w("raro_3", "time") + .1)
    TX, TY = 94, 26                                                     # el túnel inundado (corre de sur a norte)
    AX, AY = 52, 48                                                     # la cueva de la arena
    c = [dict(tipo="mapa", textura=f"{R}/voxel/T5_mapa.jpg", segs=8, relieve=0, falda=False),
         dict(tipo="voxel", datos=f"{R}/voxel/T5.json", id="zona", hondo=18, sube0=K["t_suelo"], hunde=hunde_fin, hundeK=.2,
              _horneados=[[K["t_suelo"] + 1.2, "las Far Lands estiradas brotan del mapa"],
                          [hunde_fin, "todo vuelve al mapa"]],
              estrella="«Up on the WALL» → las Far Lands brotan del mapa, estiradas de norte a sur (desde arriba, a rayas) → "
                       "principio 1"),
         dict(tipo="voxel", datos=f"{R}/voxel/T5a.json", id="arena", hondo=-K["arena_alto"], sube0=K["t_arena"],
              hunde=hunde_fin - .3, hundeK=.6, op=[[0, 1], [hunde_fin + .1, 1], [hunde_fin + .12, 0]],   # no flota sobre el mapa
              _horneados=[[K["t_arena"], "la arena y la grava caen de los techos"],
                          [K["t_arena"] + 1.3, "siguen cayendo"], [K["t_arena"] + 2.6, "montones en el piso"]],
              estrella="«thousands of blocks of SAND and GRAVEL, all FALLING at the same time» → de todos los techos de "
                       "los cañones cae arena y grava a la vez y se amontona → principio 3")]
    t_lluvia, t_nieve = L(w("raro_1", "rain") - .1), L(w("raro_2", "snow") - .3)
    t_cuevas = L(w("raro_2", "caves"))
    c.append(dict(tipo="lluvia_mc", mundo="zona", area=[28, 36, 84, 92], y=[CI.MAR + 20, 100], n=12000, color="#0b0c0f",
                  op=[[t_lluvia, 0], [t_lluvia + .5, 1], [t_nieve, 1], [t_nieve + .5, 0]], semilla=7,
                  estrella="«rain falls BLACK instead of blue» → la lluvia del juego cae negra sobre las Far Lands → "
                           "principio 1"))
    c.append(dict(tipo="lluvia_mc", mundo="zona", area=[34, 44, 84, 92], y=[CI.MAR + 20, 96], n=6000, nieve=True, vel=1.8,
                  op=[[t_nieve, 0], [t_nieve + .5, 1], [t_cuevas + .3, 1], [t_cuevas + .9, 0]], semilla=8,
                  estrella="«Snow never PILES UP» → cae nieve y el pasto sigue verde: nada se acumula → principio 3"))
    # «LIGHTNING strikes the top, and you can't SEE it»: dos destellos sin rayo sobre la punta más alta; no prende nada
    t_r = L(w("raro_1", "strikes"))
    for xyz_dy, k in ((4, 1), (40, .6)):
        u, v = T.uv(RX + .5, RZ + .5)
        c.append(dict(tipo="luz", u=u, v=v, dy=T.yw(RY + xyz_dy), color="#dfe6ff", dist=140, decae=.6,
                      intensidad=[[t_r - .05, 0], [t_r, 14 * k], [t_r + .12, 0], [t_r + .3, 0], [t_r + .36, 10 * k],
                                  [t_r + .5, 0]]))
    G = [dict(clase="humo", centro=[RX + .5, RY + 1.2, RZ + .5], radio=.5, alto=.6, t0=t_r + .05, dur=.1, n=8, vida=.8,
              vel=.5, tam=.7, gris=.55, semilla=3),
         dict(clase="humo", centro=[RX + .5, RY + 1.2, RZ + .5], radio=.4, alto=.5, t0=L(w("raro_1", "fires") - .2), dur=.1,
              n=6, vida=.9, vel=.4, tam=.6, gris=.6, semilla=4)]
    c.append(dict(tipo="particulas_mc", mundo="zona", grupos=G))
    c.append(dict(tipo="item_mc", png="item/flint_and_steel.png", en=[RX + .5, RY + 3.2, RZ + .5], tam=2.2, flota=True,
                  aparece=L(w("raro_1", "start")),
                  op=[[L(w("raro_1", "start")) - .1, 0], [L(w("raro_1", "start")), 1], [t_nieve - .4, 1], [t_nieve, 0]],
                  estrella="«It doesn't even start FIRES» → el pedernal del juego flota sobre la punta: nada arde → "
                           "principio 1"))
    # «squid are EVERYWHERE»: calamares nadando en el túnel inundado
    import random as _r
    RS = _r.Random(12)
    t_sq = L(w("raro_2", "squid") - .15)
    for i in range(10):
        x, y, z = TX - 5 + RS.random() * 9, 21.2 + RS.random() * 1.8, 58 + i * 3.2 + RS.random() * 2
        c.append(dict(tipo="ente_mc", modelo="calamar", x=round(x, 2), z=round(z, 2), y=round(y, 2),
                      rumbo=RS.randint(0, 359), nada=.25, fase=RS.random() * 6, aparece=round(t_sq + i * .07, 3),
                      t0=round(t_sq + i * .07 - .05, 3), t1=hunde_fin,
                      **({"estrella": "«SQUID are everywhere» → calamares del juego aparecen nadando en todo el túnel "
                                       "inundado → principio 1"} if i == 0 else {})))
    OPC = [[K["t_suelo"] + .4, 0], [K["t_suelo"] + 1.4, 1], [hunde_fin - .3, 1], [hunde_fin + .6, 0]]
    c.append(dict(tipo="cielo_mc", dir=[35, 50, 70], solTam=46, nubesY=95, nubesTam=900, pixel=7.3, viento=.0012,
                  op=[[K["t_suelo"] + .4, 0], [K["t_suelo"] + 1.4, .35], [hunde_fin - .3, .35], [hunde_fin + .6, 0]]))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#3e4552", abajo="#8a919b", op=OPC),       # cielo de tormenta
                  niebla=dict(color="#7d848e", densidad=[[K["t_suelo"], 0], [K["t_suelo"] + 1.2, .006], [hunde_fin, .006],
                                                         [hunde_fin + .8, 0]])))
    # --- cámara (norte arriba, giro ≤ 35°): el mapa a rayas · arriba de las Far Lands con la lluvia negra · la punta del
    # destello · la nieve sobre el pasto · baja al túnel inundado y lo recorre con los calamares · se aleja («not the TERRAIN»)
    # · dentro de la cueva donde llueve arena · vuelve al mapa
    cam = [T.alto(T.t0, 64, 66, 92, 58, -4),
           T.alto(w("raro_1", "up") + .1, 64, 66, 70, 46, -6),
           T.cam(w("raro_1", "wall", fin=True), 52, 66, 50, 80, 44, -10),
           T.cam(w("raro_1", "black"), 50, 60, 52, 62, 40, 6),
           T.cam(w("raro_1", "blue", fin=True), 48, 58, 52, 58, 40, 12),
           T.cam(w("raro_1", "strikes") - .2, RX, RZ, RY, 52, 40, 16),
           T.cam(w("raro_1", "see", fin=True), RX, RZ, RY + 1, 40, 40, 20),
           T.cam(w("raro_1", "fires", fin=True), RX, RZ, RY + 2, 20, 36, 18),
           T.cam(w("raro_2", "piles"), 54, 64, 66, 20, 30, -10),
           T.cam(w("raro_2", "up", fin=True), 58, 70, 62, 26, 34, -18),
           T.cam(w("raro_2", "below"), TX, 96, TY + 4, 30, 24, -6),
           T.cam(w("raro_2", "flooded"), TX, 86, TY - 1.5, 9, 6, -2),
           T.cam(w("raro_2", "squid") + .2, TX, 76, TY - 2.2, 10, 8, 4),
           T.cam(w("raro_2", "everywhere", fin=True) + .3, TX, 66, TY - 2.2, 12, 10, -6),
           T.cam(w("raro_3", "terrain"), 70, 66, 34, 84, 20, -8),
           T.cam(w("raro_3", "thousands") - .2, 48.5, 84, 48, 16, 6, 0),        # DENTRO del túnel recto (aire de z 60 a 127,
           T.cam(w("raro_3", "gravel", fin=True), 48.5, 78, 48, 13, 5, 0),       # techo en y 51): la arena cae delante
           T.cam(w("raro_3", "falling"), 48.5, 96, 48.5, 26, 8, 0),             # retrocede por el túnel (sin tocar el techo)
           T.cam(w("raro_3", "time") - .35, 48.5, 112, 50, 30, 14, 0),          # y sale por su extremo abierto (z > 127)
           T.cam(w("raro_3", "time") - .05, AX + 6, 70, AY + 10, 62, 50, -6),
           T.alto(T.t0 + hunde_fin + .6, 64, 66, 84, 56, -2),
           T.alto(T.t1, 64, 66, 92, 58, -4)]
    DOF = [[0, 16], [K["t_suelo"], 8], [K["t_suelo"] + 1.4, 4], [L(w("raro_1", "black")), 3], [hunde_fin, 3],
           [hunde_fin + .6, 7], [L(T.t1), 15]]
    T.escribe(c, cam, sol=[35, 50, 70], fondo="#2b2a26", ambientacion=dict(sol=.75, relleno=.7), desenfoque=DOF,
              focoRango=.2, nearAuto=True,
              anclas=dict(cima=[*T.uv(RX, RZ), T.yw(RY + 4)], tunel=[*T.uv(TX, 76), T.yw(TY)],
                          zona_mapa=[*T.uv(64, 66), .3]))


# ================================================================================================== T6 · raro_5-7 (28 s)
def T6():
    T = Toma("T6")
    L = T.L
    K = TD.T6_tiempos()
    LE = MU.Lejos()
    crash = K["t_crash"]
    fin = crash + .6
    SX, SZ = 34, 98
    hs = LE.alto(SX, SZ) + 1
    t_ex = L(w("raro_5", "existing"))
    c = [dict(tipo="mapa", textura=f"{R}/voxel/T6_mapa.jpg", segs=8, relieve=0, falda=False),
         dict(tipo="voxel", datos=f"{R}/voxel/T6.json", id="zona", hondo=16, sube0=K["t_llano"], hunde=fin, hundeK=.01,
              _horneados=[[K["t_llano"] + .8, "la llanura de 32 millones brota"], [K["t_antorchas"], "antorchas"],
                          [K["t_farther"], "las Farther Lands brotan del centro"], [K["t_farther"] + 1.2, "llegan a los lados"],
                          [K["t_alfombra"], "la alfombra del mundo normal: 8×8 parcelas"],
                          [K["t_chico"], "se encoge a una parcela de netherrack"], [K["t_nether"], "el mar de lava del Nether"],
                          [K["t_portal1"], "portal 1"], [K["t_portal2"], "portal 2"],
                          [fin, "el juego truena: todo cae de golpe al mapa"]],
              estrella="«one BILLION blocks out… even more STRETCHED» → una segunda pared con los rasgos tres veces más "
                       "grandes brota del centro hacia los lados → principio 2"),
         dict(tipo="ente_mc", modelo="steve", x=SX + .5, camina=[[L(w("raro_5", "thirty-two")), SX + .5, 116.5],
                                                                 [t_ex - .1, SX + .5, SZ + .5]],
              yk=[[t_ex, hs], [t_ex + .25, hs - .4], [t_ex + 1.3, hs - 14]], t0=L(w("raro_5", "thirty-two")) - .05,
              t1=t_ex + 1.4, aparece=L(w("raro_5", "thirty-two")),
              estrella="«blocks STOP EXISTING» → Steve cae a través del suelo: los bloques se ven pero ya no están → "
                       "principio 3"),
         dict(tipo="ente_mc", modelo="creeper", x=46.5, z=95.5, rumbo=-120, materializa=[L(w("raro_5", "no")) - .1,
                                                                                       L(w("raro_5", "mobs"))],
              disuelve=[L(w("raro_5", "spawn")), L(w("raro_5", "spawn")) + .5], t0=L(w("raro_5", "no")) - .15,
              t1=L(w("raro_5", "spawn")) + .6,
              estrella="«NO MOBS spawn» → un creeper empieza a aparecer y se deshace antes de existir → principio 3"),
         dict(tipo="temblor_mc", t0=crash - .25, dur=.9, amp=.9, semilla=6)]
    # «Players call it the FARTHER LANDS»: un letrero del juego clavado al pie de la segunda pared
    t_nom = L(w("raro_6", "players") - .2)
    c.append(dict(tipo="cartel_mc", en=[60, LE.alto(60, 50) + 1, 50], tam=7, giro=0, aparece=t_nom,
                  lineas=["", "Farther Lands", "", ""], op=[[t_nom - .1, 0], [t_nom, 1], [K["t_alfombra"] - .2, 1],
                                                            [K["t_alfombra"] + .1, 0]],
                  estrella="«Players call it the FARTHER LANDS» → un letrero del juego brota al pie de la segunda pared → "
                           "principio 1"))
    OPC = [[K["t_llano"] + .4, 0], [K["t_llano"] + 1.4, 1], [fin - .1, 1], [fin + .5, 0]]
    c.append(dict(tipo="cielo_mc", dir=[35, 50, 70], solTam=46, nubesY=95, nubesTam=900, pixel=7.3, viento=.0012, op=OPC))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#6f8fd0", abajo="#c9d8e6", op=OPC),
                  niebla=dict(color="#c4d2de", color2="#5a1e14", mezcla=[[K["t_alfombra"], 0], [K["t_nether"] + .6, .8]],
                              densidad=[[K["t_llano"], 0], [K["t_llano"] + 1.2, .004], [fin, .004], [fin + .6, 0]])))
    t_luz = L(w("raro_5", "working"))
    noche = [[t_luz - .5, 0], [t_luz, .93], [L(w("raro_6", "billion")), .93], [L(w("raro_6", "billion")) + .8, 0]]
    PX, PZ = LE.PORTAL1
    QX, QZ = LE.PORTAL2
    py = LE.MAR + 7
    cam = [T.alto(T.t0, 64, 76, 92, 58, -4),
           T.alto(w("raro_5", "thirty-two") + .2, 34, 104, 60, 40, -6),
           T.cam(w("raro_5", "million", fin=True), SX + .5, 104, hs + 1, 14, 14, 10),
           T.cam(w("raro_5", "existing"), SX + .5, SZ, hs, 9, 18, 14),
           T.cam(w("raro_5", "no") - .1, 46.5, 95.5, hs + 1, 6.5, 12, 22),          # el creeper grande, a ¼ del cuadro
           T.cam(w("raro_5", "spawn", fin=True), 46, 96, hs + 1, 8, 14, 26),
           T.cam(w("raro_5", "light"), 34, 102, hs, 34, 26, 8),
           T.cam(w("raro_5", "working", fin=True) + .4, 34, 98, hs, 30, 30, 4),
           T.cam(w("raro_6", "one"), 64, 50, 30, 96, 32, 0),                     # el mapa llena el cuadro: la 2.ª pared brota
           T.cam(w("raro_6", "stretched"), 64, 44, 36, 96, 22, -6),
           T.cam(w("raro_6", "players") - .2, 60, 50, LE.alto(60, 50) + 3, 30, 12, -6),   # el letrero, con la pared detrás
           T.cam(w("raro_6", "lands", fin=True) + .2, 72, 40, 36, 70, -8, 10),
           T.cam(w("raro_7", "shortcut"), 96, 92, 14, 70, 44, -6),
           T.cam(w("raro_7", "eight"), 96, 90, 16, 70, 58, -6),                   # el tablero 8×8 entero, desde arriba
           T.cam(w("raro_7", "smaller", fin=True) + .1, 94, 88, 16, 76, 58, -6),   # QUIETA: el tablero se encoge en su sitio
           T.cam(w("raro_7", "so") + .25, 76, 70, 17, 30, 50, -8),                      # y se acerca a la parcela que queda
           T.cam(w("raro_7", "one") + .1, 75.5, 69.5, 17, 28, 48, -8),
           T.cam(w("raro_7", "point") + .2, PX + 3, PZ, py, 30, 12, 12),
           T.cam(w("raro_7", "blocks"), PX + 3, PZ - 20, py, 24, 4, 0),
           T.cam(w("raro_7", "lands", fin=True), PX + 3, 20, 36, 34, -8, 0),
           T.cam(w("raro_7", "step") + .1, QX + 3, QZ, py, 24, 14, -14),
           T.cam(w("raro_7", "nether", 2), QX + 3, QZ, py, 15, 8, -8),
           T.cam(w("raro_7", "crashes") + .2, QX + 3, QZ, py, 17, 14, -8),
           T.alto(T.t0 + fin + .6, 80, 84, 86, 56, -2),
           T.alto(T.t1, 80, 84, 92, 58, -4)]
    DOF = [[0, 16], [K["t_llano"], 8], [K["t_llano"] + 1.4, 4], [L(w("raro_5", "million")), 3], [fin, 3],
           [fin + .6, 7], [L(T.t1), 15]]
    T.escribe(c, cam, sol=[35, 50, 70], fondo="#2b2a26", ambientacion=dict(sol=1.1, relleno=.6), desenfoque=DOF,
              focoRango=.2, nearAuto=True, noche=noche,
              estrella=["«the LIGHT stops working» → se encienden antorchas y aun así todo se queda a oscuras (horneado) "
                        "→ principio 3",
                        "«The Nether is EIGHT TIMES smaller» → una alfombra de 8×8 parcelas del mundo normal se encoge a una "
                        "sola parcela de netherrack (horneado) → principio 3",
                        "«takes you STRAIGHT to the Far Lands» → la cámara cruza el portal y del otro lado está la pared "
                        "(horneado) → principio 4",
                        "«and the game CRASHES» → la pantalla tiembla y todo cae de golpe al mapa (horneado) → principio 4"],
              anclas=dict(steve=[*T.uv(SX, SZ), T.yw(hs + 3)], farther=[*T.uv(64, 40), T.yw(50)],
                          portal=[*T.uv(QX + 3, QZ), T.yw(py + 4)], zona_mapa=[*T.uv(80, 84), .3]))


# ================================================================================================== T7 · kurt_1-4 (34 s)
def T7():
    T = Toma("T7")
    L = T.L
    K = TD.T7_tiempos()
    OE = MU.Oeste()
    J = json.load(open(os.path.join(AQUI, "voxel", "T7.json"), encoding="utf-8"))
    hunde_fin = L(w("kurt_4", "causes", fin=True))
    gy = OE.SUELO + 1
    cz = OE.CZ + .5
    t_walk, t_alone = L(w("kurt_1", "walk")), L(w("kurt_2", "alone", fin=True))
    t_lobo, t_wolfie = L(w("kurt_2", "wolf")), L(w("kurt_2", "wolfie"))
    t_sigue, t_l0, t_l1 = L(w("kurt_2", "came")), K["t_lapso"], K["t_lapso_fin"]
    t_k4, t_fin_c = L(w("kurt_4", "so")), L(w("kurt_4", "charity", fin=True))
    t_sale = K["t_casa"] + 1.1                                           # sale por la puerta cuando la casa ya está
    ruta = [[0, 109.5, 63.4], [t_sale, 109.5, 63.4], [t_sale + 1.1, 109.5, 67.2], [t_walk, 109.5, 67.3], [t_walk + .6, 109.5, cz],
            [t_alone, 92.5, cz], [t_sigue, 92.5, cz],
            [t_l0, 84, cz], [t_l1, 30, cz], [t_k4, 24, cz], [t_fin_c, 12.5, cz]]

    def sx(t):
        for (ta, xa, za), (tb, xb, zb) in zip(ruta, ruta[1:]):
            if ta <= t <= tb:
                return xa + (xb - xa) * (t - ta) / max(tb - ta, 1e-6)
        return ruta[-1][1]
    c = [dict(tipo="mapa", textura=f"{R}/voxel/T7_mapa.jpg", segs=8, relieve=0, falda=False),
         dict(tipo="voxel", datos=f"{R}/voxel/T7.json", id="zona", hondo=16, sube0=K["t_suelo"], hunde=hunde_fin, hundeK=.2,
              _horneados=[[K["t_suelo"] + 1.2, "el mundo del let's play brota"], [K["t_casa"], "la casa y el huerto"],
                          [t_l0, "retoños"], [t_l0 + 1.8, "los retoños se vuelven árboles"],
                          [K["t_postes"], "un poste por episodio"], [K["t_postes"] + 1.3, "postes hasta el oeste"],
                          [hunde_fin, "vuelve al mapa"]],
              estrella="«just a NORMAL let's play» → brota la casita con su huerto, el mundo de cualquier serie → principio 1"),
         dict(tipo="ente_mc", modelo="steve", x=109.5, camina=ruta, giraDesde=t_walk - .3, t0=t_sale - .05, t1=hunde_fin + .1,
              mira=[L(w("kurt_1", "decision")) - .6, L(w("kurt_1", "decision")) + .4],
              estrella="«He would WALK WEST» → Steve sale de su casa por el camino hacia el oeste → principio 2"),
         dict(tipo="ente_mc", modelo="lobo", x=89.5, z=74.5, rumbo=20, t0=-1, t1=t_wolfie, mira=[t_lobo - .6, t_wolfie]),
         dict(tipo="ente_mc", modelo="lobo_manso", nombre="Wolfie", nombreTam=.04, t0=t_wolfie - .02, t1=hunde_fin + .1,
              rumbo=20, camina=[[t_wolfie, 89.5, 74.5], [t_wolfie + .7, 89.5, 74.5], [t_sigue + .6, 90.4, 69.2], [t_l0, 82.2, 69.2],
                      [t_l1, 28.2, 69.2], [t_k4, 22.2, 69.2], [t_fin_c, 10.7, 69.2]],       # DELANTE de Steve
              estrella="«His wolf, WOLFIE» → el lobo salvaje se vuelve manso, con collar y su nombre encima → principio 3"),
         dict(tipo="item_mc", png="item/bone.png", en=[90.8, gy + 1.5, 74.0], tam=2.0, flota=True, aparece=t_lobo - .1,
              op=[[t_lobo - .2, 0], [t_lobo - .1, 1], [t_wolfie - .1, 1], [t_wolfie + .1, 0]],
              estrella="«His WOLF» → el hueso del juego para domarlo → principio 1"),
         dict(tipo="particulas_mc", grupos=[dict(clase="corazon", centro=[88.3, gy + 1, 74.9], radio=1.0, t0=t_wolfie - .1,
                                                 dur=.7, n=8, semilla=5)])]
    # ★ «turned every STEP into MONEY»: cada paso deja una pepita de oro detrás de Steve
    t_s0, t_s1 = L(w("kurt_4", "every")), L(w("kurt_4", "charity"))
    for i in range(8):
        tk = round(t_s0 + (t_s1 - t_s0) * i / 7, 3)
        c.append(dict(tipo="item_mc", png="item/gold_nugget.png", en=[round(sx(tk) + 1.1, 2), gy + .55, cz - .3 + (i % 2) * .6],
                      tam=1.8, flota=True, aparece=tk, op=[[tk - .05, 0], [tk, 1], [hunde_fin - .2, 1], [hunde_fin, 0]],
                      **({"estrella": "«turned every STEP into MONEY for charity» → cada paso de Steve deja una pepita de "
                                      "oro en el camino → principio 1"} if i == 0 else {})))
    OPC = [[K["t_suelo"] + .4, 0], [K["t_suelo"] + 1.4, 1], [hunde_fin - .3, 1], [hunde_fin + .6, 0]]
    c.append(dict(tipo="cielo_mc", dir=[35, 50, 70], solTam=46, nubesY=95, nubesTam=900, pixel=7.3, viento=.0012, op=OPC))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#6f8fd0", abajo="#c9d8e6", op=OPC),
                  niebla=dict(color="#c4d2de", densidad=[[K["t_suelo"], 0], [K["t_suelo"] + 1.2, .004], [hunde_fin, .004],
                                                         [hunde_fin + .8, 0]])))
    # «800 HOURS»: el día y la noche giran (8 vueltas) mientras caminan
    noche = [[t_l0 - .1, 0]]
    n_v = 8
    for k in range(n_v):
        a = t_l0 + (t_l1 - t_l0) * k / n_v
        noche += [[round(a + (t_l1 - t_l0) / n_v * .5, 3), .9], [round(a + (t_l1 - t_l0) / n_v, 3), 0]]
    cam = [T.alto(T.t0, 64, 66, 92, 58, -4),
           T.alto(w("kurt_1", "at") + .1, 106, 64, 52, 42, -6),
           T.cam(w("kurt_1", "normal"), 109, 64, gy + 1, 20, 18, 14),
           T.cam(w("kurt_1", "episode"), 109.5, 66.5, gy + 1, 9, 12, -12),
           T.cam(w("kurt_1", "decision"), 109.5, 67.3, gy + 1.4, 6.5, 6, 18),
           T.cam(w("kurt_1", "west"), 104, 70, gy + 1, 22, 28, 30),
           T.cam(w("kurt_1", "lands", fin=True), 84, 70, gy, 60, 30, 20),
           T.cam(w("kurt_1", "cheats", fin=True), sx(L(w("kurt_1", "cheats"))) - 1, cz, gy + 1, 12, 10, 26),
           T.cam(w("kurt_2", "didn't"), 90.5, 74, gy + .8, 11, 18, 14),
           T.cam(w("kurt_2", "wolfie") + .2, 90.5, 74, gy + .5, 8.5, 12, -6),
           T.cam(w("kurt_2", "trip", fin=True), 86, 71, gy, 20, 20, 24),
           T.cam(w("kurt_3", "takes"), 58, 70, gy, 64, 34, 10),
           T.cam(w("kurt_3", "hours", fin=True), 40, 70, gy, 60, 30, 4),
           T.cam(w("kurt_3", "math", fin=True), 28, cz, gy + 1, 20, 48, 20),
           T.cam(w("kurt_4", "little"), 28, 70, gy + 1.5, 30, 64, 20),            # por encima de las copas          # los postes brotan hacia Steve
           T.cam(w("kurt_4", "episode", 2, fin=True) + .3, 20, 70, gy + 1.5, 26, 38, 24),
           T.cam(w("kurt_4", "every"), sx(t_s0) - 1, cz, gy + 1, 11, 16, 22),
           T.cam(w("kurt_4", "charity", fin=True), sx(t_s1), cz, gy + 1, 13, 20, 16),
           T.cam(w("kurt_4", "many"), 50, 70, gy, 90, 40, 6),
           T.alto(T.t0 + hunde_fin + .6, 64, 66, 86, 56, -2),
           T.alto(T.t1, 64, 66, 92, 58, -4)]
    DOF = [[0, 16], [K["t_suelo"], 8], [K["t_suelo"] + 1.4, 4], [L(w("kurt_1", "normal")), 3], [hunde_fin, 3],
           [hunde_fin + .6, 7], [L(T.t1), 15]]
    T.escribe(c, cam, sol=[35, 50, 70], fondo="#2b2a26", ambientacion=dict(sol=1.1, relleno=.6), desenfoque=DOF,
              focoRango=.2, nearAuto=True, noche=noche,
              estrella=["«around EIGHT HUNDRED HOURS» → el día y la noche giran ocho veces y los retoños crecen hasta "
                        "árboles mientras caminan (horneado) → principio 3",
                        "«episode after EPISODE» → un poste con antorcha brota cada 8 bloques, del este al oeste (horneado) "
                        "→ principio 2"],
              anclas=dict(steve=[*T.uv(109.5, 67.3), T.yw(gy + 3)], wolfie=[*T.uv(89.5, 74.5), T.yw(gy + 2)],
                          zona_mapa=[*T.uv(64, 66), .3]))


# ================================================================================================== T8a · quitadas_0-1 (17 s)
def T8a():
    T = Toma("T8a")
    L = T.L
    K = TD.T8a_tiempos()
    hunde_fin = L(w("quitadas_1", "mods", fin=True) + .3)
    te, tl = K["t_empuja"], K["t_lejos"]
    c = [dict(tipo="mapa", textura=f"{R}/voxel/T8a_mapa.jpg", segs=8, relieve=0, falda=False),
         dict(tipo="voxel", datos=f"{R}/voxel/T8a.json", id="zona", hondo=16, sube0=K["t_suelo"], hunde=hunde_fin, hundeK=.2,
              _horneados=[[K["t_suelo"] + 1, "la llanura de Beta y la pared brotan"],
                          [K["t_regen"], "los chunks viejos se van"]],
              estrella="«In September 2011, BETA 1.8» → brota la llanura vieja de Beta con la pared de las Far Lands al norte "
                       "→ principio 1"),
         dict(tipo="voxel", datos=f"{R}/voxel/T8n.json", id="nuevo", hondo=16, sube0=K["t_regen"], hunde=hunde_fin, hundeK=.2,
              _horneados=[[K["t_regen"] + .2, "el terreno nuevo sube chunk a chunk"],
                          [K["t_regen"] + 1.2, "nieve, bosque y desierto"], [hunde_fin, "vuelve al mapa"]],
              estrella="«a brand NEW TERRAIN GENERATOR» → cada chunk viejo se va y en su lugar sube uno nuevo de 1.8, con "
                       "colinas, nieve, bosque y desierto → principio 2"),
         dict(tipo="voxel", datos=f"{R}/voxel/T8w.json", id="pared", hondo=16, sube0=K["t_suelo"],
              mueve=dict(z=[[te, 0], [te + .5, -4], [te + 1.4, -60], [tl, -420]]),
              op=[[tl - .2, 1], [tl, 0]],
              _horneados=[[te, "la pared se desliza al norte"], [te + 1.4, "se pierde en el horizonte"]],
              estrella="«It PUSHED them about fifty-three quadrillion blocks AWAY» → la pared de las Far Lands, intacta, se "
                       "desliza al norte hasta perderse en el horizonte → principio 4")]
    OPC = [[K["t_suelo"] + .4, 0], [K["t_suelo"] + 1.4, 1], [hunde_fin - .3, 1], [hunde_fin + .6, 0]]
    c.append(dict(tipo="cielo_mc", dir=[35, 50, 70], solTam=46, nubesY=95, nubesTam=900, pixel=7.3, viento=.0012, op=OPC))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#6f8fd0", abajo="#c9d8e6", op=OPC),
                  niebla=dict(color="#c4d2de", densidad=[[K["t_suelo"], 0], [K["t_suelo"] + 1.2, .004], [te + .5, .004],
                                                         [te + 1.6, .009], [tl + .6, .005], [hunde_fin, .004],
                                                         [hunde_fin + .8, 0]])))
    cam = [T.alto(T.t0, 64, 72, 92, 58, -4),
           T.alto(w("quitadas_0", "in") + .1, 64, 74, 70, 46, -6),
           T.cam(w("quitadas_0", "beta"), 64, 60, 13, 60, 22, 4),
           T.cam(w("quitadas_0", "adventure"), 64, 70, 13, 34, 14, 10),
           T.cam(w("quitadas_0", "arrived"), 64, 84, 13, 80, 38, -8),
           T.cam(w("quitadas_0", "generator", fin=True), 64, 70, 14, 70, 30, -4),
           T.cam(w("quitadas_1", "didn't"), 64, 40, 30, 70, 14, 6),
           T.cam(w("quitadas_1", "lands", fin=True), 64, 40, 30, 60, 10, 10),
           T.cam(w("quitadas_1", "quadrillion"), 64, 30, 30, 80, 12, 4),
           T.cam(w("quitadas_1", "away", fin=True), 64, 52, 20, 74, 28, -4),
           T.cam(w("quitadas_1", "mods", fin=True), 64, 58, 18, 66, 32, -8),
           T.alto(T.t0 + hunde_fin + .6, 64, 72, 86, 56, -2),
           T.alto(T.t1, 64, 72, 92, 58, -4)]
    DOF = [[0, 16], [K["t_suelo"], 8], [K["t_suelo"] + 1.4, 4], [L(w("quitadas_0", "beta")), 3], [hunde_fin, 3],
           [hunde_fin + .6, 7], [L(T.t1), 15]]
    T.escribe(c, cam, sol=[35, 50, 70], fondo="#2b2a26", ambientacion=dict(sol=1.1, relleno=.6), desenfoque=DOF,
              focoRango=.2, nearAuto=True,
              anclas=dict(pared=[*T.uv(64, 40), T.yw(60)], zona_mapa=[*T.uv(64, 72), .3]))


# ================================================================================================== T9b · llegada_6-8 (31 s)
def T9b():
    T = Toma("T9b")
    L = T.L
    K = TD.T9b_tiempos()
    LL = MU.Llegada
    J = json.load(open(os.path.join(AQUI, "voxel", "T9b.json"), encoding="utf-8"))
    hunde_fin = L(w("llegada_8", "charity", fin=True) + .25)
    cz = LL.CAMINO_Z + .5
    t_arr, t_pie = L(w("llegada_6", "pressed")), L(w("llegada_6", "standing"))
    t_cartel = L(w("llegada_7", "sign") - .1)
    SXN = LL.BORDE - .1                         # el PRIMER bloque de las Far Lands (x < BORDE): de pie y a la vista
    ruta = [[K["t_suelo"] + .5, 92, cz], [t_arr, LL.BORDE + 1.6, cz], [t_pie - .1, LL.BORDE + 1.6, cz], [t_pie + .9, SXN, cz]]
    YP = LL.SUELO + 1                                                     # el claro es plano: los pies a SUELO + 1
    CX, CZ_ = LL.BORDE + 5, LL.CAMINO_Z + 4                               # el cartel, junto al camino, de cara al sur
    CY = LL().alto(CX, CZ_) + 1                                           # clavado SOBRE el pasto
    c = [dict(tipo="mapa", textura=f"{R}/voxel/T9b_mapa.jpg", segs=8, relieve=0, falda=False),
         dict(tipo="voxel", datos=f"{R}/voxel/T9b.json", id="zona", hondo=16, sube0=K["t_suelo"], hunde=hunde_fin, hundeK=.2,
              _horneados=[[K["t_suelo"] + 1.2, "brotan el camino y la pared al oeste"], [hunde_fin, "vuelve al mapa"]],
              estrella="«Then, on Saturday, October 4th, 2025» → brota el final del camino con la pared de las Far Lands "
                       "al oeste → principio 1"),
         dict(tipo="ente_mc", modelo="steve", x=92, camina=ruta, yk=[[0, YP], [1, YP]],
              t0=K["t_suelo"] + .4, t1=hunde_fin + .1, aparece=K["t_suelo"] + .5,
              mira=[L(w("llegada_6", "read")), L(w("llegada_6", "twenty-five", fin=True))],
              estrella="«He was STANDING on the Far Lands» → Steve se mete al pie de la pared: ya está dentro de las Far "
                       "Lands → principio 2"),
         dict(tipo="ente_mc", modelo="lobo_manso", nombre="Wolfie", nombreTam=.04, x=93, t0=K["t_suelo"] + .4,
              t1=hunde_fin + .1, aparece=K["t_suelo"] + .6,
              camina=[[K["t_suelo"] + .5, 93.6, cz + 1.4], [t_arr + .2, LL.BORDE + 3.4, cz + 1.4],
                      [t_pie + .3, LL.BORDE + 3.4, cz + 1.4], [t_pie + 1.2, LL.BORDE + .2, cz + 1.1]],
              yk=[[0, YP], [1, YP]]),
         dict(tipo="cartel_mc", en=[CX, CY, CZ_], tam=1.5, giro=0, aparece=t_cartel,
              lineas=["Here Farlanders", "first set foot", "upon Far Lands!", "October 4, 2025"],
              revela=[L(w("llegada_7", "here") - .1), L(w("llegada_7", "first") - .1), L(w("llegada_7", "upon") - .1),
                      L(w("llegada_7", "october") - .1)],
              op=[[t_cartel - .1, 0], [t_cartel, 1], [hunde_fin - .3, 1], [hunde_fin, 0]], ancla="cartel",
              estrella="«A SIGN now marks the spot» → brota el letrero del juego con su texto real, legible → principio 1")]
    OPC = [[K["t_suelo"] + .4, 0], [K["t_suelo"] + 1.4, 1], [hunde_fin - .3, 1], [hunde_fin + .6, 0]]
    c.append(dict(tipo="cielo_mc", dir=[35, 50, 70], solTam=46, nubesY=95, nubesTam=900, pixel=7.3, viento=.0012, op=OPC))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#6f8fd0", abajo="#e9c9a0", op=OPC),      # tarde de la llegada
                  niebla=dict(color="#d9cbb8", densidad=[[K["t_suelo"], 0], [K["t_suelo"] + 1.2, .004], [hunde_fin, .004],
                                                         [hunde_fin + .8, 0]])))
    G = [dict(clase="humo", centro=[x + .5, y + 1, z], radio=.6, alto=1.2, t0=K["t_suelo"] + 2, dur=hunde_fin - 3, n=60,
              vida=1.4, vel=.4, tam=1.1, gris=.85, alfa=.35, semilla=20 + i) for i, (x, y, z) in enumerate(J["cascadas"][:6])]
    # fuegos artificiales sobre la pared: al pisar las Far Lands y en cada cifra del final (14,5 años · 853 · medio millón)
    for i, (pal, k) in enumerate((("standing", "llegada_6"), ("years", "llegada_8"), ("episodes", "llegada_8"),
                                  ("dollars", "llegada_8"))):
        for j in range(2 if i else 3):
            G.append(dict(clase="chispa", centro=[LL.BORDE + 4 + j * 6, 40 + j * 5 + i * 2, LL.CAMINO_Z - 12 + j * 9 + i * 3],
                          t0=round(L(w(k, pal)) + j * .22, 3), n=70, vel=8, semilla=i * 3 + j))
    G[len(J["cascadas"][:6])]["estrella"] = ("«He was standing ON THE FAR LANDS» → estallan fuegos artificiales del juego "
                                             "sobre la pared → principio 4")
    c.append(dict(tipo="particulas_mc", grupos=G))
    cam = [T.alto(T.t0, 62, 74, 92, 58, -4),
           T.alto(w("llegada_6", "then") + .1, 60, 74, 66, 44, -6),
           T.cam(w("llegada_6", "october"), 70, cz, 14, 40, 18, 24),  
           T.cam(w("llegada_6", "stream", fin=True), LL.BORDE + 8, cz, 15, 24, 18, 18),  
           T.cam(w("llegada_6", "pressed"), LL.BORDE + 3, cz, 14.5, 15, 22, 24),  
           T.cam(w("llegada_6", "twenty-five", fin=True), LL.BORDE + 2.5, cz, 15, 12, 20, 28),
           T.cam(w("llegada_6", "standing"), LL.BORDE + .5, cz, YP + 1.2, 9, 10, 30),   # Steve DE PIE en el borde, a la vista
           T.cam(w("llegada_6", "standing") + 1.2, LL.BORDE + .5, cz, YP + 1.4, 11, 12, 28),
           T.cam(w("llegada_6", "lands", fin=True) + .2, LL.BORDE + 2, cz, 26, 40, 24, 18),  
           T.cam(w("llegada_7", "sign"), CX + .5, CZ_ + .5, CY + 1.2, 9, 10, 10),
           T.cam(w("llegada_7", "here"), CX + .5, CZ_ + .5, CY + 1.2, 3.6, 4, 2),
           T.cam(w("llegada_7", "2025", fin=True), CX + .5, CZ_ + .5, CY + 1.2, 3.4, 3, 2),  
           T.cam(w("llegada_8", "years"), CX + .5, CZ_ + .5, CY + 1, 18, 46, 10),         # sube por encima de los árboles
           T.cam(w("llegada_8", "years", fin=True), LL.BORDE + 10, cz, 22, 44, 26, 20),  
           T.cam(w("llegada_8", "episodes", fin=True), 70, cz, 14, 70, 30, 12),  
           T.cam(w("llegada_8", "charity"), 64, 74, 14, 96, 40, 6),  
           T.alto(T.t0 + hunde_fin + .6, 62, 74, 86, 56, -2),
           T.alto(T.t1, 62, 74, 92, 58, -4)]
    DOF = [[0, 16], [K["t_suelo"], 8], [K["t_suelo"] + 1.4, 4], [L(w("llegada_6", "october")), 3], [hunde_fin, 3],
           [hunde_fin + .6, 7], [L(T.t1), 15]]
    T.escribe(c, cam, sol=[35, 50, 70], fondo="#2b2a26", ambientacion=dict(sol=1.1, relleno=.6), desenfoque=DOF,
              focoRango=.2, nearAuto=True,
              anclas=dict(steve=[*T.uv(LL.BORDE + 1.5, cz), T.yw(16.5)], zona_mapa=[*T.uv(62, 74), .3]))


# ================================================================================================== T10 · regreso_3-5 (22 s)
def T10():
    T = Toma("T10")
    L = T.L
    K = TD.T10_tiempos()
    RG = MU.Regreso
    px, pz = RG.PLAT
    hunde_fin = L(w("regreso_5", "purpose", fin=True) + .25)
    BX, BZ, BY = px + 4.5, pz + 4.5, RG.SUELO + 1.5                       # el bloque de piedra (sin botón)
    CX = px + 7.5                                                         # el bloque de comandos
    PX, PZ_ = px + 8, pz + 1.5                                            # el portal
    c = [dict(tipo="mapa", textura=f"{R}/voxel/T10_mapa.jpg", segs=8, relieve=0, falda=False),
         dict(tipo="voxel", datos=f"{R}/voxel/T10.json", id="zona", hondo=16, sube0=-1e8, hunde=hunde_fin, hundeK=.2,
              _horneados=[[K["t_plat"] + .3, "la plataforma brota con un bloque de piedra y su botón"],
                          [K["t_boton"], "el botón se cae: no hay botón"], [K["t_comando"], "brota el bloque de comandos"],
                          [K["t_portal"], "brota el marco del portal"], [K["t_enciende"], "el portal se enciende"],
                          [K["t_lava"] + .2, "el mar de lava del Nether"], [K["t_end"], "brotan los trozos del End"],
                          [hunde_fin, "vuelve al mapa"]],
              estrella="«There's NO BUTTON for it in any menu» → un bloque de piedra brota con su botón, y el botón se cae "
                       "→ principio 3"),
         dict(tipo="voxel", datos=f"{R}/voxel/T10w.json", id="pared", hondo=80, sube0=-1e8, hunde=hunde_fin, hundeK=.2,
              _horneados=[[K["t_sube"], "la pared del Nether sube de la lava"],
                          [K["t_sube"] + 1.0, "sigue subiendo, chunk a chunk"]],
              estrella="«the broken walls RISE over a sea of LAVA» → la pared de las Far Lands, de netherrack, sube entera "
                       "desde el mar de lava, chunk a chunk → principio 2")]
    # «special JAVA ARGUMENTS»: el bloque de comandos echa chispas y humo al «ejecutarse»; fuegos en «put them BACK»
    G = [dict(clase="brillo", centro=[CX, RG.SUELO + 1.6, pz + 4.5], radio=.7, alto=1, t0=K["t_comando"] + .25, dur=.5, n=20,
              vida=1, vel=.5, tam=.6, semilla=5),
         dict(clase="humo", centro=[BX, RG.SUELO + 1.2, BZ + .7], radio=.3, alto=.3, t0=K["t_boton"], dur=.1, n=8, vida=.7,
              vel=.4, tam=.5, gris=.7, semilla=6),
         dict(clase="humo", centro=[44, 52, 34], radio=13, alto=6, t0=L(w("regreso_5", "notch")), dur=1.0,       # «REMOVED»:
              n=320, vida=2.2, vel=1.8, tam=7, gris=.18, semilla=7)]                          # humo oscuro sobre la pared
    for i, (pal, k) in enumerate((("back", "regreso_5"), ("purpose", "regreso_5"))):
        for j in range(3):
            G.append(dict(clase="chispa", centro=[18 + j * 22, 50 + j * 3 + i * 3, 32 + j * 3], t0=round(L(w(k, pal)) + j * .2, 3),
                          n=140, vel=16, tamK=7, semilla=i * 3 + j,       # tamK: se ven a 120 bloques
                          colores=[[1, .4, .2], [1, .8, .3], [.9, .3, 1]]))
    G[-1]["estrella"] = "«Mojang put them BACK on PURPOSE» → fuegos artificiales del juego sobre la pared del Nether → principio 4"
    c.append(dict(tipo="particulas_mc", grupos=G))
    for x, z in ((20, 60), (50, 70), (70, 56), (34, 86)):                # la lava alumbra de verdad
        u, v = T.uv(x, z)
        c.append(dict(tipo="luz", u=u, v=v, dy=T.yw(RG.MAR + 3), color="#ff7a2a", dist=40, decae=1.2,
                      intensidad=[[K["t_lava"], 0], [K["t_lava"] + .8, 3], [hunde_fin, 3], [hunde_fin + .3, 0]]))
    u, v = T.uv(PX, PZ_)
    c.append(dict(tipo="luz", u=u, v=v, dy=T.yw(RG.SUELO + 3.5), color="#a24bff", dist=8, decae=1.4,
                  intensidad=[[K["t_enciende"], 0], [K["t_enciende"] + .3, 2.5], [hunde_fin, 2.5], [hunde_fin + .3, 0]]))
    OPC = [[K["t_plat"], 0], [K["t_plat"] + 1, 1], [hunde_fin - .3, 1], [hunde_fin + .6, 0]]
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#2a1416", abajo="#6e3324", op=OPC),        # el cielo del Nether
                  niebla=dict(color="#5c2a1c", densidad=[[K["t_plat"], 0], [K["t_plat"] + 1, .003], [K["t_lava"], .003],
                                                         [K["t_lava"] + 1, .006], [hunde_fin, .006], [hunde_fin + .8, 0]])))
    cam = [T.alto(T.t0, 64, 70, 92, 58, -4),
           T.alto(w("regreso_3", "there's") + .1, 64, 100, 70, 46, -6),
           T.cam(w("regreso_3", "button"), BX, BZ, BY, 8, 18, 10),  
           T.cam(w("regreso_3", "menu", fin=True), BX, BZ, BY, 6, 14, 8),
           T.cam(w("regreso_3", "launch"), px + 6, pz + 4.5, BY + .5, 10, 20, 14),
           T.cam(w("regreso_3", "arguments", fin=True), CX, pz + 4.5, BY + .3, 6, 16, 20),
           T.cam(w("regreso_4", "modern"), px + 7, pz + 3, BY + 1.5, 14, 16, 6),
           T.cam(w("regreso_4", "terrain", fin=True), PX, PZ_, BY + 2, 13, 10, -6),
           T.cam(w("regreso_4", "nether"), PX, PZ_, BY + 2, 20, 14, 0),
           T.cam(w("regreso_4", "end"), 106, 40, 30, 86, 24, 10),                # la pared del End entera en cuadro
           T.cam(w("regreso_4", "end", fin=True) + .3, 104, 40, 30, 72, 20, 14),
           T.cam(w("regreso_4", "broken"), 42, 62, 22, 70, 10, -6),
           T.cam(w("regreso_4", "lava", fin=True), 42, 50, 30, 92, 14, -4),
           T.cam(w("regreso_5", "fifteen"), 40, 40, 46, 82, 20, -10),             # más cerca: el humo y los fuegos
           T.cam(w("regreso_5", "accident", fin=True), 50, 44, 48, 86, 22, 8),     # se ven grandes sobre la pared
           T.cam(w("regreso_5", "purpose"), 50, 50, 46, 98, 26, 4),
           T.alto(T.t0 + hunde_fin + .6, 64, 70, 86, 56, -2),
           T.alto(T.t1, 64, 70, 92, 58, -4)]
    DOF = [[0, 16], [K["t_plat"], 8], [K["t_plat"] + 1, 3], [hunde_fin, 3], [hunde_fin + .6, 7], [L(T.t1), 15]]
    T.escribe(c, cam, sol=[35, 50, 70], fondo="#2b2a26", ambientacion=dict(sol=.7, relleno=.6), desenfoque=DOF,
              focoRango=.2, nearAuto=True,
              anclas=dict(boton=[*T.uv(BX, BZ), T.yw(BY)], pared=[*T.uv(40, 30), T.yw(50)],
                          zona_mapa=[*T.uv(64, 70), .3]))


# ================================================================================================== T11 · cierre_5 (10 s)
def T11():
    T = Toma("T11")
    L = T.L
    K = TD.T11_tiempos()
    CI = MU.Cierre
    W_ = CI()
    cz = CI.CAMINO_Z + .5
    hunde_fin = L(w("cierre_5", "there", fin=True) + .35)
    t_walk = L(w("cierre_5", "walk"))
    c = [dict(tipo="mapa", textura=f"{R}/voxel/T11_mapa.jpg", segs=8, relieve=0, falda=False),
         dict(tipo="voxel", datos=f"{R}/voxel/T11.json", id="zona", hondo=16, sube0=K["t_suelo"], hunde=hunde_fin, hundeK=.2,
              _horneados=[[K["t_suelo"] + 1, "el mundo carga hacia el oeste"], [K["t_suelo"] + 2.4, "llega al borde"],
                          [K["t_muro"], "la pared sube bloque a bloque"], [K["t_antorcha"], "se prende la antorcha al pie"],
                          [hunde_fin, "vuelve al mapa"]],
              estrella="«the WALL is still STANDING» → la pared de las Far Lands sube bloque a bloque al final del camino, "
                       "al atardecer → principio 2")]
    # «WAITING for the next one to WALK there»: pisadas de luz recorren el camino hacia la pared (nadie camina: aún)
    G = []
    for i, x in enumerate(range(100, CI.BORDE + 1, -4)):
        G.append(dict(clase="brillo", centro=[x + .5, W_.alto(x, CI.CAMINO_Z) + 1.1, cz + (.5 if i % 2 else -.5)], radio=.35,
                      alto=.3, t0=round(K["t_pasos"] + i * (t_walk + .6 - K["t_pasos"]) / 15, 3), dur=.3, n=24, vida=1.9,
                      vel=.25, tamK=6, semilla=50 + i))
    G[0]["estrella"] = ("«WAITING for the next one to WALK there» → pisadas de luz del juego recorren el camino vacío hasta "
                        "la pared → principio 4")
    G.append(dict(clase="luciernaga", area=[CI.BORDE + 2, 60, 90, 90, 0], desde=1, altoR=3, t0=K["t_muro"], t1=hunde_fin,
                  n=60))
    c.append(dict(tipo="particulas_mc", grupos=G))
    u, v = T.uv(CI.BORDE + 2.5, CI.CAMINO_Z + 2.5)
    c.append(dict(tipo="luz", u=u, v=v, dy=T.yw(W_.alto(CI.BORDE + 2, CI.CAMINO_Z + 2) + 1.7), color="#ffb25a", dist=9,
                  decae=1.5, intensidad=[[K["t_antorcha"], 0], [K["t_antorcha"] + .2, 2.4], [hunde_fin, 2.4],
                                         [hunde_fin + .2, 0]]))
    OPC = [[K["t_suelo"] + .4, 0], [K["t_suelo"] + 1.4, 1], [hunde_fin - .3, 1], [hunde_fin + .6, 0]]
    c.append(dict(tipo="cielo_mc", dir=[60, 14, 40], solTam=60, nubesY=95, nubesTam=900, pixel=7.3, viento=.0012, op=OPC))
    c.append(dict(tipo="ambiente", cielo=dict(arriba="#4b5a92", abajo="#f2a35c", op=OPC),             # atardecer
                  niebla=dict(color="#e6a874", densidad=[[K["t_suelo"], 0], [K["t_suelo"] + 1.2, .004], [hunde_fin, .004],
                                                         [hunde_fin + .8, 0]])))
    cam = [T.alto(T.t0, 74, 74, 92, 58, -4),
           T.alto(w("cierre_5", "somewhere") + .1, 92, 74, 70, 46, -6),
           T.cam(w("cierre_5", "west"), 84, cz, 16, 64, 26, 20),  
           T.cam(w("cierre_5", "blocks", fin=True), 62, cz, 18, 72, 24, 26),  
           T.cam(w("cierre_5", "wall"), 46, cz, 30, 76, 20, 30),  
           T.cam(w("cierre_5", "standing", fin=True), 44, cz, 34, 70, 18, 32),  
           T.cam(w("cierre_5", "waiting"), 86, cz, 15, 24, 50, 20),   # cerca de las primeras pisadas, por encima de las copas
           T.cam(w("cierre_5", "there", fin=True), 56, cz, 17, 32, 40, 26),
           T.alto(T.t0 + hunde_fin + .6, 74, 74, 86, 56, -2),
           T.alto(T.t1, 74, 74, 92, 58, -4)]
    DOF = [[0, 16], [K["t_suelo"], 8], [K["t_suelo"] + 1.4, 4], [hunde_fin, 4], [hunde_fin + .6, 7], [L(T.t1), 15]]
    T.escribe(c, cam, sol=[60, 14, 40], fondo="#2b2a26", ambientacion=dict(sol=1.0, relleno=.6), desenfoque=DOF,
              focoRango=.2, nearAuto=True,
              anclas=dict(pared=[*T.uv(CI.BORDE - 4, cz), T.yw(40)], zona_mapa=[*T.uv(74, 74), .3]))

if __name__ == "__main__":
    for n in sys.argv[1:] or ["T1"]:
        globals()[n]()
