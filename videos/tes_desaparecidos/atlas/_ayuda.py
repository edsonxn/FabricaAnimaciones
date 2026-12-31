K = .0148      # unidades de motor por unidad del juego: tú = 1.82, el centurión = 4.1


def Q(X, x, z):
    """punto a x, z unidades del motor desde X (x = este, z = hacia la cámara)"""
    return [round(X[0] + x / 100, 5), round(X[1] + z / 75, 5)]


def CAM(X, *ks): return [[t, *Q(X, x, z)] for t, x, z in ks]


def LT(texto, estilo, entrada, u, v, dy, t0, t1, px=50, **k):
    if estilo in ("piedra", "mision"): k.setdefault("legible", True); px = round(px * 1.12)
    if k.get("color") and estilo in ("piedra", "mision", "placa"): k["colorTexto"] = k["color"]      # rojo = mal, oro = bien, también en la letra
    return dict(tipo="letrero", texto=texto, estilo=estilo, entrada=entrada, u=round(u, 4), v=round(v, 4), dy=dy, t0=t0, t1=t1, px=px, **k)


def ISLA(u, v, r, t0, t1, brillo="#e2b54a", alto=.8, sem=1, ex=1.0, n=64, sub=.8):
    """solo el lugar brota: losa de contorno irregular con acantilado (§R73)"""
    f = [(2, .06, sem * 1.7), (3, .05, sem * 2.9 + 1), (5, .03, sem * 4.1)]
    R = lambda a: r * (1 + sum(k * math.sin(m * a + p) for m, k, p in f))
    pol = [[round(u + ex * R(a) * math.cos(a) / 100, 5), round(v + R(a) * math.sin(a) / 75, 5)] for a in [i * 2 * math.pi / n for i in range(n)]]
    return dict(tipo="losa", poligono=pol, tinteK=.03, grosor=1.0, elev=[[t0, 0], [t0 + sub, alto], [t1 - .5, alto], [t1, 0]], sale=[[t0, 0], [t0 + .3, 1], [t1 - .1, 1], [t1, 0]],
                op=[[t0, 0], [t0 + .1, 1], [t1 - .1, 1], [t1, 0]], brillo=brillo, brilloAncho=2.2, canto="#2b2116", centro=[u, v]), pol


def SALA(n, X, t0, t1, giro=0, dy=None, **k):
    """la sala REAL del juego (salas.py) brota entera del papel, a su escala"""
    PIS[0] = pisos.H(n, giro)
    d = dict(tipo="modelo", gltf=MT + f"s_{n}.glb", u=X[0], v=X[1], escala=K, nivel=0, giro=giro, dy=round(DZ[0] + .02, 3) if dy is None else dy, t0=t0, t1=t1, entra="sube", mancha=False, realceTex=.30, posa="la sala real del juego", vuelve="el escenario de la toma")
    d.update(k); return d


def UT(X, t0, t1, *cosas):
    return [M3(c[0], *Q(X, c[1], c[2]), t0 + .09 * i, t1, **{k: v for k, v in {**dict(ancho=c[3], giro=c[4], posa="utilería apoyada", mancha=c[3] * .7), **(c[5] if len(c) > 5 else {})}.items() if v is not None}) for i, c in enumerate(cosas)]


def _en(cam, t):
    """posición (x, z) de un recorrido [(t, x, z)…] en t"""
    if not isinstance(cam, list): return cam
    if t <= cam[0][0]: return cam[0][1:3]
    for a, b in zip(cam, cam[1:]):
        if t <= b[0]:
            f = (float(t) - float(a[0])) / max(float(b[0]) - float(a[0]), 1e-6); return (a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f)
    return cam[-1][1:3]


def _suave(cam, paso=.08, n=5):
    """recorrido [(t, x, z)…] con las esquinas redondeadas (media móvil corta), sin mover principio ni fin"""
    a, b = float(cam[0][0]), float(cam[-1][0]); m = max(2, int((b - a) / paso)); P_ = [_en(cam, G(a + (b - a) * i / m)) for i in range(m + 1)]; o = []
    for i in range(m + 1):
        w = min(n, i, m - i); q = P_[i - w:i + w + 1]; o.append((G(a + (b - a) * i / m), sum(p[0] for p in q) / len(q), sum(p[1] for p in q) / len(q)))
    return o


