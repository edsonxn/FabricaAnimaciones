# -*- coding: utf-8 -*-
"""KIT 2.5D DE KURIOX (Ajolote, 22-dic-2026): la acuarela del cachalote (acuarela.py del video) en CAPAS con profundidad real.

Pedido del usuario (22-dic): «gente en X hace videos 2.5D, 2D combinado con 3D… le quedaría bien a Kuriox para mostrar los
procesos». Es la cámara multiplano de Disney hecha por código: cada pieza se PINTA una vez con el kit acuarela (papel, lavado
con borde húmedo, tinta que hierve) en su propia hoja transparente, y la hoja vive en un espacio 3D. Lo que suma:
  · cámara 3D (posición, mira, lente, giro) que viaja ENTRE las hojas → parallax de verdad, no un zoom plano
  · hojas que GIRAN en el espacio (puertas con bisagra, tarjetas que se voltean, piezas que se separan en vista explosionada)
  · grosor de cartón (la hoja tiene canto al girar), cara de atrás más oscura
  · LUZ sobre las hojas: direccional + focos de color (la lámpara de Kuri, el fuego) que pintan cada hoja según su ángulo
  · SOMBRA proyectada de cada hoja sobre lo que tiene detrás (se separa y se ablanda con la distancia)
  · desenfoque por distancia al foco y bruma en lo lejano
  · APOYO EN EL SUELO (22-dic, corrección del usuario: «flotan»): `piso=Y` en la pose = sombra de contacto (oscura y pegada a la
    base) + sombra proyectada TUMBADA sobre el plano del suelo; al saltar la pieza, la de contacto se abre y se apaga sola
  · AMBIENTE del lugar en capas (22-dic, «los fondos se ven vacíos»): nucleo/ambientes25d.py (comedor de fiesta, bodega, cocina)
No cambia de motor (§R37): sigue siendo Python + acuarela.py del video; es una capa encima, opt-in.

Mundo: x a la derecha, y hacia ABAJO, z hacia el fondo. Con la cámara por defecto (0, 0, -F) mirando a (0, 0, 0) el plano z = 0
se ve 1:1 en pantalla con (0, 0) en el centro: una hoja pintada a escala 1 en z = 0 se ve del mismo tamaño que en 2D.

    hoja = Hoja("grano", pintor, ancla=(960, 540))     pintor(im, t) pinta con acuarela.py sobre un cuadro W×H vacío
    hoja.en(x, y, z, esc=1, rx=0, ry=0, rz=0, alfa=1, grosor=0, sombra=60)   → copia con pose (se arma una lista por cuadro)
    cam = Camara((0, 0, -F), (0, 0, 0)); cam = camara_claves(t, [(t0, pos, mira, lente), ...])
    im = componer(t, [poses...], cam, fondo=PAPEL_COL, luz=Luz(...)) → im (sin terminar; luego acuarela.terminar)
    a_pantalla(cam, (x, y, z)) → (sx, sy, escala): para pegar rótulos 2D sobre algo del mundo
"""
import math

import cv2
import numpy as np

from acuarela import BOIL, H, W, clamp, suave

F = 1400.0                                # distancia focal en px: a z = 0 el mundo se ve 1:1
_CACHE = {}


# ------------------------------------------------------------ hojas
class _Tex(tuple):
    """(color, opacidad, origen) + `ext`: derivados que se calculan una vez (mitad de tamaño, borde, alfa chica)."""

    def __new__(cls, C, A, o):
        q = super().__new__(cls, (C, A, o))
        q.ext = {}
        return q


