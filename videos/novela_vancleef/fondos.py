# -*- coding: utf-8 -*-
"""Fondos que cierran cada escenario (27-dic, nota de Edson: «se ve cielo y así… quedaría mejor con montañas»). python fondos.py cueva|boca|colina|arroyo|torre|bodega → set/fondo_<nombre>.glb (anexos en comun1.LUGAR)
cueva: roca con relieve de verdad delante de la pared lisa (parecía cielo nublado), peñascos en el agua y teas en la roca · boca: mar, costa lejana, islotes y nubes · colina/arroyo/torre: cerros con neblina, lomas con árboles, casas y molino · bodega: la bóveda que se ve por la escotilla."""
import io, json, math, os, sys, numpy as np
from PIL import Image
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter, map_coordinates as mc
from sets1 import nuevo, malla_reja, BOCA, A, WX, viste
from recorta_wmo import leer
B_ = WX + "/world/wmo/azeroth/buildings/"
def fbm(x, y, sem=1, oct=5, k=.55):
    r = np.random.default_rng(sem); o = np.zeros(np.broadcast(x, y).shape, np.float32); a, s = 1., 0.
    for i in range(oct):
        T = r.random((64, 64)).astype(np.float32); f = 2 ** i; o += a * mc(T, [(np.asarray(y) * f) % 64, (np.asarray(x) * f) % 64], order=1, mode="grid-wrap"); s += a; a *= k
    return o / s
def emisor(s, i, factor=(1, 1, 1), otra=None, sin_luz=False):
    m = s.J["materials"][i]; t = m if otra is None else s.J["materials"][otra]; m["emissiveFactor"] = list(factor); m["emissiveTexture"] = dict(index=t["pbrMetallicRoughness"]["baseColorTexture"]["index"]); m["doubleSided"] = True
    if sin_luz: m["pbrMetallicRoughness"]["baseColorFactor"] = [0, 0, 0, 1]
def al_reves(P, dentro, fuera=False):
    """¿la rejilla (n, m, 3) da la espalda al punto `dentro`? (el motor pinta SOLO la cara de enfrente: 27-dic, los cerros y la roca salían invisibles). fuera=True: debe mirar hacia afuera de él (peñascos)"""
    a, b, c = P[:-1, :-1], P[:-1, 1:], P[1:, :-1]; n = np.cross(b - a, c - a); k = float((n * (np.array(dentro) - a)).sum()); return (k > 0) if fuera else (k < 0)
def facetas(s, P, uv, mat, nombre, dentro=None, fuera=False):
    """rejilla (n, m, 3) → caras planas: cada una con su normal, como roca partida"""
    afuera = al_reves(P, dentro, fuera); n, m = P.shape[:2]; a = (np.arange(n - 1)[:, None] * m + np.arange(m - 1)).ravel(); alt = ((np.arange(n - 1)[:, None] + np.arange(m - 1)) % 2).ravel()[:, None]; I = np.where(alt, np.stack([a, a + 1, a + m, a + 1, a + m + 1, a + m], -1), np.stack([a, a + 1, a + m + 1, a, a + m + 1, a + m], -1)).reshape(-1, 3); I = I[:, ::-1] if afuera else I
    V = P.reshape(-1, 3)[I]; N = np.cross(V[:, 1] - V[:, 0], V[:, 2] - V[:, 0]); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
    G = P.reshape(-1, 3); S = np.zeros_like(G); [np.add.at(S, I[:, q], N) for q in range(3)]; S /= np.linalg.norm(S, axis=1, keepdims=True) + 1e-9; N = N[:, None] * .6 + S[I] * .4; N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-9
    s.malla(V.reshape(-1, 3).astype(np.float32), N.reshape(-1, 3).astype(np.float32), uv.reshape(-1, 2)[I].reshape(-1, 2).astype(np.float32), np.arange(len(V) * 3).reshape(-1, 3).astype(np.uint32), mat, nombre)
