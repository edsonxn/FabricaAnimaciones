# -*- coding: utf-8 -*-
"""Ajolote, 27-dic: la cala de las Minas con el terreno REAL del juego (mapa 36). CPU: python -X utf8 ajo_cala.py [dia] [noche] [barco]
set/ajo_cala_dia.glb · set/ajo_cala_noche.glb = paredes + techo + agua + mar y cielo de afuera + faroles (sustituyen a fondo_cueva Y a fondo_boca) · set/ajo_barco.glb = barco.glb sin la pared, el techo y el agua viejos.
La forma sale del terreno exportado (ajo_terreno.py) y el techo del propio edificio; la luz y la neblina verdeazul van pintadas (así se ve en el juego). Única licencia: la boca al mar, que en el juego no existe."""
import json, math, os, struct, sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates as mc, zoom
from scipy.spatial import cKDTree
import ajo_terreno as AT, sets1
from fondos import emisor
from sets1 import nuevo, WX, A
Image.MAX_IMAGE_PIXELS = None; CX, CZ, AGUA = 13., 16., -38.5; BOCA, ANCHO, CIMA = 62., 18.5, 60.; YT = 150.; lin = lambda c: (np.asarray(c, np.float32) / 255) ** 2.2
def fbm(x, y, sem=1, oct=5, k=.55):
    """el de fondos.py con grid-wrap: el "wrap" de scipy repite cada 63 y no cada 64, y dejaba un corte recto en cada vuelta (repisa a la altura 0 en toda la cueva)"""
    r = np.random.default_rng(sem); o = np.zeros(np.broadcast(x, y).shape, np.float32); a, s = 1., 0.
    for i in range(oct): T = r.random((64, 64)).astype(np.float32); f = 2 ** i; o += a * mc(T, [(np.asarray(y) * f) % 64, (np.asarray(x) * f) % 64], order=1, mode="grid-wrap"); s += a; a *= k
    return o / s
def alturas():
    """mapa de alturas (y) y color del juego en una rejilla de 1 yd: [-300, 300)²"""
    f = A + "/previews/_ajo/cala_grid.npz"
    if os.path.exists(f): q = np.load(f); return q["H"], q["C"]
    from scipy.interpolate import LinearNDInterpolator
    V, Cl = [], []; ims = {c: np.asarray(Image.open(f"{AT.E}/tex_{c}.png").convert("RGB"), np.float32) for c in AT.CAS}
    for c, P, U in AT.terreno():
        P, U = P.reshape(-1, 3), U.reshape(-1, 2); V.append(P); im = ims[c]; h, w = im.shape[:2]; Cl.append(np.stack([mc(im[..., k], [np.clip((1 - U[:, 1]) * h, 0, h - 1), np.clip(U[:, 0] * w, 0, w - 1)], order=1) for k in range(3)], 1))
    V, Cl = np.concatenate(V), np.concatenate(Cl); k = (abs(V[:, 0]) < 330) & (abs(V[:, 2]) < 330); V, Cl = V[k], Cl[k]; _, i = np.unique(V[:, [0, 2]].round(1), axis=0, return_index=True); g = np.arange(-300, 300, 1.); X, Z = np.meshgrid(g, g, indexing="ij"); I = LinearNDInterpolator(V[i][:, [0, 2]], np.concatenate([V[i][:, 1:2], Cl[i]], 1)); R = np.nan_to_num(I(X, Z), nan=0).astype(np.float32)
    # el color a tamaño real del PNG (0.26 yd): otra rejilla fina, por la UV de cada casilla
    np.savez_compressed(f, H=R[..., 0], C=R[..., 1:]); return R[..., 0], R[..., 1:]
def tesela(n): im = Image.open(f"{WX}/tileset/{n}.png").convert("RGB").resize((512, 512), Image.LANCZOS); a = np.asarray(im, np.float32) / 255; return a / a.mean((0, 1))
RA, RB = tesela("hyjal/hyjalrocka"), tesela("elwynn/elwynnrockbase")
def pinta_t(T, a, b, esc):
    """tesela sin costura en (a, b) yardas"""
    return np.stack([mc(T[..., k], [(b / esc * 512) % 512, (a / esc * 512) % 512], order=1, mode="grid-wrap") for k in range(T.shape[2])], -1)
def caja(T, P, N, esc):
    """proyección por tres lados según la normal"""
    w = abs(N) ** 4; w = w / (w.sum(-1, keepdims=True) + 1e-9); return pinta_t(T, P[..., 2], -P[..., 1], esc) * w[..., :1] + pinta_t(T, P[..., 0], P[..., 2], esc) * w[..., 1:2] + pinta_t(T, P[..., 0], -P[..., 1], esc) * w[..., 2:]
class Bloques:
    """peñas partidas por grietas (celdas en 3D): relieve de la malla y grieta de la textura salen del mismo sitio"""
    def __init__(s, celda, sem, alto=1.35, reg=None):      # alto = cuánto se estira la peña hacia arriba
        s.c, s.k = celda, np.array([1, 1 / alto, 1]); r = np.random.default_rng(sem); g = [np.arange(a, b, celda) for a, b in (reg or ((-340, 341), (-60, 240), (-340, 341)))]; Q = np.stack(np.meshgrid(*g, indexing="ij"), -1).reshape(-1, 3).astype(np.float32); d = np.hypot(Q[:, 0] - CX, Q[:, 2] - CZ); Q = Q[(d > 40) & (d < 330)]
        s.t = cKDTree(Q + r.uniform(-.48, .48, Q.shape) * celda); s.v = r.uniform(0, 1, len(Q)).astype(np.float32); n = r.normal(size=Q.shape); s.n = (n / np.linalg.norm(n, axis=1, keepdims=True)).astype(np.float32); s.sem = sem
    def __call__(s, P):
        """→ filo (0 en la grieta, 1 en la panza), azar de la peña, su inclinación"""
        q = P.reshape(-1, 3); w = np.stack([fbm(q[:, (i + 1) % 3] / s.c * 1.9 + i * 7, q[:, i] / s.c * 1.9 + q[:, (i + 2) % 3] / s.c * .7, s.sem + i, 3, .5) for i in range(3)], 1) - .5; d, i = s.t.query((q + w * s.c * .55) * s.k, k=2, workers=-1); return ((d[:, 1] - d[:, 0]) / s.c).reshape(P.shape[:-1]).astype(np.float32), s.v[i[:, 0]].reshape(P.shape[:-1]), s.n[i[:, 0]].reshape(P.shape)
