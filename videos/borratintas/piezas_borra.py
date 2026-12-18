# -*- coding: utf-8 -*-
"""Piezas del borratintas (18-dic-2026, kit acuarela + vara §R75):
    borratintas(...)  plumón de dos puntas (blanca que borra / azul que reescribe) con tapas que salen
    pluma(...)        pluma escolar de cartucho (plumín metálico)
    hoja_cuaderno()   hoja cuadriculada con margen (cacheada, a pantalla completa)
    escrito(...)      texto a mano con tinta que se ESCRIBE, se BORRA por tramos y vuelve como FANTASMA
    molecula(...)     triarilmetano: carbono central + 3 anillos en hélice; doblez 0 = plana azul, 1 = pirámide incolora
    clip_cuadro(...)  cuadro de un clip real (clips/*.mp4) → marco polaroid / tele / lupa en la acuarela
    tarjeta(...)      tarjeta del comentario real (pegatinas/com_<id>.png) con entrada e_back
    frasco(...), cheque(...), secador(...), cubo_azucar(...)
"""
import math
import os

import cv2
import numpy as np

import acuarela as A
from acuarela import (TINTA, H, W, brillo, cinta, clamp, curva, e_back, e_out, elipse, forma, lavado, lerp, linea,
                      mancha_pts, pr, rgb, rotulo, rrect, suave, tr)
from personajes import BLANCO, PIEL

AQUI = os.path.dirname(os.path.abspath(__file__))
_C = {}


def cache(k, fn):
    if k not in _C:
        _C[k] = fn()
    return _C[k]


AZUL_TINTA = rgb("2f4fb8")
AZUL_REAL = rgb("3a62d6")
AZUL_OSC = rgb("1f2f78")
BLANCO_P = rgb("f4f2ec")
GRIS_P = rgb("c9c6bd")
ROJO_M = rgb("e0453a")
AMARILLO_S = rgb("f2c93a")
VERDE = rgb("5aa04a")
PAPEL_C = rgb("fbf8ef")
CUADRO = rgb("b9cfe6")
METAL = rgb("c7c9cf")
METAL_OSC = rgb("8a8d96")


# ------------------------------------------------------------ el borratintas
def borratintas(im, x, y, s, t, rot=0.0, tapa_b=1.0, tapa_a=1.0, seed=8000, sombra=True):
    """(x, y) = centro; largo ≈ 300·s a lo largo de `rot`. -x = punta BLANCA (borra), +x = punta AZUL (reescribe).
    tapa_* 1 = puesta, 0 = fuera (se desliza y gira un poco: anticipación la pone quien la llame)."""
    def T(p, dx=0.0, r2=0.0):
        p = np.asarray(p, np.float32)
        if r2:
            c, si = math.cos(r2), math.sin(r2)
            p = np.stack([p[:, 0] * c - p[:, 1] * si, p[:, 0] * si + p[:, 1] * c], 1)
        return tr(p + np.array([dx, 0], np.float32), x, y, s, rot)

    a_ = min(s, 2.4)
    if sombra:
        lavado(im, T(elipse(10, 26, 150, 10)), rgb("6a5a4a"), 0.22, seed + 1, humedo=6)
    # puntas (debajo de las tapas)
    forma(im, T(curva([(-118, -7), (-142, -5), (-150, 0), (-142, 5), (-118, 7)], 5, True)), BLANCO_P, t, seed + 2,
          tinta=2.2 * a_, sombra=(GRIS_P, 0, 3, 0.4))
    forma(im, T(curva([(118, -6), (140, -3), (147, 0), (140, 3), (118, 6)], 5, True)), AZUL_REAL, t, seed + 3, tinta=2.2 * a_)
    # cuerpo
    forma(im, T(rrect(0, 0, 236, 30, 12)), BLANCO_P, t, seed + 4, tinta=3.0 * a_, sombra=(GRIS_P, 0, 8, 0.55),
          luz=(BLANCO, 0, -8, 0.4))
    forma(im, T(rrect(8, 0, 120, 30, 4)), AZUL_REAL, t, seed + 5, tinta=0, mota=0.35)             # etiqueta
    for k in range(3):                                                                           # estrellitas de «magia»
        forma(im, T(elipse(-24 + 30 * k, -1, 5, 5)), BLANCO, t, seed + 6 + k, tinta=0)
    linea(im, T([(-118, -15), (-118, 15)]), 1.8 * a_, seed=seed + 9, t=t, alfa=0.5)
    linea(im, T([(118, -15), (118, 15)]), 1.8 * a_, seed=seed + 10, t=t, alfa=0.5)
    # tapas
    if tapa_b > 0.01:
        dx = -70 * (1 - tapa_b)
        forma(im, T(rrect(-128, 0, 52, 34, 10), dx, 0.25 * (1 - tapa_b)), BLANCO_P, t, seed + 11, tinta=3.0 * a_,
              sombra=(GRIS_P, 0, 8, 0.5), alfa=clamp(tapa_b * 3))
    if tapa_a > 0.01:
        dx = 70 * (1 - tapa_a)
        forma(im, T(rrect(128, 0, 52, 34, 10), dx, -0.25 * (1 - tapa_a)), AZUL_REAL, t, seed + 12, tinta=3.0 * a_,
              sombra=(AZUL_OSC, 0, 8, 0.5), alfa=clamp(tapa_a * 3))
    pb, pa = T([(-150, 0)])[0], T([(147, 0)])[0]
    return dict(borra=pb, escribe=pa)


