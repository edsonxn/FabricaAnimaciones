# -*- coding: utf-8 -*-
"""Utilería de los orcos (yardas): jarra, montoncito de tierra, terrón. python utileria_o.py → set/o_*.glb"""
import os, sys, math, numpy as np; A = os.path.dirname(os.path.abspath(__file__)); ES = os.path.join(A, "../novela_escolta"); os.chdir(ES); sys.path[:0] = [ES, os.path.join(A, "../novela_ermitano"), os.path.join(A, "../../nucleo/atlas3d")]
from utileria import tubo, rev, liso, mad, doble, Set; from PIL import Image; R = np.random.default_rng(5)
def sal(S, n): S.guarda(f"{A}/set/o_{n}.glb"); print(n)
def _mr(im):
    "misma tierra menos roja que el valle (lugar_o.menos_rojo)"
    h = np.asarray(im.convert("HSV"), np.float32).copy(); g = h[..., 0] * 360 / 255; w = np.clip((34 - np.minimum(np.abs(g - 14), 360 - np.abs(g - 14))) / 14, 0, 1); h[..., 1] *= 1 - .40 * w; h[..., 2] = np.clip(h[..., 2] * (1 + .10 * w), 0, 255); h[..., 0] = (h[..., 0] + w * 5) % 255; return Image.fromarray(h.astype(np.uint8), "HSV").convert("RGB")
tierra = lambda: _mr(Image.open("C:/FabricaPesados/wowexport/tileset/durotar/durotardirt.png").convert("RGB").resize((512, 512)))
def lomo(r, h, n=9, l=28, k=.16):
    V, N, U, I = [], [], [], []; f = R.uniform(0, 6.3, 4)
    for i in range(n + 1):
        q = i / n
        for j in range(l + 1): a = 2 * math.pi * j / l; g = 1 + k * math.sin(3 * a + f[0]) + k * .6 * math.sin(7 * a + f[1]); x, z = r * q * g * math.cos(a), r * q * g * math.sin(a); V.append([x, h * (1 - q * q) ** 1.4 * (1 + .25 * math.sin(5 * a + f[2]) * q) - .03 * q, z]); U.append([x * .4, z * .4])
    for i in range(n):
        for j in range(l): a, b = i * (l + 1) + j, (i + 1) * (l + 1) + j; I += [a, a + 1, b, a + 1, b + 1, b]
    V = np.array(V); N = np.zeros_like(V); t = np.array(I).reshape(-1, 3); c = np.cross(V[t[:, 1]] - V[t[:, 0]], V[t[:, 2]] - V[t[:, 0]]); [np.add.at(N, t[:, q], c) for q in range(3)]; N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; return V, N * np.sign(N[:, 1:2] + 1e-9), U, I
S = Set(); m = doble(S, S.textura(tierra(), "tierra", .98)); S.malla(*lomo(.85, .30), m, "monton"); sal(S, "monton")
S = Set(); m = doble(S, S.textura(tierra(), "tierra", .98)); v, n, u, i = rev([(.12 * math.sin(q), -.12 * math.cos(q)) for q in np.linspace(.01, math.pi - .01, 6)], 7); S.malla([np.array(p) * R.uniform(.75, 1.25) for p in v], n, u, i, m, "terron"); sal(S, "terron")
# jarra de madera: 0,0,0 = donde se agarra (asa hacia −x), boca arriba
S = Set(); w = doble(S, S.textura(mad((150, 98, 52)), "madera", .75)); h = S.textura(liso((92, 92, 98)), "aro", .45); e = S.textura(liso((250, 244, 224)), "espuma", .7); c = lambda v: [np.array(p) + [.13, 0, 0] for p in v]
v, n, u, i = rev([(.02, -.15), (.115, -.15), (.105, 0), (.112, .15), (.095, .15)], 16); S.malla(c(v), n, u, i, w, "jarra")
for y in (-.10, .10): v, n, u, i = rev([(.112, y - .015), (.12, y - .012), (.12, y + .012), (.112, y + .015)], 16); S.malla(c(v), n, u, i, h, f"aro{y}")
v, n, u, i = rev([(.10, .13), (.115, .165), (.07, .20), (.01, .205)], 14); S.malla(c(v), n, u, i, e, "espuma"); S.malla(*tubo([[.03, .10, 0], [-.05, .08, 0], [-.05, -.08, 0], [.03, -.10, 0]], .018, 8, False), w, "asa"); sal(S, "jarra")
# hoja de la misión: pergamino del juego, 0,0,0 = centro; lo escrito mira a −x (al que la lee), un poco echada hacia atrás y con las puntas enroscadas
from PIL import ImageDraw
S = Set(); P_ = Image.open(A + "/exp/ui/questbg.png").convert("RGB"); P_ = P_.crop((8, 8, min(P_.width, 296), min(P_.height, 330))).resize((512, 640)); T_ = P_.copy(); d_ = ImageDraw.Draw(T_)
for i in range(17): y_ = 90 + i * 30; d_.line([(56, y_), (56 + (400 if i % 5 != 4 else 210) - int(R.integers(0, 40)), y_)], fill=(70, 40, 18), width=9)
d_.line([(56, 48), (330, 48)], fill=(96, 34, 12), width=18)
def pagina(s):
    V, N, U, I = [], [], [], []; n, l = 12, 6
    for i in range(n + 1):
        for j in range(l + 1):
            v = i / n * 2 - 1; u_ = j / l * 2 - 1; r = max(0, abs(v) - .72); V.append([.02 * s * -1 + .16 * v * .5 - .9 * r * r * 2 + .02 * u_ * u_, .27 * v, .19 * u_]); N.append([-s, .2, 0]); U.append([(j / l) if s > 0 else 1 - j / l, 1 - i / n])
    for i in range(n):
        for j in range(l): a, b = i * (l + 1) + j, (i + 1) * (l + 1) + j; I += [a, b, a + 1, a + 1, b, b + 1]
    return np.array(V), np.array(N, float), np.array(U), np.array(I)