GRANDES, CHICAS, MENUDAS = Bloques(38., 5, 1.9), Bloques(12., 6, 1.5), Bloques(4.2, 9, 1.3, ((112, 180), (-60, 14), (-72, 34))); RAP = 2 if os.environ.get('RAP') else 1; suave = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def normales(P):
    a = np.gradient(P, axis=0); b = np.gradient(P, axis=1); N = np.cross(a, b); l = np.linalg.norm(N, axis=-1, keepdims=True); N = np.where(l > 1e-3, N / (l + 1e-9), 0); N = np.where(l > 1e-3, N, gaussian_filter(N, (6, 2, 0), mode='nearest')); N /= np.linalg.norm(N, axis=-1, keepdims=True) + 1e-9; d = np.array([CX, 40, CZ]) - P; return N * (-1 if (N * d).sum() < 0 else 1)
class Luz:
    def __init__(s, dia, faroles, K=None):      # K: (fuerza, alcance) de cada farol
        g = math.radians(BOCA); s.dia, s.F, s.K = dia, faroles, K or [(1.5, 5.5)] * len(faroles); s.b = np.array([CX + math.cos(g) * 205, 22., CZ + math.sin(g) * 205])
        if dia: s.boca, s.aire, s.neb, s.far, s.fuerza = np.array((1.55, 1.28, .92)), np.array((.112, .104, .092)), lin((66, 74, 70)), np.array((1., .52, .16)), 1.0
        else: s.boca, s.aire, s.neb, s.far, s.fuerza = np.array((.17, .26, .42)), np.array((.022, .029, .038)), lin((17, 28, 36)), np.array((.62, .30, .09)), 1.0
    def __call__(s, P, N, alb, hueco):
        d = s.b - P; q = np.linalg.norm(d, axis=-1, keepdims=True); l = np.clip((N * d / q).sum(-1, keepdims=True) * 1.05 + .02, 0, 1) / (1 + (q / 125) ** 2) * (.22 + .78 * np.clip((q - 25) / 90, 0, 1)); arr = (.45 + .55 * np.clip(N[..., 1:2] * 1.3, -1, 1)) * (.35 + .65 * np.exp(-np.clip(P[..., 1:2] - AGUA, 0, 999) / 75)); L = l * s.boca + arr * s.aire
        for f, (k0, k1) in zip(s.F, s.K): e = f - P; r = np.linalg.norm(e, axis=-1, keepdims=True); L = L + s.far * k0 * np.clip((N * e / (r + .1)).sum(-1, keepdims=True) * .7 + .3, 0, 1) / (1 + (r / k1) ** 2) * np.exp(-(r / 24) ** 2)
        c = alb * L * hueco; dist = np.hypot(P[..., 0] - CX, P[..., 2] - CZ)[..., None]; bajo = np.exp(-np.clip(P[..., 1:2] - AGUA, 0, 999) / 34); t = 1 - np.exp(-np.clip(dist - 50, 0, 999) / 430 * (.35 + 1.0 * bajo)); hacia = np.clip((d / q * -1 * np.array([-math.cos(math.radians(BOCA)), 0, -math.sin(math.radians(BOCA))])).sum(-1, keepdims=True), 0, 1)
        return c * (1 - t) + s.neb * t * (.55 + .55 * bajo) * (1 + .5 * hacia if s.dia else 1)
def menudo(p):
    """cuánta piedra menuda lleva un punto: toda junto al arco y nada a 34 yd; de golpe se veía como un parche desde la cubierta"""
    e = np.sqrt(((p[..., 2] + 19) / 1.15) ** 2 + ((p[..., 1] + 28) / .85) ** 2) + 7 * (fbm(p[..., 2] / 13, p[..., 1] / 13, 97, 3, .5) - .5); return 1 - suave(e, 13, 34)