def pluma(im, x, y, s, t, rot=0.0, seed=8100, col=None):
    """Pluma escolar de cartucho. (x, y) = centro; el plumín apunta a +x. Devuelve la punta."""
    def T(p):
        return tr(np.asarray(p, np.float32), x, y, s, rot)
    a_ = min(s, 2.4)
    c = col if col is not None else rgb("3d63c9")
    forma(im, T(curva([(96, -9), (136, -3), (146, 0), (136, 3), (96, 9)], 5, True)), METAL, t, seed, tinta=2.2 * a_,
          sombra=(METAL_OSC, 0, 3, 0.5))
    linea(im, T([(108, 0), (144, 0)]), 1.4 * a_, seed=seed + 1, t=t)
    forma(im, T(rrect(76, 0, 48, 24, 8)), rgb("2b2b33"), t, seed + 2, tinta=2.6 * a_)
    forma(im, T(rrect(-20, 0, 160, 30, 13)), c, t, seed + 3, tinta=3.0 * a_, sombra=(c * 0.65, 0, 8, 0.55),
          luz=(BLANCO, 0, -8, 0.3))
    forma(im, T(rrect(-60, -17, 56, 6, 3)), METAL, t, seed + 4, tinta=1.8 * a_)                  # clip
    return T([(146, 0)])[0]


# ------------------------------------------------------------ cuaderno y tinta
def _hoja():
    im = np.empty((H, W, 3), np.float32)
    im[:] = PAPEL_C
    for x in range(0, W, 54):
        im[:, x:x + 2] = im[:, x:x + 2] * 0.55 + CUADRO * 0.45
    for y in range(0, H, 54):
        im[y:y + 2] = im[y:y + 2] * 0.55 + CUADRO * 0.45
    im[:, 200:204] = rgb("e98a86")
    lavado(im, mancha_pts(W * 0.7, H * 0.3, 700, 8200, 0.2, ry=420), rgb("f3e6cc"), 0.35, 8201, humedo=20)
    return im


def hoja_cuaderno():
    return cache("hoja", _hoja)


def _mascara_texto(texto, px):
    def f():
        m, _ = A._txt_mask(texto, px, "Inkfree.ttf")
        return m
    return cache(("txt", texto, px), f)


