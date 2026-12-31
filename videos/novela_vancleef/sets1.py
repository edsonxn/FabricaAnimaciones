# -*- coding: utf-8 -*-
"""Escenarios de la parte 1. python sets1.py barco|bodega|colina|torre|arroyo → set/<nombre>.glb (una malla por material; faroles aparte con nombre farol_*).
barco: el MISMO sistema de coordenadas del camarote (x = x_juego + 167, y = y_juego - 9, z = z_juego - 76): cubierta de popa a proa z = +7 → +42, x = 7 → 19; muelle en y = -19; la puerta del camarote queda en su sitio."""
import io, os, re, sys, math, numpy as np
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(A, "../.."); sys.path[:0] = [A, os.path.join(R, "nucleo/atlas3d"), os.path.join(R, "videos/novela_ermitano")]
import viste, barco; from arma_set import Set
WX = barco.WX; OF = np.array([167., -9., -76.])
def qR(q): x, y, z, w = q; return np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
def recorte(nom, ruta, deja, of=(0, 0, 0)):
    """deja(centros) → máscara de triángulos; queda como pieza virtual «nom» en viste, ya movida"""
    o = []
    for V, N, U, I, m in viste.piezas(ruta, None):
        T = I.reshape(-1, 3)
        if not len(T): continue
        k = deja(V[T].mean(1))
        if k.any(): u, inv = np.unique(T[k].ravel(), return_inverse=True); o.append((V[u] + np.array(of), N[u], U[u], inv.astype(np.uint32), m))
    viste._C[(nom, "housesmoke")] = viste._C[(nom, None)] = o; return nom
def nuevo():
    s = Set(); v = viste.Viste(s, WX); f = v.ruta; v.ruta = lambda g: g if g.startswith("@") else f(g); return s, v
def mete(v, g, x, y, z, Q, e=1., tinte=1.):
    """como Viste.pon, pero con el giro completo del juego (cuaternión)"""
    k0 = ("@q" + str(v.n), "housesmoke"); M = qR(Q); viste._C[k0] = [(P @ M.T, N @ M.T, U, I, m) for P, N, U, I, m in viste.piezas(g)]; v.pon(k0[0], x, y, z, 0, e, tinte=tinte)
def ruido(X, Y, Z, sem=3, oct=4):
    """ruido suave 3D en [-1, 1] por suma de senos girados (sin dependencias)"""
    r = np.random.default_rng(sem); o = 0; a = 1.; t = 0.
    for k in range(oct):
        for _ in range(4): w = r.normal(size=3); w /= np.linalg.norm(w); o = o + a * np.sin((X*w[0] + Y*w[1] + Z*w[2]) * 2**k + r.uniform(0, 6.28)); t += a * .7
        a *= .55
    return o / t
def malla_reja(s, P, uv, mat, nombre, afuera=False):
    """rejilla (n, m, 3) → malla con normales suaves"""
    n, m = P.shape[:2]; a = (np.arange(n - 1)[:, None] * m + np.arange(m - 1)).ravel(); I = np.stack([a, a + 1, a + m, a + 1, a + m + 1, a + m], -1); I = I[:, ::-1] if afuera else I
    V = P.reshape(-1, 3); N = np.zeros_like(V); T = I.reshape(-1, 3); q = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); [np.add.at(N, T[:, i], q) for i in range(3)]; N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
    s.malla(V, N, uv.reshape(-1, 2), I, mat, nombre)