class Roca:
    """relieve y color de una pared de roca en yardas (l = a lo largo, y = alto): bloques, estratos y grietas; la misma cuenta mueve la malla y pinta la textura"""
    def __init__(s, largo, alto, y0, sem=5):
        r = np.random.default_rng(sem); n = int(largo * alto / 210); s.c = np.stack([r.uniform(-20, largo + 20, n), r.uniform(y0 - 20, y0 + alto + 20, n)], 1); s.h = r.uniform(0, 1, n); s.b = r.uniform(.62, 1.18, n); s.K = np.array([1 / 2.3, 1.]); s.T = cKDTree(s.c * s.K); s.t = np.asarray(Image.open(A + "/previews/_roca_juego.png").convert("RGB"), np.float32) / 255; s.sem = sem
    def parte(s, l, y):
        w = 15 * (fbm(l / 21, y / 13, s.sem + 1, 5, .62) - .5); d, i = s.T.query(np.stack([l + w, y + w * .7], -1) * s.K, k=2, workers=-1); e = y / 8.5 + 2.2 * fbm(l / 60, y / 60, s.sem + 2, 2); return d[..., 1] - d[..., 0], i[..., 0], e
    def sale(s, l, y):
        g, i, e = s.parte(l, y); return 5.2 * s.h[i] + 3.0 * (e % 1) ** 1.6 + 5 * (fbm(l / 46, y / 46, s.sem + 3, 3) - .5) * 2 - 1.1 * np.exp(-(g / .6) ** 2)
    def color(s, l, y):
        g, i, e = s.parte(l, y); q = lambda k, o: np.stack([mc(s.t[..., c], [((y / k + o) * 256) % 256, ((l / k + o * .7) * 256) % 256], order=1, mode="grid-wrap") for c in range(3)], -1)
        a, b = q(11., 0.), q(3.7, .37); c = a * .65 + b * .45; f = e % 1; som = s.b[i] * (.45 + .75 * f ** .7) * (1 - .60 * np.exp(-(g / .24) ** 2) * np.clip((fbm(l / 14, y / 14, s.sem + 7, 3) - .42) * 5, 0, 1)) * (1 - .55 * np.clip((fbm(l / 3.2, y / 9, s.sem + 8, 5) - .60) * 8, 0, 1)) * (.7 + .6 * fbm(l / 2.6, y / 1.7, s.sem + 5, 4)); veta = np.exp(-((e * 3.1 % 1) - .5) ** 2 / .01) * .16
        c = c.mean(-1, keepdims=True) * .55 + c * .45; return c * (som + veta)[..., None] * np.array((1.22, 1.03, .84))
def nubes(W, H, sem, x=5., y=9.): X, Y = np.meshgrid(np.linspace(0, x, W), np.linspace(0, y, H)); return fbm(X, Y, sem, 6, .6)
def pared_vieja():
    j, B = leer(f"{A}/set/barco.glb"); W, O = [], []
    for z in j["meshes"]:
        for q in z["primitives"]:
            k = j["accessors"][q["attributes"]["POSITION"]]; b = j["bufferViews"][k["bufferView"]]; P = np.frombuffer(B, np.float32, k["count"] * 3, b.get("byteOffset", 0) + k.get("byteOffset", 0)).reshape(-1, 3); (W if "cueva" in z.get("name", "") else O).append(P)
    return np.concatenate(W), np.concatenate(O)
