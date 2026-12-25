# -*- coding: utf-8 -*-
"""Puesto 14 · los jabalíes de Durotar (Gavilán, 24-dic). Lo carga tomas.py (OTROS)."""
import math, os
import numpy as np
from PIL import Image
from tapa import proyector
from tomas import A, V, W, CR, D, WX, SU, dura, pal, pro, toma, mod, Senda, alfa
DUR = V + "mapas/durotar_4k.jpg"
KD = W + "kalimdor/durotar/passivedoodads/"
JAB, JABM, TROL, ORCO, TAU = [CR + f"o1_{n}.glb" for n in ("jabali_durotar", "jabali_durotar_mayor", "trol_nv1", "orco_nv1", "tauren_nv1")]
CARNE = [W + f"generic/human/passivedoodads/meat/bloodymeat0{i}.glb" for i in (1, 2)]
PALM = [alfa(f"world/kalimdor/durotar/passivedoodads/trees/durotarpalm0{i}.glb") for i in (1, 2, 3)]
RISCO = [KD + f"rocks/durotarrock0{i}.glb" for i in (1, 3, 4)]        # la 02 es una losa acostada: suelta en el mapa parece un tubo
R = lambda x, n=2: round(float(x), n)


def curva(q, paso=.5):
    """la misma ruta sin esquinas (Catmull-Rom), con un punto cada `paso` unidades: los que corren giran poco a poco"""
    P = np.array([[u * 100, v * D] for u, v in q]); P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); o = []
    for i in range(1, len(P) - 2):
        a, b, c, d = P[i - 1:i + 3]; n = max(2, int(np.linalg.norm(c - b) / paso))
        for s in np.arange(n) / n: o.append(.5 * (2 * b + (c - a) * s + (2 * a - 5 * b + 4 * c - d) * s * s + (3 * b - a - 3 * c + d) * s ** 3))
    o.append(P[-2]); return Senda([(R(x / 100, 5), R(z / D, 5)) for x, z in o])


def a_la_vista(capa, cam, corto=.9, junta=.7):
    """parte una capa `modelo` que camina en los tramos en que la cámara ve CUALQUIER parte de su cuerpo (lo demás no se dibuja). Los huecos cortos no se parten: nadie se esfuma ni reaparece a la vista"""
    E, K, h = dict(camara=cam), capa["camina"], capa["alto"]; vis, o = [], []
    for k in K:
        q, ve = proyector(E, k[0])[0], False
        for du, dv, y in [(0, 0, 0), (0, 0, h * 1.1), (h, 0, h * .6), (-h, 0, h * .6), (0, h, h * .6), (0, -h, h * .6)]:
            z, x, y_ = q(k[1] + du / 100, k[2] + dv / D, y); ve = ve or (z > .2 and abs(x) < 1.80 and abs(y_) < 1.02)
        vis.append(ve and capa["t0"] <= k[0] <= capa["t1"])
    salto = lambda a, b: any(math.hypot((q[1] - p[1]) * 100, (q[2] - p[2]) * D) > 6 for p, q in zip(K[a:b], K[a + 1:b + 1]))      # la vuelta a las puertas: ahí siempre se parte
    i, tr = 0, []
    while i < len(K):
        if not vis[i]: i += 1; continue
        j = i
        while j + 1 < len(K) and vis[j + 1] and not salto(j, j + 1): j += 1
        if tr and K[i][0] - K[tr[-1][1]][0] <= junta and not salto(tr[-1][1], i): tr[-1][1] = j
        else: tr.append([i, j])
        i = j + 1
    for i, j in tr:
        if K[j][0] - K[i][0] >= corto: m, n = max(0, i - 1), min(len(K) - 1, j + 1); m, n = (i if salto(m, i) else m), (j if salto(j, n) else n); e = min(len(K) - 1, n + 1); e = n if salto(n, e) else e; o.append({**capa, "t0": max(capa["t0"], K[m][0]), "t1": min(capa["t1"], K[n][0] + (0 if n > j else 1)), "camina": K[m:e + 1]})
    return o