S.malla(*pagina(1), doble(S, S.textura(T_, "escrito", .9)), "cara"); S.malla(*pagina(-1), doble(S, S.textura(P_, "envés", .9)), "enves"); sal(S, "hoja")
# escena 5: tajo para partir leña, leño, raja y chichón
S = Set(); w = doble(S, S.textura(mad((112, 74, 44)), "corteza", .95)); c = doble(S, S.textura(mad((214, 170, 112)), "corte", .8)); v, n, u, i = rev([(.02, 0), (.44, 0), (.40, .10), (.37, .30), (.39, .46), (.36, .50)], 13); S.malla([np.array(p) * [1 + .05 * math.sin(k * 1.3), 1, 1 + .05 * math.cos(k * 1.9)] for k, p in enumerate(v)], n, u, i, w, "tajo"); v, n, u, i = rev([(.005, .505), (.18, .507), (.36, .50)], 13); S.malla(v, n, u, i, c, "tapa"); sal(S, "tajo")
S = Set(); w = doble(S, S.textura(mad((124, 82, 48)), "corteza", .95)); c = doble(S, S.textura(mad((222, 180, 122)), "corte", .8)); v, n, u, i = rev([(.13, 0), (.14, .02), (.135, .30), (.14, .58), (.13, .60)], 11); S.malla(v, n, u, i, w, "leno")
for y in (0, .60): v, n, u, i = rev([(.004, y), (.13, y)], 11); S.malla(v, n, u, i, c, f"cara{y}")
sal(S, "leno")
S = Set(); w = doble(S, S.textura(mad((124, 82, 48)), "corteza", .95)); c = doble(S, S.textura(mad((222, 180, 122)), "corte", .8)); A_ = np.linspace(-math.pi / 2, math.pi / 2, 7); V = [[.13 * math.cos(a), y, .13 * math.sin(a)] for y in (-.3, .3) for a in A_]; N = [[math.cos(a), 0, math.sin(a)] for y in (0, 1) for a in A_]; I = [q for j in range(6) for q in (j, j + 7, j + 1, j + 1, j + 7, j + 8)]; S.malla([np.array(p) for p in V], N, [[j % 7 / 6, j // 7] for j in range(14)], I, w, "lomo")
V = [[0, -.3, -.13], [0, -.3, .13], [0, .3, -.13], [0, .3, .13]]; S.malla([np.array(p) for p in V], [[-1, 0, 0]] * 4, [[0, 0], [1, 0], [0, 1], [1, 1]], [0, 1, 2, 1, 3, 2], c, "plano")
for y, g in ((-.3, -1), (.3, 1)): V = [[0, y, 0]] + [[.13 * math.cos(a), y, .13 * math.sin(a)] for a in A_]; S.malla([np.array(p) for p in V], [[0, g, 0]] * 8, [[.5, .5]] + [[.5 + .5 * math.cos(a), .5 + .5 * math.sin(a)] for a in A_], [q for j in range(1, 7) for q in (0, j, j + 1)], c, f"punta{g}")
sal(S, "raja")
def degrada(a, b, n=64):
    "de la punta (a, rojiza) a la base (b, color piel): si no, parecía gorro"
    from PIL import Image; im = Image.new("RGB", (n, n)); [im.paste(tuple(int(p + (q_ - p) * min(1, y / n * 1.15)) for p, q_ in zip(a, b)), (0, y, n, y + 1)) for y in range(n)]; return im
S = Set(); m = doble(S, S.textura(degrada((172, 104, 62), (158, 146, 52)), "chichon", .5)); v, n, u, i = rev([(.003, .115), (.035, .110), (.062, .085), (.072, .045), (.075, 0), (.06, -.03)], 14); import numpy as np; v_, u = np.asarray(v, float), np.array(u, float); u[:, 1] = np.clip((v_[:, 1].max() - v_[:, 1]) / np.ptp(v_[:, 1]), .02, .98); S.malla(v, n, u, i, m, "chichon"); sal(S, "chichon")