def escrito(im, texto, x, y, px, t, escrito_=1.0, borrado=None, fantasma=0.0, col=None, rot=0.0, seed=8300, alfa=1.0):
    """Texto a mano centrado en (x, y). escrito_ 0..1 = hasta dónde se ha escrito (de izq. a der.).
    borrado = (a, b) fracciones del ancho que ya no tienen color; fantasma 0..1 = lo borrado vuelve tenue.
    Devuelve (x0, x1) en pantalla, para que la punta siga la línea."""
    m = _mascara_texto(texto, px)
    h, w = m.shape
    col = AZUL_TINTA if col is None else col
    xs = np.linspace(0, 1, w, dtype=np.float32)
    a = (xs <= escrito_).astype(np.float32)
    if escrito_ < 1:
        a *= np.clip((escrito_ - xs) * w / 6, 0, 1)
    if borrado is not None:
        b0, b1 = borrado
        dentro = ((xs >= b0) & (xs <= b1)).astype(np.float32)
        borde = np.clip((xs - b1) * w / 10, 0, 1)
        dentro = np.maximum(dentro, 0) * (1 - borde)
        a = a * (1 - dentro * (1 - fantasma * 0.55))
    mm = m * a[None, :] * alfa
    rg = np.random.default_rng(seed + A.boil(t))
    M = cv2.getRotationMatrix2D((w / 2, h / 2), -math.degrees(rot) + rg.normal(0, 0.3), 1.0)
    M[0, 2] += x - w / 2
    M[1, 2] += y - h / 2
    mw = cv2.warpAffine(mm, M, (W, H), flags=cv2.INTER_LINEAR)
    ys, xs_ = np.nonzero(mw > 0.01)
    if len(xs_):
        x0, x1, y0, y1 = xs_.min(), xs_.max() + 1, ys.min(), ys.max() + 1
        R = im[y0:y1, x0:x1]
        pig = A.PIG[seed % 4][y0:y1, x0:x1, None] - 0.5
        c = np.asarray(col, np.float32) * (1 + 0.6 * pig)
        aa = mw[y0:y1, x0:x1, None] * 0.92
        R *= 1 - aa
        R += aa * c
    return (x - w / 2, x + w / 2)


def destellos(im, x, y, r, t, n=6, seed=8400, f=1.0, col=None):
    """Chispitas de «magia» (núcleo + halo + cruz) alrededor de (x, y)."""
    if f <= 0.01:
        return
    col = BLANCO if col is None else col
    rg = np.random.default_rng(seed)
    for k in range(n):
        a = rg.uniform(0, 2 * math.pi)
        d = r * rg.uniform(0.3, 1.0)
        fase = (t * 2.3 + rg.uniform(0, 1)) % 1.0
        e = math.sin(math.pi * fase) * f
        if e < 0.05:
            continue
        px, py = x + d * math.cos(a), y + d * math.sin(a) - 20 * fase
        brillo(im, px, py, 22 * e, rgb("fff3b0"), 0.5 * e)
        L = 16 * e
        for ang in (0, math.pi / 2):
            linea(im, [(px - L * math.cos(ang), py - L * math.sin(ang)), (px + L * math.cos(ang), py + L * math.sin(ang))],
                  3.0 * e + 0.5, col=col, seed=seed + k, t=t, seco=0, alfa=0.9)


# ------------------------------------------------------------ la molécula (animación nueva #1)
def _anillo(im, cx, cy, r, giro, t, seed, col, alfa, tinta):
    """Hexágono de un anillo aromático visto con un giro (hélice): se aplasta en un eje."""
    pts = []
    for k in range(6):
        a = k * math.pi / 3 + math.pi / 6
        pts.append((cx + r * math.cos(a) * (0.45 + 0.55 * abs(math.cos(giro))), cy + r * math.sin(a)))
    pts = np.array(pts, np.float32)
    if alfa > 0.02:
        lavado(im, pts, col, 0.75 * alfa, seed, humedo=6)
    linea(im, np.vstack([pts, pts[:1]]), tinta, seed=seed + 1, t=t, cerrado=False, punta=False)
    linea(im, elipse(cx, cy, r * 0.48 * (0.45 + 0.55 * abs(math.cos(giro))), r * 0.48, n=24), tinta * 0.6, seed=seed + 2,
          t=t, cerrado=True, punta=False, alfa=0.6)


