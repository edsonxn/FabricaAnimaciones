# -*- coding: utf-8 -*-
"""EFECTOS DE IMPACTO del kit cómico (Ajolote, 28-dic-2026): van encima del cuadro ya dibujado, por eso se afinan sin volver a renderizar el 3D.
    from comica_post import Efectos
    fx = Efectos([("golpe", 17.70, .45, 900, 640), ("lineas", 4.6, 5.6, 960, 520), …]);  cuadro = fx(cuadro_rgb_uint8, t)
Eventos (t en segundos del video, x e y en píxeles de 1920×1080):
    ("golpe", t, dur, x, y, [k])                  acercón que rebota + estallido radial + franjas de color: el instante del madrazo
    ("impacto", t, x, y, [color])                 2 cuadros de tinta (fondo claro, siluetas negras). UNA vez por gag, nunca seguidos
    ("lineas", t0, t1, x, y, [color, op, hueco])  líneas de concentración de manga que tiemblan; hueco = radio libre alrededor del personaje
    ("barrido", t, dur, dx, dy)                   latigazo de cámara montado en un corte: el corte cae a la mitad
    ("velocidad", t0, t1, ang, [color, op])       rayas paralelas de carrera
    ("destello", t, dur, color, op)               luz que se apaga
    ("oscuro", t0, t1, x, y, [op, radio])         el mundo se apaga alrededor del personaje
    ("congela", t0, t1)                           se queda en el cuadro de t0 y brinca al de t1 (peso del golpe)
"""
import math, numpy as np, cv2
W, H = 1920, 1080
def _rgb(c): return np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
def _s(x): x = min(1., max(0., x)); return x * x * (3 - 2 * x)
def _zoom(f, z, x, y, dx=0, dy=0): return cv2.warpAffine(f, np.float32([[z, 0, x * (1 - z) + dx], [0, z, y * (1 - z) + dy]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def _mezcla(f, m, c, op):
    a = (m.astype(np.float32) * (op / 255.))[..., None]; return np.clip(f * (1 - a) + c * a, 0, 255).astype(np.uint8)
def _suma(f, m, c, op): return np.clip(f + (m.astype(np.float32) * (op / 255.))[..., None] * c, 0, 255).astype(np.uint8)
class Efectos:
    def __init__(s, eventos): s.L = eventos; s.quieto = {}
    def __call__(s, f, t):
        t += 1e-3                                                    # el cuadro cae exacto en su tiempo aunque el decimal no
        for i, e in enumerate(s.L):
            if e[0] == "congela" and e[1] - 1e-6 <= t < e[2]: f = s.quieto.setdefault(i, f.copy())
        for e in s.L:
            if e[0] != "congela": f = getattr(s, e[0])(f, t, *e[1:])
        return f
    def golpe(s, f, t, t0, dur, x, y, k=1.):
        q = (t - t0) / dur
        if not 0 <= q < 1: return f
        a = k * (1 - q) ** 2.4; f = _zoom(f, 1 + .13 * a, x, y)
        if a > .04:
            ac = f.astype(np.float32); n = 7
            for i in range(1, n): ac += _zoom(f, 1 + .10 * a * i / n, x, y)
            f = (ac / n).astype(np.uint8)
            r, b = _zoom(f[..., 0], 1 + .014 * a, x, y), _zoom(f[..., 2], 1 - .010 * a, x, y); f = np.dstack([r, f[..., 1], b])
        return f
    def impacto(s, f, t, t0, x, y, color="#fff1c9"):
        n = round((t - t0) * 30)
        if not 0 <= n < 2: return f
        g = cv2.GaussianBlur(cv2.cvtColor(f, cv2.COLOR_RGB2GRAY), (0, 0), 4.5).astype(np.float32); u = np.clip((g - np.percentile(g, 38)) / 26 + .5 + s._lejos(x, y), 0, 1)
        if n: u = 1 - u
        c = _rgb(color); im = (u[..., None] * c + (1 - u[..., None]) * np.array([18, 8, 10], np.float32)).astype(np.uint8)
        return _mezcla(im, s._rayos(n + 77, x, y, 260, 110), np.array([18, 8, 10], np.float32) if not n else c, 1.)
    def _lejos(s, x, y): yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); return np.clip(np.hypot((xx - x) / 1.5, yy - y) / 380 - 1.1, 0, 1.6)      # el fondo se va a papel: quedan las siluetas
    def _rayos(s, sem, x, y, hueco, n):
        r = np.random.default_rng(sem); m = np.zeros((H, W), np.uint8); R = 2300
        for i in range(n):
            a = 2 * math.pi * (i + r.random() * .9) / n; w = (.004 + .015 * r.random() ** 2); d = hueco * (.95 + .8 * r.random())
            P = [(x + math.cos(a) * d * 1.45, y + math.sin(a) * d), (x + math.cos(a - w) * R, y + math.sin(a - w) * R), (x + math.cos(a + w) * R, y + math.sin(a + w) * R)]
            cv2.fillPoly(m, [np.int32(np.round(np.array(P) * 16))], 255, cv2.LINE_AA, 4)
        return m
    def lineas(s, f, t, t0, t1, x, y, color="#ffffff", op=.8, hueco=330):
        if not t0 <= t < t1: return f
        o = op * min(1, (t - t0) / .10, (t1 - t) / .08); return _mezcla(f, s._rayos(int(t * 15), x, y, hueco * (1.25 - .25 * min(1, (t - t0) / .15)), 120), _rgb(color), o)
    def velocidad(s, f, t, t0, t1, ang=0, color="#ffffff", op=.5):
        if not t0 <= t < t1: return f
        r = np.random.default_rng(int(t * 30)); m = np.zeros((H, W), np.uint8); c, z = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        for _ in range(34):
            v = (r.random() * 2 - 1); v = math.copysign(abs(v) ** .6, v) * 760; u = (r.random() * 2 - 1) * 1100; l = 260 + 620 * r.random(); w = 1.2 + 4.5 * r.random() ** 2; cx, cy = W / 2 + u * c - v * z, H / 2 + u * z + v * c
            P = [(cx - c * l / 2, cy - z * l / 2), (cx + c * l * .2 - z * w, cy + z * l * .2 + c * w), (cx + c * l / 2, cy + z * l / 2), (cx + c * l * .2 + z * w, cy + z * l * .2 - c * w)]; cv2.fillPoly(m, [np.int32(np.round(np.array(P) * 16))], 255, cv2.LINE_AA, 4)
        return _mezcla(f, m, _rgb(color), op * min(1, (t - t0) / .12, (t1 - t) / .12))
    def barrido(s, f, t, t0, dur, dx, dy=0):
        q = (t - t0) / (dur / 2)                                      # -1 … 0 sale el plano viejo · 0 … 1 entra el nuevo
        if not -1 <= q < 1: return f
        a = (1 - abs(q + 1 / (dur * 30))) if q < 0 else (1 - q); a = max(0, a) ** 1.5; L = math.hypot(dx, dy); n = max(1, int(L * a * .55)); K = np.zeros((2 * n + 1,) * 2, np.float32)
        cv2.line(K, (round(n - dx / L * n), round(n - dy / L * n)), (round(n + dx / L * n), round(n + dy / L * n)), 1.); K /= K.sum(); sg = 1 if q < 0 else -1; o = (1 - (1 - a) ** 1) * .45
        g = cv2.resize(_zoom(f, 1, 0, 0, sg * dx * o, sg * dy * o), (W // 2, H // 2), interpolation=cv2.INTER_AREA); K = cv2.resize(K, (n | 1, n | 1), interpolation=cv2.INTER_AREA) if n > 1 else K; K /= K.sum()
        return cv2.resize(cv2.filter2D(g, -1, K, borderType=cv2.BORDER_REFLECT), (W, H))
    def destello(s, f, t, t0, dur, color="#ffffff", op=.8):
        q = (t - t0) / dur
        return f if not 0 <= q < 1 else np.clip(f + (255 - f.astype(np.float32)) * (_rgb(color) / 255.) * op * (1 - q) ** 2, 0, 255).astype(np.uint8)
    def oscuro(s, f, t, t0, t1, x, y, op=.7, radio=420):
        if not t0 <= t < t1: return f
        if (x, y, radio) not in s.quieto: yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = np.hypot((xx - x) / 1.5, yy - y) / radio; s.quieto[(x, y, radio)] = np.clip((d - .55) / 1.1, 0, 1) ** 1.2
        k = op * _s((t - t0) / .18) * _s((t1 - t) / .12); return (f * (1 - k * s.quieto[(x, y, radio)][..., None]) * np.array([1, 1, 1], np.float32)).astype(np.uint8)