def _pintar(pintor, t, k, caja=None):
    """Pinta sobre blanco y sobre negro para sacar color premultiplicado y opacidad POR CANAL: así lo opaco (gouache), lo que
    multiplica (lavado) y lo que suma (brillo) se componen exactos sobre cualquier fondo."""
    b = np.ones((H, W, 3), np.float32)
    n = np.zeros((H, W, 3), np.float32)
    if k is None:
        pintor(b, t), pintor(n, t)
    else:
        pintor(b, t, k), pintor(n, t, k)
    cx, cy = 0, 0
    if caja is not None:                       # solo se mira la zona donde se sabe que pinta (hojas vivas: más rápido)
        cx, cy = caja[0], caja[1]
        b, n = b[cy:caja[3], cx:caja[2]], n[cy:caja[3], cx:caja[2]]
    A = np.clip(1.0 - (b - n), 0, 1)
    C = np.clip(n, 0, 1.5)
    m = A.max(2) + C.max(2)
    ys, xs = np.nonzero(m > 0.004)
    if len(xs) == 0:
        return None
    x0, x1 = max(0, xs.min() - 6), min(A.shape[1], xs.max() + 7)
    y0, y1 = max(0, ys.min() - 6), min(A.shape[0], ys.max() + 7)
    return _Tex(C[y0:y1, x0:x1].copy(), A[y0:y1, x0:x1].copy(), (x0 + cx, y0 + cy))


class Hoja:
    """Una pieza pintada en su hoja. `ancla` = punto de la hoja (px del cuadro donde se pintó) que va en la posición del mundo y
    alrededor del cual gira (para una bisagra, ponla en el borde). `clave(t)` → entero que cambia el dibujo (cara de Kuri,
    nivel del termómetro): el pintor recibe (im, t, k). Hervor: 3 dibujos en bucle a 12 fps, como la tinta del kit.
    `viva=True`: se repinta en CADA cuadro con el t real (personaje que mueve los brazos, líquido, chorro); `caja` = (x0, y0, x1, y1)
    donde pinta, para que cueste menos."""

    def __init__(self, nombre, pintor, ancla=(W / 2, H / 2), clave=None, hierve=True, viva=False, caja=None):
        self.nombre, self.pintor, self.ancla, self.clave, self.hierve = nombre, pintor, ancla, clave, hierve
        self.viva, self.caja, self._ult = viva, caja, (None, None)

    def textura(self, t):
        if self.viva:
            if self._ult[0] != t:
                self._ult = (t, _pintar(self.pintor, t, self.clave(t) if self.clave else None, self.caja))
            return self._ult[1]
        v = (int(t * BOIL) % 3) if self.hierve else 0
        k = self.clave(t) if self.clave else None
        key = (self.nombre, v, k)
        if key not in _CACHE:
            _CACHE[key] = _pintar(self.pintor, v / BOIL + 0.01, k, self.caja)
        return _CACHE[key]

    def en(self, x, y, z, esc=1.0, rx=0.0, ry=0.0, rz=0.0, alfa=1.0, grosor=0.0, sombra=None, luz=True, brilla=0.0,
           canto=None, orden=0, piso=None, prof=None, mira=False):
        """Pose de la hoja en este cuadro (ángulos en grados). sombra = distancia (mundo) a lo que tiene detrás: separa y ablanda
        la sombra proyectada; 0 = sin sombra (por defecto 60, o 0 si hay `piso`). piso = altura (y del mundo) de la mesa o el
        suelo donde se apoya: pinta ahí la sombra de contacto y la tumbada. OBLIGATORIO en todo lo que esté parado sobre algo. brilla = luz propia (0..1: no la oscurece la luz de la escena).
        prof = (x, y, z) que decide quién tapa a quién: las piezas de UN mismo objeto (corcho, cuello, líquido) comparten x, y y solo cambian
        z; sin eso, con la cámara alta el corcho se pinta encima del cuello. mira = True: letreros y tarjetas siempre de cara a la cámara
        (ry se suma como un giro pequeño)."""
        if sombra is None:
            sombra = 60.0 if piso is None else 0.0
        return dict(h=self, piso=piso, p=np.array([x, y, z], np.float64), esc=esc, r=(rx, ry, rz), alfa=alfa, grosor=grosor,
                    sombra=sombra, luz=luz, brilla=brilla, canto=canto, orden=orden, prof=prof, mira=mira)