def hace_cueva():
    s, v = nuevo(); W, O = pared_vieja(); wa = np.degrees(np.arctan2(W[:, 2] - 16, W[:, 0] - 13)) % 360; wr = np.hypot(W[:, 0] - 13, W[:, 2] - 16); T = cKDTree(np.stack([wa * 2.2, W[:, 1]], 1)); g0, g1 = BOCA[0] + BOCA[1] - 1, BOCA[0] + 360 - BOCA[1] + 1; Y0, Y1 = -26., 118.; RR = 112.; L = math.radians(g1 - g0) * RR; R = Roca(L, Y1 - Y0, Y0)
    n, m = 430, 100; l, y = np.meshgrid(np.linspace(0, L, n), np.linspace(Y0, Y1, m), indexing="ij"); fq = lambda y_, k: 9 * (fbm(y_ / 19, y_ * 0 + k, 77, 5, .6) - .35); g = g0 + (g1 - g0) * l / L; g = g - fq(y, 3) * np.clip(1 - l / 30, 0, 1) + fq(y, 11) * np.clip(1 - (L - l) / 30, 0, 1); d, i = T.query(np.stack([(g % 360) * 2.2, y], -1), k=4); viejo = wr[i].min(-1); orilla = np.clip(np.minimum(l, L - l) / 14, 0, 1); r = viejo - 2.5 - (R.sale(l, y) + 3) * (.25 + .75 * orilla); r = np.maximum(r, 84); G = np.radians(g)
    P = np.stack([13 + np.cos(G) * r, y, 16 + np.sin(G) * r], -1); uv = np.stack([l / L, 1 - (y - Y0) / (Y1 - Y0)], -1)
    W_, H_ = 8192, 1792; X, Y = np.meshgrid(np.linspace(0, L, W_), np.linspace(Y1, Y0, H_)); c = np.concatenate([R.color(x, q) for x, q in zip(np.array_split(X, 8), np.array_split(Y, 8))]); c *= (.62 + .38 * np.clip((Y + 24) / 10, 0, 1))[..., None]; c = np.clip(c * .92 / np.percentile(c, 97), 0, 1)
    rng = np.random.default_rng(12); glow = np.zeros((H_, W_), np.float32); teas = []
    for q in np.linspace(18, L - 18, 17): x, yy = q + rng.uniform(-7, 7), rng.uniform(3, 17); teas.append((x, yy)); glow += np.exp(-(((X - x) / 8.5) ** 2 + ((Y - yy - 2.5) / 9.5) ** 2)) * rng.uniform(.75, 1.1)
    luz = c * (glow[..., None] * np.array((1.0, .50, .20)) * .75 + np.array((.030, .040, .058))); mt = s.textura(Image.fromarray((c * 255).astype(np.uint8)), "roca_viva", .96); ml = s.textura(Image.fromarray((np.clip(luz, 0, 1) * 255).astype(np.uint8)), "roca_teas", .96); emisor(s, mt, otra=ml); facetas(s, P, uv, mt, "roca_viva", (13, 20, 16))
    fl = s.textura(Image.new("RGB", (8, 8), (255, 176, 84)), "flama_tea", .9); emisor(s, fl, (1, 1, 1)); pal = s.textura(Image.new("RGB", (8, 8), (58, 38, 24)), "palo_tea", .9)
    for x, yy in teas:
        a = math.radians(g0 + (g1 - g0) * x / L); i, k = min(n - 1, int(x / L * (n - 1))), int((yy - Y0) / (Y1 - Y0) * (m - 1)); rr = r[max(0, i - 1):i + 2, max(0, k - 1):k + 2].min() - 1.; p = np.array([13 + math.cos(a) * rr, yy, 16 + math.sin(a) * rr]); bola(s, p + [0, .5, 0], (.32, .62, .32), fl, "flama_tea"); bola(s, p - [0, .9, 0], (.13, 1.1, .13), pal, "palo_tea")
    # el dintel: la misma roca cierra la boca por arriba, con el arco mellado
    n2, m2 = 90, 46; a = np.linspace(BOCA[0] - BOCA[1] - 7, BOCA[0] + BOCA[1] + 7, n2); f = (a - BOCA[0]) / (BOCA[1] + 7); arco = 15 + 27 * np.sqrt(np.clip(1 - f ** 2, 0, 1)) + 11 * (fbm(a / 5, a * 0, 78, 5, .6) - .5) * 2; Yd = arco[:, None] + (118 - arco[:, None]) * np.linspace(0, 1, m2)[None] ** 1.3; ld = (a[:, None] - a[0]) * math.pi / 180 * RR + 210 + 0 * Yd; rd = 122 - 14 * ((Yd - 15) / 100) - R.sale(ld, Yd); rd[:, 0] += 7; Ga = np.radians(a)[:, None]
    facetas(s, np.stack([13 + np.cos(Ga) * rd, Yd, 16 + np.sin(Ga) * rd], -1), np.stack([ld / L, 1 - (Yd - Y0) / (Y1 - Y0)], -1), mt, "dintel_vivo", (13, 10, 16)); mo = len(s.J["materials"]); s.J["materials"].append(json.loads(json.dumps(s.J["materials"][mt]))); s.J["materials"][mo].update(name="penasco"); s.J["materials"][mo]["pbrMetallicRoughness"]["baseColorFactor"] = [.55, .52, .5, 1]; s.J["materials"][mo]["emissiveFactor"] = [.35, .35, .35]
    # peñascos que salen del agua, donde no hay barco ni muelle
    To = cKDTree(O[O[:, 1] > -22][:, [0, 2]]); k = 0
    for _ in range(900):
        a, q = rng.uniform(0, 2 * math.pi), rng.uniform(56, 108); x, z, ra = 13 + math.cos(a) * q, 16 + math.sin(a) * q, rng.uniform(4, 9); en = abs((math.degrees(a) - BOCA[0] + 180) % 360 - 180) < 19
        if en or To.query([x, z])[0] < ra + 4: continue
        penasco(s, x, z, ra, -25, rng.uniform(2, 17) if q > 74 else rng.uniform(-6, 7), mo, rng); k += 1
        if k > 30: break
    for lado in (-1, 1):      # el borde de la boca: farallones a los dos lados, por fuera
        for q, dg, ra, h in ((139, 17.5, 9, 20), (150, 14, 6.5, 9), (128, 22, 8, 26), (166, 18.5, 9, 13)): a = math.radians(BOCA[0] + lado * dg); penasco(s, 13 + math.cos(a) * q, 16 + math.sin(a) * q, ra, -25, h, mo, rng)
    print("teas", len(teas), "peñascos", k); v.cierra(); s.guarda(A + "/set/fondo_cueva.glb")