def molecula(im, cx, cy, s, t, doblez=0.0, color=1.0, seed=8500, sulfito=None, gira=True):
    """Triarilmetano: carbono central y tres anillos a 90°, 210°, 330° (hélice de tres aspas).
    doblez 0 = plana (los tres anillos alrededor), 1 = pirámide (los anillos bajan y se juntan: paraguas cerrado; el centro
    sube). color 0..1 = cuánto azul tiene. sulfito = (x, y) de la bolita amarilla (None = no hay)."""
    d = suave(clamp(doblez))
    giro0 = 0.5 * math.sin(t * 1.6) if gira else 0.0
    c_y = cy - 70 * s * d
    a_col = AZUL_REAL * color + rgb("d9dde3") * (1 - color)
    if color > 0.05:
        brillo(im, cx, cy, 300 * s, AZUL_REAL, 0.22 * color)
    anillos = []
    for k in range(3):
        a = -math.pi / 2 + k * 2 * math.pi / 3 + 0.25 * math.sin(t * 0.7)
        r = 150 * s * (1 - 0.42 * d)
        ax = cx + r * math.cos(a)
        ay = cy + r * math.sin(a) * (1 - 0.55 * d) + 60 * s * d
        anillos.append((ax, ay, a))
    # enlaces (detrás)
    for ax, ay, a in anillos:
        linea(im, [(cx, c_y), (ax, ay)], 9 * s, seed=seed + 10, t=t, punta=False)
    for k, (ax, ay, a) in enumerate(anillos):
        _anillo(im, ax, ay, 62 * s, giro0 + k * 0.9 + 1.2 * d, t, seed + 20 + 3 * k, a_col, 1.0, 4.5 * s)
        if k == 0:                                                                # el N(CH3)2 de las puntas, apenas sugerido
            pass
    # carbono central
    forma(im, elipse(cx, c_y, 30 * s, 30 * s), rgb("3b3b44"), t, seed + 40, tinta=3.6 * s, luz=(BLANCO, -8, -8, 0.35))
    rotulo(im, "C", cx, c_y + 2, int(32 * s), BLANCO, t, seed + 41, tinta=False)
    if sulfito is not None:
        sx, sy = sulfito
        forma(im, elipse(sx, sy, 34 * s, 34 * s), AMARILLO_S, t, seed + 50, tinta=3.6 * s, sombra=(rgb("b98a24"), 0, 8, 0.5),
              luz=(BLANCO, -8, -10, 0.35))
        rotulo(im, "S", sx, sy + 2, int(34 * s), rgb("6a4a10"), t, seed + 51, tinta=False)
    return dict(centro=(cx, c_y), anillos=anillos)


def rayo_luz(im, x0, y0, x1, y1, t, col, ancho=14, f=1.0, seed=8600):
    """Rayo de luz pintado: halo + núcleo + flechita."""
    if f <= 0.01:
        return
    n = 12
    pts = [(lerp(x0, x1, k / n), lerp(y0, y1, k / n) + 3 * math.sin(k + t * 9)) for k in range(n + 1)]
    linea(im, pts, ancho * 2.4, col=col, seed=seed, t=t, alfa=0.25 * f, seco=0, punta=False)
    linea(im, pts, ancho, col=col, seed=seed + 1, t=t, alfa=0.85 * f, seco=0)
    brillo(im, x1, y1, ancho * 2, col, 0.4 * f)


# ------------------------------------------------------------ clips reales dentro de la acuarela
_CAP = {}


def clip_cuadro(nombre, seg, w=640, h=360):
    """Cuadro (float RGB, h×w) del clip `clips/<nombre>.mp4` en el segundo `seg` (a 12 cuadros/s, en dos: como la tinta)."""
    seg = math.floor(seg * 12) / 12

    def f():
        ruta = os.path.join(AQUI, "clips", nombre + ".mp4")
        cap = _CAP.get(ruta)
        if cap is None:
            cap = _CAP[ruta] = cv2.VideoCapture(ruta)
        cap.set(cv2.CAP_PROP_POS_MSEC, seg * 1000)
        ok, fr = cap.read()
        if not ok:
            return np.ones((h, w, 3), np.float32) * 0.5
        fh, fw = fr.shape[:2]
        k = max(w / fw, h / fh)
        fr = cv2.resize(fr, (int(fw * k + 0.5), int(fh * k + 0.5)), interpolation=cv2.INTER_AREA)
        oy, ox = (fr.shape[0] - h) // 2, (fr.shape[1] - w) // 2
        fr = fr[oy:oy + h, ox:ox + w]
        out = fr[..., ::-1].astype(np.float32) / 255
        # un toque de papel encima (que no parezca pegado de otra película): tibio y con grano
        out = out * 0.92 + np.array([0.06, 0.05, 0.03], np.float32)
        return out
    if len(_C) > 400:
        for k in [k for k in _C if isinstance(k, tuple) and k and k[0] == "clip"][:200]:
            _C.pop(k, None)
    return cache(("clip", nombre, seg, w, h), f)