# ------------------------------------------------------------ cámara
class Camara:
    def __init__(self, pos=(0, 0, -F), mira=(0, 0, 0), lente=F, giro=0.0, foco=None, apertura=0.0, bruma=None):
        """lente = focal en px (más = tele, menos = angular). foco = distancia enfocada (None = a la mira); apertura = cuánto
        desenfoca lo que no está en foco (0 = todo nítido; 6-14 se ve bien). bruma = (z_cerca, z_lejos, col, máx)."""
        self.pos = np.array(pos, np.float64)
        self.mira = np.array(mira, np.float64)
        self.lente, self.apertura, self.bruma = lente, apertura, bruma
        fw = self.mira - self.pos
        fw /= np.linalg.norm(fw) + 1e-9
        ab = np.array([0.0, 1.0, 0.0])
        de = np.cross(ab, fw)
        if np.linalg.norm(de) < 1e-6:
            de = np.array([1.0, 0.0, 0.0])
        de /= np.linalg.norm(de)
        ab2 = np.cross(fw, de)
        g = math.radians(giro)
        self.der = de * math.cos(g) + ab2 * math.sin(g)
        self.aba = ab2 * math.cos(g) - de * math.sin(g)
        self.fw = fw
        self.foco = float(np.dot(self.mira - self.pos, fw)) if foco is None else foco

    def cam(self, P):
        d = np.asarray(P, np.float64) - self.pos
        return np.stack([d @ self.der, d @ self.aba, d @ self.fw], -1)

    def proy(self, P):
        c = self.cam(P)
        z = np.maximum(c[..., 2], 1.0)
        return np.stack([W / 2 + self.lente * c[..., 0] / z, H / 2 + self.lente * c[..., 1] / z], -1), c[..., 2]


def camara_claves(t, claves, **kw):
    """claves = [(t, pos, mira, lente), ...]: entre claves, salida y llegada suaves (suave). kw pasa a Camara (apertura…)."""
    if t <= claves[0][0]:
        c = claves[0]
        return Camara(c[1], c[2], c[3], **kw)
    for a, b in zip(claves, claves[1:]):
        if t <= b[0]:
            u = suave((t - a[0]) / max(1e-6, b[0] - a[0]))
            L = lambda i: np.asarray(a[i], np.float64) * (1 - u) + np.asarray(b[i], np.float64) * u
            return Camara(L(1), L(2), a[3] + (b[3] - a[3]) * u, **kw)
    c = claves[-1]
    return Camara(c[1], c[2], c[3], **kw)


def a_pantalla(cam, P):
    """Punto del mundo → (x, y) de pantalla y escala aparente (1 = como en z = 0 con la cámara por defecto)."""
    s, z = cam.proy(np.array([P], np.float64))
    return float(s[0, 0]), float(s[0, 1]), cam.lente / max(1.0, float(z[0]))


# ------------------------------------------------------------ luz
class Luz:
    """dir = hacia dónde viaja la luz (mundo); amb = luz ambiente; focos = [(pos, col, fuerza, radio)] luces puntuales de color
    (fuego, lámpara de Kuri). La sombra proyectada usa dir."""

    def __init__(self, dir=(-0.45, 0.55, 0.7), amb=0.78, dif=0.32, focos=(), sombra=0.38, col=(1.0, 0.98, 0.94)):
        d = np.array(dir, np.float64)
        self.dir = d / np.linalg.norm(d)
        self.amb, self.dif, self.focos, self.sombra = amb, dif, list(focos), sombra
        self.col = np.array(col, np.float32)

    def en_punto(self, P, n, brilla):
        """Color multiplicador de la luz en el punto P con normal n (que mira hacia la cámara)."""
        c = self.col * (self.amb + self.dif * max(0.0, float(-n @ self.dir)))
        for pos, col, f, r in self.focos:
            d = np.asarray(pos, np.float64) - P
            dist = float(np.linalg.norm(d)) + 1e-6
            lam = max(0.0, float(n @ (d / dist))) * 0.7 + 0.3
            c = c + np.asarray(col, np.float32) * (f * lam * math.exp(-(dist / r) ** 2))
        return np.asarray(c, np.float32) * (1 - brilla) + brilla


