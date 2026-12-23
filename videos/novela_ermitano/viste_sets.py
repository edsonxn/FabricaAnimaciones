# -*- coding: utf-8 -*-
"""Viste los escenarios de «Siete costillas» sin moverles un mueble: abre set/<n>.glb, le suma capas de cerca, medio y fondo y lo guarda en set_v/<n>.glb.
python viste_sets.py [choza choza2 choza_noche camino …]"""
import os, sys, math, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); os.chdir(A); sys.path[:0] = [A, os.path.join(A, "../../nucleo/atlas3d")]
from arma_set import Set, WX
from viste import Viste, abre, altura, piezas, _nodos
SAL = os.environ.get("SETV", "set_v"); os.makedirs(SAL, exist_ok=True); SITIOS = (["wxc"] if os.path.isdir("wxc") else []) + [f"set/{n}.glb" for n in ("choza", "choza_noche", "camino", "plaza", "alcaldia", "cementerio")]
ARBOL = ("duskwoodtree06", "duskwoodtreespookless01", ("duskwoodtreespookless02", .72), ("duskwoodtree07", .78), ("duskwoodtreecanopy03", .8)); LEJOS = ("duskwoodtree06", "duskwoodtreespookless01", ("duskwoodtree07", .8)); MATA = (("duskwoodbush01", .45), ("duskwoodbush02", .45), ("duskwoodbush03", .6), "duskwoodbush06", "duskwoodbush07"); HIERBA = ("duskwoodbush07", "duskwoodbush07", ("duskwoodthornbush01", 2.6), ("duskwoodmushroom01", 2.4))
from cam_aj import camaras
TOMAS = dict(choza="choza1 choza4 choza6", choza2="choza2", choza_noche="choza3 choza5 taller tumba", camino="camino encuentro puesto vela", cementerio="cementerio", plaza="plaza batalla lecciones final", alcaldia="alcaldia alcaldia2", alcaldia_dia="alcaldia3 alcaldia4 despacho")
def pasillos(n):
    """segmentos (cámara → persona) de todas las tomas de un escenario, vistos desde arriba: ahí no crece nada"""
    L = set()
    for q in TOMAS[n].split():
        for en in (.02, .5, .98):
            for c in camaras(q, en=en):
                L.add(tuple(np.round([c["cam"][0], c["cam"][2], c["mira"][0], c["mira"][2]], 1)))      # la línea de la cámara a lo que mira, siempre libre
                for _, p, _ in c["gente"]:
                    if np.linalg.norm(p - c["cam"]) < 45: L.add(tuple(np.round([c["cam"][0], c["cam"][2], p[0], p[2]], 1)))
    return np.array(sorted(L))