def tele(im, img, cx, cy, esc, t, seed=8700, rot=0.0, alfa=1.0):
    """Tele vieja de madera pintada con la imagen en la pantalla (curva de tubo)."""
    if esc <= 0.01:
        return
    h, w = img.shape[:2]
    caja = rrect(cx, cy, (w + 120) * esc, (h + 110) * esc, 40 * esc, rot)
    lavado(im, caja + np.array([14 * esc, 18 * esc]), rgb("6a5a4a"), 0.35 * alfa, seed + 1, humedo=6)
    forma(im, caja, rgb("a8703f"), t, seed, tinta=4 * min(esc, 1.4), alfa=alfa, sombra=(rgb("7a4a26"), 0, 14 * esc, 0.5))
    from personajes_ia import pegar
    pegar(im, img, cx - 10 * esc, cy - 6 * esc, esc, rot, alfa, marco=0, sombra=False, t=t, seed=seed + 2)
    brillo(im, cx - w * 0.25 * esc, cy - h * 0.25 * esc, 160 * esc, BLANCO, 0.12 * alfa)
    for k in range(2):                                                        # perillas
        forma(im, elipse(cx + (w / 2 + 34) * esc, cy + (-40 + 70 * k) * esc, 16 * esc, 16 * esc), rgb("e8d6b0"), t,
              seed + 5 + k, tinta=2.6, alfa=alfa)


def lupa(im, cx, cy, r, t, pintar, seed=8800, mango=(1, 1)):
    """Círculo de papel con un detalle en grande: pintar(sub) dibuja dentro de una copia que luego se recorta al círculo."""
    sub = im.copy()
    pintar(sub)
    yy, xx = np.ogrid[:H, :W]
    m = (((xx - cx) ** 2 + (yy - cy) ** 2) <= r * r).astype(np.float32)
    m = cv2.GaussianBlur(m, (0, 0), 1.5)[..., None]
    im *= 1 - m
    im += sub * m
    forma(im, cinta([(cx + mango[0] * r * 0.72, cy + mango[1] * r * 0.72), (cx + mango[0] * r * 1.35, cy + mango[1] * r * 1.35)],
                    26, 30), rgb("8a5a34"), t, seed + 1, tinta=4)
    linea(im, elipse(cx, cy, r, r, n=90), 9, seed=seed, t=t, cerrado=True, punta=False)
    linea(im, elipse(cx, cy, r - 7, r - 7, n=90), 3, col=rgb("d9dde3"), seed=seed + 2, t=t, cerrado=True, punta=False, alfa=0.8)
    brillo(im, cx - r * 0.4, cy - r * 0.45, r * 0.4, BLANCO, 0.12)


# ------------------------------------------------------------ tarjetas de comentarios (§R74: el id va con el nombre que dice la voz)
def _rgba(ruta):
    def f():
        im = cv2.imread(ruta, cv2.IMREAD_UNCHANGED)
        if im is None:
            return None
        if im.shape[2] == 3:
            im = np.concatenate([im, np.full(im.shape[:2] + (1,), 255, np.uint8)], 2)
        return im.astype(np.float32) / 255
    return cache(("rgba", ruta), f)


