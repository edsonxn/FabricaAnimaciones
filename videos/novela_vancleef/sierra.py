# -*- coding: utf-8 -*-
"""Sierra de verdad para cerrar los exteriores (27-dic, Ajolote: «la sierra se ve como cortina de rayas»): un terreno en redondo con barrancas erosionadas, piedra del juego en lo empinado, pasto en lo tendido, sol y neblina ya pintados.
montes(s, …) → suelo(ángulo°, q 0..1) = (radio, altura) para plantar árboles encima."""
import os, math, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
A = os.path.dirname(os.path.abspath(__file__))
def _vn(x, z, T):
    """ruido de valores con derivadas (quíntico)"""
    i, j = np.floor(x).astype(np.int32), np.floor(z).astype(np.int32); f, g = x - i, z - j; u, v = f * f * f * (f * (f * 6 - 15) + 10), g * g * g * (g * (g * 6 - 15) + 10); du, dv = 30 * f * f * (f * (f - 2) + 1), 30 * g * g * (g * (g - 2) + 1)
    n = len(T); q = lambda a, b: T[(j + b) % n, (i + a) % n]; a, b, c, d = q(0, 0), q(1, 0), q(0, 1), q(1, 1); k1, k2, k4 = b - a, c - a, a - b - c + d
    return a + k1 * u + k2 * v + k4 * u * v, du * (k1 + k4 * v), dv * (k2 + k4 * u)
def erodido(x, z, sem, octavas=8, k=.5):
    """montaña con barrancas: cada octava pesa menos donde la ladera ya es empinada (I. Quilez)"""
    T = np.random.default_rng(sem).random((97, 97)).astype(np.float32); o = np.zeros_like(x); dx, dz = np.zeros_like(x), np.zeros_like(x); a = .5
    for _ in range(octavas):
        n, p, q = _vn(x, z, T); dx += p; dz += q; o += a * n / (1 + dx * dx + dz * dz); a *= k; x, z = (1.6 * x - 1.2 * z + 11.3), (1.2 * x + 1.6 * z + 5.7)
    return o
def suave(x, z, sem, octavas=4):
    T = np.random.default_rng(sem).random((97, 97)).astype(np.float32); o = np.zeros_like(x); a, s = .5, 0
    for _ in range(octavas): o += a * _vn(x, z, T)[0]; s += a; a *= .5; x, z = 1.6 * x - 1.2 * z + 11.3, 1.2 * x + 1.6 * z + 5.7
    return o / s
def loseta(f, sat=.5):
    im = np.asarray(Image.open(f).convert("RGB"), np.float32) / 255; l = (im @ np.array([.3, .59, .11], np.float32))[..., None]; return l + (im - l) * sat
def lee(T, x, z, yd):
    """loseta leída a dos escalas giradas: no se le nota la repetición"""
    from scipy.ndimage import map_coordinates as mc
    n = T.shape[0]; q = lambda u, v: np.stack([mc(T[..., c], [(v * n) % n, (u * n) % n], order=1, mode="grid-wrap") for c in range(3)], -1); return q(x / yd, z / yd) * .55 + q((x * .8 + z * .6) / (yd * 3.1), (z * .8 - x * .6) / (yd * 3.1)) * .45