def bola(s, c, r, mat, nombre):
    a, b = np.meshgrid(np.linspace(0, 2 * np.pi, 9), np.linspace(0, np.pi, 6), indexing="ij"); P = np.stack([np.cos(a) * np.sin(b) * r[0], np.cos(b) * r[1], np.sin(a) * np.sin(b) * r[2]], -1) + np.array(c); malla_reja(s, P, np.stack([a, b], -1), mat, nombre, al_reves(P, c, True))
def penasco(s, x, z, ra, y0, y1, mat, rng):
    n, m = 19, 11; a, t = np.meshgrid(np.linspace(0, 2 * np.pi, n), np.linspace(0, 1, m), indexing="ij"); f = rng.uniform(0, 6.28, 4); k = 1 + .22 * np.sin(2 * a + f[0]) + .14 * np.sin(3 * a + f[1] + t * 4) + .10 * np.sin(5 * a + f[2]); q = ra * k * (1 - t ** 3 * .62) * (1 + .13 * np.sin(t * 17 + f[3])); j = rng.normal(0, .05 * ra, (n, m)); j[-1] = j[0]; q = q + j
    P = np.stack([x + np.cos(a) * q, y0 + (y1 - y0) * t + (.18 * (y1 - y0) * np.sin(a * 2 + f[0]) * t ** 3), z + np.sin(a) * q], -1); u0, v0 = rng.uniform(.05, .85), rng.uniform(.45, .6); facetas(s, P, np.stack([u0 + a / 6.28 * ra * 5 / 640, v0 + .16 * (1 - t)], -1), mat, "penasco", (x, (y0 + y1) / 2, z), True)