def tarjeta(im, idc, cx, cy, ancho, t, t_in, t_out=None, rot=-0.03, seed=8900):
    """Pega la tarjeta del comentario `idc` (pegatinas/com_<idc>.png) con entrada elástica y salida que se encoge."""
    e = e_back(pr(t, t_in, t_in + 0.45), 1.6)
    if t_out is not None:
        e *= 1 - suave(pr(t, t_out - 0.3, t_out))
    if e <= 0.01:
        return
    src = _rgba(os.path.join(AQUI, "pegatinas", "com_%s.png" % idc))
    if src is None:
        rotulo(im, "FALTA com_" + idc[:6], cx, cy, 40, ROJO_M, t, seed)
        return
    h, w = src.shape[:2]
    k = ancho / w * e
    lavado(im, rrect(cx + 14, cy + 18, w * k, h * k, 18 * k, rot), rgb("6a5a4a"), 0.3, seed, humedo=6)
    M = cv2.getRotationMatrix2D((w / 2, h / 2), -math.degrees(rot) + 0.6 * math.sin(t * 2), k)
    M[0, 2] += cx - w / 2
    M[1, 2] += cy - h / 2
    out = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    a = out[..., 3:4]
    im *= 1 - a
    im += out[..., 2::-1][..., :3] * a


# ------------------------------------------------------------ utilería
def frasco(im, x, y, s, t, col, etiqueta="", seed=9000, tapa=None, tachado=0.0, palomita=0.0):
    def T(p):
        return tr(np.asarray(p, np.float32), x, y, s)
    forma(im, T(curva([(-40, -40), (40, -40), (52, 10), (48, 60), (-48, 60), (-52, 10)], 6, True)), rgb("e8f0f4"), t, seed,
          tinta=3.4 * s, alfa=0.9)
    lavado(im, T(curva([(-46, 0), (46, 0), (46, 56), (-46, 56)], 2, True)), col, 0.95, seed + 1, humedo=5)
    forma(im, T(rrect(0, -52, 70, 26, 6)), tapa if tapa is not None else rgb("2b2b33"), t, seed + 2, tinta=3 * s)
    if etiqueta:
        forma(im, T(rrect(0, 26, 80, 34, 4)), BLANCO_P, t, seed + 3, tinta=2.4 * s)
        rotulo(im, etiqueta, x, y + 26 * s, int(19 * s), TINTA, t, seed + 4, tinta=False)
    if tachado > 0.01:
        L = 70 * s * e_out(tachado)
        for d in (-1, 1):
            linea(im, [(x - L, y + 10 * s - L * d), (x + L, y + 10 * s + L * d)], 12 * s, col=ROJO_M, seed=seed + 5 + d, t=t)
    if palomita > 0.01:
        e = e_out(palomita)
        linea(im, [(x - 40 * s, y + 6 * s), (x - 10 * s, y + 36 * s * e), (x + 50 * s * e, y - 40 * s * e)], 13 * s,
              col=VERDE, seed=seed + 8, t=t)


def secador(im, x, y, s, t, rot=0.0, encendido=0.0, seed=9100):
    """Secador de pelo de caricatura; la boca apunta a +x. Devuelve la boca."""
    def T(p):
        return tr(np.asarray(p, np.float32), x, y, s, rot)
    forma(im, T(cinta([(-10, 20), (-26, 130)], 46, 40)), rgb("e35d4a"), t, seed, tinta=3.6 * s, sombra=(rgb("a83a2e"), 10, 0, 0.5))
    forma(im, T(curva([(-90, -60), (60, -50), (110, -40), (110, 40), (60, 50), (-90, 60), (-110, 0)], 6, True)),
          rgb("e35d4a"), t, seed + 1, tinta=4 * s, sombra=(rgb("a83a2e"), 0, 14, 0.5), luz=(BLANCO, -10, -16, 0.3))
    forma(im, T(rrect(116, 0, 24, 84, 8)), rgb("3b3b44"), t, seed + 2, tinta=3 * s)
    for k in range(3):
        linea(im, T([(-70 + 14 * k, -30), (-70 + 14 * k, 30)]), 3 * s, seed=seed + 4 + k, t=t, alfa=0.6)
    boca = T([(130, 0)])[0]
    if encendido > 0.01:
        brillo(im, boca[0] + 40 * s, boca[1], 90 * s, rgb("ffb060"), 0.35 * encendido)
        for k in range(5):
            f = (t * 2.4 + k / 5) % 1
            yy = (k - 2) * 22 * s
            pts = [(140 + 260 * f * u, yy * (1 + 0.6 * f * u) + 10 * math.sin(6 * u + t * 12 + k)) for u in np.linspace(0, 1, 8)]
            linea(im, T(pts), 5 * s * (1 - f), col=rgb("ff9a3a"), seed=seed + 10 + k, t=t, alfa=0.7 * encendido * (1 - f), seco=0)
    return boca