def _rot(rx, ry, rz):
    a, b, c = (math.radians(v) for v in (rx, ry, rz))
    Rx = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
    Ry = np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]])
    Rz = np.array([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]])
    return Rz @ Ry @ Rx


# ------------------------------------------------------------ composición
def _esquinas(pose, tex):
    C, A, (ox, oy) = tex
    th, tw = A.shape[:2]
    ax, ay = pose["h"].ancla
    R = _rot(*pose["r"])
    loc = np.array([[ox - ax, oy - ay, 0], [ox + tw - ax, oy - ay, 0], [ox + tw - ax, oy + th - ay, 0],
                    [ox - ax, oy + th - ay, 0]], np.float64) * pose["esc"]
    return pose["p"] + loc @ R.T, R @ np.array([0.0, 0.0, -1.0])


def _warp(src, Hm, caja, borde=cv2.BORDER_CONSTANT):
    x0, y0, x1, y1 = caja
    T = np.array([[1, 0, -x0], [0, 1, -y0], [0, 0, 1]], np.float64)
    return cv2.warpPerspective(src, T @ Hm, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=borde)


CERCA = 40.0                              # plano cercano (unidades del mundo)


def _una(im, pose, tex, cam, luz, desplaza=0.0, oscurece=1.0):
    C, A, _ = tex
    th, tw = A.shape[:2]
    P, n = _esquinas(pose, tex)
    if desplaza:
        P = P - n * desplaza
    c = cam.cam(P)
    if (c[:, 2] < CERCA).all():
        return None
    cruza = bool((c[:, 2] < CERCA).any())              # suelo o pared que pasa por detrás de la cámara: se ve solo lo de delante
    zc = float(np.maximum(c[:, 2], CERCA).mean())
    s, _ = cam.proy(P)
    if cruza:
        x0, y0, x1, y1 = 0, 0, W, H
    else:
        x0, y0 = np.floor(np.clip(s.min(0), -9e6, 9e6)).astype(int) - 2
        x1, y1 = np.ceil(np.clip(s.max(0), -9e6, 9e6)).astype(int) + 2
    # desenfoque por distancia al foco: lo muy borroso se calcula a 1/2 o 1/4 (nadie ve la diferencia y cuesta 4-16 veces menos)
    sg = cam.apertura * abs(1.0 / max(cam.foco, 1) - 1.0 / max(zc, 1)) * cam.lente if cam.apertura > 0 else 0.0
    k = 4 if sg > 9 else 2 if sg > 3 else 1
    m = int(3 * sg) if sg > 0.6 else 0                # margen para que el borde desenfocado no se corte
    x0, y0, x1, y1 = max(0, x0 - m), max(0, y0 - m), min(W, x1 + m), min(H, y1 + m)
    if x1 - x0 < 2 or y1 - y0 < 2:
        return None
    w, h = -(-(x1 - x0) // k), -(-(y1 - y0) // k)
    # homografía exacta textura → pantalla (de la propia cámara, así vale aunque una esquina quede detrás)
    K = np.array([[cam.lente / k, 0, (W / 2 - x0) / k], [0, cam.lente / k, (H / 2 - y0) / k], [0, 0, 1.0]])
    Hm = K @ np.stack([(c[1] - c[0]) / tw, (c[3] - c[0]) / th, c[0]], 1)
    caja = (0, 0, w, h)
    esc_px = 1.0 if cruza else math.sqrt(max(1.0, abs(cv2.contourArea((s / k).astype(np.float32)))) / (tw * th))
    if esc_px < 0.45:                                 # reducción fuerte: textura a la mitad (menos trabajo y sin dientes)
        mini = tex.ext.get("mini")
        if mini is None:
            mini = (cv2.resize(C, (max(2, tw // 2), max(2, th // 2)), interpolation=cv2.INTER_AREA),
                    cv2.resize(A, (max(2, tw // 2), max(2, th // 2)), interpolation=cv2.INTER_AREA))
            tex.ext["mini"] = mini
        C, A = mini[0], mini[1]
        Hm = Hm @ np.diag([tw / C.shape[1], th / C.shape[0], 1.0])
        th, tw = A.shape[:2]
    Cw, Aw = _warp(C, Hm, caja), _warp(A, Hm, caja)
    if cruza:                                         # píxeles cuyo punto del plano queda detrás de la cámara: fuera
        g = np.linalg.inv(Hm)[2]
        ok = (g[0] * np.arange(w)[None] + g[1] * np.arange(h)[:, None] + g[2]) > 0
        Cw, Aw = Cw * ok[..., None], Aw * ok[..., None]
        Cw, Aw = Cw.astype(np.float32), Aw.astype(np.float32)
    # luz por esquina (2×2 interpolado sobre la hoja)
    ve = cam.pos - P.mean(0)
    atras = float(n @ ve) < 0
    nl = -n if atras else n
    if pose["luz"]:
        L = np.array([luz.en_punto(P[i], nl, pose["brilla"]) for i in (0, 1, 3, 2)], np.float32).reshape(2, 2, 3)
        if float((L.max((0, 1)) - L.min((0, 1))).max()) < 0.03:
            Cw *= L.mean((0, 1))
        else:
            Cw *= _warp(L, Hm @ np.diag([float(tw), float(th), 1.0]), caja, cv2.BORDER_REPLICATE)
    if atras:
        Cw *= 0.72
    Cw *= oscurece
    if sg > 0.6:
        Cw, Aw = cv2.GaussianBlur(Cw, (0, 0), sg / k), cv2.GaussianBlur(Aw, (0, 0), sg / k)
    if k > 1:
        g = (w * k, h * k)
        Cw = cv2.resize(Cw, g, interpolation=cv2.INTER_LINEAR)[:y1 - y0, :x1 - x0]
        Aw = cv2.resize(Aw, g, interpolation=cv2.INTER_LINEAR)[:y1 - y0, :x1 - x0]
    if cam.bruma is not None:
        z0, z1, col, mx = cam.bruma
        b = clamp((zc - z0) / max(1, z1 - z0)) * mx
        if b > 0:
            Cw = Cw * (1 - b) + np.asarray(col, np.float32) * Aw * b
            Aw = Aw * (1 - b * 0.15)
    a = pose["alfa"]
    if a < 1:
        Cw, Aw = Cw * a, Aw * a
    return Cw, Aw, (x0, y0, x1, y1), zc


def _sombra(im, Aw, caja, zc, pose, cam, luz):
    if luz.sombra <= 0 or not pose["sombra"]:
        return
    d = pose["sombra"] * cam.lente / max(zc, 1)
    v = cam.cam(cam.pos + luz.dir) - cam.cam(cam.pos)
    dx, dy = float(v[0]) * d, float(v[1]) * d
    sg = 2.0 + 0.28 * d
    pad = int(abs(dx) + abs(dy) + 3 * sg) + 2
    x0, y0, x1, y1 = caja
    X0, Y0, X1, Y1 = max(0, x0 - pad), max(0, y0 - pad), min(W, x1 + pad), min(H, y1 + pad)
    m = np.zeros((Y1 - Y0, X1 - X0), np.float32)
    m[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] = Aw.mean(2)
    M = np.float32([[1, 0, dx], [0, 1, dy]])
    m = cv2.GaussianBlur(cv2.warpAffine(m, M, (X1 - X0, Y1 - Y0)), (0, 0), sg)
    im[Y0:Y1, X0:X1] *= 1 - (luz.sombra * pose["alfa"] * m)[..., None]


# ------------------------------------------------------------ apoyo en el suelo
_g = np.linspace(-1, 1, 96, dtype=np.float32)
_GAUSS = np.exp(-3.2 * (_g[None] ** 2 + _g[:, None] ** 2)) * np.clip(1.25 - np.hypot(_g[None], _g[:, None]), 0, 0.25) * 4
SOMBRA_COL = np.array([0.30, 0.17, 0.20], np.float32)   # la sombra es un lavado tibio, nunca gris


def _contorno(tex):
    """Puntos del borde visible de la hoja (px de la textura), cacheados: de ahí sale qué parte toca el suelo."""
    v = tex.ext.get("borde")
    if v is None:
        m = (tex[1].max(2) > 0.45).astype(np.uint8)
        cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        cs = [q for q in cs if len(q) > 4]
        q = np.vstack(cs)[:, 0].astype(np.float64) if cs else np.zeros((0, 2))
        v = tex.ext["borde"] = q[::max(1, len(q) // 220)]
    return v


def _pega(M, tile, quad3, cam, k):
    """Suma a la máscara M (pantalla a 1/k) una loseta apoyada en el mundo (4 esquinas 3D)."""
    if (cam.cam(quad3)[:, 2] < CERCA).any():
        return
    s, _ = cam.proy(quad3)
    th, tw = tile.shape[:2]
    Hm = cv2.getPerspectiveTransform(np.float32([[0, 0], [tw, 0], [tw, th], [0, th]]), (s / k).astype(np.float32))
    np.maximum(M, cv2.warpPerspective(tile, Hm, (M.shape[1], M.shape[0]), flags=cv2.INTER_LINEAR), out=M)


def _apoyo(im, items, cam, luz):
    """Sombras sobre el suelo de todas las hojas con `piso`: proyectada (tumbada, nítida en la base y blanda lejos) + contacto."""
    k = 4
    h, w = H // k, W // k
    cerca, lejos, toca = (np.zeros((h, w), np.float32) for _ in range(3))
    d = luz.dir.copy()
    d[1] = max(d[1], 0.62)                             # sol alto: la sombra no se va hasta la pared
    hay = False
    for _, _, _, p, tex in items:
        Y = p["piso"]
        if Y is None or p["alfa"] <= 0.02:
            continue
        q = _contorno(tex)
        if len(q) < 4:
            continue
        hay = True
        P, _ = _esquinas(p, tex)
        th, tw = tex[1].shape[:2]
        B = P[0] + (P[1] - P[0]) * (q[:, :1] / tw) + (P[3] - P[0]) * (q[:, 1:] / th)
        alto = max(20.0, float(B[:, 1].max() - B[:, 1].min()))
        base = B[B[:, 1] > B[:, 1].max() - 0.10 * alto]
        vuela = max(0.0, Y - float(B[:, 1].max()))
        f = p["alfa"]
        # contacto: dos óvalos tumbados (núcleo pegado a la base + halo); se abren y se apagan cuando la pieza salta
        xa, xb = float(base[:, 0].min()), float(base[:, 0].max())
        cx, cz = (xa + xb) / 2, float(base[:, 2].mean())
        ancho = max(26.0, (xb - xa) / 2)
        for ka, kz, fz in ((1.18, 0.30, 0.95), (1.75, 0.62, 0.50)):
            a = ancho * ka + 0.5 * vuela + 10
            b = max(14.0, ancho * kz) + 0.35 * vuela
            g = f * fz * math.exp(-vuela / 130.0)
            quad = np.array([[cx - a, Y, cz + b], [cx + a, Y, cz + b], [cx + a, Y, cz - b], [cx - a, Y, cz - b]])
            _pega(toca, _GAUSS * g, quad, cam, k)
        # proyectada: la silueta entera tumbada en la dirección de la luz
        Q = P + d[None] * ((Y - P[:, 1]) / d[1])[:, None]
        A4 = tex.ext.get("alfa4")
        if A4 is None:
            A4 = tex.ext["alfa4"] = cv2.resize(tex[1].mean(2), (max(2, tw // 4), max(2, th // 4)), interpolation=cv2.INTER_AREA)
        yv = P[0, 1] + (P[3, 1] - P[0, 1]) * np.linspace(0, 1, A4.shape[0]) + 0.5 * (P[1, 1] - P[0, 1])
        u = np.clip((Y - yv) / 420.0, 0, 1).astype(np.float32)[:, None]
        g = f * math.exp(-vuela / 420.0)
        _pega(cerca, A4 * (1 - u) * g, Q, cam, k)
        _pega(lejos, A4 * u * g, Q, cam, k)
    if not hay:
        return
    m = luz.sombra * 1.15 * (cv2.GaussianBlur(cerca, (0, 0), 2.2) + 0.75 * cv2.GaussianBlur(lejos, (0, 0), 7.0))
    m = np.clip(1 - (1 - np.clip(m, 0, 0.8)) * (1 - 0.88 * cv2.GaussianBlur(toca, (0, 0), 1.2)), 0, 0.92)
    ys, xs = np.nonzero(m > 0.004)
    if len(xs) == 0:
        return
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    g = cv2.resize(m[y0:y1, x0:x1], ((x1 - x0) * k, (y1 - y0) * k), interpolation=cv2.INTER_LINEAR)
    im[y0 * k:y1 * k, x0 * k:x1 * k] *= 1 - g[..., None] * (1 - SOMBRA_COL)


def componer(t, poses, cam, fondo=(0.96, 0.93, 0.86), luz=None, im=None):
    """Compone las hojas de atrás hacia adelante. Devuelve el cuadro SIN terminar (pásalo luego por acuarela.terminar)."""
    luz = luz or Luz()
    if im is None:
        im = np.empty((H, W, 3), np.float32)
        im[:] = np.asarray(fondo, np.float32)
    items = []
    for p in poses:
        if p is None or p["alfa"] <= 0.003:
            continue
        tex = p["h"].textura(t)
        if tex is None:
            continue
        if p.get("mira"):
            dx, _, dz = cam.pos - p["p"]
            p = dict(p, r=(p["r"][0], p["r"][1] - math.degrees(math.atan2(dx, -dz)), p["r"][2]))
        P, _ = _esquinas(p, tex)
        if p.get("prof") is not None:
            P = np.asarray([p["prof"]], np.float64)
        items.append((p["orden"], -float(cam.cam(P.mean(0))[2]), id(p), p, tex))
    items.sort(key=lambda e: e[:3])
    apoyado = False
    for od, _, _, p, tex in items:
        if od >= 0 and not apoyado:                            # el suelo ya está pintado: ahora sus sombras, y encima las piezas
            _apoyo(im, items, cam, luz)
            apoyado = True
        capas = []
        if p["grosor"] > 0:                                    # canto de cartón: copias más oscuras hacia atrás
            for k in (3, 2, 1):
                r = _una(im, p, tex, cam, luz, desplaza=-p["grosor"] * k / 3, oscurece=p["canto"] or 0.55)
                if r:
                    capas.append(r)
        r = _una(im, p, tex, cam, luz)
        if r is None and not capas:
            continue
        if r is not None:
            _sombra(im, r[1], r[2], r[3], p, cam, luz)
        for Cw, Aw, (x0, y0, x1, y1), _ in capas + ([r] if r else []):
            R = im[y0:y1, x0:x1]
            R *= 1 - Aw
            R += Cw
    return im
