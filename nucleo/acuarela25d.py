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
def _pintar(pintor, t, k):
    """Pinta sobre blanco y sobre negro para sacar color premultiplicado y opacidad POR CANAL: así lo opaco (gouache), lo que
    multiplica (lavado) y lo que suma (brillo) se componen exactos sobre cualquier fondo."""
    b = np.ones((H, W, 3), np.float32)
    n = np.zeros((H, W, 3), np.float32)
    if k is None:
        pintor(b, t), pintor(n, t)
    else:
        pintor(b, t, k), pintor(n, t, k)
    A = np.clip(1.0 - (b - n), 0, 1)
    C = np.clip(n, 0, 1.5)
    m = A.max(2) + C.max(2)
    ys, xs = np.nonzero(m > 0.004)
    if len(xs) == 0:
        return None
    x0, x1 = max(0, xs.min() - 6), min(W, xs.max() + 7)
    y0, y1 = max(0, ys.min() - 6), min(H, ys.max() + 7)
    return np.ascontiguousarray(C[y0:y1, x0:x1]), np.ascontiguousarray(A[y0:y1, x0:x1]), (x0, y0)


class Hoja:
    """Una pieza pintada en su hoja. `ancla` = punto de la hoja (px del cuadro donde se pintó) que va en la posición del mundo y
    alrededor del cual gira (para una bisagra, ponla en el borde). `clave(t)` → entero que cambia el dibujo (cara de Kuri,
    nivel del termómetro): el pintor recibe (im, t, k). Hervor: 3 dibujos en bucle a 12 fps, como la tinta del kit."""

    def __init__(self, nombre, pintor, ancla=(W / 2, H / 2), clave=None, hierve=True):
        self.nombre, self.pintor, self.ancla, self.clave, self.hierve = nombre, pintor, ancla, clave, hierve

    def textura(self, t):
        v = (int(t * BOIL) % 3) if self.hierve else 0
        k = self.clave(t) if self.clave else None
        key = (self.nombre, v, k)
        if key not in _CACHE:
            _CACHE[key] = _pintar(self.pintor, v / BOIL + 0.01, k)
        return _CACHE[key]

    def en(self, x, y, z, esc=1.0, rx=0.0, ry=0.0, rz=0.0, alfa=1.0, grosor=0.0, sombra=60.0, luz=True, brilla=0.0,
           canto=None, orden=0):
        """Pose de la hoja en este cuadro (ángulos en grados). sombra = distancia (mundo) a lo que tiene detrás: separa y ablanda
        la sombra proyectada; 0 = sin sombra. brilla = luz propia (0..1: no la oscurece la luz de la escena)."""
        return dict(h=self, p=np.array([x, y, z], np.float64), esc=esc, r=(rx, ry, rz), alfa=alfa, grosor=grosor,
                    sombra=sombra, luz=luz, brilla=brilla, canto=canto, orden=orden)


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


def _una(im, pose, tex, cam, luz, desplaza=0.0, oscurece=1.0):
    C, A, _ = tex
    th, tw = A.shape[:2]
    P, n = _esquinas(pose, tex)
    if desplaza:
        P = P - n * desplaza
    c = cam.cam(P)
    if (c[:, 2] < 20).any():                          # una esquina detrás de la cámara: se recorta la hoja al frente visible
        return None
    s, _ = cam.proy(P)
    x0, y0 = np.floor(s.min(0)).astype(int) - 2
    x1, y1 = np.ceil(s.max(0)).astype(int) + 2
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1 - x0 < 2 or y1 - y0 < 2 or (x1 - x0) * (y1 - y0) > 9 * W * H:
        return None
    src = np.float32([[0, 0], [tw, 0], [tw, th], [0, th]])
    Hm = cv2.getPerspectiveTransform(src, s.astype(np.float32))
    caja = (x0, y0, x1, y1)
    Cw, Aw = _warp(C, Hm, caja), _warp(A, Hm, caja)
    zc = float(c[:, 2].mean())
    # luz por esquina (2×2 interpolado sobre la hoja)
    ve = cam.pos - P.mean(0)
    atras = float(n @ ve) < 0
    nl = -n if atras else n
    if pose["luz"]:
        L = np.array([luz.en_punto(P[i], nl, pose["brilla"]) for i in (0, 1, 3, 2)], np.float32).reshape(2, 2, 3)
        Lw = _warp(L, Hm @ np.diag([float(tw), float(th), 1.0]), caja, cv2.BORDER_REPLICATE)
        Cw *= Lw
    if atras:
        Cw *= 0.72
    Cw *= oscurece
    # desenfoque por distancia al foco
    if cam.apertura > 0:
        sg = cam.apertura * abs(1.0 / max(cam.foco, 1) - 1.0 / max(zc, 1)) * cam.lente
        if sg > 0.6:
            Cw, Aw = cv2.GaussianBlur(Cw, (0, 0), sg), cv2.GaussianBlur(Aw, (0, 0), sg)
    if cam.bruma is not None:
        z0, z1, col, mx = cam.bruma
        b = clamp((zc - z0) / max(1, z1 - z0)) * mx
        if b > 0:
            Cw = Cw * (1 - b) + np.asarray(col, np.float32) * Aw * b
            Aw = Aw * (1 - b * 0.15)
    a = pose["alfa"]
    if a < 1:
        Cw, Aw = Cw * a, Aw * a
    return Cw, Aw, caja, zc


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
        P, _ = _esquinas(p, tex)
        items.append((p["orden"], -float(cam.cam(P.mean(0))[2]), id(p), p, tex))
    items.sort(key=lambda e: e[:3])
    for _, _, _, p, tex in items:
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