def srgb(c): return (np.clip(c, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8)
def sube(P, W, H):
    """rejilla (n, m, 3) → (H, W, 3) texeles, n = a lo largo (W), m = alto (H, la fila 0 es la última m)"""
    n, m = P.shape[:2]; u, v = np.meshgrid(np.linspace(0, n - 1, W), np.linspace(m - 1, 0, H)); return np.stack([mc(P[..., k], [u, v], order=1) for k in range(P.shape[2])], -1).astype(np.float32)
def pinta(p, no, oc, luz, alb0, gr=1., osc=1., fino=0.):
    """color ya iluminado de cada texel; fino = peñas menudas y poro para lo que se ve a menos de 15 yd"""
    man = suave(fbm(p[..., 0] / 19 + p[..., 1] / 23, p[..., 2] / 19 - p[..., 1] / 31, 21, 3, .5), .46, .60); (fg, vg, ng), (fc, vc, nc) = GRANDES(p), CHICAS(p); no = no + .34 * ng + .26 * nc * man[..., None]; no = no / (np.linalg.norm(no, axis=-1, keepdims=True) + 1e-9); a = caja(RA, p, no, 9.).mean(-1, keepdims=True); b = caja(RB, p + 5, no, 13.).mean(-1, keepdims=True); d = (.30 + .35 * a + .35 * b) * (.74 + .34 * vg + .24 * vc * man)[..., None]; tono = .8 + .4 * fbm(p[..., 0] / 37 + p[..., 1] / 50, p[..., 2] / 37 + p[..., 1] / 31, 12, 4)[..., None]
    agua = np.clip((p[..., 1:2] - AGUA) / 5, 0, 1); hue = ((.22 + .78 * suave(fg, .0, .07)) * (1 - man * .62 * (1 - suave(fc, .0, .09))))[..., None]
    if fino: fino = fino * menudo(p); fm, vm, _ = MENUDAS(p); a2 = caja(RA, p + 3, no, 3.6).mean(-1, keepdims=True); b2 = caja(RB, p + 1, no, 5.).mean(-1, keepdims=True); hue = hue * (1 - fino * .68 * (1 - suave(fm, 0, .11)))[..., None]; d = d * (1 + fino * (.55 * vm - .28))[..., None] * (1 + fino[..., None] * (.55 * a2 ** 1.6 + .55 * b2 ** 1.6 - 1.1))
    return srgb(luz(p, no, alb0 * d * tono * (.45 + .55 * agua), (1 - gr * (1 - hue)) * oc) * osc)
def hoja(s, P, W, H, luz, nombre, alb0, G, gr=1., quita=None, osc=1., fino=0., tapa=None):
    """hornea y agrega una rejilla: textura propia que brilla sola (la luz ya va pintada)"""
    N, NS, OC = G[..., :3], G[..., 3:6], G[..., 6:]; n, m = P.shape[:2]; im = []; Hs = np.array_split(np.arange(H), 16); PF, NF = [], []
    for q in Hs:
        u, v = np.meshgrid(np.linspace(0, n - 1, W), (m - 1) * (1 - q / (H - 1.))); f = lambda G: np.stack([mc(G[..., k], [u, v], order=1) for k in range(G.shape[2])], -1).astype(np.float32); p, no = f(P), f(NS); oc = np.clip(.62 + .75 * f(OC), .16, 1.3)
        im.append(pinta(p, no, oc, luz, alb0, gr, osc, fino))
    im = np.concatenate(im); mt = s.textura(Image.fromarray(im), nombre, .97); emisor(s, mt, sin_luz=True); s.J["materials"][mt]["pbrMetallicRoughness"]["baseColorFactor"] = [0, 0, 0, 1]
    a = (np.arange(n - 1)[:, None] * m + np.arange(m - 1)).ravel(); I = np.stack([a, a + 1, a + m, a + 1, a + m + 1, a + m], -1).reshape(-1, 3); V = P.reshape(-1, 3); nn = np.cross(V[I[:, 1]] - V[I[:, 0]], V[I[:, 2]] - V[I[:, 0]])
    if (nn * (np.array([CX, 40, CZ]) - V[I[:, 0]])).sum() < 0: I = I[:, ::-1]
    if tapa: i0, i1, k1 = tapa; ii = (I.min(1) // m); kk = I.min(1) % m; I = I[~((ii >= i0) & (ii < i1) & (kk < k1))]
    if quita: I = I[~quita(V[I])]
    uv = np.stack(np.meshgrid(np.linspace(0, 1, n), 1 - np.linspace(0, 1, m), indexing="ij"), -1); s.malla(V.astype(np.float32), N.reshape(-1, 3).astype(np.float32), uv.reshape(-1, 2).astype(np.float32), I.astype(np.uint32), mt, nombre); return Image.fromarray(im)
def panel(s, luz, P, G, ny):
    """la pared junto al arco, cuatro veces más fina: ahí la cámara de «canon» pasa a 10 yd y la rejilla general se veía lisa y borrosa"""
    n = len(P); m = P[:, 20]; k = np.where((m[:, 0] > 118) & (m[:, 2] > -58) & (m[:, 2] < 20))[0]; i0, i1 = k[0], k[-1]; k1 = int(np.searchsorted(P[(i0 + i1) // 2, :ny, 1], 6)); q = 4 // RAP; Z = P[i0:i1 + 1, :k1 + 1]; u, w = np.meshgrid(np.linspace(0, i1 - i0, (i1 - i0) * q + 1), np.linspace(0, k1, k1 * q + 1), indexing="ij"); F = np.stack([mc(Z[..., j], [u, w], order=1) for j in range(3)], -1)
    N = gaussian_filter(normales(F), (q, q, 0), mode="nearest"); N /= np.linalg.norm(N, axis=-1, keepdims=True) + 1e-9; bo = np.minimum(np.minimum(u, i1 - i0 - u) / 6, (k1 - w) / 6).clip(0, 1); f, v, _ = MENUDAS(F); F = F + N * (((suave(f, 0, .42) * (.5 + 1.0 * v) - .45) * 1.15 + 1.2 * (fbm(F[..., 2] / 3.1, F[..., 1] / 3.1, 87, 3, .5) - .5)) * suave(bo, 0, 1) * menudo(F))[..., None]
    Q = base(F); g = np.stack([mc(G[i0:i1 + 1, :k1 + 1, 6], [u, w], order=1)], -1); Q[..., 6:] = Q[..., 6:] * .5 + g * .7; hoja(s, F, 4096 // RAP, 3072 // RAP, luz, "ajo_roca_arco", ALB, Q, quita=hueco_arco, fino=1.); return i0, i1, k1
def tunel(s, luz):
    """la roca del juego que envuelve el arco (relleno_12 y _29): misma forma, partida en triángulos chicos, con la roca de la cueva; la suya venía estirada y gris"""
    T = np.concatenate([P[I.astype(int).reshape(-1, 3)] for n, P, I in _malla()[2] if n in ENVUELVE]).astype(np.float64)
    for _ in range(2): a, b, c = T[:, 0], T[:, 1], T[:, 2]; ab, bc, ca = (a + b) / 2, (b + c) / 2, (c + a) / 2; T = np.concatenate([np.stack(q, 1) for q in ((a, ab, ca), (ab, b, bc), (ca, bc, c), (ab, bc, ca))])
    def norm(T): V = T.reshape(-1, 3); nn = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); _, i = np.unique(V.round(2) if norm.k is None else norm.k, axis=0, return_inverse=True); i = i.ravel(); S = np.zeros((i.max() + 1, 3)); np.add.at(S, i, np.repeat(nn, 3, 0)); S /= np.linalg.norm(S, axis=1, keepdims=True) + 1e-9; return S[i].reshape(T.shape)
    norm.k = None; N = norm(T); norm.k = T.reshape(-1, 3).round(2); f, v, _ = MENUDAS(T); T = T + N * ((suave(f, 0, .42) * (.25 + .85 * v)) + .5 * fbm(T[..., 2] / 3.1 + T[..., 0] / 4, T[..., 1] / 3.1, 87, 3, .5))[..., None]; N = norm(T)
    M = len(T); c = 72 // RAP; w = math.ceil(math.sqrt(M)); W = w * c; g = (np.arange(c) + .5 - 3) / (c - 8); b1, b2 = np.meshgrid(g, g); B = np.stack([1 - b1 - b2, b1, b2], -1); im = np.zeros((W, W, 3), np.uint8)
    for q in np.array_split(np.arange(M), 12): p = np.einsum("hwk,nkj->nhwj", B, T[q]); no = np.einsum("hwk,nkj->nhwj", B, N[q]); no /= np.linalg.norm(no, axis=-1, keepdims=True) + 1e-9; z = pinta(p.astype(np.float32), no.astype(np.float32), 1., luz, ALB, fino=1.); [im.__setitem__((slice(i // w * c, i // w * c + c), slice(i % w * c, i % w * c + c)), z[k]) for k, i in enumerate(q)]
    mt = s.textura(Image.fromarray(im), "ajo_tunel", .97); emisor(s, mt, sin_luz=True); s.J["materials"][mt]["pbrMetallicRoughness"]["baseColorFactor"] = [0, 0, 0, 1]; o = np.array([[3, 3], [c - 5, 3], [3, c - 5]]) ; uv = (np.stack([np.arange(M) % w, np.arange(M) // w], -1)[:, None] * c + o[None]) / W; s.malla(T.reshape(-1, 3).astype(np.float32), N.reshape(-1, 3).astype(np.float32), uv.reshape(-1, 2).astype(np.float32), np.arange(M * 3).reshape(-1, 3).astype(np.uint32), mt, "ajo_tunel")
NJ = 44      # columnas de cada jamba (el grueso de la roca en la boca)
def cose(P):
    """normales y hundido con la vuelta completa: calculados por mitades quedaba una raya clara donde cierra la pared"""
    def f(Q): N = normales(Q); return np.concatenate([N, gaussian_filter(N, (1.2, 1.2, 0)), sum(np.clip(((Q - gaussian_filter(Q, (q, q, 0), mode="nearest")) * N).sum(-1) / (q * .55), -1, 1) * k for q, k in ((3, .4), (9, .6)))[..., None]], -1)
    G = f(P); n = len(P); c = P[NJ:n - NJ]; m = 40; W = f(np.concatenate([c[-m - 1:-1], c, c[1:m + 1]]))[m:-m]; d = np.linalg.norm(c[0] - c[-1], axis=-1); ci = (d < .05).astype(np.float32)[None, :, None]; ex = np.concatenate([np.repeat(W[:1], NJ, 0), W, np.repeat(W[-1:], NJ, 0)]); return G * (1 - ci) + ex * ci
ORILLA = -33.      # la pared nace en la orilla (los muelles van a -30); de ahí al agua es playa(): el fondo real del juego
ARCO_X = 153.      # junto al túnel del arco la pared va derecha en esta x y atraviesa la roca que ya envuelve al túnel; el paso se abre con hueco_arco()
def hueco_arco(T):
    """triángulos de la pared que caen dentro del túnel"""
    c = T.mean(1); return (c[:, 0] > 120) & (c[:, 1] < np.interp(c[:, 2], [-32, -31.2, -27, -20, -16, -12, -10.5, -9], [-45, -26, -21, -18.9, -20.2, -20.5, -27, -45]))
def fondo_arco(luz, s):
    """roca que cierra el túnel por detrás (la puerta de hierro de canon_set va antes, x < 165)"""
    Z, Y = np.meshgrid(np.linspace(-46, 6, 60), np.linspace(-40, -8, 40), indexing="ij"); P = np.stack([168 - 0 * Z, Y, Z], -1).astype(np.float32); q = suave(CHICAS(P)[0], 0, .4); P[..., 0] -= 2.2 * q + 2 * (fbm(Z / 9, Y / 9, 83, 3) - .5); hoja(s, P, 1024 // RAP, 640 // RAP, luz, "ajo_fondo_arco", ALB, base(P), osc=.3)
def playa():
    """rejilla del fondo real que asoma entre el agua y la pared"""
    H, C = alturas(); g = np.arange(-120, 176, 1.25); X, Z = np.meshgrid(g, np.arange(-140, 205, 1.25), indexing="ij"); y = mc(gaussian_filter(H, 1.), [X + 300, Z + 300], order=1); y = y + 1.1 * (fbm(X / 11, Z / 11, 81, 4, .55) - .5) + .5 * suave(CHICAS(np.stack([X, y, Z], -1))[0], 0, .4) - .3
    g = math.radians(BOCA); av = (X - CX) * math.cos(g) + (Z - CZ) * math.sin(g); la = abs(-(X - CX) * math.sin(g) + (Z - CZ) * math.cos(g)); y = np.minimum(y, -32.1 - 15 * (1 - suave(la, 62, 84)) * suave(av, 40, 75))      # canal: por la boca tiene que caber el barco
    return np.stack([X, np.clip(y, -47, -32.1), Z], -1)
def base(Q): N = normales(Q); return np.concatenate([N, gaussian_filter(N, (1.2, 1.2, 0)), sum(np.clip(((Q - gaussian_filter(Q, (q, q, 0), mode="nearest")) * N).sum(-1) / (q * .55), -1, 1) * k for q, k in ((3, .4), (9, .6)))[..., None]], -1)
def paredes():
    """rejilla de la pared: columnas = recorrido (jamba, vuelta completa, jamba); filas = altura, y al final el techo que cierra"""
    H, C = alturas(); Hs = gaussian_filter(H, .8); lum = C.mean(-1); lum = gaussian_filter(np.clip((lum - 78) / 50, 0, 1), 1.2); en = lambda G, x, z: mc(G, [np.clip(x + 300, 0, 599), np.clip(z + 300, 0, 599)], order=1)
    y = np.concatenate([np.linspace(AGUA - 5, 20, 62), np.linspace(20, YT, 116)[1:]]); f = (y - AGUA) / (CIMA - AGUA); w = ANCHO * np.sqrt(np.clip(1 - np.clip(f, 0, 1) ** 2.2, 0, 1)); on = np.clip(w / 6, 0, 1); nc = 760; t = np.linspace(0, 1, nc)
    wi, wd = [np.clip(w + on * (9 * (fbm(y / 34, y * 0, q, 2, .5) - .5) + 1.6 * (fbm(y / 9, y * 0, q + 9, 2, .5) - .5)), 0, 60) for q in (91, 92)]      # ondas largas: con 5 octavas el filo salía como holán
    th = BOCA + wd[None] + (360 - wd - wi)[None] * t[:, None]      # (nc, ny): empieza y acaba en el filo de la boca
    ta = np.radians(np.linspace(0, 360, 1441)); R = np.arange(40, 292, .5); hh = en(Hs, CX + np.cos(ta)[:, None] * R, CZ + np.sin(ta)[:, None] * R); r = np.empty((len(ta), len(y)))
    for i in range(len(ta)):
        k = np.where(hh[i] < ORILLA)[0]; k0 = k[-1] if len(k) else 0; r[i] = np.interp(y, np.maximum.accumulate(hh[i][k0:]) + np.arange(len(R) - k0) * 1e-4, R[k0:])
    zz = CZ + np.tan(ta) * (ARCO_X - CX); sec = np.where(np.cos(ta) > .3, suave(zz, -72, -46) * (1 - suave(zz, 8, 34)), 0)[:, None] * (1 - suave(y, -13, 8)); r = r * (1 - sec) + (ARCO_X - CX) / np.maximum(np.cos(ta), .3)[:, None] * sec
    rs = gaussian_filter(r, (10, 7), mode=("wrap", "nearest")); r = gaussian_filter(r, (1.5, .5), mode=("wrap", "nearest")); kb = np.exp(-((abs((np.linspace(0, 360, 1441) - BOCA + 180) % 360 - 180) - 18) / 16) ** 4)[:, None]; r = r * (1 - kb) + rs * kb      # junto a la boca, sin escalones que corten el filo
    g = np.radians(th); ri = mc(r, [(th % 360) * 4, np.broadcast_to(np.arange(len(y)), th.shape)], order=1); P = np.stack([CX + np.cos(g) * ri, np.broadcast_to(y, th.shape), CZ + np.sin(g) * ri], -1)
    N = normales(P); Nh = N * [1, .35, 1]; bul = en(lum, P[..., 0], P[..., 2]) - .45; (fg, vg, _), (fc, vc, _) = GRANDES(P), CHICAS(P); f3 = fbm(P[..., 0] / 45 + P[..., 1] / 60, P[..., 2] / 45 - P[..., 1] / 70, 33, 3, .5) - .5; D = 3 * bul + 11 * f3 + suave(fg, 0, .38) * (4 + 13 * vg) + suave(fc, 0, .4) * (.6 + 2.6 * vc) - 7
    O = edificio(); To = cKDTree(O[(O[:, 1] < 18)]); cerca = np.clip((To.query(P)[0] - 5) / 16, 0, 1); D = np.where(D > 0, D * cerca, D); sp = (P[..., 0] > 118) * suave(P[..., 2], -60, -44) * (1 - suave(P[..., 2], 6, 22)) * (1 - suave(P[..., 1], -13, 4)); D = D * (1 - sp) + np.clip((.6 * suave(fg, 0, .3) + 2.2 * suave(fc, 0, .35) * (.4 + vc) - 1.6) * 1.3, -2.4, .8) * sp; D *= 1 - suave(y, YT - 24, YT)      # el relieve muere antes del techo: una peña salida se estiraba en raya hasta el centro
    e = np.exp(-(np.minimum(np.arange(nc), np.arange(nc)[::-1]) / 16.) ** 2)[:, None]; D = D * (1 - e) + gaussian_filter(D, (3, 7), mode="nearest") * e; P = P + Nh * D[..., None]; lis = gaussian_filter(P, (12, 0, 0), mode="nearest"); q = suave(y, YT - 24, YT)[None, :, None]; P = P * (1 - q) + lis * q
    ju = 1 - np.clip(w / 1.5, 0, 1); me = (P[0] + P[-1]) / 2; fa = (1 - np.linspace(0, 1, 16)) ** 2; o0, o1 = (me - P[0]) * ju[:, None], (me - P[-1]) * ju[:, None]
    for q in range(16): P[q] += o0 * fa[q]; P[-1 - q] += o1 * fa[q]
    # a la izquierda del arco la pared se metía 5 yd y volvía a salir: su esquina se veía como una bola colgada (crítico, 27-dic)
    x, y0, z = P[..., 0], P[..., 1], P[..., 2]; tope = 153. + 14 * suave(y0, -12, 10); pz = (x > 118) * suave(z, -74, -62) * (1 - suave(z, -48, -42)); so = x - tope; P[..., 0] = x - pz * np.where(so > -3, np.log1p(np.exp(np.clip(so / 1.2, -30, 30))) * 1.2 - .22 * np.clip(so, 0, 9), 0)
    # techo: de la orilla de arriba al centro
    k = np.linspace(0, 1, 26)[1:]; ar = P[:, -1:]; c = np.array([CX, 214, CZ]); q = np.stack([np.sin(k * np.pi / 2), np.sin(k * np.pi / 2)], 0); te = ar + (c - ar) * np.stack([1 - np.cos(k * np.pi / 2), np.sin(k * np.pi / 2), 1 - np.cos(k * np.pi / 2)], -1)[None]; te = te + (9 * (fbm(te[..., 0] / 21, te[..., 2] / 21, 44, 5, .6) - .5) * np.sin(k * np.pi))[..., None] * np.array([0, 1, 0]); P = np.concatenate([P, te], 1)
    # jambas: el grueso de la roca en la boca, hacia afuera
    j = np.linspace(0, 1, NJ + 1)[1:]; J = []
    for e, sg in ((0, -1), (nc - 1, 1)):
        o = P[e]; ny = len(y); fu = np.array([math.cos(math.radians(BOCA)), 0, math.sin(math.radians(BOCA))]); la = np.array([-fu[2], 0, fu[0]]) * -sg      # la: hacia dónde se abre
        ex = o[None] + fu * (42 * j)[:, None, None] + la * ((10 * j ** 1.4)[:, None, None]); ex = ex + (7 * (fbm(ex[..., 0] / 17 + ex[..., 1] / 21, ex[..., 2] / 17 - ex[..., 1] / 26, 55 + e % 7, 3, .5) - .5) * j[:, None] ** .4)[..., None] * la; pes = np.concatenate([np.clip(w / 5, 0, 1), np.zeros(P.shape[1] - ny)])[None, :, None]; J.append(o[None] * (1 - pes) + ex * pes)
    # nada de roca pasa del telón de cielo (a 214 yd hacia la boca): la pared real se acuesta hacia atrás y ahí dejaba ver cielo por arriba
    T = np.concatenate([J[0][::-1], P, J[1]]); g = math.radians(BOCA); av = (T[..., 0] - CX) * math.cos(g) + (T[..., 2] - CZ) * math.sin(g); q = np.where(av > 176, 176 + 32 * (1 - np.exp(-(av - 176) / 32)), av) - av; T[..., 0] += q * math.cos(g); T[..., 2] += q * math.sin(g)
    return T, len(y)
def _malla(fuente="barco"):
    j, B = leer(f"{A}/set/{fuente}.glb"); o = []
    for z in j["meshes"]:
        for q in z["primitives"]:
            v = lambda i, t, k: np.frombuffer(B, t, j["accessors"][i]["count"] * k, j["bufferViews"][j["accessors"][i]["bufferView"]].get("byteOffset", 0) + j["accessors"][i].get("byteOffset", 0)).reshape(-1, k); ti = {5123: np.uint16, 5125: np.uint32, 5121: np.uint8}[j["accessors"][q["indices"]]["componentType"]]; o.append((z.get("name", ""), v(q["attributes"]["POSITION"], np.float32, 3), v(q["indices"], ti, 1).reshape(-1, 3)))
    return j, B, o
from recorta_wmo import leer
ENVUELVE = ("relleno_12", "relleno_29"); FUERA = ("pared_cueva", "dintel_cueva", "agua_cala", "relleno_31")
_E = None
def edificio():
    global _E
    if _E is None: _E = np.concatenate([P for n, P, I in _malla()[2] if n not in FUERA])
    return _E
def boveda(s, luz):
    """el techo del juego (relleno_31), con la misma roca en lugar de la textura de nube"""
    P, I = next((P, I) for n, P, I in _malla()[2] if n == "relleno_31"); T = P[I.astype(int)].copy(); T = T[T[:, :, 1].min(1) > 62]
    for _ in range(3):      # más triángulos para el relieve
        a, b, c = T[:, 0], T[:, 1], T[:, 2]; ab, bc, ca = (a + b) / 2, (b + c) / 2, (c + a) / 2; T = np.concatenate([np.stack(q, 1) for q in ((a, ab, ca), (ab, b, bc), (ca, bc, c), (ab, bc, ca))])
    V = T.reshape(-1, 3); q = np.stack([fbm(V[:, 0] / 16 + k, V[:, 2] / 16 + V[:, 1] / 19, 70 + k, 4, .6) for k in range(3)], -1) - .5; p0 = V * [1, 0, 1] + [0, 170, 0]; V = V + q * [5, 6, 5]; V[:, 1] -= suave(GRANDES(p0)[0], 0, .42) * 7 + suave(CHICAS(p0)[0], 0, .4) * 2 - 4; V = V.astype(np.float32); T = V.reshape(-1, 3, 3); N = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; pc = T.mean(1); m = (N * (np.array([CX, 20, CZ]) - pc)).sum(1) < 0; T[m] = T[m][:, ::-1]; N[m] *= -1
    # atlas por proyección: planta (x, z) para casi todo; las estalactitas por fuera quedan estiradas pero son pocas y oscuras
    W = 4096 // RAP; g = np.linspace(-170, 200, W); X, Z = np.meshgrid(g, g); ym = np.full_like(X, 170.); p = np.stack([X, ym, Z], -1).astype(np.float32); im = []
    for w in np.array_split(np.arange(W), 8): pp = p[w]; (fg, vg, ng), (fc, vc, nc) = GRANDES(pp), CHICAS(pp); man = suave(fbm(pp[..., 0] / 19, pp[..., 2] / 19, 21, 3, .5), .46, .60); no = np.array([0, -1, 0]) + .5 * ng + .3 * nc * man[..., None]; no /= np.linalg.norm(no, axis=-1, keepdims=True); a = pinta_t(RA, pp[..., 0], pp[..., 2], 9.).mean(-1, keepdims=True); b = pinta_t(RB, pp[..., 0], pp[..., 2], 13.).mean(-1, keepdims=True); hue = ((.18 + .5 * suave(fg, 0, .3)) * (1 - man * .62 * (1 - suave(fc, 0, .09))))[..., None]; im.append(srgb(luz(pp, no, ALB * (.30 + .35 * a + .35 * b) * (.74 + .34 * vg + .24 * vc * man)[..., None], hue)))
    mt = s.textura(Image.fromarray(np.concatenate(im)), "ajo_boveda", .97); emisor(s, mt, sin_luz=True); V = T.reshape(-1, 3); s.malla(V, np.repeat(N, 3, 0).astype(np.float32), ((V[:, [0, 2]] + 170) / 370).astype(np.float32), np.arange(len(V)).reshape(-1, 3).astype(np.uint32), mt, "ajo_boveda")
ALB = lin((184, 158, 130))      # parda: con la gris azulada, de día y desenfocada, la pared se leía como cielo (crítico, 27-dic)
def telon(s, dia):
    """mar y cielo de afuera (la pintura de Gavilán, fondo_boca), con espuma en vez de la raya recta al pie de los farallones"""
    import io
    j, B = leer(f"{A}/set/fondo_boca_{'dia' if dia else 'noche'}.glb"); w = j["bufferViews"][j["images"][0]["bufferView"]]; o = w.get("byteOffset", 0); a = np.asarray(Image.open(io.BytesIO(bytes(B[o:o + w["byteLength"]]))).convert("RGB"), np.float32).copy(); H, W = a.shape[:2]; f = lambda y: int((150 - y) / 210 * H)
    y0, y1 = f(2.2), f(-2.6); z = a[y0:y1]; lum = z.mean(-1); ref = np.median(a[f(-3.2) - 2:f(-3.2) + 3].mean(0), 0); xx = np.arange(W); fila = a[f(-3.4)]
    for y in range(y0, y1):
        m = (abs(a[y] - np.array((231, 200, 160) if dia else (40, 50, 70))).max(-1) < (46 if dia else 30)) & (a[y, :, 0] > a[y, :, 2] + 12 if dia else a[y, :, 0] > 34); m = gaussian_filter(m.astype(np.float32), 2) > .25
        if m.any(): e = np.clip((fbm(xx / 60, xx * 0 + y / 6, 71, 4, .6) - .47) * 6, 0, 1)[:, None] * math.exp(-((y - y0) / (y1 - y0) - .45) ** 2 * 9); a[y] = np.where(m[:, None], fila * (1 - .75 * e) + (np.array((226, 236, 236)) if dia else np.array((70, 88, 116))) * .75 * e, a[y])
    y0, y1 = f(-13), f(-41); yy, xx = np.meshgrid(np.arange(y0, y1), np.arange(W), indexing="ij"); u = (xx / W - .5) * 300; h = 13 + (yy - y0) / (y1 - y0) * 28; o = fbm(u / 4.2 + h / 3, h / .62, 73, 4, .55); k = suave(h, 14, 38) * np.exp(-(u / 52) ** 2); a[y0:y1] += (np.clip(o - .56, 0, 1) * 5 * k)[..., None] * (np.array((150, 128, 92)) if dia else np.array((44, 56, 76)))      # brillos del mar de afuera hasta la orilla del agua de adentro
    mt = s.textura(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), "ajo_cielo", .97); emisor(s, mt, sin_luz=True); g = math.radians(BOCA); q = (-math.sin(g), math.cos(g)); c = (CX + math.cos(g) * 212, CZ + math.sin(g) * 212); P = [[c[0] + q[0] * u * 150, y, c[1] + q[1] * u * 150] for u in (-1, 1) for y in (-60, 150)]
    s.malla(np.array(P, np.float32), np.array([[-math.cos(g), 0, -math.sin(g)]] * 4, np.float32), np.array([[0, 1], [0, 0], [1, 1], [1, 0]], np.float32), np.array([[0, 2, 1], [1, 2, 3]], np.uint32), mt, "ajo_cielo"); Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((1200, 840)).save(f"{A}/previews/_ajo/telon_{'dia' if dia else 'noche'}.jpg"); return a
def agua(s, luz):
    """el agua hasta la boca: oscura y verdosa adentro, y se aclara hasta empatar con el mar de afuera"""
    ref = telon(s, luz.dia); fila = gaussian_filter(ref[int((150 - AGUA) / 210 * ref.shape[0]) - 3], (14, 0)); W = 3072; x0, x1, z0, z1 = -210, 260, -170, 250; X, Z = np.meshgrid(np.linspace(x0, x1, W), np.linspace(z0, z1, W)); g = math.radians(BOCA); av = (X - CX) * math.cos(g) + (Z - CZ) * math.sin(g); la = -(X - CX) * math.sin(g) + (Z - CZ) * math.cos(g)
    o = fbm(X / 7 + Z / 21, Z / 3.1 - X / 40, 61, 5, .55); o2 = fbm(X / 31, Z / 24, 62, 4); orilla = lin(np.stack([np.interp(la, np.linspace(-150, 150, fila.shape[0]), fila[:, q]) for q in range(3)], -1)); k = np.clip((1 / 70 - 1 / np.clip(av, 1, 212)) / (1 / 70 - 1 / 212), 0, 1) * np.exp(-(la / (34 + .34 * np.clip(av, 0, 300))) ** 4); base = (lin((26, 62, 66)) if luz.dia else lin((9, 24, 32))) * (.6 + .5 * o2 + 1.1 * (o - .5))[..., None]; c = base * (1 - k[..., None]) + orilla * k[..., None] * (.82 + .5 * (o - .4))[..., None]; br = np.clip(o - .56, 0, 1) * 7 * np.exp(-(la / (14 + .12 * np.clip(av, 0, 300))) ** 2) * np.clip((av + 20) / 160, 0, 1) * (1 - .55 * suave(av, 130, 212)); c = c + br[..., None] * (np.array((.55, .46, .32)) if luz.dia else np.array((.07, .095, .14)))
    for f in luz.F: c = c + (np.exp(-(((X - f[0]) / 5) ** 2 + ((Z - f[2]) / 5) ** 2)) * np.clip(o - .35, 0, 1) * 3)[..., None] * luz.far * .5
    mt = s.textura(Image.fromarray(srgb(c)), "ajo_agua", .97); emisor(s, mt, sin_luz=True); s.malla(np.array([[x0, AGUA, z0], [x1, AGUA, z0], [x0, AGUA, z1], [x1, AGUA, z1]], np.float32), np.array([[0, 1, 0]] * 4, np.float32), np.array([[0, 0], [1, 0], [0, 1], [1, 1]], np.float32), np.array([[0, 2, 1], [1, 2, 3]], np.uint32), mt, "ajo_agua")
def cubo(s, c, d, mat, nom):
    c, d = np.array(c, np.float32), np.array(d, np.float32) / 2; V, N, I = [], [], []
    for ax in range(3):
        for sg in (-1, 1):
            n = np.zeros(3); n[ax] = sg; u, w = np.roll(n, 1), np.roll(n, 2); k = len(V); V += [c + (n + a * u + b * w) * d for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; N += [n] * 4; q = [[0, 1, 2], [0, 2, 3]]; q = q if np.dot(np.cross(u, w), n) > 0 else [t[::-1] for t in q]; I += [[k + t for t in z] for z in q]
    s.malla(np.array(V, np.float32), np.array(N, np.float32), np.zeros((len(V), 2), np.float32), np.array(I, np.uint32), mat, nom)
def farol(s, f, w, fl, pal):
    """farol de jaula en un brazo clavado en la roca (w)"""
    cubo(s, f, (.8, 1.1, .8), fl, "ajo_farol_luz"); cubo(s, f + [0, .72, 0], (1.15, .3, 1.15), pal, "ajo_farol_tapa"); cubo(s, f - [0, .66, 0], (1.05, .22, 1.05), pal, "ajo_farol_tapa")
    for a in (-1, 1):
        for b in (-1, 1): cubo(s, f + [a * .46, 0, b * .46], (.12, 1.2, .12), pal, "ajo_farol_reja")
    import sets2
    if w is None: sets2.viga(s, f + [0, .8, 0], np.array([f[0], -36., f[2]]), .5, .5, pal, 1.6, 'ajo_farol_poste', (1, 0, 0)); return
    e = f - w; e = e / np.linalg.norm(e); sets2.viga(s, w - e * 1.6, f - [0, .7, 0], .34, .34, pal, 1.6, 'ajo_farol_brazo')
def hace(dia):
    P, ny = paredes(); n = len(P); G = cose(P); rng = np.random.default_rng(8); F, FW = [], []
    # faroles sobre las repisas, cerca del agua, lejos de la boca
    for i in np.linspace(NJ + 46, n - NJ - 46, 15): i = int(i + rng.integers(-9, 9)); k = int(np.argmin(abs(P[i, :ny, 1] - rng.uniform(-22, 2)))); d = np.array([CX, P[i, k, 1], CZ]) - P[i, k]; F.append(P[i, k] + d / np.linalg.norm(d) * 2.6 + [0, 2.6, 0]); FW.append(P[i, k].astype(float))
    for q in ((152, -25, -42), (152, -25, 5)):      # dos más a los lados del arco de hierro: ahí llega el asalto
        w = P[:, :ny].reshape(-1, 3); w = w[np.linalg.norm(w - q, axis=1).argmin()]; d = np.array([CX, w[1], CZ]) - w; f = w + d / np.linalg.norm(d) * 5.; f[1] = -26.6; F.append(f); FW.append(None)      # en poste: colgados de la peña parecían flotar y la pintaban como otra luna
    luz = Luz(dia, np.array(F, np.float32), [(1.5, 5.5)] * (len(F) - 2) + [(.95, 5.2)] * 2); s, v = nuevo(); m = "dia" if dia else "noche"; mit = n // 2; i0, i1, k1 = panel(s, luz, P, G, ny); tunel(s, luz)
    for a, b, q in ((0, mit + 1, "a"), (mit, n, "b")): im = hoja(s, P[a:b], 6144 // RAP, 2560 // RAP, luz, f"ajo_roca_{q}", ALB, G[a:b], quita=hueco_arco, tapa=(i0 - a, i1 - a, k1)); im.resize((1536, 640)).save(f"{A}/previews/_ajo/cala_{m}_{q}.jpg")
    pl = playa(); hoja(s, pl, 4096 // RAP, 4096 // RAP, luz, "ajo_playa", lin((168, 142, 110)), base(pl), gr=.4); fondo_arco(luz, s); boveda(s, luz); agua(s, luz); fl = s.textura(Image.new("RGB", (8, 8), (255, 206, 120)), "ajo_farol", .9); emisor(s, fl); pal = s.textura(Image.new("RGB", (8, 8), (46, 32, 22)), "ajo_palo", .9)
    for f, w in zip(F, FW): farol(s, f, w, fl, pal)
    v.cierra(); s.guarda(f"{A}/set/ajo_cala_{m}{os.environ.get('SUF', '')}.glb"); print(m, "faroles", len(F), "columnas", n, "radio", np.hypot(P[:, :ny, 0] - CX, P[:, :ny, 2] - CZ).min().round(1))
def barco():
    b = open(f"{A}/set/barco.glb", "rb").read(); l = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + l]); q = {i for i, n in enumerate(j["nodes"]) if "mesh" in n and j["meshes"][n["mesh"]].get("name") in FUERA + ENVUELVE}      # la roca del arco se rehace en tunel()
    for n in j["nodes"]:
        if "children" in n: n["children"] = [c for c in n["children"] if c not in q]
    for e in j["scenes"]: e["nodes"] = [c for c in e["nodes"] if c not in q]
    t = json.dumps(j, separators=(",", ":")).encode(); t += b" " * (-len(t) % 4); r = b[20 + l:]; open(f"{A}/set/ajo_barco{os.environ.get('SUF', '')}.glb", "wb").write(b"glTF" + struct.pack("<II", 2, 20 + len(t) + len(r)) + struct.pack("<I", len(t)) + b"JSON" + t + r); print("barco sin", len(q), "mallas")
if __name__ == "__main__":
    import time
    for x in sys.argv[1:] or ["barco", "dia", "noche"]: t = time.time(); barco() if x == "barco" else hace(x == "dia"); print(x, round(time.time() - t), "s", flush=True)