def hace_boca():
    """mar abierto por la boca de la cueva, de día y de noche: nubes, sol o luna bajos, costa lejana y farallones"""
    for dia in (1, 0):
        s, v = nuevo(); W, H = 3072, 1024; y = np.linspace(150, -60, H)[:, None] * np.ones((1, W)); x = np.linspace(-150, 150, W)[None] * np.ones((H, 1)); hz = 5.0; e = np.clip((y - hz) / 90, 0, 1)
        C = lambda q: np.array(q, np.float32) / 255; al, ba = (C((112, 158, 205)), C((250, 222, 176))) if dia else (C((9, 15, 34)), C((38, 54, 86))); c = ba + (al - ba) * (e ** .55)[..., None]; sx = -22.
        nu = np.clip((nubes(W, H, 31, 7, 11) - .50) * 5, 0, 1) * np.clip((y - hz - 3) / 14, 0, 1); c = c * (1 - .85 * nu[..., None]) + (C((255, 246, 230)) if dia else C((52, 64, 92))) * (.80 + .2 * nubes(W, H, 32, 16, 20))[..., None] * .85 * nu[..., None]; d = np.hypot(x - sx, (y - hz - 13)); c += (np.exp(-(d / 26) ** 2) * (.38 if dia else .20))[..., None] * C((255, 214, 150) if dia else (150, 180, 230)); 
        if not dia: c = np.where((d < 3.1)[..., None], C((226, 234, 250)), c)
        for k, (h0, a, q, sem) in enumerate(((9, 9, .30, 41), (4, 13, .52, 42))):      # costa lejana, dos planos
            lo = hz + np.clip(h0 * (np.abs(x[0] + 30 * k) / 80) ** .8 + a * (fbm(x[0] / 34, x[0] * 0, sem, 6, .5) - .42), 0, 60); m = (y > hz - .4) & (y < lo[None]); r_ = (C((96, 116, 134)) if dia else C((17, 25, 42))) * (.75 + .5 * fbm(x / 7, y / 4, sem + 9, 4))[..., None]; c = np.where(m[..., None], r_ * q + ba * .8 * (1 - q), c)
        mar = y < hz; pr = 300. / np.clip(hz - y + 1.2, .5, 90); o = fbm(x * pr / 170 + 9, pr / 5.2, 51, 5, .6); re = np.exp(-((x - sx) / (9 + (hz - y) * .5)) ** 2); q = (C((62, 112, 136)) if dia else C((12, 22, 40))) * (.6 + .8 * o)[..., None] + ba * .35 * np.exp(-(hz - y) / 9)[..., None] + (np.clip(o - .52, 0, 1) * 6 * re)[..., None] * (C((255, 226, 170)) if dia else C((150, 175, 220))) * (.9 if dia else .5); c = np.where(mar[..., None], q, c)
        oc = np.clip((hz - 5 - y) / 16, 0, 1)[..., None]; c = np.where(mar[..., None], c * (1 - .78 * oc) + (C((22, 44, 50)) if dia else C((7, 12, 20))) * .78 * oc, c)      # hacia abajo el mar se va al tono del agua de la cueva: sin corte turquesa / oscuro
        s_ = lambda q: np.clip(q, 0, 1) ** 2 * (3 - 2 * np.clip(q, 0, 1)); pie = hz - 4.2
        for px, an, al_, f in ((-52, 9, 27, 3), (-39, 5, 13, 7), (34, 7, 21, 5), (49, 11, 33, 9), (12, 3.2, 7, 11)):      # farallones: orilla suave, bruma al pie, reflejo quebrado y espuma rota (27-dic: parecían recortes de papel)
            anc = lambda t, w: an * (1.15 - .75 * np.clip(t, 0, 1) ** 1.6) * (1 + .5 * (fbm(w / 5, w * 0 + f, 60 + f, 4) - .5)); t = (y - pie) / al_; bd = 2.5 * (fbm(y / 6, y * 0, 70 + f, 3) - .5); b = anc(t, y); cima = .93 + .14 * fbm(x / 2.5, x * 0, 80 + f, 3)
            m = s_((b - abs(x - px + bd)) / .9 + .5) * s_((cima - t) * al_ / 1.1 + .5) * (t > 0); lu = np.clip((sx - px) * (x - px) / an / 40, -.4, .8); r_ = (C((104, 96, 90)) if dia else C((15, 19, 29))) * (.42 + .60 * fbm(x / 2.2, y / 1.6, 90 + f, 5) + .30 * fbm(x / .8, y / .6, 95 + f, 3) + .55 * lu)[..., None]; br = (.22 + .55 * np.exp(-np.clip(t, 0, 9) * al_ / 4.5))[..., None]; r_ = r_ * (1 - br) + ba * (.86 if dia else .55) * br; c = c * (1 - m[..., None]) + r_ * m[..., None]
            y2 = pie + (pie - y) * 1.7; t2 = (y2 - pie) / al_; on = 2.6 * (fbm(x / 9, y * 1.9, 120 + f, 3) - .5) * (1 + (pie - y) * .35); re = s_((anc(t2, y2) - abs(x - px + on)) / 2.2 + .3) * (y < pie) * (t2 < .9) * np.exp(-(pie - y) / 7) * .62; c = c * (1 - re[..., None]) + (C((58, 66, 70)) if dia else C((8, 11, 19))) * re[..., None]
            esp = s_((b + 2.2 - abs(x - px)) / 2.4) * np.exp(-((y - pie + .25 + .5 * (fbm(x / 3, x * 0, 99 + f, 3) - .5)) / .34) ** 2) * s_((fbm(x / 1.7, y / .7, 130 + f, 4) - .42) * 5) * (.55 if dia else .22); c = c * (1 - esp[..., None]) + ba * esp[..., None]
        i = v._mat(Image.fromarray((np.clip(c, 0, 1) * 255).astype(np.uint8)), "cielo_boca"); emisor(s, i, sin_luz=True); g = np.radians(BOCA[0]); R_ = 214; q = np.array([-np.sin(g), np.cos(g)]); o = np.array([13 + np.cos(g) * R_, 16 + np.sin(g) * R_])
        P = [[o[0] + q[0] * u * 150, yy, o[1] + q[1] * u * 150] for u in (-1, 1) for yy in (-60, 150)]; s.malla(P, [[-np.cos(g), 0, -np.sin(g)]] * 4, [[0, 1], [0, 0], [1, 1], [1, 0]], [[0, 2, 1], [1, 2, 3]], i, "cielo_boca"); s.guarda(f"{A}/set/fondo_boca_{'dia' if dia else 'noche'}.glb"); Image.fromarray((np.clip(c, 0, 1) * 255).astype(np.uint8)).resize((1536, 512)).save(f"{A}/previews/_boca_{dia}.jpg")