def roca_grande(im, n=6, lado=2048):
    """la loseta del juego repetida n × n con volteos, mezclada consigo misma a otra escala y con vetas de humedad: no se le nota la cuadrícula"""
    q = lado // n; a = np.asarray(im.convert("RGB").resize((q, q), Image.LANCZOS), np.float32); T = np.concatenate([np.concatenate([a] * n, 1)] * n, 0); f = T.shape[0]; g = np.asarray(im.convert("RGB").resize((f, f), Image.BICUBIC), np.float32)
    yy, xx = np.mgrid[0:f, 0:f] / f * 2 * np.pi; r = np.random.default_rng(4); o = 0
    for k in (1, 2, 3, 5, 7, 9): o = o + np.sin(k * xx + r.integers(-3, 4) * yy + r.uniform(0, 6)) * np.sin(k * yy + r.integers(-3, 4) * xx + r.uniform(0, 6)) / k ** .7
    o = (o - o.min()) / np.ptp(o); m = np.clip((o - .35) * 2.4, 0, 1)[..., None]; h = g / g.mean(); c = T * (1 - .55 * m) + np.roll(T, (q // 2, q // 3), (0, 1))[:, ::-1] * .55 * m; c = c * (.45 + .55 * h ** 1.3) * (.55 + .75 * o[..., None]) * np.array((1.02, .97, .90))
    return Image.fromarray(np.clip(c, 0, 255).astype(np.uint8))
BOCA = (62., 24.)      # la boca de la cueva: rumbo (grados desde +x hacia +z) y media abertura
def cueva(s):
    """paredes de la caverna (en el juego son del terreno, no del edificio): la misma roca del techo, con boca al mar por la proa; y el agua"""
    n = {}      # la roca del techo = el material con más triángulos arriba de 140
    for p in viste.piezas(barco.B, None):
        if len(p[3]): c = p[0][p[3].reshape(-1, 3)].mean(1); k = int(((c[:, 1] > 140) & (abs(c[:, 0] + 152) < 120) & (abs(c[:, 2] - 92) < 120)).sum()); n[k] = p[4]
    # OJO 26-dic: malla_reja deja estas dos paredes con la cara hacia fuera; en barco.glb se voltearon a mano (triángulos y normales)
    roca = n[max(n)]; print("roca:", max(n), "triangulos"); m = s.textura(roca_grande(Image.open(io.BytesIO(roca[0]))), "roca_cueva")
    g = np.radians(np.linspace(BOCA[0] + BOCA[1], BOCA[0] + 360 - BOCA[1], 190)); h = np.linspace(0, 1, 46); H, G = np.meshgrid(h, g); Y = -32 + 216 * H; r = 132 + 18 * np.sin(G * 3 + 1) - 34 * H ** 3 + 10 * (1 - H) ** 3
    x, z = np.cos(G) * r, np.sin(G) * r; d = 13 * ruido(x * .035, Y * .03, z * .035, 5) + 4.5 * ruido(x * .13, Y * .10, z * .13, 6, 3); r = r + d; P = np.stack([13 + np.cos(G) * r, Y, 16 + np.sin(G) * r], -1)
    malla_reja(s, P, np.stack([G * 132 / 88, Y / 88], -1), m, "pared_cueva")
    a = np.radians(np.linspace(BOCA[0] - BOCA[1] - 5, BOCA[0] + BOCA[1] + 5, 30)); H, G = np.meshgrid(np.linspace(0, 1, 16), a); arco = 34 + 46 * np.cos((G - np.radians(BOCA[0])) / np.radians(BOCA[1] + 5) * np.pi / 2) ** .6      # dintel de la boca
    Y = arco + (190 - arco) * H; r = 138 - 28 * H ** 2; x, z = np.cos(G) * r, np.sin(G) * r; r = r + 10 * ruido(x * .035, Y * .03, z * .035, 5) + 4 * ruido(x * .13, Y * .1, z * .13, 6, 3)
    malla_reja(s, np.stack([13 + np.cos(G) * r, Y, 16 + np.sin(G) * r], -1), np.stack([G * 132 / 88, Y / 88], -1), m, "dintel_cueva")
    yy, xx = np.mgrid[0:512, 0:512] / 512 * 2 * np.pi; o = sum(np.sin(a * xx + b * yy + c) / (abs(a) + abs(b)) for a, b, c in ((1, 3, 0), (2, -5, 1), (-3, 7, 2), (5, 9, 3), (-7, 12, 4), (9, -15, 5), (4, 21, 6))); o = (o - o.min()) / np.ptp(o)
    im = np.array([9, 22, 26]) + o[..., None] ** 2 * np.array([26, 48, 50]); s.suelo(lambda X, Z: -23.2 + .12 * np.sin(X * .5 + Z * .3) + .08 * np.sin(Z * .9 - X * .4), -170, 200, -170, 230, 2.5, s.textura(Image.fromarray(im.astype(np.uint8)), "agua_cala", .12), 14., "agua_cala")
def boca(dia):
    """lo que se ve por la boca de la cueva: mar y cielo que brillan solos. set/boca_dia.glb y set/boca_noche.glb (van como anexo)"""
    s, v = nuevo(); y = np.linspace(1, 0, 256)[:, None]; r = np.random.default_rng(2); alto, bajo, mar = ((150, 178, 205), (250, 226, 178), (120, 148, 160)) if dia else ((10, 16, 34), (34, 48, 74), (14, 22, 34))
    c = np.array(bajo) + (np.array(alto) - bajo) * np.clip((y - .30) / .7, 0, 1)[..., None] ** .7; c = np.where(y[..., None] < .29, np.array(mar) * (.75 + .5 * y[..., None]), c); c = np.repeat(c, 256, 1); X = np.linspace(0, 1, 256)[None]; c[y[:, 0] < .29] *= 1 + .12 * np.sin(X[..., None] * 90 + r.uniform(0, 6, (int((y[:, 0] < .29).sum()), 1, 1)))
    i = v._mat(Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)), "cielo_boca", brillo=(1, 1, 1)); g = np.radians(BOCA[0]); R_ = 215; q = np.array([-np.sin(g), np.cos(g)]); o = np.array([13 + np.cos(g) * R_, 16 + np.sin(g) * R_])
    P = [[o[0] + q[0] * u * 150, yy, o[1] + q[1] * u * 150] for u in (-1, 1) for yy in (-60, 150)]; s.malla(P, [[-np.cos(g), 0, -np.sin(g)]] * 4, [[0, 1], [0, 0], [1, 1], [1, 0]], [[0, 1, 2], [1, 3, 2]], i, "cielo_boca"); s.guarda(f"{A}/set/boca_{'dia' if dia else 'noche'}.glb")
