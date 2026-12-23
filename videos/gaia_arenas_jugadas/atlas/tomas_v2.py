# -*- coding: utf-8 -*-
"""Tomas Atlas V2 de gaia_arenas_jugadas (Gavilán, 22-dic-2026): T0 «quién es quién» y las repeticiones R3, R2, R1 con personajes.
    python videos/gaia_arenas_jugadas/atlas/tomas_v2.py [--muestras 8]     → atlas/tomas_v2/{T0,R1,R2,R3}.json
Poses y posiciones: atlas/render/Rn.json (medidas del juego). BANDOS Y CONTROLES: atlas/pedido_v2.md § CORRECCIONES manda sobre los .json.
Las R empiezan y terminan EXACTAMENTE en la pose del juego y sin una sola marca (la conversión la hace el montaje).
Todo va en tiempo de VIDEO (sin reloj). Verde = nosotros, rojo = rivales. Seguro del recorte del montaje: x 57-1811, y 0-987."""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "../../../nucleo/atlas3d"))
from arenas import Arena, MODULOS, ALIADO, RIVAL
MUESTRAS = int(sys.argv[sys.argv.index("--muestras") + 1]) if "--muestras" in sys.argv else 16
DUR = {k: v["dur"] for k, v in json.load(open(AQUI + "/duraciones_v2.json", encoding="utf-8")).items() if isinstance(v, dict)}
SEGURO, ORO, CURA = [57, 0, 1811, 987], "#ffd45a", "#ffe9a0"
Y0 = {"lordaeron": 97.7844, "maldraxxus": -2084.18}         # altura en el motor del cero del GLB (la imprime luces_mundo); se corrige con ajustes_v2.json
if os.path.exists(AQUI + "/ajustes_v2.json"):
    Y0.update(json.load(open(AQUI + "/ajustes_v2.json", encoding="utf-8")).get("Y0", {}))


def lee(n):
    return json.load(open(f"{AQUI}/render/{n}.json", encoding="utf-8"))


def pose(R, t):
    a = R["pose"]["atlas"]
    return dict(t=round(t, 3), u=a["u"], v=a["v"], yg=a["y_glTF"], dist=a["dist"], incl=a["incl"], giro=a["giro"], fov=a["fov"], ppx=a["ppx"])


