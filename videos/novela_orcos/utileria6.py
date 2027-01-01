# -*- coding: utf-8 -*-
"""Escena 6: toga delicada, garra rota, pata de escórpido y piedra. python utileria6.py"""
import sys, re; s = open("utileria_o.py", encoding="utf-8").read(); exec(compile(s[:s.index("\nS = Set()")], "utileria_o.py", "exec").replace(co_name="x") if False else s[:s.index("\nS = Set()")].replace("__file__", repr(__import__("os").path.abspath("utileria_o.py"))))
def bordada(base, hilo, n=256):
    "tela clara con cenefa dorada abajo y florecitas"
    from PIL import ImageDraw; im = Image.new("RGB", (n, n), base); d = ImageDraw.Draw(im)
    for x in range(0, n, 32): d.line([(x, 0), (x + 5, n)], fill=tuple(int(c * .93) for c in base), width=5)
    d.rectangle([0, n - 34, n, n - 12], fill=hilo)
    for x in range(0, n, 32): d.ellipse([x + 9, n - 31, x + 23, n - 16], fill=(255, 246, 214))
    for y in (60, 120, 180):
        for x in range((y // 60) % 2 * 24, n, 48): [d.ellipse([x + 8 + a, y + b, x + 14 + a, y + 6 + b], fill=hilo) for a, b in ((0, -5), (0, 5), (-5, 0), (5, 0))]
    return im
# toga colgada en el aire: 0,0,0 = al centro; cuello en y .62, orilla en y -.75
S = Set(); t = doble(S, S.textura(bordada((214, 196, 240), (214, 168, 74)), "tela", .7)); o = doble(S, S.textura(liso((222, 176, 84)), "oro", .4))
P = [(.13, .62), (.17, .56), (.27, .50), (.25, .30), (.20, .10), (.21, -.02), (.30, -.30), (.40, -.60), (.46, -.75)]; v, n, u, i = rev(P, 36); v = np.array(v, float); n = np.array(n, float); a = np.arctan2(v[:, 2], v[:, 0]); k = np.clip((.05 - v[:, 1]) / .8, 0, 1); f = 1 + .13 * k * np.sin(9 * a); v[:, 0] *= f * .62; v[:, 2] *= f; u = np.array(u, float); u[:, 0] = (a / (2 * np.pi)) * 2; u[:, 1] = np.clip((.62 - v[:, 1]) / 1.37, .01, .99)
S.malla(v, n, u, i, t, "toga")
for q in (-1, 1):
    L = [[0, .50, .20 * q], [.02, .40, .36 * q], [.05, .24, .50 * q], [.09, .04, .60 * q]]; V, N, U, I = [], [], [], []; r = (.09, .10, .13, .19); l = 14
    for j, (c, w) in enumerate(zip(L, r)):
        for m in range(l + 1): g = 2 * math.pi * m / l; V.append([c[0] + w * .7 * math.cos(g), c[1] + w * .55 * math.sin(g), c[2] + w * .8 * math.sin(g) * q]); N.append([math.cos(g), .5 * math.sin(g), math.sin(g) * q]); U.append([m / l, .3 + .69 * j / 3])
    for j in range(3):
        for m in range(l): a_, b_ = j * (l + 1) + m, (j + 1) * (l + 1) + m; I += [a_, a_ + 1, b_, a_ + 1, b_ + 1, b_]
    V, N = np.array(V), np.array(N); T3 = np.array(I).reshape(-1, 3); c_ = np.cross(V[T3[:, 1]] - V[T3[:, 0]], V[T3[:, 2]] - V[T3[:, 0]]); T3 = T3[:, ::-1] if (c_ * N[T3[:, 0]]).sum() < 0 else T3   # si no, una manga sale en sombra
    S.malla(V, N, np.array(U), T3.reshape(-1).tolist(), t, f"manga{q}")
for y, w in ((.62, .135), (.06, .205)): v, n, u, i = rev([(w - .01, y - .03), (w + .02, y - .025), (w + .02, y + .025), (w - .01, y + .03)], 24); v = np.array(v, float); v[:, 0] *= .66; S.malla(v, n, u, i, o, f"cinta{y}")
sal(S, "toga")
def cono(L, r, l=10):
    V, N, U, I = [], [], [], []; L = [np.array(p, float) for p in L]
    for j, (c, w) in enumerate(zip(L, r)):
        d = L[min(j + 1, len(L) - 1)] - L[max(j - 1, 0)]; d /= np.linalg.norm(d); e = np.array([0, 0, 1.]); f = np.cross(d, e); f /= np.linalg.norm(f)
        for m in range(l + 1): g = 2 * math.pi * m / l; p = math.cos(g) * f + math.sin(g) * e; V.append(c + w * p); N.append(p); U.append([m / l * 1.0, j / (len(L) - 1)])
    for j in range(len(L) - 1):
        for m in range(l): a, b = j * (l + 1) + m, (j + 1) * (l + 1) + m; I += [a, b, a + 1, a + 1, b, b + 1]
    return np.array(V), np.array(N), np.array(U), I
# garra rota: astillada en la base
S = Set(); h = doble(S, S.textura(mad((206, 188, 150)), "hueso", .6)); c = doble(S, S.textura(liso((120, 92, 70)), "corte", .9)); A_ = np.linspace(0, 1.5, 9); S.malla(*cono([[.42 * math.sin(a) - .2, .42 * (1 - math.cos(a)) - .16, 0] for a in A_], [.105 * (1 - .93 * (k / 8) ** 1.3) for k in range(9)]), h, "garra")
for k in range(5): a = k * 1.256; S.malla(*cono([[-.19, -.16 + .06 * math.sin(a), .06 * math.cos(a)], [-.25 - .03 * (k % 3), -.17 + .075 * math.sin(a), .075 * math.cos(a)]], [.05, .004], 5), c, f"astilla{k}")
sal(S, "garra")
# pata de escórpido: tres artejos y uña
S = Set(); p = doble(S, S.textura(mad((146, 84, 40)), "pata", .55)); q = doble(S, S.textura(liso((58, 34, 22)), "nudo", .5)); J = [[-.42, -.10, 0], [-.16, .16, 0], [.16, .10, 0], [.36, -.20, 0]]
for k, (a, b) in enumerate(zip(J, J[1:])): m = [(x + y) / 2 for x, y in zip(a, b)]; S.malla(*cono([a, m, b], [.055 - .012 * k, .075 - .015 * k, .035 - .008 * k]), p, f"artejo{k}")
for k, a in enumerate(J): v, n, u, i = rev([((.052 - .010 * k) * math.sin(g), -(.052 - .010 * k) * math.cos(g)) for g in np.linspace(.01, math.pi - .01, 7)], 10); S.malla(np.array(v) + a, n, u, i, q, f"nudo{k}")
S.malla(*cono([J[3], [.40, -.32, 0], [.37, -.42, 0]], [.032, .022, .003]), q, "una"); sal(S, "pata")
# una piedra. Una piedra cualquiera.
S = Set(); r_ = np.random.default_rng(3); g = r_.integers(-16, 16, (64, 64, 1)); im = Image.fromarray(np.clip(np.array([132, 126, 118]) + g, 0, 255).astype(np.uint8)).resize((256, 256), Image.BICUBIC); m = doble(S, S.textura(im, "piedra", .95)); v, n, u, i = rev([(.24 * math.sin(q), -.17 * math.cos(q)) for q in np.linspace(.01, math.pi - .01, 8)], 12); v = np.array(v, float); a = np.arctan2(v[:, 2], v[:, 0]); v[:, 0] *= 1 + .14 * np.sin(2 * a + 1); v[:, 2] *= 1 + .10 * np.cos(3 * a); v[:, 1] *= 1 + .12 * np.hypot(v[:, 0], v[:, 2]) / .24 * np.sin(3 * a + v[:, 1] * 9); S.malla(v, n, u, i, m, "piedra"); sal(S, "piedra")
# agua del mago: botellita azul con corcho; 0,0,0 = donde se agarra
S = Set(); g = doble(S, S.textura(liso((86, 168, 226)), "vidrio", .15)); k = doble(S, S.textura(mad((186, 142, 92)), "corcho", .9)); e = doble(S, S.textura(liso((226, 240, 250)), "etiqueta", .8))
v, n, u, i = rev([(.01, -.17), (.09, -.17), (.105, -.12), (.105, .02), (.07, .10), (.035, .14), (.035, .22), (.045, .24)], 20); S.malla(v, n, u, i, g, "vidrio"); v, n, u, i = rev([(.034, .20), (.034, .29), (.01, .295)], 12); S.malla(v, n, u, i, k, "corcho"); v, n, u, i = rev([(.107, -.10), (.107, -.01)], 20); S.malla(v, n, u, i, e, "etiqueta"); sal(S, "agua")