COSTA = [(.4560, .1230), (.4700, .1385), (.5100, .1440), (.5480, .1436), (.5690, .1600), (.5830, .1960), (.5845, .2300), (.5790, .2680), (.5820, .3000), (.5895, .3340), (.5925, .3750), (.5900, .4080), (.5760, .4220), (.5510, .4250)]
CAMINO = [(.4560, .1230), (.4620, .1700), (.4680, .2600), (.4950, .2980), (.5200, .3450), (.5250, .4050), (.5310, .4180)]      # el camino pintado del mapa


def p14a():
    """P14A «Jabalí tras jabalí»: la manada ES la ruta; el mago la remonta a contracorriente y deja la costa sembrada de carne: 42, y otros tres carriles iguales = 168"""
    f, p = dura("P14A"), lambda *a: pal("P14A", *a)
    pue, baja, cost, cer, jab, sin, mago, doce, crono, n42, car, qui, n168, hora = p("p14_1", "puertas"), p("p14_1", "baja"), p("p14_1", "costa"), p("p14_1", "cerrotajo"), p("p14_1", "jabali tras"), p("p14_1", "sin una"), p("p14_2", "un mago"), p("p14_2", "doce"), p("p14_2", "cronometro"), p("p14_2", "cuarenta"), p("p14_2", "carne"), p("p14_2", "quince"), p("p14_2", "ciento"), p("p14_2", "por hora")
    S0 = curva(COSTA); hue = lambda t: 1 + .75 * min(1, max(0, (t - sin) / (mago - 1.4 - sin)))      # la manada le abre un pasillo al mago antes de que entre
    S = Senda([S0.pt(s, .75 * min(1, s / 3, (S0.largo - s) / 3)) for s in np.arange(0, S0.largo + .01, .4)]); LG = S.largo      # tres cuartos de unidad tierra adentro: nadie corre sobre el mar
    # el paso de la manada: la cabeza llega a Cerrotajo cuando la voz lo dice y después baja el ritmo; nadie se detiene
    v2 = 4.3; marcha = lambda t: LG * min(1, max(0, (t + .5) / (cer + .6))) ** 1.05 + max(0, t - cer - .1) * v2
    N, C, cierra = 40, LG + 2.4, sin + .6                                             # `cierra` = de las puertas ya no sale ninguno
    L = [dict(tipo="mapa", textura=DUR, relieve=0, quema=.9, sat=1.0)]; manada = []
    r = np.random.default_rng(14); carril = (-1.1, .62, -.62, 1.05)
    for i in range(N):
        off = i * C / N + r.uniform(-.12, .12); l = carril[i % 4] + r.uniform(-.12, .12); cam_, zo, ta, vivo = [], [], None, True
        for t in np.arange(0, f + .15, .15):
            q = marcha(t) - off
            if q < 0: continue
            vuelta, s = divmod(q, C)
            if ta is not None and vuelta != ta:                                       # llegó al fuerte: vuelve a salir por las puertas, o ya no
                if t > cierra: vivo = False; break
                cam_.append([R(t - .005), *S.pt(0, l)])
            if ta is None: t_1 = R(t)
            ta = vuelta; g = min(1, s / .9, max(0, (LG - s) / 1.3)); cam_.append([R(t), *S.pt(s, l * hue(t) * min(1, .35 + s / 3, .25 + max(0, LG - s) / 3))]); zo.append([R(t), R(max(.001, g))])
        if len(cam_) < 3: continue
        lim = cam_[:2]                                                               # sin pasitos hacia atrás en las curvas (se volteaban un cuadro); el salto de vuelta a las puertas sí se respeta
        for k in cam_[2:]:
            a, b = lim[-2:]; x0, z0, x1, z1 = (b[1] - a[1]) * 100, (b[2] - a[2]) * D, (k[1] - b[1]) * 100, (k[2] - b[2]) * D
            if x0 * x1 + z0 * z1 < 0 and math.hypot(x0, z0) < 4 and math.hypot(x1, z1) < 4 and k is not cam_[-1]: continue
            lim.append(k)
        cam_ = lim
        manada.append(mod(JABM if i % 7 == 3 else JAB, 0, 0, alto=R(r.uniform(1.0, 1.2) * (1.15 if i % 7 == 3 else 1)), mancha=.95, t0=t_1, t1=R(f + 1 if vivo else cam_[-1][0]), camina=cam_, zoom=zo, rumboSuave=.3, vuelve="la manada es un solo grupo", anims=[[0, "Run", R(r.uniform(1.15, 1.35))], [cer + .4, "Run", R(r.uniform(.92, 1.08))]], fase=R(r.uniform(0, 6)), **(dict(ancla="cabeza") if i == 0 else {})))
    for t, s, n in [(pue - .4, .8, 60), (pue + .5, 1.4, 50), (cer - .1, LG - 1.0, 70), (cer + .9, LG - 1.2, 50)]:
        u, v = S.pt(s); L.append(dict(tipo="polvo", u=u, v=v, t0=R(t), n=n * 2 // 3, radio=.014, tam=1.1, color="#c98a5c"))
    # el mago va por en medio, al revés que todos
    s0 = 21.4; paseo = [(mago - 1.0, s0 + 6.2), (mago + .35, s0 + .9), (crono + .55, s0 + .85), (n42 + .1, s0 - 1.0), (qui + .9, s0 - 13.0), (f, s0 - 13.02)]
    L.append(mod(TROL, 0, 0, alto=1.75, mancha=.95, ancla="mago", vuelve="el mago del cronometrado", t0=R(mago - 1.0), camina=[[R(t), *S.pt(s, 0)] for (a, x), (b, y) in zip(paseo, paseo[1:]) for t, s in [(a + (b - a) * k / 12, x + (y - x) * k / 12) for k in range(12)]] + [[f, *S.pt(paseo[-1][1], 0)]],
                 anims=[[0, "Run", 1.1], [mago + .35, "MagSpellCastBothFront", 1.15, False], [doce + .25, "MagSpellCastBothFront", 1.15, False], [crono + .5, "Run", 1.1], [qui + .9, "EmoteCheer", 1, False], [n168 + .3, "EmoteFlex", 1, False]]))
    for k, (tm, sm) in enumerate([(mago + .75, s0 - 2.4), (doce + .65, s0 - 2.0)]):                # dos que le embisten de frente y caen
        b, h, c = S.pt(sm, 0), S.pt(s0 - 1.4 + .55, 0), S.pt(sm + .35, 0)
        s1 = 1.0; ca = [[R(tm - (sm - s1) * (1 - j / 30) / v2), *S.pt(s1 + (sm - s1) * j / 30, 0)] for j in range(31)] + [[R(tm + .25), *c], [R(tm + 2), R(c[0] + (c[0] - b[0]) * .01, 6), R(c[1] + (c[1] - b[1]) * .01, 6)]]
        L += [mod(JAB, 0, 0, alto=1.15, mancha=.95, t0=ca[0][0], ya_t0=True, zoom=[[ca[0][0], .001], [R(ca[0][0] + .35), 1]], rumboSuave=.3, t1=R(tm + 1.25), ancla=f"caido{k + 1}", vuelve="la manada es un solo grupo", camina=ca, anims=[[0, "Run", 1.0], [tm, "Death", 1.4, False]]),
              dict(tipo="dardo", vuelve="el hechizo del mago del puesto", de=[*h, 1.15], a=[*S.pt(sm + .3, 0), .6], t0=R(tm - .3), dur=.3, radio=.24), dict(tipo="polvo", u=b[0], v=b[1], t0=R(tm), n=24, radio=.006, tam=.8, color="#d08a55")]
    # 42 trozos, de sur a norte, por donde él pasa; y luego otros tres carriles con 42 cada uno
    K = curva(CAMINO); mez = lambda s, w, l=0: tuple(R(x * (1 - w) + y * w, 5) for x, y in zip(S.pt(s, l), K.pt(s / LG * K.largo, 0)))      # w = cuánto se arrima del borde del mar al camino
    def siembra(l, a, b, sem, sur=LG - 1.6, nor=1.6, al=1.05, pasa=None):
        for g in range(7): L.append(dict(tipo="arboles", modelos=CARNE, medida="mayor", alto=al, semilla=sem + g, puntos=[[*mez(sur + (nor - sur) * (g * 6 + j) / 41, l, .45 if j % 2 else -.45), al, (g * 67 + j * 101) % 360] for j in range(6)], crecer=[R(q := max(a + (b - a) * g / 7, pasa(sur + (nor - sur) * g * 6 / 41) if pasa else 0)), R(q + (b - a) * 1.3 / 7)]))
    siembra(0, n42 - .1, qui - .1, 20, pasa=lambda s: min(qui + .9, n42 + .15 + (s0 - 1 - s) / 12 * (qui + .8 - n42)))      # la carne queda detrás de él, nunca delante
    for k, (l, t) in enumerate([(.27, n168 - .05), (.54, n168 + .45), (.81, n168 + .95)]): siembra(l, t, t + .85, 40 + 10 * k)
    L.append(dict(tipo="arboles", semilla=5, alto=3.0, crecer=[-2, -1], modelos=PALM, puntos=[[.6035, .245, 2.9, 10], [.5975, .305, 3.2, 80], [.568, .250, 2.7, 200], [.445, .165, 2.8, 300], [.495, .165, 2.7, 45], [.530, .122, 2.9, 20], [.612, .392, 3.0, 260], [.520, .440, 2.8, 90]]))
    L.append(dict(tipo="arboles", semilla=3, medida="mayor", alto=1, modelos=RISCO, puntos=[[.468, .118, 1.9, 20], [.606, .318, 1.6, 220], [.560, .395, 1.8, 80]]))
    L.append(pro(f, [[0, [52, 18, 30]], [jab, [40, 20, 34]], [n42, [20, 40, 34]], [f, [-30, 44, 34]]], nubes=[[0, .25], [n42, .12]], viento=.08, niebla=dict(color="#e6a877", densidad=[[0, .006], [jab, .012], [n42, .005], [f, .003]], rayos=[[0, .3], [jab, .55], [n42, .25]]), color=dict(exposicion=1.06, luces="#ffe0b8")))
    P = lambda t, s, dist, incl, giro, l=0, **k: dict(t=R(t), u=S.pt(s, l)[0], v=S.pt(s, l)[1], dist=dist, incl=incl, giro=giro, **k)
    cam = [P(0, 2.2, 13.5, 44, 12), P(pue + .2, 4.4, 13, 42, 6), P(baja + .3, marcha(baja + .3) - 2, 13.5, 40, -10), P(cost + .3, marcha(cost + .3) - 2, 13, 35, -24, sobre=.4), P(cer + .1, LG - 2.2, 13, 33, -8, sobre=.5),
           P(jab + .5, s0 + 1, 8.6, 26, 22, sobre=.6), P(sin + .3, s0 + .2, 7.8, 26, 30, sobre=.7), P(mago - .7, s0 + 2.0, 11.6, 30, 25, sobre=.3), P(mago + .6, s0 - .6, 9.4, 29, 19, sobre=.5), P(crono + .3, s0 - .7, 9.4, 29, 10, sobre=.5), dict(t=R(car + .1), u=.548, v=.297, dist=38, incl=50, giro=4), dict(t=R(n168 + .2), u=.548, v=.300, dist=37.5, incl=52, giro=0), dict(t=f, u=.545, v=.302, dist=37, incl=50, giro=-5)]
    L[1:1] = [x for m in manada for x in a_la_vista(m, cam)]
    return toma(f, "«Jabalí tras jabalí, sin una sola pausa» → la manada sale por las puertas y dibuja ella misma la ruta hasta Cerrotajo; el mago la remonta al revés y la costa queda sembrada de carne → principio 7", "P14A · n.º 14 Jabalíes · frases p14_1 y p14_2", cam, L), \
        [[R(pue - .4), "la manada sale en estampida (pezuñas, sigue hasta el s 14)"], [R(cer - .1), "la cabeza llega a Cerrotajo"], [R(jab), "gruñidos de jabalí muy cerca"], [R(mago + .45), "hechizo de escarcha y cae uno"], [R(doce + .35), "segundo hechizo y cae otro"], [R(n42 - .1), "brotan 42 trozos, de sur a norte (golpecitos seguidos)"], [R(n168 - .05), "carril 2 de carne"], [R(n168 + .45), "carril 3"], [R(n168 + .95), "carril 4 (= 168)"]]


def p14b():
    """P14B «Casi dos de oro»: caen una plata y pico y dos de oro, pero a la segunda le da un bocado el jabalí; detrás, la fila de cocineros resulta ser un círculo"""
    f, p = dura("P14B"), lambda *a: pal("P14B", *a)
    pide, plata, ruta_, casi, dos, oro, compran, coc, emp, nunca, acab = p("p14_5", "se pide"), p("p14_5", "una plata"), p("p14_5", "la ruta"), p("p14_5", "casi"), p("p14_5", "dos de"), p("p14_5", "oro"), p("p14_6", "la compran"), p("p14_6", "cocineros"), p("p14_6", "empezando"), p("p14_6", "nunca"), p("p14_6", "se acaban")
    CX, CY, RR = .4310, .1880, 3.7; X = lambda x, z: (R(CX + x / 100, 5), R(CY + z / D, 5))
    # la loma: media esfera suave en el centro; la fila le da la vuelta por abajo
    g = np.mgrid[0:683, 0:1024]; q = np.hypot((g[1] / 1024 - CX) * 100, (g[0] / 683 - CY) * D); Image.fromarray((255 * np.clip(np.cos(np.clip(q / 2.9, 0, 1) * math.pi / 2), 0, 1) ** 1.4).astype("uint8")).convert("RGB").save(os.path.join(A, "mapas/durotar_loma.png"))
    L = [dict(tipo="mapa", textura=DUR, altura=V + "mapas/durotar_loma.png", relieve=1.5, segs=520, falda=False, quema=.9, sat=1.0),
         mod(W + "azeroth/burningsteppes/passivedoodads/bonfire/orcbonfire.glb", *X(0, 0), ancho=1.9, mancha=1.6, giro=20), mod(W + "generic/human/passivedoodads/cauldrons/cauldron.glb", *X(.0, .0), dy=.55, ancho=1.15, giro=10, mancha=False, ancla="caldero"),
         dict(tipo="fuego", u=CX, v=CY, alto=1.0, ancho=.8), dict(tipo="luz", xyz=[(CX - .5) * 100, 3.0, (CY - .5) * D], color="#ff9a48", dist=9, intensidad=[[0, 5], [f, 9]])]
    # la fila: 17 cocineros nuevos dando vueltas; el que pasa por la carne se lleva la suya
    n, w = 17, .27; pasa = math.pi / 2                                                  # ángulo del puesto de carne (al frente, abajo)
    for i in range(n):
        a0 = i * 2 * math.pi / n; k = i % 3; al = (1.35, 1.5, 1.6)[k]
        an = lambda t: a0 - w * t
        L.append(mod((ORCO, TROL, TAU)[k], 0, 0, alto=al, mancha=.85, vuelve="la fila de cocineros son los mismos tres", camina=[[R(t), *X(RR * math.cos(an(t)), RR * math.sin(an(t)))] for t in np.arange(0, f + .3, .25)], anims=[[0, "Walk", .72]], fase=i * .37, **(dict(ancla=f"cocinero{i + 1}") if i in (4, 5) else {})))
    # la carne y el dinero, delante de la fila
    mc = X(-1.4, 5.35); L += [dict(tipo="monton", vuelve="los 42 trozos del cronometrado, juntos", gltfs=CARNE, n=42, u=mc[0], v=mc[1], radio=.95, cerro=.8, alto=.62, t0=.1, t1=R(pide + .2), ancla="carne")]
    m1, c1, c2, o1, o2 = X(.35, 5.95), X(1.18, 6.45), X(1.15, 5.45), X(2.35, 5.85), X(4.05, 6.15)
    L += [dict(tipo="moneda", plata=True, u=m1[0], v=m1[1], t0=R(plata), radio=.55, ancla="plata", vuelve="las monedas son la cuenta del puesto"), dict(tipo="moneda", cobre=True, vuelve="el pico de la plata", u=c1[0], v=c1[1], t0=R(plata + .45), radio=.25), dict(tipo="moneda", cobre=True, vuelve="el pico de la plata", u=c2[0], v=c2[1], t0=R(plata + .62), radio=.25),
          dict(tipo="moneda", u=o1[0], v=o1[1], t0=R(casi - .25), radio=.74, ancla="oro1", vuelve="las monedas son la cuenta del puesto"), dict(tipo="moneda", u=o2[0], v=o2[1], t0=R(dos - .15), radio=.74, muerde=R(oro + .32), t1=R(emp - .45), ancla="oro2", vuelve="las monedas son la cuenta del puesto; aquí a la segunda le falta el bocado")]
    b0, b1, b2 = X(7.6, 9.3), X(5.55, 6.75), X(9.6, 8.6)
    L.append(mod(JABM, 0, 0, alto=1.25, mancha=1.0, t0=R(ruta_ + .1), t1=R(compran + 1.0), ancla="jabali", rumboSuave=.3, camina=[[R(ruta_ + .1), *b0], [R(oro - .1), *b1], [R(compran - .1), R(b1[0] - .00012, 6), R(b1[1] - .00002, 6)], [R(compran + 1.2), *b2]], anims=[[0, "Run", 1.0], [oro - .1, "AttackUnarmed", 1.1, False], [oro + .85, "EmoteEat"], [compran - .1, "Run", 1.15]]))
    L.append(dict(tipo="polvo", u=o2[0], v=o2[1], t0=R(oro + .32), n=18, radio=.004, tam=.35, color="#ffd45e"))
    aro = [list(X((RR + .75) * math.cos(a), (RR + .75) * math.sin(a))) for a in np.linspace(math.pi / 2, math.pi / 2 - 2 * math.pi, 40)]
    L.append(dict(tipo="ruta", ruta=aro, t0=R(emp + .5), dur=R(acab + .3 - emp - .5), ancho=.26, guion=.8, hueco=.45))
    L.append(dict(tipo="arboles", semilla=5, alto=2.8, crecer=[-2, -1], modelos=PALM, puntos=[[.372, .150, 2.9, 10], [.380, .235, 3.1, 80], [.489, .150, 2.7, 200], [.494, .222, 2.8, 300], [.430, .098, 2.8, 45]]))
    L.append(dict(tipo="arboles", semilla=3, medida="mayor", alto=1, modelos=RISCO, puntos=[[.377, .195, 1.8, 20], [.484, .180, 1.5, 130], [.460, .105, 1.7, 220]]))
    L.append(pro(f, [[0, [-52, 14, 26]], [f, [-46, 12, 30]]], nubes=.1, viento=.05, niebla=dict(color="#e9a06a", densidad=[[0, .008], [f, .004]], rayos=[[0, .45], [f, .3]]), color=dict(exposicion=1.08, luces="#ffd6a4")))
    C = lambda t, x, z, dist, incl, giro, **k: dict(t=R(t), u=X(x, z)[0], v=X(x, z)[1], dist=dist, incl=incl, giro=giro, **k)
    cam = [C(0, .3, 5.0, 9.2, 31, 16, sobre=.7), C(pide, .9, 5.2, 8.4, 31, 12, sobre=.6), C(plata + .4, 2.3, 6.0, 8.4, 33, 6, sobre=.2), C(casi, 4.0, 6.0, 9.2, 32, 0, sobre=.3), C(oro + .5, 5.2, 6.1, 8.8, 31, -8, sobre=.6), C(compran + .2, 1.8, 4.4, 10.5, 33, -14, sobre=.8), C(emp, -.2, 1.8, 13, 41, 16, sobre=.6), C(nunca + .2, 0, .8, 17, 49, 10, sobre=.4), C(f, 0, .2, 19.5, 54, -4)]
    return toma(f, "«Los cocineros que están empezando, y esos nunca se acaban» → la fila que rodea la loma no tiene final: al subir la cámara es un círculo, y a la segunda moneda de oro le falta el bocado del jabalí («casi dos») → principio 7", "P14B · n.º 14 Jabalíes · frases p14_5 y p14_6", cam, L), \
        [[.1, "cae la carne (golpes blandos)"], [R(plata), "cae la moneda de plata y dos de cobre"], [R(casi - .25), "cae la primera de oro"], [R(dos - .15), "cae la segunda"], [R(oro + .32), "el jabalí le da un bocado (crujido de metal)"], [R(compran), "se ve la fila (murmullo + olla)"], [R(emp + .5), "se cierra el círculo"]]


def p14c():
    """P14C «Medio nivel»: embestida, golpe y remate; la columna dorada de subir de nivel se queda a la mitad y el mago la mira"""
    f, p = dura("P14C"), lambda *a: pal("P14C", *a)
    mien, subes, quince, mago, gano, medio, niv = p("p14_7", "mientras"), p("p14_7", "subes"), p("p14_7", "quince"), p("p14_7", "mago"), p("p14_7", "gano"), p("p14_7", "medio"), p("p14_7", "nivel")
    CX, CY = .5450, .4850; X = lambda x, z: (R(CX + x / 100, 5), R(CY + z / D, 5))
    # las lomas del mapa se levantan detrás (oeste y norte)
    g = np.mgrid[0:683, 0:1024]; h = sum(k * np.exp(-(((g[1] / 1024 - u) * 100) ** 2 + ((g[0] / 683 - v) * D) ** 2) / (2 * s * s)) for u, v, s, k in [(.506, .352, 1.3, .8), (.500, .385, 1.2, 1), (.575, .335, 1.5, 1), (.581, .378, 1.3, .8), (.563, .372, 1.0, .6), (.487, .478, 1.3, .8)])
    Image.fromarray((255 * np.clip(h, 0, 1)).astype("uint8")).convert("RGB").save(os.path.join(A, "mapas/durotar_lomas.png"))
    L = [dict(tipo="mapa", textura=DUR, altura=V + "mapas/durotar_lomas.png", relieve=[[0, 0], [.2, 0], [1.3, 1.9], [f, 1.9]], segs=520, falda=False, quema=.9, sat=1.0)]
    m, ch = X(-1.25, .15), X(1.75, .0)                                                   # el mago y donde choca el jabalí
    t1, t2 = R(mien + .12), R(quince + .1); lejos = X(5.4, -.9); golpe = R(subes + .35)
    q = (t1 + .28) / (golpe - .05); hx = (5.4 + (1.75 - 5.4) * q - .55, -.9 + .9 * q)        # dónde va la trompa cuando le pega el primer hechizo
    L.append(mod(TROL, *m, alto=1.8, giro=-2, mancha=1.0, ancla="mago", vuelve="el mismo mago del puesto", anims=[[0, "ReadySpellDirected"], [t1 - .45, "MagSpellCastBothFront", 1.1, False], [golpe + .12, "StandWound", 1, False], [t2 - .62, "MagSpellCastBothFront", 1.05, False], [t2 + .75, "ReadySpellDirected"], [gano - .25, "EmoteCheer", 1.1, False], [niv, "EmoteTalkQuestion", 1, False]]))
    fin = X(1.15, -.1)
    L.append(mod(JABM, 0, 0, alto=1.45, mancha=1.2, ancla="jabali", vuelve="el jabalí del puesto", camina=[[0, *lejos], [golpe - .05, *ch], [t2 + .28, R(ch[0] - 1e-5, 6), ch[1]], [t2 + .60, R(ch[0] - 2e-5, 6), ch[1]], [f, R(ch[0] - 3e-5, 6), ch[1]]], anims=[[0, "Run", 1.2], [golpe - .25, "AttackUnarmed", 1.1, False], [golpe + .75, "ParryUnarmed", 1, False], [t2 + .3, "Death", 1.15, False]]))
    L += [dict(tipo="dardo", vuelve="el hechizo del mago del puesto", de=[*X(-.55, .12), 1.25], a=[*X(*hx), .75], t0=t1, dur=.28, radio=.22), dict(tipo="polvo", u=X(*hx)[0], v=X(*hx)[1], t0=R(t1 + .28), n=18, radio=.005, tam=.6, color="#cfe9f5"),
          dict(tipo="polvo", u=ch[0], v=ch[1], t0=golpe, n=40, radio=.008, tam=.9, color="#d08a55"), dict(tipo="dardo", vuelve="el hechizo del mago del puesto", de=[*X(-.35, .12), 1.38], a=[*X(1.25, 0), .8], t0=t2, dur=.28, radio=.22, color="#a9e2ff", semilla=9), dict(tipo="polvo", u=ch[0], v=ch[1], t0=R(t2 + .75), n=36, radio=.010, tam=1.0, color="#d08a55")]
    L.append(dict(tipo="haz_nivel", u=m[0], v=m[1], radio=.78, sube=[[gano - .02, 0], [medio - .02, 1.25], [medio + .2, .86], [medio + .4, .98], [f, .92]], op=[[gano, 1], [f, 1]]))
    car = X(.62, 1.42); L.append(mod(CARNE[0], *car, ancho=.95, giro=40, t0=R(mago - .25), entra="cae", mancha=.9, ancla="carne", vuelve="lo que suelta cada jabalí"))
    L.append(dict(tipo="arboles", semilla=5, alto=2.8, crecer=[-2, -1], modelos=PALM, puntos=[[.500, .430, 2.6, 10], [.594, .442, 2.7, 80], [.572, .425, 2.6, 200], [.503, .497, 2.8, 300]]))
    L.append(dict(tipo="arboles", semilla=3, medida="mayor", alto=1, modelos=RISCO, puntos=[[.515, .478, 1.4, 20], [.578, .455, 1.3, 130], [.576, .498, 1.0, 220], [.509, .500, 1.2, 80]]))
    L.append(pro(f, [[0, [-34, 50, 34]], [f, [-28, 52, 34]]], nubes=.12, viento=.09, niebla=dict(color="#f0c79a", densidad=.005), color=dict(exposicion=1.02)))
    C = lambda t, x, z, dist, incl, giro, **k: dict(t=R(t), u=X(x, z)[0], v=X(x, z)[1], dist=dist, incl=incl, giro=giro, **k)
    cam = [C(0, 1.6, -.2, 9.0, 28, 24, sobre=.9), C(golpe - .1, .6, 0, 7.2, 26, 14, sobre=.9), C(t2 + .1, .4, 0, 6.8, 27, 4, sobre=.9), C(mago, .95, .2, 7.6, 29, -8, sobre=.8), C(medio + .1, -.05, .1, 6.6, 27, -14, sobre=.95), C(f, -.1, .1, 6.3, 27, -18, sobre=.95)]
    return toma(f, "«El mago ganó medio nivel» → la columna dorada de subir de nivel arranca con todo y se queda en la cintura: medio nivel → principio 7", "P14C · n.º 14 Jabalíes · frase p14_7", cam, L), \
        [[t1, "hechizo de escarcha"], [golpe, "embestida (gruñido + golpe)"], [t2, "segundo hechizo, el que lo tumba"], [R(t2 + .75), "cae el jabalí"], [R(gano), "sonido de subir de nivel, cortado a la mitad"]]


TOMAS = [("P14A", p14a), ("P14B", p14b), ("P14C", p14c)]