# ───────────────────────── Poniente a lo lejos
def anillo(s, R, y0, alto, hondo, col, neb, kn, sol, sem, nombre, n=560, m=26, ang=(0, 360), pico=1.25):
    """una sierra en redondo con su luz y su neblina pintadas (no depende del sol del motor). alto(g°) → altura de la cresta; regresa la función del suelo de la cresta"""
    g = np.radians(np.linspace(*ang, n)); t = np.linspace(0, 1, m); G, T_ = np.meshgrid(g, t, indexing="ij"); per = R * 2 * np.pi / 64; l = G * R; h = alto(np.degrees(g)); gu = fbm(l / 26, T_ * 1.3, sem, 5); r = R + hondo * T_ - 9 * (gu - .5) * (1 - .4 * T_) * hondo / 26; y = y0 + (h[:, None] - y0) * T_ ** (1 / pico); P = np.stack([np.cos(G) * r, y, np.sin(G) * r], -1); P[-1] = P[0] if ang[1] - ang[0] >= 360 else P[-1]
    W, H = 8192, 512; gg = np.linspace(0, 1, W); tt = np.linspace(1, 0, H); X, Y = np.meshgrid(gg * (g[-1] - g[0]) + g[0], tt); hh = np.interp(X[0], g, h); lx = X * R; yy = (hh[None] - y0) * Y ** (1 / pico); gu = fbm(lx / 26, Y * 1.3, sem, 5) + .30 * fbm(lx / 5, (yy - y0) / 5, sem + 1, 5); rr = -gu * 9 * hondo / 26; dl = np.gradient(rr, axis=1) / (R * (g[-1] - g[0]) / W); dy = np.gradient(rr, axis=0) / (-(hh[None] - y0) / H)
    # normal hacia el centro: (−radial) con pendientes a lo largo y a lo alto
    N = np.stack([-dl, .75 + dy * .5, np.ones_like(dl)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); sx, sy, sz = np.array(sol, float) / np.linalg.norm(sol); al_, ra_ = -np.sin(X) * sx + np.cos(X) * sz, -(np.cos(X) * sx + np.sin(X) * sz); luz = np.clip(N[..., 0] * al_ + N[..., 1] * sy + N[..., 2] * ra_, 0, 1)
    ro, pa = np.array(col[0], np.float32) / 255, np.array(col[1], np.float32) / 255; f = fbm(lx / 9, yy / 5, sem + 2, 6); mz = np.clip((f + .35 * (1 - Y) - .55) * 4, 0, 1)[..., None]; c = (ro * (1 - mz) + pa * mz) * (.55 + .8 * fbm(lx / 1.7, yy / 1.1, sem + 3, 5))[..., None] * (.42 + .85 * luz)[..., None]; ne = np.array(neb, np.float32) / 255; k = np.clip(kn + (1 - kn) * .75 * (1 - Y) ** 1.6, 0, 1)[..., None]; c = c * (1 - k) + ne * k
    i = s.textura(Image.fromarray((np.clip(c, 0, 1) * 255).astype(np.uint8)), nombre, 1.); emisor(s, i, sin_luz=True); malla_reja(s, P, np.stack([(G - g[0]) / (g[-1] - g[0]), 1 - T_], -1), i, nombre, al_reves(P, (0, 5, 0))); return lambda a, q=1.: (R + hondo * q, float(y0 + (np.interp(np.radians(a) % (2 * np.pi), g, h) - y0) * q ** (1 / pico)))
def cresta(base, amp, sem, picos=()):
    def f(a):
        x = np.asarray(a) % 360; u = np.where(x < 180, x, 360 - x) / 7.0; o = base + amp * (fbm(u, u * 0, sem, 5, .55) * 2 - .9)
        for c, w, h in picos: o = o + h * np.exp(-(((x - c + 180) % 360 - 180) / w) ** 2)
        return o
    return f
T_ = "world/azeroth/westfall/passivedoodads/trees/westfalltree0%d.glb"; FIN, MOL = "exp/crudo/westfall_human_farm.glb", None
def puebla(s, v, suelo, lista, rng, q=.93):
    for a, que, e in lista:
        r, y = suelo(a, q); x, z = math.cos(math.radians(a)) * r, math.sin(math.radians(a)) * r; g = A + "/" + que if que.startswith("exp") else que
        if os.path.isabs(g) and os.path.exists(g) or v.ruta(g): v.pon(g, x, y - .7, z, float(rng.uniform(0, 360)), e, apoya=True)
        else: print("no hay", g)
LOS = lambda n, alt: next(f for f in (f"{A}/exp/crudo/tile/{n}.png", f"{WX}/tileset/elwynn/{alt}.png") if os.path.exists(f))      # losetas propias de Páramos (lote 6); mientras no estén, las de Elwynn
def hace_colina():
    from sierra import montes
    s, v = nuevo(); rng = np.random.default_rng(6); lo = montes(s, "sierra_colina", cresta(44, 17, 21, ((95, 26, 14), (200, 22, 18), (318, 30, 12))), LOS("rock", "elwynnrockgranite"), LOS("grass", "elwynngrassbase"), (-.62, .7, -.5), (196, 200, 196), (.06, .56), radio=(126, 158, 244, 272), tr=(.46, .41, .36), tp=(.45, .40, .31), sem=5)
    cen = np.cumsum(rng.uniform(9, 31, 40)); cen = cen[cen < 352]      # en manchones y a distintas distancias, no en fila
    for j, q in enumerate((.42, .30, .22)): puebla(s, v, lo, [(c + rng.normal(0, 2.3), T_ % rng.integers(1, 5), rng.uniform(.75, 1.4)) for i, c in enumerate(cen) if i % 3 == j for _ in range(rng.integers(1, 6))], rng, q)
    puebla(s, v, lo, [(a, FIN, 1.) for a in (38, 171, 244, 330)], rng, .3); v.cierra(); s.guarda(A + "/set/fondo_colina.glb")
def riscos(s, n, tinte, desde=40, umbral=.84, tam=15.):
    """las laderas empinadas del terreno lejano llevan la foto del mapa estirada (se ven derretidas): encima va roca del juego proyectada por el lado que da"""
    import insp_glb; P, I = next(q[4] for q in insp_glb.cajas(A + f"/set/{n}.glb") if q[0] == "suelo_lejos"); T = P[I].astype(float); N = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; N *= np.sign(N[:, 1:2]) + (N[:, 1:2] == 0)
    k = (N[:, 1] < umbral) & (np.hypot(T[..., 0], T[..., 2]).min(1) > desde); T, N = T[k], N[k]; Tn = T + N[:, None] * .35; ej = np.abs(N[:, 0]) > np.abs(N[:, 2]); u = np.where(ej[:, None], T[..., 2], T[..., 0]) / tam; w = -T[..., 1] / tam; U = np.stack([u, w], -1); im = np.asarray(Image.open(LOS("rock", "elwynnrockgranite")).convert("RGB"), np.float32) / 255; im = im / im.mean((0, 1)); m = s.textura(Image.fromarray((np.clip(im * np.array(tinte), 0, 1) * 255).astype(np.uint8)), "risco", .97)
    s.malla(Tn.reshape(-1, 3), np.repeat(N, 3, 0), U.reshape(-1, 2), np.arange(len(T) * 3).reshape(-1, 3), m, "riscos"); print(len(T), "caras de risco")
def hace_arroyo():
    from sierra import montes
    s, v = nuevo(); montes(s, "sierra_arroyo", cresta(66, 24, 24, ((0, 30, 20), (120, 26, 22), (230, 26, 16))), LOS("rock", "elwynnrockgranite"), LOS("grass", "elwynngrassbase"), (-.8, .28, .5), (214, 138, 98), (.16, .66), radio=(150, 190, 262, 290), lomas=(8., 34.), tr=(.44, .35, .31), tp=(.52, .41, .34), sem=7); riscos(s, "arroyo", (.40, .31, .24)); v.cierra(); s.guarda(A + "/set/fondo_arroyo.glb")
def hace_finca():
    """sierra de noche para el camino y la cocina: la misma tierra de la colina, azul y con la luna de lado; la bruma del pie cierra el horizonte"""
    from sierra import montes
    s, v = nuevo(); rng = np.random.default_rng(12); lo = montes(s, "sierra_finca", cresta(46, 18, 31, ((60, 24, 16), (185, 26, 18), (300, 28, 14))), LOS("rock", "elwynnrockgranite"), LOS("grass", "elwynngrassbase"), (-.5, .72, .48), (58, 74, 112), (.16, .72), radio=(146, 178, 252, 280), tr=(.15, .19, .30), tp=(.16, .20, .30), sem=12)
    cen = np.cumsum(rng.uniform(10, 30, 40)); cen = cen[cen < 352]; puebla(s, v, lo, [(c + rng.normal(0, 2.3), T_ % rng.integers(1, 5), rng.uniform(.75, 1.4)) for c in cen for _ in range(rng.integers(1, 5))], rng, .3); v.cierra(); s.guarda(A + "/set/fondo_finca.glb")
def hace_torre():
    from sierra import montes
    s, v = nuevo(); rng = np.random.default_rng(8); lo = montes(s, "sierra_torre", cresta(27, 11, 26, ((0, 22, 11), (150, 30, 10), (265, 26, 9))), LOS("rock", "elwynnrockgranite"), LOS("grass", "elwynngrassbase"), (.62, .55, 0.2), (206, 204, 192), (.10, .60), radio=(68, 94, 122, 140), lomas=(4., 20.), hondo=-10., esc=46., tr=(.52, .46, .39), tp=(.56, .52, .46), sem=9)
    puebla(s, v, lo, [(a, T_ % (1 + i % 4), rng.uniform(.8, 1.1)) for i, a in enumerate(np.arange(60, 300, 15))], rng, .3); ce = lambda a, q: (97, 1.5); puebla(s, v, ce, [(-7, FIN, .8), (13, T_ % 1, 1.2), (3, T_ % 3, 1.1), (-15, T_ % 2, 1.2)], rng); v.cierra(); s.guarda(A + "/set/fondo_torre.glb")
def hace_bodega():
    """lo que se ve por la escotilla: el ENTREPUENTE (27-dic, Tlacuache: la bóveda de la cueva a lo lejos se leía como un gris liso con un triángulo): techo de tablas con sus baos, costados del casco, mamparo del fondo con cajas, y un farol encendido"""
    from sets2 import TB, viga, tx, farol, H
    s, v = nuevo(); YT = TB + 3.05; F = np.array((-4.0, YT - .95, 11.0)); palo = s.textura(tx("deadminecarvedlog", c=(.50, .38, .27)), "palo_alto")
    def tabla(nom, im, P0, du, dv, u, w, uv, piso=.38):      # paño plano con la luz del farol ya pintada: brilla solo, no depende de cuántas luces deje el motor
        P0, du, dv = map(lambda q: np.array(q, float), (P0, du, dv)); W, Hh = 1024, 1024; a = np.asarray(im.convert("RGB"), np.float32) / 255; X, Y = np.meshgrid(np.linspace(0, 1, W), np.linspace(0, 1, Hh)); c = a[((Y * w / uv) % 1 * (a.shape[0] - 1)).astype(int), ((X * u / uv) % 1 * (a.shape[1] - 1)).astype(int)]
        q = P0 + du * X[..., None] * u + dv * Y[..., None] * w; r = np.linalg.norm(q - F, axis=-1); luz = piso * np.array((.62, .66, .80)) + (1 / (1 + (r / 1.9) ** 2))[..., None] * np.array((1.75, 1.4, .95)); i = s.textura(Image.fromarray((c * 255).astype(np.uint8)), nom, .95); l = s.textura(Image.fromarray((np.clip(c * luz, 0, 1) * 255).astype(np.uint8)), nom + "_luz", .95); emisor(s, i, otra=l, sin_luz=True)
        g = np.stack(np.meshgrid(np.linspace(0, 1, 5), np.linspace(0, 1, 5), indexing="ij"), -1); al = P0 + du * g[..., :1] * u + dv * g[..., 1:] * w; facetas(s, al, g, i, nom, (-3, TB + 1, 6))
    piso_, casco = tx("bridgefloor_01", c=(1.15, 1.02, .90)), tx("tiledrustyplate", c=(1.05, .98, .92))
    tabla("techo_alto", piso_, (-7, YT, -4), (1, 0, 0), (0, 0, 1), 14, 22, 3.); [tabla(f"costado_alto{k}", casco, (x, TB - .1, -4), (0, 0, 1), (0, 1, 0), 22, 3.2, 3.2) for k, x in enumerate((-5.4, 4.6))]; tabla("mamparo_alto", tx("dreadnaughtdeck", c=(.95, .84, .74)), (-7, TB - .1, 13.2), (1, 0, 0), (0, 1, 0), 14, 3.2, 3.2); tabla("mamparo_popa", casco, (-7, TB - .1, -3.9), (1, 0, 0), (0, 1, 0), 14, 3.2, 3.2)
    for z in np.arange(-2.6, 13, 1.75): viga(s, (-5.4, YT - .16, z), (4.6, YT - .16, z), .26, .30, palo, nombre="bao_alto")
    viga(s, (-2.6, TB - .3, 12.6), (-2.6, YT + .1, 12.6), .55, .55, palo, nombre="mastil", arriba=(1, 0, 0)); v.pon(farol(), *F, 0, .8)
    [viga(s, (a, TB + .9, b), (c_, TB + .9, d_), .09, .09, palo, nombre="barandal") for a, b, c_, d_ in ((-4.75, 3.2, -4.75, 9.8), (-1.65, 3.2, -1.65, 9.8), (-4.75, 9.8, -1.65, 9.8))]; [viga(s, (a, TB, b), (a, TB + .95, b), .10, .10, palo, nombre="poste", arriba=(1, 0, 0)) for a in (-4.75, -1.65) for b in (3.2, 6.5, 9.8)]
    for g, x, z, a, e in (("crates/replacecrate01.glb", -4.6, 11.6, 8, 1.1), ("crates/stormwindcrate01.glb", -.6, 11.9, 70, 1.1), ("crates/replacecrate02.glb", -.9, 1.7, 20, 1.)): v.pon(H + g, x, TB, z, a, e)
    s.malla([[0, -4, 0], [.01, -4, 0], [0, -4, .01]], [[0, 1, 0]] * 3, [[0, 0]] * 3, [[0, 2, 1]], palo, "ancla")      # el motor esconde lo que queda en el 2 % de abajo de la caja: sin esto borraba el PISO
    v.cierra(); s.guarda(A + "/set/fondo_bodega.glb")
if __name__ == "__main__":
    for q in sys.argv[1:]: globals()["hace_" + q]()
    __import__("os").system(f'python "{A}/retoca_glb.py" vidrio puntos')      # v.pon apaga el vidrio de los faroles
