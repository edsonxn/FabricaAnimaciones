# -*- coding: utf-8 -*-
"""KIT RUNA · texturas PBR en mosaico hechas por código (Ajolote, 29-dic-2026). Solo CPU (numpy); no necesita turno.
  python -X utf8 nucleo/atlas3d/runa/texturas_runa.py [nombre …]   → videos/_kit_atlas3d/runa/tex/<n>_{c,n,r}.jpg (color, normal OpenGL, R = rugosidad · G = cavidad) y <n>_h.npy (altura en metros)
Cada una declara su LADO en metros (`LADO`): las uv van en metros / lado, así una piedra mide lo mismo en todas partes."""
import json, os, sys
import cv2, numpy as np
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
SAL = os.path.join(RAIZ, "videos", "_kit_atlas3d", "runa", "tex"); N = 2048
LADO = dict(sillar=2.4, sillar_claro=2.4, losa=2.4, talla=1.2, roble=1.2, duela=2.4, lino=.6, lana=.6, barro=.8, metal=.5, cuero=.4, papel=.3)
_fx = np.fft.fftfreq(N)[None, :] * N; _fy = np.fft.fftfreq(N)[:, None] * N
suave = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
mezcla = lambda a, b, k: a + (b - a) * k


def ruido(s, b=2.0, lo=1, hi=1e9, ax=1.0, ay=1.0):
    """ruido periódico 1/f^b entre las frecuencias lo y hi (ciclos por loseta); ax/ay > 1 lo estira en ese eje. Media 0, desviación 1."""
    r = np.random.default_rng(s); f = np.sqrt((_fx * ax) ** 2 + (_fy * ay) ** 2); a = np.where((f >= lo) & (f <= hi), 1 / np.maximum(f, 1e-6) ** (b / 2 + .5), 0); a[0, 0] = 0
    x = np.fft.ifft2(np.fft.fft2(r.standard_normal((N, N))) * a).real; return ((x - x.mean()) / (x.std() + 1e-12)).astype(np.float32)


def borroso(x, s):
    return cv2.GaussianBlur(np.pad(x, 96, mode="wrap").astype(np.float32), (0, 0), s)[96:-96, 96:-96]


def grietas(s, esc=5, ancho=.02, donde=.6):
    """red fina de grietas: donde un ruido cruza el cero, y solo a trozos."""
    a = ruido(s, 2.4, esc); g = np.hypot(*np.gradient(a)) + 1e-4; linea = np.exp(-(a / g / (ancho * 100)) ** 2); return linea * suave(donde, donde + .6, ruido(s + 1, 2, 2, 12))


def color(*c):
    return np.array(c, np.float32)[None, None] / 255