def ACT(nombre, X, cam, t0, t1, anims, mira=None, nom=None, **k):
    """actor del juego con sus animaciones reales. cam = (x, z) o [(t, x, z)…] desde X · mira = blanco (x, z) | recorrido | [(t, blanco)…] | «ruta»: SIEMPRE mira a su blanco"""
    fijo = not isinstance(cam, list); c = [(t0, *cam), (t1, cam[0] + 1e-4, cam[1])] if fijo else (_suave(cam) if len(cam) > 2 else cam)
    T = [float(q[0]) for q in c]; a, b = max(float(t0), 0), float(t1); n = max(2, int((b - a) / .1)); yaw, prev = [], None
    lista = mira if isinstance(mira, list) and mira and len(mira[0]) == 2 else [(t0, mira or "ruta")]
    def rumbo(t, m):
        p = _en(c, t)
        if m == "ruta":
            for e in (.12, .4, 1.2, 4):
                q0, q1 = _en(c, t - e), _en(c, t + e)
                if math.hypot(q1[0] - q0[0], q1[1] - q0[1]) > .03: return math.atan2(q1[0] - q0[0], q1[1] - q0[1])
            return prev or 0.
        q = _en(m, t); return math.atan2(q[0] - p[0], q[1] - p[1])
    for i in range(n + 1):
        t = G(a + (b - a) * i / n); j = max([0] + [z for z, l in enumerate(lista) if float(l[0]) <= float(t)]); y = rumbo(t, lista[j][1])
        if j and float(t) - float(lista[j][0]) < .5: y0 = rumbo(t, lista[j - 1][1]); f = (float(t) - float(lista[j][0])) / .5; f = f * f * (3 - 2 * f); y = y0 + math.atan2(math.sin(y - y0), math.cos(y - y0)) * f
        if prev is not None: y = prev + math.atan2(math.sin(y - prev), math.cos(y - prev))
        yaw.append([t, round(math.degrees(y) + 180, 2)]); prev = y
    lim = [yaw[0]] + [q for p, q, r in zip(yaw, yaw[1:], yaw[2:]) if abs(q[1] - p[1]) > .3 or abs(r[1] - q[1]) > .3] + [yaw[-1]]
    d = dict(tipo="modelo", gltf=MT + f"a_{nombre}.glb", u=Q(X, *c[0][1:])[0], v=Q(X, *c[0][1:])[1], camina=[[t, *Q(X, x, z)] for t, x, z in c], encara=lim, frente=180, escala=K, nivel=0, t0=t0, t1=t1, anims=[list(q) for q in anims], fundido=.16, mancha=1.3, dy=round(DZ[0] + .03, 3), realceTex=.32 if not nombre.startswith("tu") else .55, nombre=nom)
    if PIS[0] and "dy" not in k:
        ks = [[G(a + (b - a) * i / n), round(SUELO(*_en(c, G(a + (b - a) * i / n))), 3)] for i in range(n + 1)]
        ks = [[t, round(sum(q[1] for q in ks[max(0, i - 2):i + 3]) / len(ks[max(0, i - 2):i + 3]) + .07, 3)] for i, (t, _) in enumerate(ks)]
        d["dy"] = [ks[0]] + [q for p, q, r in zip(ks, ks[1:], ks[2:]) if abs(q[1] - p[1]) > .004 or abs(r[1] - q[1]) > .004] + [ks[-1]]
    d.update(k); return {x: y for x, y in d.items() if y is not None}


import pisos  # noqa: E402
PIS = [None]     # altura real del piso de la sala de la toma (pisos.H): nadie flota ni se hunde
DZ = [0.]      # cuánto sube la sala sobre la losa para que su PISO tape el papel (−z del piso × K + un pelo); cada toma pone el suyo


def EN(X, cam, dy=0):
    dy = round(dy + DZ[0], 3)
    return [[t, *Q(X, x, z), dy] for t, x, z in cam] if isinstance(cam, list) else [*Q(X, *cam), dy]


def HACIA(p, q, d):
    l = math.hypot(q[0] - p[0], q[1] - p[1]) or 1; return (p[0] + (q[0] - p[0]) * d / l, p[1] + (q[1] - p[1]) * d / l)


def SUELO(x, z): return DZ[0] + (PIS[0](x, z) if PIS[0] else 0.)


def EN_P(X, cam, dy=0):
    """como EN, pero a `dy` sobre el piso REAL de cada punto"""
    return [[t, *Q(X, x, z), round(SUELO(x, z) + dy, 3)] for t, x, z in cam] if isinstance(cam, list) else [*Q(X, *cam), round(SUELO(*cam) + dy, 3)]


def TINTA(X, x, z, r, forma, color, t0, t1, **k):
    if PIS[0] and "dy" not in k and "camina" not in k:
        e = 1.75 if forma == "mancha" else 1.2; ex = k.get("ex", 1); c0 = SUELO(x, z); L = []
        for j in range(17):
            for i in range(17):
                a, b = (i / 8 - 1) * e * r * ex, (j / 8 - 1) * e * r; d = math.hypot(a / ex, b) / r; h = max(SUELO(x + a, z + b), SUELO(x + a * .97, z + b * .97)); L.append(round(min(max(h, c0 - 1.2 - d), c0 + .45), 3))
        k["relieve"] = L; k["dy"] = .02       # .05 sobre el piso con el .03 de la capa: los pies (ACT, +.07) van SIEMPRE por encima de la tinta
    if color == "rojo" and forma == "mancha": k.setdefault("op", .66)
    k.setdefault("vuelve", "las marcas del suelo son el hilo del video: rojo = donde te paras, oro = donde funciona")
    return dict(tipo="tinta", u=Q(X, x, z)[0], v=Q(X, x, z)[1], r=r, forma=forma, color=color, t0=t0, t1=t1, dy=k.pop("dy", round(DZ[0] + .04, 3)), **k)


def COREO(X):
    return lambda t, x, z, **q: dict(t=t, u=Q(X, x, z)[0], v=Q(X, x, z)[1], **q)


YO = "tú: el guerrero es el espectador y pelea en todas las tomas a propósito"


# ======================================================================= at_p14 · el atronach de las llamas (sala real de Fellglow)
# «Le das el último espadazo, te quedas a ver cómo cae, y explota. Contigo al lado. / No fue mala suerte: explota siempre que muere. Y tu bola de fuego no le
#  hace nada, porque está hecho de fuego. / Hielo, que es lo que más le duele. Y el último golpe, de lejos: con arco o con magia.»
# ★ LA ONDA CON MEDIDA: la bola de fuego se frena EXACTO en el borde de la mancha roja; la segunda vez, tú estás dos pasos más allá, en el oro, y te lame los pies.
def DERIVA(nombre, clip, vel=1., n=14):
    """cuánto se mueve de verdad el cuerpo dentro de un clip: [(s, adelante, a su derecha)] en unidades del motor"""
    f = os.path.join(AQUI, "pruebas", f"_deriva_{nombre}_{clip}.json")