class Esc:
    def paso(s, x, z, d):
        a, b = s.pas[:, :2], s.pas[:, 2:]; v = b - a; k = np.clip((([x, z] - a) * v).sum(1) / np.maximum((v * v).sum(1), 1e-6), 0, 1)[:, None]; return bool((np.hypot(*(a + v * k - [x, z]).T) < d).any())
    def corona(s, x, y, z, r=.3):
        """segundos en que (x, y, z) queda pegado detrás de una cabeza en un plano de cerca: ahí nada se cuelga (el «sombrerito»)"""
        if not hasattr(s, "cam"): s.cam = [(c["cam"], [g[1] for g in c["gente"] if .3 < np.linalg.norm(g[1] - c["cam"]) < 6], c["a"] - c["de"]) for q in TOMAS[s.n].split() for c in camaras(q)]
        k = 0
        for o, G, seg in s.cam:
            v = np.array([x, y, z]) - o; d = np.linalg.norm(v)
            for h in G:
                w = h + [0, .1, 0] - o; e = np.linalg.norm(w)
                if d > e and math.acos(min(1, float(v @ w) / d / e)) < .21 / e + r * .4 / d: k += seg; break      # .21 yd = media cabeza con pelo; solo estorba lo que le nace de la silueta
        return k
    def __init__(s, n):
        s.pas = pasillos(n)
        s.n = n; b = f"set/{n}.glb"; s.s = abre(b, Set); s.w = Viste(s.s, WX, b, SITIOS); s.alt = None if n.startswith('alcaldia') else altura(b); s.A0 = lambda x, z: float(s.alt(np.array(float(x)), np.array(float(z)))); s.troncos = [(q["translation"][0], q["translation"][2]) for q in _nodos(b) if "tree" in q.get("name", "") and q.get("translation")]
    def bosque(s, linea2, r2, lejos, r3, libre, semilla=31, esc=(.3, .5), maleza=0, rm=(6, 34), hierba=0, rh=(4, 20), lejos_libre=None, centro=(0, 0), tinte=1.0, kl=1):
        """2.ª línea = árboles de verdad entre los que ya hay; 3.ª = tarjetas; maleza y hierba en manchas"""
        w = s.w; cerca = lambda x, z, d: any((x - p) ** 2 + (z - q) ** 2 < d * d for p, q in s.troncos); r = np.random.default_rng(semilla); v = k = 0
        while k < linea2 and v < 9000:
            v += 1; a, d = r.uniform(0, 6.2832), math.sqrt(r.uniform(r2[0] ** 2, r2[1] ** 2)); x, z = centro[0] + math.cos(a) * d, centro[1] + math.sin(a) * d
            if libre(x, z) or cerca(x, z, 5.2) or s.paso(x, z, 2.6) or np.hypot(*(s.pas[:, :2] - [x, z]).T).min() < 6.5: continue
            s.troncos.append((x, z)); L = w.hay(*ARBOL); g, q = L[r.integers(len(L))]; w.pon(g, x, s.A0(x, z) - .4, z, r.uniform(0, 360), r.uniform(*esc) * q, tinte=tinte); k += 1
        w.lejos(LEJOS, lejos, s.alt, *r3, semilla + 1, (esc[0] * 1.05 * kl, esc[1] * 1.15 * kl), lejos_libre or libre, hunde=.8, tinte=tinte * .8, centro=centro, junta=2.6)
        def anillo(r0, r1): return lambda r: (lambda a, d: (centro[0] + math.cos(a) * d, centro[1] + math.sin(a) * d))(r.uniform(0, 6.2832), math.sqrt(r.uniform(r0 * r0, r1 * r1)))
        if maleza: w.regados(MATA, maleza, s.alt, anillo(*rm), semilla + 2, (.35, .75), lambda x, z: libre(x, z) or s.paso(x, z, 2.3), hunde=.12, grupos=max(6, maleza // 5), junto=2.2)
        if hierba: w.regados(HIERBA, hierba, s.alt, anillo(*rh), semilla + 3, (.12, .26), libre, hunde=.03, grupos=max(8, hierba // 7), junto=1.1)
    def q(s, g, x, z, giro=0, esc=1, d=1.0, desde=2.5, tinte=.8, **k):
        """apoya la pieza en el piso, salvo que estorbe entre una cámara y una persona"""
        return None if s.paso(x, z, d) else s.w.sobre(g, x, z, (s.A0(x, z) if s.alt else 0) + desde, giro, esc, tinte=tinte, **k)
    def ocupado(s, x, z, m=2.5):
        """¿hay casa, pozo o tumba ahí? (rejilla de 1 yarda con lo que ya traía el escenario, sin árboles)"""
        if not hasattr(s, "ocu"):
            s.ocu = np.zeros((200, 200), bool)
            for p in piezas(f"set/{s.n}.glb", r"tree|suelo|bush"):
                T = p[0][p[3].reshape(-1, 3)]; T = T[T[..., 1].max(1) > s.alt(T[..., 0].mean(1), T[..., 2].mean(1)) + .9]
                for a, b, c, d in zip(*(np.clip(np.floor(q) + 100, 0, 199).astype(int) for q in (T[..., 0].min(1), T[..., 0].max(1), T[..., 2].min(1), T[..., 2].max(1)))): s.ocu[a:b + 1, c:d + 1] = True
        i, j, k = int(x // 1) + 100, int(z // 1) + 100, max(0, math.ceil(m) - 1); return bool(s.ocu[max(0, i - k):i + k + 1, max(0, j - k):j + k + 1].any())
    def caserio(s, L):
        """casas lejanas (x, z, giro, tamaño): silueta oscura de dos aguas con su chimenea y ventanas encendidas"""
        from PIL import Image
        m = s.s.textura(Image.new("RGB", (8, 8), (20, 22, 30)), "silueta"); V = []
        for x, z, g, k in L:
            a = math.radians(g); R = lambda u, y, v: [x + (u * math.cos(a) + v * math.sin(a)) * k, s.A0(x, z) - .5 + y * k, z + (-u * math.sin(a) + v * math.cos(a)) * k]
            for sg in (1, -1): s.s.malla([R(-4, 0, 3 * sg), R(4, 0, 3 * sg), R(4, 4, 3 * sg), R(-4, 4, 3 * sg), R(-4.6, 3.6, 3.7 * sg), R(4.6, 3.6, 3.7 * sg), R(4.6, 7.4, 0), R(-4.6, 7.4, 0)], [[0, 1, 0]] * 8, [[0, 0]] * 8, [[0, 1, 2], [0, 2, 3], [0, 2, 1], [0, 3, 2], [4, 5, 6], [4, 6, 7], [4, 6, 5], [4, 7, 6]], m, "caserio"); s.s.malla([R(4 * sg, 0, -3), R(4 * sg, 0, 3), R(4 * sg, 4, 3), R(4 * sg, 7.2, 0), R(4 * sg, 4, -3)], [[0, 1, 0]] * 5, [[0, 0]] * 5, [[0, 1, 2], [0, 2, 4], [4, 2, 3], [0, 2, 1], [0, 4, 2], [4, 3, 2]], m, "caserio")
            V += [(*R(u, y, 3.08), g) for u, y in ((-2.3, 2.1), (1.9, 2.2))]
        s.w.luces(V, .8, 1.05, (255, 176, 84))
    def guarda(s): s.w.cierra(); s.s.guarda(f"{SAL}/{s.n}.glb")

# Los modelos miran a +x: giro 0 = de cara al oriente, -90 = al sur (+z), 90 = al norte, 180 = al poniente
def choza(n="choza"):
    e = Esc(n); w = e.w; F = 3.95; noche = n == "choza_noche"; P, Q = w.pon, w.sobre
    # — norponiente: el embalsamador. Estante de frascos, hierbas secándose, barril y costales
    P("duskwoodbookshelf01", -2.75, F + .16, -5.25, -90, (.85, .8, .85)); x0 = -2.75
    for i, (dx, h, g, es) in enumerate(((-.8, .75, "generalbookstackshort", .01), (-.72, 1.2, "bottlesmoke", .62), (-.3, 1.2, "greenbottle02", .9), (.1, 1.2, "greenbottle02", .7), (.62, 1.2, "smallvials", .72), (-.6, 2.0, "smallvials", .72), (.0, 2.0, "greenbottle01", .95), (.4, 2.0, "bottlesmoke", .5), (.78, 2.0, "bottle01", .72), (-.72, 2.8, "ragdoll_02", .62), (-.2, 2.8, "clothyarnballyellow", 1.4), (.2, 2.8, "bottle01", .7), (.7, 2.8, "vialsbottles", .4))): (Q(g, x0 + dx, -5.2, F + h, -90 + 14 * (i % 3 - 1), es) if es > .1 else None)
    Q("barrel02", -4.95, -5.0, F + .5, 30, 1.0); Q("sack02", -4.15, -5.1, F + .5, 60, 1.05); Q("sack01", -4.4, -4.45, F + .5, 100, .9); Q("smallvials", -4.95, -5.0, F + 1.6, -60, .7)
    for i, (x, y) in enumerate(((-4.75, 2.75), (-4.4, 2.62), (-4.05, 2.78))): P("flowersbunch03", x, F + y, -5.45, 50 * i, 1.05, (180, 0), tinte=.5)
    P("webdangle02", -5.3, F + 2.6, -5.2, 45, .3)
    # — leña junto a la chimenea; de la repisa solo la punta poniente (nada arriba de la cabeza del viejo)
    Q("firewoodpile03", -1.1, -5.0, F + .5, 90, .68); Q("firewoodpile03", -1.05, -5.1, F + 1.3, 84, .5); 
    # — LO QUE VE CADA CÁMARA (v2). 1) el viejo frente a la chimenea: cuelga de la repisa a media altura; libre x .1-1.4, donde cae su cabeza
    H = lambda g, x, y, z, giro, k, c=.72, inc=(0, 90): P(g, x, F + y, z, giro, k, inc, tinte=c) if e.corona(x, F + y - .15, z) < 19 else print('  fuera', n, g, x, z, round(e.corona(x, F + y - .15, z), 1), 's tras una cabeza')      # colgado, a lo largo
    for i, (x, k) in enumerate(((-1.0, .95), (-.78, .8), (2.45, .95), (2.7, .85))[:2 if noche else 4]): H("flowersbunch03", x, 1.98, -4.72, 60 * i, k, .5, (180, 0))
    H("haunch", -.42, 1.55, -4.68, 90, .62, .7); (H("cavekoboldropecoil", 2.25, 1.35, -4.7, 0, .42, .75, (90, 0))) if not noche else None      # en choza3 la cámara se asoma por ese lado
    for g, x, k, c in (("bottlesmoke", -.62, .42, .7), ("greenbottle02", -.42, .62, .55), ("candleoff03", -.18, .55, .5), ("bottle01", 1.7, .5, .65), ("smallvials", 2.0, .55, .7), ("bottlesmoke", 2.35, .36, .6), ("greenbottle02", 2.62, .6, .55))[:3 if noche else 7]: (Q(g, x, -4.9, F + 3, -90, k, tinte=c) if e.corona(x, F + 2.45, -4.9, .15) < 19 else print("  fuera de la repisa", g, x))
    P("stormwindpainting05", 1.25, F + 3.55, -5.12, -90, .55, tinte=.75); noche or Q("cauldronempty", 1.85, -5.6, F + 1.2, 20, .5, tinte=.85)
    # 2) el viejo sentado (muro poniente): fila de cosas de oficio a la izquierda de su cabeza y frascos a contraluz en la ventana
    for i, (z, y) in enumerate(((2.75, 2.95), (3.05, 2.85), (3.75, 2.95), (5.25, 2.9))): H("flowersbunch03", -5.45, y, z, 70 * i, .95, .5, (180, 0))
    H("cavekoboldropecoil", -5.52, 1.95, 2.75, 90, .42, .7, (90, 0)); H("kitchenknife", -5.5, 2.05, 3.75, 90, 1.1, .8); H("cleaver01", -5.5, 2.0, 5.2, 90, .55, .75)
    if not noche: Q("ragdoll01", -4.95, 3.15, F + 2.2, 20, .62, tinte=.7); Q("clothboltwhite", -4.6, 2.9, F + 2.2, 80, .8, (0, 90), tinte=.6)
    # 3) Nela de pie (muro sur, el liso): jabalí, arco y flechas de cuando cazaba; barril, caja y costal al pie
    P("duskwoodboarhead01", 2.62, F + 2.8, 5.95, 90, .72, tinte=.75); H("humanbow02", -5.1, 2.2, 5.85, 0, 1.0, .75)      # libre x -.4 a 2.1: ahí cae la cabeza de Nela en choza2 y choza5
    Q("barrel02", 1.35, 5.4, F + .5, 20, .85, tinte=.8); Q("candleoff03", 1.35, 5.4, F + 2, 0, .8, tinte=.5); Q("crate01", .55, 5.5, F + .5, 8, .75, tinte=.8); Q("sack01", .55, 5.5, F + 1.6, 40, .8, tinte=.7)
    H("cavekoboldropecoil", -2.75, 2.1, 5.85, 0, .5, .75, (90, 0)); [H("flowersbunch03", x, 2.9, 5.7, 50 * i, 1.0, .5, (180, 0)) for i, x in enumerate((-4.35, -4.7))]; H("hangingshirtbrown", -4.5, 1.8, 5.9, 90, .85, .5, (0, 0))
    # 4) Nela sentada (muro oriente) y el cuarto completo: jamón y hierbas junto a la ventana, cajón de estambre abajo, cuadro, tapete y cobijas
    H("haunch", 5.62, 1.9, -2.15, 0, .55, .65); H("flowersbunch03", 5.7, 2.35, -1.75, 30, .9, .5, (180, 0)); [H("flowersbunch03", 5.7, 2.5, z, 60 * z, .95, .5, (180, 0)) for z in (1.35, 1.7, 2.1)]
    Q("crategrainempty", 5.35, .35, F + .5, 90, .62, tinte=.75); Q("clothyarnballyellow", 5.3, .2, F + .9, 0, 1.6, tinte=.6); Q("clothyarnballyellow", 5.35, .55, F + .9, 40, 1.5, tinte=.8); P("stormwindpainting04", 5.98, F + 3.2, 2.0, 180, .4, tinte=.7)
    H("cavekoboldropecoil", 5.9, 1.85, 1.45, 90, .4, .7, (90, 0)); H("cleaver01", 5.85, 1.75, 2.0, 90, .5, .75)
    if not noche: Q("bedroll_01", -4.7, -.1, F + .5, 0, 1.0, tinte=.75); Q("foldedpantsgrey", -4.7, -1.2, F + .8, 0, 1.2, tinte=.6)
    # — librero del poniente: un bosque pintado, frascos y una vela apagada
    P("stormwindpainting05", -5.5, F + 2.72, -2.95, 0, .5, tinte=.8); Q("candleoff03", -5.2, -2.2, F + 2, 20, .9); Q("vialsbottles", -5.25, -3.4, F + 2, 0, .5); Q("greenbottle02", -5.2, -2.75, F + 2, 0, .85)
    # — nororiente: caldero y venado arriba del baúl; los rasguños (x 3.1-4.3) quedan libres
    Q("barrel02", 5.2, -4.75, F + .5, 20, .8); P("duskwooddeerhead01", 5.86, F + 2.15, -2.9, 180, .72, tinte=.8)
    # — oriente: mesita con lo de coser, junto a la ventana
    Q("inntabletiny", 5.05, 1.5, F + .5, 88, .72); Q("foldedpantsgrey", 4.95, 1.15, F + 1.5, 0, 1.1); Q("foldershirtgreen", 4.95, 1.15, F + 1.6, 12, 1.05, tinte=.7); Q("clothspoolredlow", 5.2, 1.7, F + 1.5, 0, 1.1); Q("clothyarnballyellow", 4.9, 1.95, F + 1.5, 0, 1.3)
    # — suroriente: el telar y lo que sube del pueblo una vez al mes
    Q("loomhumanwhite", 3.95, 5.35, F + .5, 90, .92, tinte=.85); Q("sack02", 5.25, 5.3, F + .5, 80, 1.0); Q("clothyarnballyellow", 3.3, 4.75, F + .5, 0, 1.6); Q("clothyarnballyellow", 3.55, 4.62, F + .5, 90, 1.3, tinte=.75)
    if n != "choza": Q("shadowfanghaypile02", 2.3, 5.2, F + .5, 30, .55, tinte=.75); Q("sack01", 2.45, 5.45, F + .9, 80, .9)      # la paja del «espantapájaros»: desde que lo encarga
    # — rincón de costura: rollos parados en la esquina, ropa colgada en fila, carretes, botas
    P("hangingshirtbrown", -5.62, F + 1.9, 4.55, 0, .95, tinte=.62); Q("bootsleatherdark", -5.1, .95, F + .5, 20, .85); Q("cavekoboldropecoil", -4.7, 5.0, F + .5, 0, .6)
    if not noche: Q("clothspoolblue", -4.55, 2.4, F + 2, 0, 1.15); Q("clothspoolredlow", -4.8, 2.15, F + 2, 0, 1.15); Q("clothspoolyellow", -4.95, 3.7, F + 2, 0, 1.1); Q("foldedshirtbrown", -4.9, 4.35, F + 2, 10, 1.1, tinte=.75); Q("foldedpantsbrown", -4.9, 4.35, F + 2, -8, 1.); Q("sack01", -4.6, 2.2, F + .5, 75, .8); Q("crategrainempty", -4.5, 3.8, F + .5, 6, .72)
    for i, (g, x, z, t) in enumerate((("clothboltred", -5.35, 5.3, -8), ("clothboltgreen", -5.15, 5.5, -5), ("clothboltwhite", -4.9, 5.55, -7))): Q(g, x, z, F + .5, 25 * i, 1.3, (0, t), tinte=.7)
    P("webdangle01", 5.6, F + 2.5, 5.2, -45, .6)
    # — afuera: leña, huerto de calabazas, carreta vieja
    pat = lambda x, z: abs(x + 1.5 - 3.2 * math.sin((z - 7) * .09)) < 2.6 and z > 4; casa = lambda x, z: abs(x) < 9.4 and -9 < z < 8.8; tumba = lambda x, z: math.hypot(x - 4.2, z + 10) < 2.6
    libre = lambda x, z: pat(x, z) or casa(x, z) or tumba(x, z)
    for x, z, k, g in ((-7.6, 17.5, .42, 20), (-1.2, 23.5, .46, 140), (-10.5, 24.5, .44, 260), (-14.5, 19, .4, 80), (-4.2, 20, .4, 200)): e.troncos.append((x, z)); w.pon('duskwoodtree06', x, e.A0(x, z) - .4, z, g, k, tinte=(.62, .95, 1.6) if n == 'choza2' else (1.0, 1.35, 1.95))      # luz fría de luna; los que enmarca la puerta: más claros, para que se lean en celular
    e.bosque(46, (15, 44), 150, (42, 58), lambda x, z: libre(x, z) or math.hypot(x - 4, z + 9) < 9 or (abs(x - 8) < 7 and 0 < z < 26), 41, (.3, .46), 90, (10, 36), 0, lejos_libre=lambda x, z: False)
    w.regados(HIERBA, 230, e.alt, lambda r: (r.uniform(-22, 22), r.uniform(-20, 26)), 44, (.12, .26), libre, grupos=34, junto=1.2)
    Q("deadminelumberpilesmall", 10.6, -1.0, 6, 90, .8, tinte=.6); Q("firewoodpile03", 10.6, 1.9, 6, 0, 1.0, tinte=.8); Q("firewoodpile03", 10.7, 3.2, 6, 10, .9, tinte=.8); Q("barrel01", -4.6, 8.0, 6, 20, .95); Q("crate01", -5.9, 8.1, 6, 8, .9); Q("sack02", -5.9, 8.1, 7, 40, 1); Q("innbench", 3.6, 8.1, 5, 90, .8); Q("cavekoboldbucket", 5.6, 8.3, 6, 30, .8)
    for i, (x, z, k) in enumerate(((-11.4, 6.6, .5), (-12.8, 5.2, .42), (-11.0, 4.6, .36), (-13.6, 7.2, .4))): Q(("pumpkinpatch01", "pumpkin01")[i % 2], x, z, 6, 70 * i, k, tinte=.62)
    Q("duskwoodhaywagon", -14.0, 1.0, 6, 70, .85, tinte=.8)
    e.guarda()
def choza2(): choza("choza2")
def choza_noche(): choza("choza_noche")

def camino():
    e = Esc("camino"); w = e.w; cx = lambda z: 4 + 2.2 * math.sin(z * .07); P, Q = w.pon, w.sobre
    via = lambda a: lambda x, z: abs(x - cx(z)) < a or math.hypot(x, z) < 5.5
    e.bosque(62, (13, 50), 190, (50, 72), via(5.2), 51, (.3, .48), 150, (8, 44), 0, lejos_libre=lambda x, z: abs(x - cx(z)) < 2 and z > 0)
    w.regados(HIERBA, 330, e.alt, lambda r: (r.uniform(-24, 28), r.uniform(-28, 28)), 54, (.12, .27), lambda x, z: abs(x - cx(z)) < 2.4 or math.hypot(x, z) < 4.4, grupos=46, junto=1.2)
    # — el puesto: lo que junta una guardia que duerme al raso
    Q("duskwoodhaywagon", -9.2, -4.6, 4, 118, .8, tinte=.85); Q("shadowfanghaypile02", -7.4, -3.2, 3, 0, .7, tinte=.75); Q("barrel01", -5.6, -1.5, 2, 40, .85); Q("barrel02", -5.1, -2.3, 2, 10, .75); Q("brokenbarrel02", -6.8, 1.0, 2, 200, .7)
    Q("crate03", -5.7, 3.7, 2, 60, .95); Q("sack02", -5.7, 3.7, 2.5, 20, 1.1); Q("sack01", -5.0, 4.2, 2, 80, 1.1); Q("sack02", -4.6, .75, 2, 30, 1.0); Q("generallantern02", -4.4, 3.0, 2.5, 30, .5)
    Q("bedroll_01", -3.4, 4.6, 2, 60, 1.0); Q("bootsleatherdark", -2.3, 3.4, 2, 200, .8); Q("mug01", -1.75, -1.2, 2, 30, .8); Q("generaldirtyplate01", -1.75, -1.5, 2, 30, .5); Q("firewoodpile03", -2.9, -1.0, 2, 30, .6); Q("cavekoboldbucket", -3.6, -1.7, 2, 100, .7); Q("cavekoboldropecoil", -5.3, 2.6, 2, 0, .55); Q("innbench", -2.6, -2.9, 2, 128, .75)
    # — orilla del camino: cercas que siguen hasta perderse, alguna ya vencida
    for z in range(-38, 44, 5):
        for sg, r0 in ((-1, 3.6), (1, 3.4)):
            if -8 < z < 12 or (z * 7 + sg * 3) % 4 == 0: continue
            x = cx(z) + sg * r0
            if e.paso(x, z, 1.8): continue
            g = 90 + math.degrees(math.atan(2.2 * .07 * math.cos(z * .07))); P(("duskwoodfencetop", "duskwoodfencebottom", "duskwoodfencebottombroken")[(z // 5) % 3], x, e.A0(x, z), z, g, .95, tinte=.75)
    e.guarda()
def alcaldia(n="alcaldia"):
    """el salón de 40 yardas que se ve detrás de Nela estaba pelón: archivo, bancas de espera, estandartes y velas"""
    e = Esc(n); q = e.q; P = e.w.pon; dia = n.endswith("dia"); L = ("vialsbottles", "scrolla02", "bottle01", "scrollb03", "bookmediumopen05")
    [P("stormwindrug02", -50, 1.02, z, 0, 1.9, tinte=.85) for z in (0, 3.3, 6.6, 9.9, 13.2)]      # encimados: a 3.6 se veía el piso claro entre tapetes
    for z in (-.9, .9, 7.1, 8.9, 15.1, 16.9):      # entre columna y columna (las hay en z 4, 12 y 20)
        for x, g in ((-57.5, 0), (-42.7, 180)):
            q("duskwoodbookshelf02" if (z + x) % 2 > 1 else "duskwoodbookshelf01", x, z, g, .95, .8, 3)
            for i, h in enumerate((.9, 1.7, 2.5)): e.w.sobre(L[(i + int(z)) % 5], x, z + (i - 1) * .45, 1 + h, g + 90, .8, tinte=.75)
            (q("crate01", x + (1.1 if g == 0 else -1.1), z + 1.6, 12 * z, .9), q("scrolla02", x + (1.1 if g == 0 else -1.1), z + 1.6, 40, .9, desde=4)) if z in (.9, 8.9, 16.9) else None
    for z in (1.5, 8.5, 15.5): q("innbench", -54.6, z, 90, 1); q("innbench", -45.4, z, 90, 1)
    for z in (4, 12): q("candelabratall02", -55.6, z, 0, .9); q("candelabratall02", -44.4, z, 0, .9)
    for x, k in ((-55.2, 1), (-44.9, 4)): k == 4 and P("stormwindpainting04", x, 5.4, -11.9, -90, .55, tinte=.75)
    for z, k in ((1.4, 2), (8.2, 5), (15, 4)): P(f"stormwindpainting0{k}", -57.55, 5.2, z, 0, .7, tinte=.7); P(f"stormwindpainting0{6 - k}", -42.45, 5.2, z, 180, .7, tinte=.7)
    q("inntable", -50, 21.5, 0, 1); q("candelabra01", -50, 21.5, 0, 1, desde=4); q("generalmedchair01", -51.8, 21.5, 0, 1); q("generalmedchair01", -48.2, 21.5, 180, 1)
    for i, (x, z) in enumerate(((-57.2, -10.6), (-56.4, -11.2), (-43, -10.8), (-57.3, -8.6), (-43.2, -9.4))): q(("crate02", "barrel01", "crate01", "sack02", "stormwindcrate01")[i], x, z, 31 * i, .9, .8, 4)
    # lo que ve la cámara del alcalde (75 s): cosas de oficina a contraluz en el alféizar; libre x -51.3 a -48.9, donde cae su cabeza
    for g, x, k, a in (("bottlesmoke", -52.0, .42, 0), ("bookmedium07", -51.72, .75, 80), ("scrolla02", -51.72, .5, 70), ("candleoff03", -51.5, .6, 0), ("goblet02", -48.72, .7, 0), ("scrollb03", -48.35, .55, 100), ("scrolla02", -48.3, .5, 80), ("vialsbottles", -48.05, .32, 0)): e.w.sobre(g, x, -12.05, 4.1, a, k, tinte=.6)
    P("stormwindpainting05", -57.5, 5.6, -7.6, 0, .85, tinte=.7); q("duskwoodbookshelf02", -57.6, -6.6, 0, .9, .8, 4); [e.w.sobre(L[i], -57.6, -6.9 + .3 * i, 2.4 + h, 90, .8, tinte=.7) for i, h in enumerate((.9, 1.7, 2.5))]
    if dia: [q("crategrainempty", x, z, g, 1.0, .8, 4) for x, z, g in ((-56.2, -7.4, 20), (-44.2, -11.3, 60), (-55.4, -10.4, 75))]     # se acumularon las cajas de reclamos
    e.guarda()
def alcaldia_dia(): alcaldia("alcaldia_dia")

def w_hierba(i): h = HIERBA[i % len(HIERBA)]; return h if isinstance(h, str) else h[0]
def plaza():
    e = Esc("plaza"); [b.update(scale=[1, .62, .76]) for b in e.s.J["nodes"] if b.get("name", "") in ("banca", "innbench") and b.get("scale", [1, 1, 1])[1] == 1]      # las bancas llegaban al pecho
    [b.update(translation=[0, 0, -.62]) for b in e.s.J["nodes"] if b.get("name", "").startswith("encargo_") and not b.get("translation")]      # los papeles estaban dentro de la madera
    [b.update(scale=[.8] * 3) for b in e.s.J["nodes"] if b.get("name") == "pozo"]      # el brocal llegaba al cuello
    from PIL import Image      # el salón de la alcaldía es un cascarón: por la puerta se veía el cielo; adentro queda penumbra con un resplandor de velas abajo
    im = Image.new("RGB", (64, 64)); im.putdata([tuple(int(a + (b - a) * math.exp(-((i % 64 - 32) / 17) ** 2 - ((i // 64 - 46) / 15) ** 2)) for a, b in ((13, 120), (11, 72), (14, 30))) for i in range(4096)])
    e.s.malla([[-6, -1, -79], [7, -1, -79], [7, 10, -79], [-6, 10, -79]], [[0, 0, 1]] * 4, [[0, 1], [1, 1], [1, 0], [0, 0]], [[0, 1, 2], [0, 2, 3]], e.s.textura(im, "penumbra"), "relleno_puerta")
    w = e.w; q = e.q; calle = lambda x, z: abs(z - 4 * math.sin(x * .06)) < 4.5 or (abs(x - 2) < 5 and z < 0) or math.hypot(x, z) < 15
    libre = lambda x, z: calle(x, z) or e.ocupado(x, z) or z < -10 and abs(x - 2) < 24 or math.hypot(x - 4.2, z - 3.8) < 3      # la alcaldía manda en el fondo; Royce cae en (4.6, 4.2)
    e.bosque(34, (24, 62), 170, (60, 74), libre, 61, (.34, .5), 110, (17, 60), 0, lejos_libre=lambda x, z: z < 0 and abs(x - 1) < 27, kl=.7)      # sin tarjetas delante de la alcaldía: es lo que se ve detrás de Nela y Bram
    w.regados(HIERBA, 300, e.alt, lambda r: (r.uniform(-34, 34), r.uniform(-46, 36)), 64, (.12, .27), lambda x, z: math.hypot(x, z) < 8 or abs(x - 2) < 2.6 and z < 0 or e.ocupado(x, z, .4), grupos=44, junto=1.2)
    # — junto a las casas: lo que la gente deja afuera
    for g, x, z, a, k in (("deadminelumberpilelarge", -3.5, 25, 0, 1), ("firewoodpile03", -7.2, 25.2, 90, 1.1), ("barrel01", -20.5, -1, 0, 1), ("barrel02", -20.2, .4, 40, .95), ("brokenbarrel02", -19.6, 9.8, 120, .9), ("crate01", -20.4, 11.2, 14, 1), ("sack02", -19.2, 11.6, 70, 1), ("innbench", -19.4, 5.6, 90, 1), ("firewoodpile03", 15.2, -11.6, 30, 1.1), ("firewoodpile03", 15.9, -10.4, 34, 1), ("barrel01", 14.6, -13.8, 0, 1), ("shadowfanghaypile01", 13.6, 11.4, 40, 1.2), ("shadowfanghaypile02", 10.4, 12.2, 90, 1.1), ("sack01", 9.2, 10.8, 10, 1.1), ("crate03", 12.4, -5.4, 30, 1), ("cavekoboldbucket", 1.7, -.4, 30, .9), ("cavekoboldropecoil", -1.5, 1.3, 0, .8), ("deadminelumberpilesmall", -13.5, -13.6, 80, 1), ("barrel01", 8.6, -36, 0, 1), ("crate02", -5, -38.5, 20, 1), ("barrel02", -4.2, -37.5, 60, 1), ("woodcross02", 17, 17, 20, 1), ("duskwoodhaywagon", -12.6, 14.6, 130, .9), ("crate01", 5.9, 12.8, 50, .9)): q(g, x, z, a, k)
    for i, (x, z, k) in enumerate(((16.4, 13.2, .5), (17.6, 14.6, .42), (15.6, 15.4, .36), (18.8, 12.6, .46), (-15.4, 12.8, .4))): q(("pumpkinpatch01", "pumpkin01")[i % 2], x, z, 70 * i, k, tinte=.7)
    for x0, z0, g in ((-21, -13, -20), (-25, -11.4, -20), (17.5, 9.4, 10), (21.5, 9.0, 0), (-6.2, -41, 90), (9.9, -24.5, 90), (-16, 17, 40), (6, 17, 0), (1.5, 17.4, 4)): q("duskwoodfencebottombroken" if x0 == 21.5 else "duskwoodfencetop", x0, z0, g, 1)
    # lo que queda detrás de Nela y Bram cuando bajan platicando de la alcaldía (cámaras hacia el norte): leña, cajas y ventanas prendidas lejos
    for g, x, z, a, k in (("firewoodpile03", 8.6, -34.5, 20, 1.1), ("barrel01", 11.2, -31.2, 0, 1), ("barrel02", 11.9, -32, 40, .9), ("crate01", 9.9, -29.6, 15, 1), ("barrel02", -7.8, -36, 0, .95), ("sack02", -7.0, -36.8, 60, 1), ("crate01", 4.8, -44, 24, 1), ("brokenbarrel02", 6.4, -39.5, 200, .9)): q(g, x, z, a, k, 1.2)
    w.regados(MATA, 26, e.alt, lambda r: (r.uniform(12, 24) * r.choice([-1, 1]), r.uniform(-56, -46)), 67, (.3, .5), lambda x, z: e.ocupado(x, z, .6), hunde=.1)
    for i, a in enumerate((20, 95, 160, 230, 300)): w.sobre(w_hierba(i), 7.55 + .42 * math.cos(a), -1.22 + .42 * math.sin(a), 2, 70 * i, .16, tinte=.8)      # el poste de encargos nace de la hierba: sin esto parece flotar
    e.caserio([(-52, -26, 40, 1), (-46, 30, 130, 1.05), (42, -40, -40, 1), (54, 26, 235, 1), (-22, -54, 10, .95), (30, 56, 200, 1), (-62, 2, 90, 1.1), (26, -62, -15, 1)])
    e.guarda()

def cementerio():
    e = Esc("cementerio"); w = e.w; q = e.q; via = lambda x, z: abs(x - 3.2 - 2.5 * math.sin(z * .12)) < 2.6 and z > 0 or math.hypot(x, z) < 6
    e.bosque(12, (28, 50), 120, (52, 66), via, 71, (.34, .5), 46, (12, 40), 0, lejos_libre=lambda x, z: False, kl=.6)      # árboles bajos al fondo: se les ve el cielo encima
    w.regados(HIERBA, 320, e.alt, lambda r: (r.uniform(-24, 24), r.uniform(-22, 22)), 74, (.12, .27), lambda x, z: via(x, z) and math.hypot(x, z) > 4 or math.hypot(x, z) < 3.2, grupos=48, junto=1.2)
    r = np.random.default_rng(76); L = ("tombstonemonument01", "woodcross01", "woodcross02", "tombstonemonument02", "woodcross02", "dirtmound01", "duskwoodgraveframe"); V = []; k = 0      # segunda y tercera fila de tumbas: el pueblo lleva años enterrando gente
    while k < 34:
        x, z = r.uniform(-24, 24), r.uniform(-16.5, 16)
        if math.hypot(x, z) < 8.5 or via(x, z) or any(math.hypot(x - a, z - b) < 3.4 for a, b in V) or e.ocupado(x, z, .8): continue
        V.append((x, z)); k += 1; q(L[k % 7], x, z, r.uniform(-16, 16) + (90 if k % 7 == 5 else 0), r.uniform(.8, 1.05), 1.4, incl=(r.uniform(-7, 7), r.uniform(-5, 5)))
    q("coffin", -7.6, 3.2, 24, 1); q("coffinlid", -7.0, 1.7, 70, .95); q("flowerswreath01", -.9, -3.6, 0, .8); q("flowerswreath02", 6.2, -3.6, 0, .8); q("flowersbunch03", -3.6, -2.7, 40, 1); q("generallantern02", -5.0, 4.9, 30, .7)
    for z in range(-16, 17, 5): q("gatesegment01", -21, z, 0, 1.1); q("gatesegment02", 21, z, 0, 1.1)
    e.caserio([(16, 56, 195, 1), (-20, 54, 160, .95)]); e.guarda()

if __name__ == "__main__":
    for n in sys.argv[1:] or ("choza", "choza2", "choza_noche", "camino"): globals()[n]()