def guarda(n, c, h, rug, bump=1.0):
    """h en metros"""
    os.makedirs(SAL, exist_ok=True); px = LADO[n] / N; hx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) / (2 * px) * bump; hy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) / (2 * px) * bump
    m = 1 / np.sqrt(hx * hx + hy * hy + 1); nor = np.dstack([-hx * m, hy * m, m]) * .5 + .5                     # fila 0 = v 1 (arriba): +y de la normal hacia arriba
    cav = np.clip((h - borroso(h, 14)) / (np.std(h - borroso(h, 14)) * 4 + 1e-9) * .5 + .5, 0, 1)
    if n in ("lino", "lana"): cav = .62 + (cav - .5) * .22      # la tela no lleva cavidad de piedra: hacía motitas
    j = lambda s, x: cv2.imwrite(os.path.join(SAL, f"{n}_{s}.jpg"), (np.clip(x, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8), [1, 93])
    j("c", c); j("n", nor); j("r", np.dstack([rug, cav, np.zeros_like(rug)])); np.save(os.path.join(SAL, n + "_h.npy"), h.astype(np.float16)); print(n, "h", round(float(h.min()), 4), round(float(h.max()), 4), flush=True)


def bloques(s, hil, an, junta, bisel, warp=.012, girar=0.0, L=2.4):
    """aparejo irregular: hiladas de alto `hil`=(mín, máx) y piedras de ancho `an`; devuelve distancia al canto (m), id por piedra y uv local"""
    r = np.random.default_rng(s); y = np.arange(N) / N * L; X, Y = np.meshgrid(y, y); wx, wy = ruido(s + 1, 2.2, 3, 60) * warp, ruido(s + 2, 2.2, 3, 60) * warp; X, Y = (X + wx) % L, (Y + wy * .8) % L
    c = [0.0]
    while c[-1] < L - hil[0] * 1.2: c.append(c[-1] + r.uniform(*hil))
    c = np.array(c) * L / c[-1]; D = np.full((N, N), 9., np.float32); ID = np.zeros((N, N), np.int32); U = np.zeros((N, N), np.float32); Vv = np.zeros((N, N), np.float32); k = 0
    for i in range(len(c) - 1):
        a, b = c[i], c[i + 1]; f = (Y >= a) & (Y < b); x = [r.uniform(0, an[0])]; x0 = x[0]
        while x[-1] < x0 + L - an[0] * 1.1: x.append(x[-1] + r.uniform(*an) * (1.35 if r.random() < .15 else 1))
        x = x0 + (np.array(x) - x0) * L / (x[-1] - x0)
        for j in range(len(x) - 1):
            k += 1; p, q = x[j], x[j + 1]; Z = (X - p) % L; m = f & (Z < q - p); u, v = Z[m], Y[m] - a; w, h = q - p, b - a
            jt = junta * r.uniform(.6, 1.5); dx = np.minimum(u, w - u) - jt; dy = np.minimum(v, h - v) - jt; R = bisel * r.uniform(1.2, 3.2); qx, qy = np.maximum(R - dx, 0), np.maximum(R - dy, 0)
            D[m] = np.where((dx < R) & (dy < R), R - np.hypot(qx, qy), np.minimum(dx, dy)); ID[m] = k; U[m] = u / w - .5; Vv[m] = v / h - .5
    return D, ID, U, Vv, k + 1


def sillar(n="sillar", s=11, base=((118, 101, 79), (104, 92, 76), (132, 111, 84), (94, 84, 73), (114, 95, 74)), hil=(.125, .215), an=(.20, .50), junta=.0045, bisel=.011, hondo=.013, tosco=1.0, revoco=.75):
    """mampostería del propio juego (capturas de la Mesa Redonda): piedra tosca, junta rellena de mortero CLARO y desmoronado, y restos de revoco. Nunca junta negra dibujada."""
    D, ID, U, Vv, k = bloques(s, hil, an, junta, bisel, warp=.009); r = np.random.default_rng(s + 5); g = lambda a, b: r.uniform(a, b, k).astype(np.float32)[ID]
    canto = suave(-.004, bisel, D + ruido(s + 7, 1.7, 14, 300) * .0036 * tosco); come = suave(.5, 1.5, ruido(s + 30, 2.0, 5, 60)) * suave(.045, .0, D)      # cantos comidos a mordiscos
    labra = np.maximum(ruido(s + 31, 1.4, 24, 260, 1.0, 2.2), -1.2) * .0011; cara = .0030 * tosco * ruido(s + 8, 2.3, 7, 160) + labra + .0009 * ruido(s + 9, 1.2, 90, 800); tilt = (g(-1, 1) * U + g(-1, 1) * Vv) * .008 * tosco + g(-.0045, .009) * tosco
    pic = np.maximum(ruido(s + 10, .9, 70, 420) - 1.35, 0) * .0032 * tosco; gr = grietas(s + 13, 7, .010, 1.1) * .003
    lle = suave(-1.1, .5, ruido(s + 32, 2.0, 3, 50)); mort = hondo * (.22 + .46 * lle) + .0010 * ruido(s + 15, 1.4, 40, 600) - np.maximum(ruido(s + 33, 1.2, 30, 200) - 1.5, 0) * .003      # mortero: a ras donde queda, hundido donde se cayó
    hp = canto * (hondo + cara + tilt) - pic - gr - come * .009; h = np.maximum(hp, mort); em = suave(-.0008, .0014, mort - hp)[..., None]                                             # em = dónde asoma el mortero (a veces monta sobre la piedra)
    B = np.stack([np.array(b, np.float32) for b in base]) / 255; c = (B[r.integers(0, len(B), k)] * r.uniform(.80, 1.16, (k, 1)).astype(np.float32))[ID]; m1 = ruido(s + 16, 2.1, 3, 70)[..., None]; c = c * (1 + .15 * m1) * (1 + .085 * ruido(s + 17, 1.0, 60)[..., None])
    c = mezcla(c, color(150, 134, 108), (suave(.4, 2.0, ruido(s + 18, 1.7, 8, 160)) * .55 + suave(.8, 0, np.abs(D / bisel - 1.1)) * suave(-.6, 1.0, ruido(s + 19, 1.7, 8, 240)) * .42)[..., None].clip(0, 1)); c = c * (1 - .40 * np.clip(pic / .004 + gr / .003 + come * .5, 0, 1))[..., None]
    cm = color(138, 122, 98) * (1 + .13 * ruido(s + 20, 1.5, 20, 500)[..., None]) * (.62 + .42 * lle)[..., None]; c = mezcla(c, cm, em)
    f = ruido(s + 34, 2.2, 2, 40) + .35 * ruido(s + 35, 1.4, 30, 300); re = suave(1.05 / max(revoco, .01) - .05, 1.05 / max(revoco, .01) + .10, f)[..., None]; hr = hondo + .0062 + .0011 * ruido(s + 36, 2.2, 4, 120) + .0004 * ruido(s + 37, 1, 100); h = np.maximum(h, h + (hr - h) * re[..., 0]); cr = color(152, 134, 104) * (1 + .09 * ruido(s + 38, 2.0, 3, 90)[..., None]) * (1 + .05 * ruido(s + 39, .9, 120)[..., None]); c = mezcla(c, cr, re)      # restos de revoco
    hu = suave(.2, 2.2, ruido(s + 21, 2.4, 2, 24, 1.6, .7)); c = mezcla(c, c * color(150, 146, 140), (hu * .75)[..., None]); esc = suave(1.1, 2.3, ruido(s + 40, 2, 8, 120, 1.6, .6)); c = mezcla(c, color(172, 160, 136), (esc * .35)[..., None]); guarda(n, c, h, np.clip(.88 + .05 * ruido(s + 22, 1.5, 10) - .10 * hu, .5, 1))


def losa():
    s = 41; D, ID, U, Vv, k = bloques(s, (.38, .72), (.42, .95), .003, .011, warp=.012); r = np.random.default_rng(s); g = lambda a, b: r.uniform(a, b, k).astype(np.float32)[ID]
    canto = suave(-.003, .013, D + ruido(s + 7, 1.7, 8, 300) * .0042 - suave(.8, 1.8, ruido(s + 30, 2.0, 5, 60)) * .022); h = canto * (.013 + .0021 * ruido(s + 8, 2.6, 4, 90) + (g(-1, 1) * U + g(-1, 1) * Vv) * .006 + g(-.003, .003)) + np.maximum(ruido(s + 31, 1.4, 24, 260, 2.0, 1.0), -1.2) * .0006 - np.maximum(ruido(s + 9, .9, 70, 420) - 1.5, 0) * .0020 - np.maximum(ruido(s + 32, 1.8, 8, 90) - 1.7, 0) * .004 - grietas(s + 11, 4, .010, 1.1) * .003 + (1 - canto) * .0012 * ruido(s + 12, 1.1, 50)
    B = np.array([(96, 88, 76), (84, 80, 72), (108, 96, 78), (76, 72, 66)], np.float32) / 255; c = (B[r.integers(0, 4, k)] * r.uniform(.82, 1.14, (k, 1)).astype(np.float32))[ID] * (1 + .12 * ruido(s + 13, 2.4, 2, 50)[..., None]) * (1 + .05 * ruido(s + 14, .8, 90)[..., None])
    c = mezcla(color(70, 60, 48) * (1 + .2 * ruido(s + 15, 1, 40)[..., None]), c, suave(.1, .6, canto)[..., None]); gas = suave(-.3, 1.6, ruido(s + 16, 2.6, 2, 12)); guarda("losa", c * (1 - .4 * grietas(s + 11, 4, .010, 1.1))[..., None], h, np.clip(.78 - .24 * gas * canto + .05 * ruido(s + 17, 1.5, 20), .3, 1))


def talla(n="talla", s=61, base=(150, 136, 112)):
    h = .0016 * ruido(s, 2.6, 3, 80) + .0005 * ruido(s + 1, 1.2, 80) - np.maximum(ruido(s + 2, 1.0, 40, 300) - 1.7, 0) * .0022 - grietas(s + 3, 4, .010, 1.0) * .0028; m = ruido(s + 4, 2.4, 2, 60)[..., None]
    c = color(*base) * (1 + .11 * m) * (1 + .05 * ruido(s + 5, .8, 90)[..., None]); c = mezcla(c, color(96, 88, 76), suave(.4, 2.2, ruido(s + 6, 2.2, 2, 40))[..., None] * .55); c *= (1 - .45 * np.clip(np.maximum(ruido(s + 2, 1.0, 40, 300) - 1.7, 0) + grietas(s + 3, 4, .010, 1.0), 0, 1))[..., None]
    guarda(n, c, h, np.clip(.84 + .05 * ruido(s + 8, 1.6, 6), .5, 1))


def veta(s, cx=0.0, tono=None):
    """roble viejo: veta a lo largo de v (eje y de la imagen), con poro, repelo y aguas"""
    dis = ruido(s, 2.6, 1, 14, 1.0, 5.0) * .9; x = (np.arange(N)[None, :] / N * 9 + dis * .55 + cx); an = .5 + .5 * np.sin(x * 2 * np.pi + ruido(s + 1, 2.2, 1, 30, 1, 7) * 1.3); poro = np.maximum(ruido(s + 2, .8, 60, 900, 1, 22) - .75, 0); fib = ruido(s + 3, 1.2, 30, 900, 1, 26)
    raja = grietas(s + 5, 3, .010, .9) * 0 + np.exp(-(ruido(s + 6, 2.0, 5, 200, 1, 14) / .035) ** 2) * suave(1.0, 2.0, ruido(s + 7, 2, 2, 20, 1, 5)); return an, poro, fib, raja


def roble():
    s = 81; an, poro, fib, raja = veta(s); h = .0009 * an + .00035 * fib - .0006 * poro - .0028 * raja + .0016 * ruido(s + 9, 2.8, 1.5, 24, 1, 3) - np.maximum(ruido(s + 10, 1.4, 20, 200) - 2.3, 0) * .003
    c = mezcla(color(58, 36, 22), color(112, 74, 44), (an * .55 + .25 + .10 * fib)[..., None].clip(0, 1)); c = c * (1 + .14 * ruido(s + 11, 2.4, 1, 20, 1, 3)[..., None]) * (1 - .45 * np.clip(poro, 0, 1))[..., None] * (1 - .8 * raja)[..., None]; c = mezcla(c, color(146, 104, 66), suave(1.0, 2.4, ruido(s + 12, 2, 3, 80, 1, 2))[..., None] * .35)
    guarda("roble", c, h, np.clip(.56 + .16 * (1 - an) + .06 * ruido(s + 13, 1.8, 3, 60) + .2 * raja, .3, 1), 1.4)


def duela():
    s = 101; r = np.random.default_rng(s); L = 2.4; n = 15; an, poro, fib, raja = veta(s); w = r.uniform(.8, 1.25, n); b = np.concatenate([[0], np.cumsum(w) / w.sum()]) * N; H = np.zeros((N, N), np.float32); C = np.zeros((N, N, 3), np.float32); Rg = np.zeros((N, N), np.float32); X = np.arange(N, dtype=np.float32)[None, :] + ruido(s + 20, 2, 2, 40, 1, 3) * 1.6; Y = np.arange(N, dtype=np.float32)[:, None]
    for i in range(n):
        a0, a1 = b[i], b[i + 1]; m = np.broadcast_to((np.arange(N)[None, :] >= a0) & (np.arange(N)[None, :] < a1), (N, N)); d = np.minimum(X - a0, a1 - X) * L / N; cortes = np.sort(r.uniform(0, N, r.integers(1, 3))); dy = np.min([np.abs((Y - q + N / 2) % N - N / 2) for q in cortes], 0) * L / N; tr = sum((Y > q).astype(int) for q in cortes) % len(cortes); d = np.minimum(d, dy + 0 * d) - .0018
        of = r.integers(0, N, (4, 2)); q4 = lambda A: np.choose(tr + 0 * d.astype(int), [np.roll(A, tuple(of[z]), (0, 1)) for z in range(3)]) if len(cortes) > 1 else np.roll(A, tuple(of[0]), (0, 1))
        A, P_, F_, Rj = q4(an), q4(poro), q4(fib), q4(raja); al = np.choose(tr + 0 * d.astype(int), list(r.uniform(-.0022, .0022, 3))); to = np.choose(tr + 0 * d.astype(int), list(r.uniform(.72, 1.18, 3))); u = (X - (a0 + a1) / 2) / (a1 - a0); canto = suave(-.0005, .006, d + .0012 * F_ * .3); comba = -.0026 * u * u * 4
        cl = np.zeros_like(d)
        for q in cortes:
            for sg in (-26, 26):
                for k in (.25, .75): xx, yy = a0 + (a1 - a0) * k, q + sg; cl = np.maximum(cl, suave(5.2, 3.6, np.hypot(X - xx, (Y - yy + N / 2) % N - N / 2)))
        h = canto * (.0075 + .0009 * A + .0004 * F_ + al + comba) - .0006 * P_ - .0026 * Rj - .0016 * cl; c = mezcla(color(64, 36, 21), color(124, 74, 42), np.clip(A * .5 + .28 + .1 * F_, 0, 1)[..., None]) * to[..., None] * (1 - .42 * np.clip(P_, 0, 1))[..., None] * (1 - .8 * Rj)[..., None]; c = mezcla(color(14, 9, 6), c, suave(.1, .7, canto)[..., None]); c = mezcla(c, color(30, 26, 24), cl[..., None])
        H[m], C[m], Rg[m] = h[m], c[m], (np.clip(.50 + .14 * (1 - A), .3, 1) * canto + .95 * (1 - canto) - .12 * cl)[m]
    g = suave(-.2, 1.8, ruido(s + 30, 2.6, 1.5, 12)); C *= (1 + .10 * ruido(s + 31, 2.4, 1, 30))[..., None]; C = mezcla(C, C * color(200, 186, 170) * 1.15, g[..., None] * .5); guarda("duela", C, H + .0006 * ruido(s + 32, 2, 4, 60), np.clip(Rg - .14 * g + .06 * ruido(s + 33, 1.7, 4, 90), .22, 1))


def tejido(n, s, base, hilos, alto, mancha, rug=.95, nudo=.35):
    x = np.arange(N) / N * hilos * 2 * np.pi; wx, wy = ruido(s, 2, 2, 60) * .7, ruido(s + 1, 2, 2, 60) * .7; X, Y = np.meshgrid(x, x); X, Y = X + wx, Y + wy; gx = 1 + nudo * ruido(s + 2, .9, 20, 900, 1, 40); gy = 1 + nudo * ruido(s + 3, .9, 20, 900, 40, 1); tr = np.sign(np.sin(X / 2) * np.sin(Y / 2)); a, b = np.abs(np.sin(X / 2)) * gx, np.abs(np.sin(Y / 2)) * gy; hh = np.where(tr > 0, a * (.6 + .4 * b), b * (.6 + .4 * a))
    h = alto * hh + alto * .8 * ruido(s + 4, 2.2, 6, 80); c = color(*base) * ((.72 + .34 * hh) if nudo > .2 else (.90 + .10 * hh))[..., None] * (1 + .07 * ruido(s + 5, 2.2, 1, 30))[..., None]; c = mezcla(c, color(*mancha), suave(.5, 2.4, ruido(s + 6, 2.4, 1, 16))[..., None] * .5); guarda(n, c, h, np.full((N, N), rug, np.float32) + .03 * ruido(s + 7, 2, 2))


def barro():
    s = 141; y = np.arange(N)[:, None] / N; anillos = np.sin((y * 34 + .22 * ruido(s, 2, 1, 6, 1, 1)) * 2 * np.pi); h = .0007 * anillos + .0013 * ruido(s + 1, 2.6, 2, 40) + .0003 * ruido(s + 2, 1, 90) - np.maximum(ruido(s + 3, 1.1, 30, 260) - 1.9, 0) * .003 - grietas(s + 4, 3, .010, 1.1) * .0004
    c = mezcla(color(112, 66, 42), color(150, 96, 62), (.5 + .24 * ruido(s + 5, 2.2, 1, 30))[..., None].clip(0, 1)); c = mezcla(c, color(58, 42, 34), suave(.2, 1.9, ruido(s + 6, 2.6, 1, 10))[..., None] * .75); c = mezcla(c, color(176, 156, 130), suave(1.1, 2.4, ruido(s + 7, 1.8, 4, 120))[..., None] * .45); guarda("barro", c * (1 + .05 * ruido(s + 8, .8, 90))[..., None], h, np.clip(.62 + .12 * ruido(s + 9, 2.2, 2, 60), .35, 1), 1.3)


def metal():      # neutro: el color lo pone el material (hierro o latón); aquí van desgaste, golpes y mugre
    s = 161; m = suave(-.6, 1.6, ruido(s, 2.2, 2, 90)); h = .0010 * ruido(s + 1, 2.4, 4, 60) + .00012 * ruido(s + 2, 1, 100) - np.maximum(ruido(s + 3, 1.2, 20, 200) - 1.9, 0) * .0014; c = np.dstack([.80 + .17 * m, .785 + .18 * m, .77 + .19 * m]) * (1 + .05 * ruido(s + 4, 1, 60))[..., None]; guarda("metal", c, h, np.clip(.62 - .34 * m + .06 * ruido(s + 5, 1.6, 10), .16, .95))


def cuero():
    s = 181; a = ruido(s, 1.0, 40, 190); h = .0005 * np.tanh(a) + .0012 * ruido(s + 1, 2.4, 2, 30) - grietas(s + 2, 5, .012, .6) * .0012; c = color(128, 108, 92) * (1 + .10 * np.tanh(a) + .16 * ruido(s + 3, 2.4, 1, 30))[..., None]; c = mezcla(c, color(140, 98, 66), suave(.9, 2.2, ruido(s + 4, 2, 3, 80))[..., None] * .35); guarda("cuero", c, h, np.clip(.55 + .1 * ruido(s + 5, 2, 3, 60), .3, 1))


def papel():
    s = 201; y = np.arange(N)[:, None] / N; ho = np.abs(np.sin((y * 90 + .4 * ruido(s, 2, 1, 40, 8, 1)) * np.pi)); h = .0006 * ho + .0003 * ruido(s + 1, 2, 4, 80); c = color(196, 176, 134) * (.62 + .42 * ho)[..., None] * (1 + .10 * ruido(s + 2, 2.2, 1, 40))[..., None]; c = mezcla(c, color(120, 92, 58), suave(.6, 2.2, ruido(s + 3, 2.2, 1, 20))[..., None] * .6); guarda("papel", c, h, np.full((N, N), .95, np.float32))


TODAS = dict(sillar=sillar, sillar_claro=lambda: sillar("sillar_claro", 31, ((160, 150, 118), (148, 140, 114), (168, 154, 116), (138, 132, 110)), (.15, .20), (.30, .62), .0035, .009, .012, .45), losa=losa, talla=talla, roble=roble, duela=duela,
             lino=lambda: tejido("lino", 121, (196, 184, 156), 300, .00016, (138, 118, 88), nudo=.10), lana=lambda: tejido("lana", 131, (150, 138, 112), 140, .0006, (104, 86, 62)), barro=barro, metal=metal, cuero=cuero, papel=papel)
if __name__ == "__main__":
    for q in sys.argv[1:] or TODAS: TODAS[q]()
    json.dump(LADO, open(os.path.join(SAL, "_lado.json"), "w"))