def hace_barco():
    s, v = nuevo(); C = np.array([-152., 0., 92.]); r = float(os.environ.get("RADIO", 150))
    cap = {tuple(q) for p in viste.piezas(A + "/exp/crudo/cap.glb", None) if len(p[3]) for q in np.round(p[0][p[3].reshape(-1, 3)].mean(1), 2).tolist()}      # el camarote ya está en set/camarote.glb: aquí se quita para que no se encimen; se usan SIEMPRE juntos
    v.pon(recorte("@casco", barco.B, lambda c: (np.hypot(c[:, 0] - C[0], c[:, 2] - C[2]) < r) & np.array([tuple(q) not in cap for q in np.round(c, 2).tolist()]), OF), 0, 0, 0)
    L, falta = barco.dood(C[0]-r, C[0]+r, -45, 60, C[2]-r, C[2]+r, menos="hanginglanternsmall|web|skeleton|skull|caveminecar|gemminecar"); far = []
    for g, x, y, z, Q, e in L:
        p = np.array([x, y, z]) + OF
        if "lantern" in g.lower(): far.append((g, *p, Q, e)); continue
        mete(v, g, *p, Q, e)
    print("muebles", len(L), "faroles", len(far), "faltan", falta); v.cierra(); cueva(s); boca(1); boca(0)
    for i, (g, x, y, z, Q, e) in enumerate(far):
        s.pon(os.path.relpath(g, WX).replace("\\", "/"), x, y, z, 0, e, nombre=f"farol_{i:02d}"); n = next(n for n in reversed(s.J["nodes"]) if n.get("name") == f"farol_{i:02d}"); n["rotation"] = [float(q) for q in Q]
    s.guarda(A + "/set/barco.glb"); print(round(os.path.getsize(A + "/set/barco.glb") / 1e6, 1), "MB")
if __name__ == "__main__":
    for k in sys.argv[1:]: globals()["hace_" + k]()