def guarda(n, A, capas, cam, lente, **EX):
    for c in cam:
        c.setdefault("ppx", 0)
    capas += [dict(tipo="camara_viva", mano=.04, op=EX.pop("viva", [[0, 1]]))]
    tono = EX.pop("tono"); nieb = EX.pop("nieb"); suelo = round(Y0[A.n] + A.d["piso"] * A.e, 3)
    capas.append(dict(tipo="pro", muestras=MUESTRAS, lente=dict(apertura=lente, obturador=.5, sol=.014), ao=.65, aoRadio=.35, color=tono, bloom=dict(k=.5, umbral=.86),
                      niebla=dict(base=round(suelo - .5 * A.e, 3), alto=1.6, max=60, dia=1, grumos=.8, rayos=.8, **nieb)))
    d = dict(ancho=1920, alto=1080, fps=30, de=0, a=DUR[n], calidad="aaa", modulos=MODULOS, nearAuto=True, near=.05, seguro=SEGURO, sombra=dict(min=5, suelo=suelo), capas=capas, camara=cam, **EX)
    os.makedirs(AQUI + "/tomas_v2", exist_ok=True)
    json.dump(d, open(f"{AQUI}/tomas_v2/{n}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("ok", n, DUR[n], "s")


def arena(n):
    A = Arena(n); A.n = n
    return A


def quien(R, n):
    j = R["jugadores"][n]
    return j["x"], j["z"]


NOCHE = dict(relleno=.42, contorno=.35, fondo="#2a2438", sol=[-62, 30, -46], luz=1.25, ambientacion=dict(sol=1.35, relleno=.62, solTinte=.45),
             tono=dict(exposicion=1.42, sat=1.06, contraste=1.08, vineta=.30, sombras="#c9d4ff", luces="#fff0dc"), nieb=dict(densidad=.030, color="#4c4a66", rayo="#ffb877"))
CIELO_N = dict(tipo="ambiente", cielo=dict(arriba="#141d38", abajo="#8a6a6e", nubes=True))
VERDE = dict(relleno=.24, contorno=.40, fondo="#2c3f2e", luz=2.0, ambientacion=dict(ao=.45, tinte=[.94, 1.16, .94], relleno=.95, sol=1.1),
             tono=dict(exposicion=1.25, sat=1.05, contraste=1.06, vineta=.24, sombras="#cfe8d4", luces="#fbfff0"), nieb=dict(densidad=.022, color="#41583f", rayo="#b8ffc4"))
CIELO_V = dict(tipo="ambiente", cielo=dict(arriba="#13231c", abajo="#5d7a5a", nubes=True))

# =================================================================================================== T0 · quién es quién (Ruinas de Lordaeron)
A = arena("lordaeron")
# cada quien en su COLUMNA de pantalla (≥ 2 yd entre vecinos con la cámara de 243° a 266°): así ninguna ficha brinca lejos de su dueño
Z0 = 1280.4
P0 = dict(gaia=(1650, Z0), phee=(1652.5, Z0 + 3.6), fate=(1647.5, Z0 + 5.4), chonn=(1652.5, Z0 + 10.8), blowed=(1647.5, Z0 + 12.4), itachi=(1650, Z0 + 16.2))


# en las fichas va la CLASE, no el apodo (22-dic, el hilo): es para quien nunca jugó; solo Gaia lleva su nombre
def t0(id, clase, bando, nombre, rol, tm, tr, **kw):
    x, z = P0[id]
    return A.jugador(id, clase, bando, kw.pop("camina", [(0, x, z)]), nombre=nombre, rol=rol, marcas=[tm, 99], **{"rolT": [tr, 11.5], **kw})


GRIS1, GRIS2 = [[13.75, 0], [14.15, 1], [16.7, 1], [17.0, 0]], [[15.35, 0], [15.8, 1], [16.7, 1], [17.0, 0]]
capas = [
    A.mundo(oculta="fk_plaguebarrel|slimebubbles|web|duskwoodbush02.?obj.?007|duskwoodbush03.?obj.?006|duskwoodbush03.?obj$|duskwoodbush06.?obj$"), A.luces(max=8, radio=75), CIELO_N,
    t0("fate", "monje_humano", "aliado", "MONJE", "PEGA", 1.85, 7.1, mira="blowed", fichaT=[[1.85, 10.2], [12.3, 17.2]], acciones=[[13.2, "MonkOffenseAttackUnarmed", 1]]),
    t0("phee", "brujo", "aliado", "BRUJO", "PEGA", 2.05, 7.25, mira="chonn", fichaT=[[2.05, 10.2], [12.3, 17.2]], acciones=[[12.95, "SpellCastDirected", 1]]),
    t0("blowed", "guerrero", "rival", "GUERRERO", "PEGA", 3.4, 7.4, mira="fate", miraT=[[16.95, "gaia"]], fichaT=[[3.4, 10.2], [12.75, 14.6], [16.9, 99]], gris=GRIS2, camina=[(0, *P0["blowed"]), (17.25, *P0["blowed"]), (18.1, 1647.0, Z0 + 10.2)], acciones=[[15.35, "StandWound", 1, 1.4], [18.3, "Attack2H", .9]]),
    t0("chonn", "monje", "rival", "MONJE", "PEGA", 3.55, 7.55, mira="phee", miraT=[[17.05, "gaia"]], fichaT=[[3.55, 10.2], [12.6, 14.6], [16.9, 99]], gris=GRIS2, camina=[(0, *P0["chonn"]), (17.35, *P0["chonn"]), (18.2, 1652.5, Z0 + 9.2)], acciones=[[15.35, "StandWound", 1, 1.4], [18.45, "MonkOffenseAttackUnarmed", .9]]),
    t0("itachi", "monje_tejedor", "rival", "MONJE", "CURA", 3.7, 8.15, mira="gaia", fichaT=[[3.7, 14.6], [16.9, 99]], gris=GRIS1, camina=[(0, *P0["itachi"]), (17.4, *P0["itachi"]), (18.2, 1650.0, Z0 + 14.0)]),
    t0("gaia", "sacerdote", "aliado", "GAIA", "CURA", 1.65, 8.35, mira="itachi", miraT=[[10.1, 199], [12.3, "itachi"]], fichaT=[[1.65, 12.2], [14.9, 99]], rolT=[8.35, 10.2]),
    dict(tipo="rotulo", t0=2.3, t1=5.6, x=.27, y=880, texto="MI EQUIPO", color=ALIADO), dict(tipo="rotulo", t0=3.4, t1=5.6, x=.72, y=880, texto="RIVALES", color=RIVAL),
    dict(tipo="foco_jugador", a=["gaia", "itachi"], t0=8.15, t1=9.8, color="#ffffff", sombra=.45, radio=3),
    dict(tipo="senal", a="gaia", t0=10.5, t1=11.8, texto="YO", color=ALIADO, px=64),
    dict(tipo="foco_jugador", a="itachi", t0=12.5, t1=15.0, color=RIVAL, sombra=.45, radio=3.6),
    dict(tipo="hechizo", forma="proyectil", de="phee", a="itachi", t=13.2, vuelo=.55, color="#7dff6a", fuerza=.6, arco=3.2),
    dict(tipo="flecha_ataque", de="fate", a="itachi", t0=13.1, t1=14.7, color=ALIADO, alto=2.6), dict(tipo="flecha_ataque", de="phee", a="itachi", t0=13.2, t1=14.7, color=ALIADO, alto=2.6),
    dict(tipo="rotulo", x=.64, t0=14.4, t1=16.7, y=880, texto="SIN QUIEN LOS CURE, SE CAEN", color=ORO),
    dict(tipo="flecha_ataque", de="blowed", a="gaia", t0=17.7, t1=99, color=RIVAL, alto=3.4), dict(tipo="flecha_ataque", de="chonn", a="gaia", t0=17.85, t1=99, color=RIVAL, alto=2.0), dict(tipo="flecha_ataque", de="itachi", a="gaia", t0=18.0, t1=99, color=RIVAL, alto=5.2),
    dict(tipo="foco_jugador", a="gaia", t0=18.2, t1=99, color=RIVAL, sombra=.35, radio=4.5),
]
C = A.cam; cx, cz = 1650, Z0 + 8.1
guarda("T0", A, capas, [
    C(0, 1660, 1286, 74, 34, 214, 46), C(1.6, cx, Z0 + 4.5, 23, 23, 240, 40), C(3.0, cx, Z0 + 6, 21, 22, 246, 40), C(4.2, cx, cz, 21, 22, 252, 40), C(6.0, cx, cz, 21, 23, 258, 40), C(8.9, cx, cz, 20.5, 24, 266, 40),
    C(10.35, 1650, Z0 + .3, 9.2, 13, 256, 38, 1.55), C(11.5, 1650, Z0 + .3, 8.8, 13, 253, 38, 1.55), C(13.0, 1650, Z0 + 8.9, 20.5, 24, 262, 40), C(14.8, 1650, Z0 + 8.7, 20, 24, 257, 40), C(16.7, cx, cz, 21, 27, 250, 40), C(18.0, cx, Z0 + 6.8, 19, 25, 252, 40), C(DUR["T0"] - .5, cx, Z0 + 6.4, 18, 24, 250, 40), C(DUR["T0"], cx, Z0 + 6.4, 18, 24, 250, 40)],
    [[0, 3], [1.6, 2.2], [9, 2], [10.35, 4], [11.5, 4], [13, 2.6], [16.7, 1.8], [19.7, 2.4]], arena=True, crece=[[0, 1.3]], estrella="«adivina a quién le pegan todos» → los tres rivales voltean hacia ella → principio 1", **NOCHE)

# =================================================================================================== R3 · B 212.5 (coliseo)
B = arena("maldraxxus"); R = lee("R3"); D = DUR["R3"]
OC3 = "largepillar"                                   # en 212.5 los pilares móviles están ABAJO
M = [1.0, D - .75]


def j3(id, clase, bando, n, nombre, **kw):
    return B.jugador(id, clase, bando, [(0, *quien(R, n))], nombre=nombre, marcas=M, **kw)


capas = [
    B.mundo(oculta=OC3), B.luces(max=8, radio=70), CIELO_V,
    j3("kapu", "druida", "rival", "Kåpucchi", "DRUIDA", mira="gaia", fichaT=[]),
    j3("peanut", "mago", "aliado", "Peanutmage", "MAGA", mira="jw", vida=[[0, .40]], fichaT=[[4.6, 5.75]], acciones=[[5.0, "SpellCastDirected", 1], [5.55, "SpellCastDirected", 1]]),
    j3("vib", "chaman", "rival", "Vibrationz", "CHAMÁN", mira="jw", miraT=[[11.0, "gaia"]], rol="CURA", rolT=[6.1, 10.3], fichaT=[[6.1, 10.9]], acciones=[[11.35, "SpellCastDirected", 1]]),
    j3("haga", "paladin", "aliado", "Hagarth", "PALADÍN", mira="jw", fichaT=[[3.8, 6.1]], acciones=[[4.1, "Attack2H", 1], [5.7, "Attack1H", 1]]),
    j3("jw", "guerrero_tauren", "rival", "Jwsinglemalt", "GUERRERO", mira="haga", fichaT=[[0, 10.9]], vida=[[0, .52]]),
    j3("gaia", "rana", "aliado", "Gaia", "GAIA", mira="vib", fichaT=[[10.9, 99]]),
    dict(tipo="senal", a="jw", t0=1.45, t1=3.6, texto="SU GUERRERO", color=RIVAL, px=50),
    dict(tipo="foco_jugador", a="jw", t0=1.5, t1=3.6, color=RIVAL, sombra=.45, radio=3.6),
    dict(tipo="flecha_ataque", de="haga", a="jw", t0=4.1, t1=6.0, color=ALIADO, alto=1.8), dict(tipo="flecha_ataque", de="peanut", a="jw", t0=5.0, t1=6.0, color=ALIADO, alto=2.2),
    dict(tipo="hechizo", forma="proyectil", de="peanut", a="jw", t=5.1, vuelo=.5, color="#6fc4ff", fuerza=.9), dict(tipo="hechizo", forma="proyectil", de="peanut", a="jw", t=5.7, vuelo=.5, color="#6fc4ff", fuerza=.7),
    dict(tipo="senal", a="vib", t0=6.2, t1=7.5, texto="SU SANADOR", color=RIVAL, px=50), dict(tipo="foco_jugador", a=["vib", "jw"], t0=6.4, t1=10.0, color=RIVAL, sombra=.42, radio=3.6), dict(tipo="foco_jugador", a="gaia", t0=11.0, t1=12.45, color=ALIADO, sombra=.42, radio=3.2, columna=.10),
    dict(tipo="senal", a="gaia", t0=11.0, t1=12.5, texto="YO, LA RANA", color=ALIADO, px=54),
    dict(tipo="regla", de="vib", a="jw", t0=7.5, t1=10.3, corre=.55, metros=17, color=ORO, dy=86, px=66),
    dict(tipo="hechizo", forma="proyectil", de="vib", a="gaia", t=11.35, vuelo=.75, color="#c77dff", fuerza=.55, bulto=2.4, arco=2.4),
]
jx = lambda *n: sum(quien(R, k)[0] for k in n) / len(n)
jz = lambda *n: sum(quien(R, k)[1] for k in n) / len(n)
C = B.cam; GX = quien(R, "Gaia")
guarda("R3", B, capas, [pose(R, 0), pose(R, .4), C(1.25, 2245, 2817, 21, 52, -196, 46), C(1.9, 2245.8, 2816.8, 15, 54, -206, 42), C(4.0, 2245.4, 2817, 14, 50, -214, 42), C(5.2, 2240.2, 2817.2, 23, 50, -208, 42), C(5.75, 2239.8, 2817.2, 22.5, 48, -204, 42),
                        C(6.8, 2229.6, 2818.4, 11.5, 25, -170, 42, 2.4), C(7.45, 2229.9, 2818.3, 12, 28, -166, 42, 2.3), C(8.4, 2238, 2817.4, 24, 72, -182, 42), C(10.2, 2238, 2817.4, 23.5, 70, -186, 42), C(11.25, *GX, 9.5, 40, -200, 42, 1.4), C(12.25, *GX, 9, 38, -197, 42, 1.4), pose(R, D - .5), pose(R, D)],
       [[0, 0], [.4, 0], [2.1, 1.4], [12.2, 1.4], [12.8, 0], [D, 0]], viva=[[0, 0], [.5, 0], [1.5, 1], [12.2, 1], [12.8, 0]], sol=[-70, 34, -45], poseJuego=True, crece=[[0, 1], [.6, 1], [1.8, 1.45], [12.25, 1.45], [12.85, 1]],
       estrella="«su sanador» → el chamán, a 17 metros y libre, gasta el turno en la rana → principio 1", **VERDE)

# =================================================================================================== R2 · B 439.0 (coliseo)
R = lee("R2"); D = DUR["R2"]; M = [1.0, D - .75]
j2 = lambda id, clase, bando, n, nombre, **kw: B.jugador(id, clase, bando, [(0, *quien(R, n))], nombre=nombre, marcas=M, **kw)      # vida = la que marca el juego en ese cuadro (39.8/33.7/90.2/92…); sin `vida` la ficha dice 100 %
capas = [
    B.mundo(), B.luces(max=8, radio=70), CIELO_V,
    j2("peanut", "mago", "rival", "Peanutmage", "MAGA", mira="gaia", vida=[[0, .34]], fichaT=[[1.0, 6.4]], reposo="Stand"),
    j2("haga", "paladin", "rival", "Hagarth", "PALADÍN", mira="jw", vida=[[0, .90]], fichaT=[[1.0, 4.3]], acciones=[[2.5, "Attack2H", 1], [4.4, "Attack1H", 1], [6.3, "Attack2H", 1]]),
    j2("jw", "guerrero_tauren", "aliado", "Jwsinglemalt", "GUERRERO", mira="haga", fichaT=[[1.0, 7.2]], vida=[[0, .26]], acciones=[[3.4, "Attack1H", 1], [5.4, "Attack2H", 1]]),
    j2("gaia", "sacerdote", "aliado", "Gaia", "GAIA", mira="jw", vida=[[0, .92]]),
    dict(tipo="hielo", a="peanut"),
    dict(tipo="foco_jugador", a=["gaia", "jw"], t0=1.6, t1=4.0, color=ALIADO, sombra=.40, radio=3.8),
    dict(tipo="regla", de="gaia", a="jw", t0=2.1, t1=4.05, metros=16, color=ORO, dy=80, px=66),
    dict(tipo="senal", u=B.uv(2253.8, 2863.3)[0], v=B.uv(2253.8, 2863.3)[1], yg=3266.8, t0=4.15, t1=5.9, texto="EL PILAR NO ESTORBA", color=ORO, px=46),
    dict(tipo="vision", de="gaia", a="jw", t0=4.6, t1=7.2, dy=74, textoSi="NADA ME TAPA"),
    dict(tipo="etiqueta", a="peanut", t0=1.8, t1=3.8, texto="EN SU HIELO", color="#9fd8ff", dx=60, dy=120, px=34),
    dict(tipo="foco_jugador", a="gaia", t0=7.5, t1=D - .8, color=ORO, sombra=.5, radio=3.6), dict(tipo="senal", a="gaia", t0=7.65, t1=D - .8, texto="?", color=ORO, px=84),
]
guarda("R2", B, capas, [pose(R, 0), pose(R, .4), C(1.35, 2257.6, 2848.6, 27, 46, -179, 46), C(1.9, 2260.4, 2847, 23.5, 48, -178, 42), C(3.8, 2260.6, 2847, 23, 46, -177, 42), C(4.6, 2257.4, 2852.8, 34, 32, -170, 42), C(6.2, 2257.4, 2852.2, 32, 32, -168, 42), C(6.9, 2257.6, 2848.4, 21, 38, -170, 42),
                        C(7.8, 2252.6, 2849.6, 18, 36, -175, 44), pose(R, D - .5), pose(R, D)],
       [[0, 0], [.4, 0], [1.95, 1.4], [8.0, 1.4], [9.2, 0], [D, 0]], viva=[[0, 0], [.5, 0], [1.5, 1], [8, 1], [9.2, 0]], sol=[60, 34, -45], poseJuego=True, crece=[[0, 1], [.6, 1], [1.8, 1.35], [8.0, 1.35], [9.3, 1]],
       estrella="«dieciséis metros» → la línea limpia entre las dos y el pilar señalado lejos → principio 1", **VERDE)

# =================================================================================================== R1 · C 494.2 (Lordaeron, patio con peste)
R = lee("R1"); D = DUR["R1"]; M = [1.0, D - 1.2]
j1 = lambda id, clase, bando, n, nombre, **kw: A.jugador(id, clase, bando, [(0, *quien(R, n))], nombre=nombre, marcas=M, **{"yg": 34.6, **kw})
rayo = lambda t, f=.9: dict(tipo="hechizo", forma="proyectil", de="gaia", a="chonn", t=t, vuelo=.72, color="#ffab2e", fuerza=f, bulto=2.6, arco=-.2, opaco=True)      # sobre la peste verde la luz sumada no se ve
capas = [
    dict(tipo="mundo", gltf="/videos/_kit_atlas3d/wx/mundo/lordaeron_ruinas.glb", marco=A.m, oculta="fk_plaguebarrel|fk_wagon01|web", anexos=["/videos/gaia_arenas_jugadas/atlas/peste_R1.glb"], recorte=[[1657, 1676, 1271, 1285, 37.5]]),
    A.luces(max=8, radio=75, centro=A.uv(1685, 1259)), CIELO_N,
    j1("fate", "monje_humano", "aliado", "Fatemonk", "MONJE", mira="chonn", vida=[[0, .74]], fichaT=[[3.7, 8.5]], acciones=[[2.8, "MonkOffenseAttackUnarmed", 1], [4.9, "MonkOffenseAttackUnarmedOff", 1], [6.0, "MonkOffenseSpecialUnarmed", 1], [6.9, "MonkOffenseAttackUnarmed", 1]]),
    j1("blowed", "guerrero", "rival", "Blowëd", "GUERRERO", mira="gaia", vida=[[0, .65]], fichaT=[[3.7, 8.5]]),
    j1("chonn", "monje", "rival", "Chonn", "MONJE", mira="fate", vida=[[0, .60]], fichaT=[[3.55, 99]], acciones=[[4.2, "MonkOffenseAttackUnarmed", 1]]),
    j1("gaia", "sacerdote", "aliado", "Gaia", "GAIA", mira="chonn", vida=[[0, .95]], vuela=[[0, 6.2]], alas="#ffe9a0", reposo="ReadySpellDirected"),
    *[rayo(t, f) for t, f in ((.9, .8), (1.4, .8), (1.9, .8), (2.4, .8), (8.1, .7))],
    dict(tipo="foco_jugador", a="gaia", t0=1.2, t1=3.4, color=ALIADO, sombra=.40, radio=4.2),
    dict(tipo="senal", a="gaia", t0=1.15, t1=3.4, texto="YO, VOLANDO", color=ALIADO, px=50),
    dict(tipo="foco_jugador", a="chonn", t0=3.6, t1=7.2, color=RIVAL, sombra=.40, radio=5), dict(tipo="senal", a="chonn", t0=3.65, t1=5.4, texto="EL MONJE", color=RIVAL, px=50),
    dict(tipo="flecha_ataque", de="fate", a="chonn", t0=5.6, t1=7.2, color=ALIADO, alto=1.6, hueco=.7),
    dict(tipo="rotulo", t0=7.55, t1=D - .85, y=846, texto="¿Y SU SANADOR? FUERA DE CUADRO", color=RIVAL),
]
C = A.cam
guarda("R1", A, capas, [pose(R, 0), pose(R, .4), C(1.15, 1682, 1261.6, 31, 42, -4, 46, 2.5), C(1.75, 1683, 1260.4, 28.5, 42, 6, 42, 2.5), C(3.3, 1683, 1260.2, 28, 41, 13, 42, 2.5), C(4.25, 1691.6, 1251.8, 14.5, 38, 20, 42), C(6.9, 1691.8, 1251.6, 14, 37, 29, 42),
                        C(8.1, 1685, 1258.8, 29, 45, 12, 44), pose(R, D - .5), pose(R, D)],
       [[0, 0], [.4, 0], [1.9, 1.6], [8.4, 1.6], [9.6, 0], [D, 0]], viva=[[0, 0], [.5, 0], [1.5, 1], [8.4, 1], [9.6, 0]], poseJuego=True, crece=[[0, 1], [.6, 1], [1.8, 1.45], [8.2, 1.45], [9.6, 1]],
       estrella="«volando» → ella dispara desde arriba; abajo, el monje con su compañero encima → principio 1", **NOCHE)