def montes(s, nombre, cresta, roca, pasto, sol, neb, kn=(.10, .62), radio=(140, 186, 236, 266), lomas=(9., 34.), hondo=-24., esc=88., sem=5, tr=(1, 1, 1), tp=(1, 1, 1), n=1100, m=120, W=8192, H=1400, luz=(.40, .95), ang=(0, 360)):
    """cresta(grados) → alto de la sierra; radio = (empieza, pie de la sierra, cumbre, se acaba); lomas = (alto, ancho) de los cerros de enfrente; kn = neblina de cerca y de lejos"""
    from fondos import emisor; from sets1 import malla_reja
    R0, R1, R2, R3 = radio; paso = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); kesc = R2 / 236
    def alto(G, r):
        x, z = np.cos(G) * r, np.sin(G) * r; w = 13 * kesc * (suave(x / (48 * kesc), z / (48 * kesc), sem + 9, 2) - .5) * 2; er = erodido(x / esc + 3.1, z / esc + 7.7, sem); fi = erodido(x / esc * 5 + 1.1, z / esc * 5 + 2.7, sem + 3, 4)
        E = paso(R1 + w, R2 + w * .6, r) * (1 - .75 * paso(R2 + 6 * kesc, R3, r)); lo = lomas[0] * (suave(x / lomas[1], z / lomas[1], sem + 5, 3) * 2 - .55); ba = hondo + (-hondo) * paso(R0, R0 + 34 * kesc, r)
        return ba + lo * paso(R0, R0 + 30 * kesc, r) + E * cresta(np.degrees(G) % 360) * (.34 + 1.25 * er + .13 * (fi - .3)), er
    g0, g1 = np.radians(ang); G, Q = np.meshgrid(np.linspace(g0, g1, n), np.linspace(0, 1, m), indexing="ij"); r = R0 + (R3 - R0) * Q; h, _ = alto(G, r); P = np.stack([np.cos(G) * r, h, np.sin(G) * r], -1)
    if ang[1] - ang[0] >= 360: P[-1] = P[0]
    col = []; sx, sy, sz = np.array(sol, float) / np.linalg.norm(sol); TR, TP = loseta(roca), loseta(pasto); TR = TR / TR.mean((0, 1)).mean(); TP = TP / TP.mean((0, 1)).mean(); ne = np.array(neb, np.float32) / 255; B = 8
    for b in range(B):      # por gajos: la textura se calcula con el mismo relieve, mucho más fino que la malla
        i0, i1 = W * b // B, W * (b + 1) // B; gg = g0 + (g1 - g0) * (np.arange(i0 - 1, i1 + 1) + .5) / W; rr = R0 + (R3 - R0) * (np.arange(H) + .5) / H; X, Y = np.meshgrid(gg, rr); hh, er = alto(X, Y); x, z = np.cos(X) * Y, np.sin(X) * Y
        dr = np.gradient(hh, axis=0) / ((R3 - R0) / H); da = np.gradient(hh, axis=1) / (Y * (g1 - g0) / W); gx, gz = np.cos(X) * dr - np.sin(X) * da, np.sin(X) * dr + np.cos(X) * da; k = np.sqrt(1 + gx * gx + gz * gz); li = np.clip((-gx * sx + sy - gz * sz) / k, 0, 1); pen = 1 - 1 / k
        hondura = np.clip((gaussian_filter(hh, (14, 14 * .6)) - hh) / 3.2, -1, 1); ro = np.clip((gaussian_filter(pen, 3) - .20 + .12 * (suave(x / 17, z / 17, sem + 21) - .5)) * 5.5, 0, 1)[..., None]
        lr = lee(TR, x + hh * .7, z - hh * .7, 15.); lp = lee(TP, x, z, 7.); ve = (.86 + .28 * suave(hh / 2.6 + x / 60, z / 60 + hh * .1, sem + 31, 3))[..., None]; c = lr * ve * np.array(tr, np.float32) * ro + lp * (.8 + .4 * suave(x / 19, z / 19, sem + 41))[..., None] * np.array(tp, np.float32) * (1 - ro)
        c = c * (luz[0] + luz[1] * li)[..., None] * (1 - .38 * np.clip(hondura, 0, 1) + .12 * np.clip(-hondura, 0, 1))[..., None]; q = paso(R0, R3, Y); nk = kn[0] + (kn[1] - kn[0]) * q + .16 * np.exp(-np.clip(hh, 0, 99) / 9) * q; nk = np.clip(nk, 0, .95)[..., None]; col.append((c * (1 - nk) + ne * nk)[:, 1:-1])
    im = Image.fromarray((np.clip(np.concatenate(col, 1), 0, 1) * 255).astype(np.uint8)); i = s.textura(im, nombre, 1.); emisor(s, i, sin_luz=True); malla_reja(s, P, np.stack([(G - g0) / (g1 - g0), Q], -1), i, nombre, True); im.resize((2048, 700)).save(f"{A}/previews/_sierra_{nombre}.jpg")
    def suelo(a, q=1.): j = (math.radians(a % 360) - g0) / (g1 - g0) * (n - 1); return R0 + (R3 - R0) * q, float(h[int(np.clip(round(j), 0, n - 1)), int(np.clip(round(q * (m - 1)), 0, m - 1))])
    return suelo