def cheque(im, x, y, s, t, rot=0.0, seed=9200, escudo=0.0):
    def T(p):
        return tr(np.asarray(p, np.float32), x, y, s, rot)
    forma(im, T(rrect(0, 0, 420, 190, 10)), rgb("dff0dc"), t, seed, tinta=3.6 * s, sombra=(rgb("a9c9a4"), 0, 10, 0.5))
    for k in range(4):
        lavado(im, T(rrect(-40 + 10 * k, -20 + 30 * k, 300 - 40 * k, 4, 2)), rgb("7aa874"), 0.6, seed + 1 + k)
    rotulo(im, "$", *T([(150, -40)])[0], int(60 * s), rgb("2f6a2a"), t, seed + 6)
    if escudo > 0.01:
        e = e_back(escudo)
        cx_, cy_ = T([(140, 50)])[0]
        forma(im, np.array([(cx_ - 50 * e * s, cy_ - 50 * e * s), (cx_ + 50 * e * s, cy_ - 50 * e * s),
                            (cx_ + 46 * e * s, cy_ + 10 * e * s), (cx_, cy_ + 60 * e * s), (cx_ - 46 * e * s, cy_ + 10 * e * s)],
                           np.float32), rgb("e8b53e"), t, seed + 7, tinta=4 * s)
        brillo(im, cx_, cy_, 90 * e * s, rgb("ffe08a"), 0.4)


def cubo_azucar(im, x, y, s, t, seed=9300, rot=0.0):
    def T(p):
        return tr(np.asarray(p, np.float32), x, y, s, rot)
    forma(im, T(rrect(0, 0, 60, 60, 8)), BLANCO, t, seed, tinta=3 * s, sombra=(rgb("dcd6c8"), 6, 6, 0.6), mota=0.9)
    for k in range(5):
        rg = np.random.default_rng(seed + k)
        forma(im, T(elipse(rg.uniform(-20, 20), rg.uniform(-20, 20), 4, 4)), rgb("e6e1d6"), t, seed + 10 + k, tinta=0)


# ------------------------------------------------------------ la mano vista desde arriba (cuaderno): mitón + brazo IK desde abajo
SM_C, SP_C, HOMBRO_C = 3.2, 1.3, (1150, 1260)


def mano_cuaderno(im, t, punta, que="pluma", ang=-2.25, hombro=HOMBRO_C, seed=9500, cierra=0.75):
    """Dibuja brazo + mitón con `que` en la mano ("pluma", "borra" = punta blanca por delante, "escribe" = punta azul por
    delante) de modo que la PUNTA quede en `punta`. Devuelve la muñeca."""
    from personajes_ia import SUETER
    from piezas_chile import brazo_ik, mano
    largo = (146 if que == "pluma" else 150) * SP_C
    d = 26 * SM_C + largo
    m = (punta[0] - d * math.cos(ang), punta[1] - d * math.sin(ang))
    brazo_ik(im, hombro, m, 460, 450, 80, t, SUETER, seed=seed, codo_lado=-1)

    def sost(im2):
        c = (m[0] + 26 * SM_C * math.cos(ang), m[1] + 26 * SM_C * math.sin(ang))
        if que == "pluma":
            pluma(im2, c[0], c[1], SP_C, t, rot=ang, seed=seed + 10)
        elif que == "borra":
            borratintas(im2, c[0], c[1], SP_C, t, rot=ang + math.pi, tapa_b=0.0, tapa_a=1.0, seed=seed + 30, sombra=False)
        else:
            borratintas(im2, c[0], c[1], SP_C, t, rot=ang, tapa_b=1.0, tapa_a=0.0, seed=seed + 30, sombra=False)
    mano(im, m[0], m[1], ang, SM_C, t, cierra=cierra, lado=1, seed=seed + 20, antes=sost)
    return m
