# -*- coding: utf-8 -*-
"""Piezas del asalto (escena canon): python canon_set.py → set/canon_set.glb (fijo: fondo del túnel, braseros y poste de la campana) y
set/{puerta_fa,puerta_fb,canon_mina,campana,tabla_a,tabla_b,mazo,hielo_0..5}.glb (se mueven con la capa `movil`). Coordenadas del camarote."""
import io, math, os, sys, numpy as np
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A]
import sets1, sets2, viste; from sets1 import nuevo, malla_reja, WX; from sets2 import tx, viga, CR, dobles
AX = np.array([.966, 0, -.256]); LA = np.array([.256, 0, .966]); CE = np.array([149.2, -31.4, -19.65])      # eje del túnel hacia adentro, su lado y el centro de la puerta
def tun(a, l, y=0): return CE + AX * a + LA * l + np.array([0, y, 0])
def de_piezas(sal, P, mueve=lambda V: V, filtra=None, esc=1.):
    s, v = nuevo()
    for i, (V, N, U, I, m) in enumerate(P):
        T = I.reshape(-1, 3); T = T if filtra is None else T[filtra(V[T].mean(1))]
        if len(T): s.malla(mueve(V) * esc, N, U, T.ravel(), s.textura(Image.open(io.BytesIO(m[0])).convert("RGB"), f"{sal}{i}", .8), f"{sal}{i}")
    dobles(s); s.guarda(f"{A}/set/{sal}.glb")
def puertas():
    P = list(viste.piezas(CR + "deadminedoor02.glb")); V = np.concatenate([p[0] for p in P]); e = .96
    for n, sg in (("puerta_fa", -1), ("puerta_fb", 1)):
        k = V[V[:, 2] * sg > 0]; c = np.array([k[:, 0].mean(), (k[:, 1].min() + k[:, 1].max()) / 2, sg * abs(k[:, 2]).max() / 2]); print(n, "centro de la hoja", (c * e).round(2)); de_piezas(n, P, lambda W: W - c, lambda q: q[:, 2] * sg > 0, e)
def canon(): P = list(viste.piezas(CR + "deadminescannon01.glb")); lo = min(p[0][:, 1].min() for p in P); de_piezas("canon_mina", P, lambda V: V - (0, lo, 0), esc=.78)
def tablas():
    """la tabla a la cubierta en dos mitades; origen de cada una = su extremo de apoyo, +x hacia el centro"""
    for n, L in (("tabla_a", 2.35), ("tabla_b", 2.35)):
        s, v = nuevo(); palo = s.textura(tx("deadminecarvedlog", c=(.64, .50, .36)), "palo_obra"); tabla = s.textura(tx("dreadnaughtdeck", c=(.92, .84, .72)), "tabla_obra")
        for i in range(5): viga(s, (0, 0, (i - 2) * .52), (L + (.18, -.10, .26, .05, -.16)[i], 0, (i - 2) * .52), .48, .11, tabla, 1.6, "tablon")
        for x in (.35, 1.25, 2.0): viga(s, (x, .08, -1.25), (x, .08, 1.25), .10, .08, palo, 1., "peldano")
        s.guarda(f"{A}/set/{n}.glb")
def mazo():
    """mazo de contramaestre a dos manos: mango en X, agarre en el origen, cabeza en +x"""
    s, v = nuevo(); palo = s.textura(tx("deadminecarvedlog", c=(.55, .40, .28)), "palo_obra"); r = np.random.default_rng(3); im = np.full((128, 128, 3), (96, 98, 104), np.float32) * (.75 + .4 * r.random((128, 128, 1))); im[::32] *= .6; fi = s.textura(Image.fromarray(im.clip(0, 255).astype(np.uint8)), "fierro", .45); from PIL import ImageFilter; q = np.asarray(Image.fromarray((r.random((256, 256)) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5)), np.float32); q = (q - q.mean()) / q.std(); g = r.random((256, 256)); bz = np.array((138, 92, 44), np.float32) * (1 + .22 * q + .18 * (g - .5))[..., None]; bz[(q < -1.1)] *= (.62, .74, .80); br = s.textura(Image.fromarray(bz.clip(0, 255).astype(np.uint8)), "bronce", .5); os_ = s.textura(tx("deadminecarvedlog", c=(.40, .27, .17)), "palo_oscuro")
    viga(s, (-.62, 0, 0), (1.12, 0, 0), .065, .065, palo, 1., "mango"); viga(s, (1.02, -.36, 0), (1.02, .36, 0), .34, .34, fi, 1., "cabeza", (1, 0, 0))
    for y in (-.36, .36): viga(s, (1.02, y - .035, 0), (1.02, y + .035, 0), .40, .40, br, 1., "aro", (1, 0, 0))
    for y in (-1, 1):
        viga(s, (1.02, y * .39, 0), (1.02, y * .405, 0), .27, .27, os_, 1., "testa", (1, 0, 0))
        for a in (-1, 1):
            for b in (-1, 1): viga(s, (1.02 + a * .165, y * .39, b * .165), (1.02 + a * .165, y * .415, b * .165), .045, .045, fi, 1., "remache", (1, 0, 0))
    viga(s, (1.02, -.07, 0), (1.02, .07, 0), .37, .37, br, 1., "aro", (1, 0, 0)); viga(s, (-.30, 0, 0), (.10, 0, 0), .085, .085, s.textura(Image.new("RGB", (8, 8), (70, 42, 28)), "cuero"), 1., "cuero"); s.guarda(A + "/set/mazo.glb")
def campana():
    """campana de barco: cuelga del origen hacia -y"""
    s, v = nuevo(); r = np.random.default_rng(5); im = np.full((64, 256, 3), (176, 126, 58), np.float32) * (.82 + .3 * r.random((64, 256, 1))); im[8:12] *= .55; im[44:48] *= .55; b = s.textura(Image.fromarray(im.clip(0, 255).astype(np.uint8)), "bronce", .32)
    p = np.array([(.02, 0), (.12, -.02), (.17, -.08), (.185, -.20), (.21, -.34), (.27, -.45), (.33, -.50), (.30, -.505), (.24, -.45), (.17, -.30), (.02, -.08)]); a = np.linspace(0, 2 * np.pi, 33); P = np.stack([np.stack([np.cos(a) * R, np.full(33, y - .12), np.sin(a) * R], -1) for R, y in p], 1)
    malla_reja(s, P, np.stack(np.meshgrid(np.linspace(0, 1, len(p)), a / 6.283 * 2), -1), b, "campana"); f = s.textura(Image.new("RGB", (8, 8), (60, 58, 60)), "fierro"); viga(s, (0, .0, 0), (0, -.15, 0), .06, .06, f, 1., "asa", (1, 0, 0)); viga(s, (0, -.2, 0), (0, -.58, 0), .035, .035, f, 1., "badajo", (1, 0, 0)); viga(s, (0, -.54, 0), (0, -.64, 0), .10, .10, f, 1., "badajo", (1, 0, 0))
    dobles(s); s.guarda(A + "/set/campana.glb")
MECHA = [(10.93, .42, 1.24), (10.80, .40, 1.02), (10.45, .34, .985), (10.07, .22, 1.035), (9.93, .15, 1.35), (9.88, .10, 1.9), (9.80, .06, 2.32)]      # (a, l, y) del túnel: de la punta que se prende a la recámara
def curva(P, k=6):
    """los mismos puntos unidos con una curva suave, `k` pasos por tramo: una mecha es cordón, no varilla doblada"""
    P = np.asarray(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); u = (np.arange(k) / k)[:, None]
    return [tuple(q) for a, b, c, d in zip(Q, Q[1:], Q[2:], Q[3:]) for q in .5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u ** 2 + (3 * b - a - 3 * c + d) * u ** 3)] + [tuple(P[-1])]
MECHA = curva(MECHA)
def cordon(s, P, r, luz=(168, 140, 98), nombre="cuerda", paso=None):
    """cordón torcido por los puntos P (yd): tubo de 8 caras con las hebras pintadas en diagonal"""
    yy, xx = np.mgrid[:64, :64]; h = .55 + .45 * np.abs(np.sin((xx + yy) / 64 * np.pi * 2)); c = s.textura(Image.fromarray((np.array(luz) * h[..., None]).astype(np.uint8)), "cordon_" + nombre, .9); P = np.asarray(P, float); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; f = np.eye(3)[np.argmin(abs(T).max(0))]; W = np.cross(T, f); W /= np.linalg.norm(W, axis=1)[:, None]; V = np.cross(T, W); g = np.linspace(0, 2 * np.pi, 9); r = np.broadcast_to(r, len(P))[:, None, None]
    largo = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; malla_reja(s, P[:, None] + r * (np.cos(g)[None, :, None] * W[:, None] + np.sin(g)[None, :, None] * V[:, None]), np.stack(np.meshgrid(g / 6.283, largo / (paso or 4 * float(r.min()))), -1), c, nombre)
def mecha():
    """la mecha del cañón, en coordenadas del camarote menos `tun(9.9, .2)`; la cuerda de la campana; el punto que corre por la mecha"""
    o = tun(9.9, .2)
    s, v = nuevo(); yy, xx = np.mgrid[:64, :64]; h = .62 + .38 * np.abs(np.sin((xx + yy) / 64 * np.pi * 2)); c = s.textura(Image.fromarray((np.array((132, 104, 68)) * h[..., None]).astype(np.uint8)), "mecha", .9); P = np.array([tun(*q) - o for q in MECHA]); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; W = np.cross(T, tun(10, 1, 1) - tun(10, 0, 1)); W /= np.linalg.norm(W, axis=1)[:, None]; V = np.cross(T, W); g = np.linspace(0, 2 * np.pi, 9); R = P[:, None] + .015 * (np.cos(g)[None, :, None] * W[:, None] + np.sin(g)[None, :, None] * V[:, None])
    largo = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; malla_reja(s, R, np.stack(np.meshgrid(g / 6.283, largo / .06), -1), c, "mecha"); dobles(s); s.guarda(A + "/set/mecha.glb")
    for i in range(len(P) - 1):      # un tramo por paso: el que ya quemó la chispa se quita (canon)
        s, v = nuevo(); c = s.textura(Image.fromarray((np.array((132, 104, 68)) * h[..., None]).astype(np.uint8)), "mecha", .9); malla_reja(s, R[i:i + 2], np.stack(np.meshgrid(g / 6.283, largo[i:i + 2] / .06), -1), c, "mecha"); dobles(s); s.guarda(A + f"/set/mecha_{i:02d}.glb")
    s, v = nuevo(); cordon(s, [(0, -.585 * k / 12, 0) for k in range(13)], .024); dobles(s); s.guarda(A + "/set/cuerda.glb")      # del badajo a la mano
    s, v = nuevo(); cordon(s, [(.018 * math.sin(k / 13 * 5), -.60 * k / 13, .022 * math.sin(k / 13 * 4)) for k in range(14)], .024, nombre="cola"); K = np.linspace(0, np.pi, 9); cordon(s, [(-.017, -.62 - .055 * -math.cos(q) - .02, -.017) for q in K], np.sin(K) * .052 + .004, nombre="nudo", paso=.07); cordon(s, [(-.017, -.68 - .008 * q, -.017) for q in range(9)], np.linspace(.018, .034, 9), nombre="borla", paso=.07); dobles(s); s.guarda(A + "/set/cuerda_cola.glb")      # lo que sobra, colgando de la mano
    s, v = nuevo(); cordon(s, [(-.06 + .02 * k, 0, 0) for k in range(7)], .026, nombre="agarre"); dobles(s); s.guarda(A + "/set/cuerda_mano.glb")      # el tramo que va dentro del puño: con él la mano se cierra
    s, v = nuevo(); m = s.textura(Image.new("RGB", (8, 8), (255, 214, 130)), "chispa"); s.J["materials"][m].update(emissiveFactor=[1, 1, 1], emissiveTexture=s.J["materials"][m]["pbrMetallicRoughness"]["baseColorTexture"]); viga(s, (0, -.012, 0), (0, .012, 0), .024, .024, m, 1., "chispa", (1, 0, 0)); s.guarda(A + "/set/chispa_mecha.glb")
def hielo():
    """picos de hielo: prismas torcidos con punta, base en el origen, 1 yd de alto (la capa los estira)"""
    r = np.random.default_rng(9); H, W = 256, 128; y = np.linspace(1, 0, H)[:, None]; im = np.stack([90 + 120 * y ** 1.4 + 0 * np.zeros((H, W)), 150 + 90 * y, 205 + 48 * y], -1).astype(np.float32) if 0 else np.dstack([np.repeat(q, W, 1) for q in (88 + 125 * y ** 1.4, 150 + 92 * y, 208 + 46 * y)]).astype(np.float32)
    for _ in range(60): x0, y0, l = r.integers(W), r.integers(H), r.integers(20, 90); xs = np.clip((x0 + np.arange(l) * r.uniform(-.4, .4)).astype(int), 0, W - 1); ys = np.clip(y0 + np.arange(l), 0, H - 1); im[ys, xs] = im[ys, xs] * .5 + 128
    for k in range(6):
        s, v = nuevo(); m = s.textura(Image.fromarray(im.clip(0, 255).astype(np.uint8)), "hielo", .12); s.J["materials"][m].update(emissiveFactor=[.10, .17, .26], emissiveTexture=s.J["materials"][m]["pbrMetallicRoughness"]["baseColorTexture"])
        for j in range(4):
            n = 6; a0 = r.uniform(0, 1); an = np.linspace(0, 2 * np.pi, n + 1) + a0; b = np.array([r.uniform(-.42, .42) * (j > 0), 0, r.uniform(-.3, .3) * (j > 0)]); h = 1. if j == 0 else r.uniform(.35, .75); R = r.uniform(.17, .25) * (1 if j == 0 else .75); inc = np.array([r.uniform(-.2, .2), 0, r.uniform(-.2, .2)]) + b * .5; L = [(1.0, -.06), (1.06, .22), (.86, .66), (.0, 1.)]; f = r.uniform(.8, 1.2, n); f = np.r_[f, f[:1]]
            G = np.stack([np.stack([b[0] + inc[0] * q * h + np.cos(an) * R * c * f, np.full(n + 1, q * h), b[2] + inc[2] * q * h + np.sin(an) * R * c * f], -1) for c, q in L], 1)
            for i in range(n):      # caras planas: cada lado con su normal
                q = G[i:i + 2]; t = np.stack([np.stack([np.full(4, (i + e) / n), 1 - np.array([z for _, z in L])], -1) for e in (0, 1)]); malla_reja(s, q, t, m, "pico", True)
        dobles(s); s.guarda(f"{A}/set/hielo_{k}.glb")
def fijo():
    s, v = nuevo(); muro = s.textura(tx("deadminecarvedlog", c=(.42, .34, .27)), "muro_fondo"); palo = s.textura(tx("deadminecarvedlog", c=(.64, .50, .36)), "palo_obra")
    # al fondo del cuarto del cañón el GLB se acaba: mamparo de vigas con sus puntales, piso y techo que siguen
    a0 = 15.5
    for i in range(24): viga(s, tun(a0, -11.5 + i, -1), tun(a0 + .1 * (i % 3), -11.5 + i, 17.5), 1.02, .5, muro, 2.2, "mamparo_mina", tuple(LA))
    for h in (1.6, 6., 10.4): viga(s, tun(a0 - .5, -12, h), tun(a0 - .5, 12, h), .55, .5, palo, 1.4, "travesano")
    for l in (-6.5, 0, 6.5): viga(s, tun(a0 - .85, l, -.5), tun(a0 - .85, l, 15), .7, .7, palo, 1.4, "puntal", tuple(LA))
    for l in (-10.6, 10.6):
        for i in range(9): viga(s, tun(11 + i * .52, l, -1), tun(11 + i * .52, l, 17), .5, .55, muro, 2.2, 'costado_mina', tuple(AX))
    for i in range(22): viga(s, tun(6 + i * .5, -12, -.12), tun(6 + i * .5, 12, -.12), .5, .1, muro, 2., "piso_mina"); viga(s, tun(6 + i * .5, -12, 14.6), tun(6 + i * .5, 12, 14.6), .5, .4, muro, 2., "techo_mina")
    T = "freestandingtorch01.glb"; lo, hi = viste.caja(CR + T); k = 1.9 / (hi[1] - lo[1])
    def nodo(n, p): s.J["nodes"].append(dict(name=n, translation=[float(q) for q in p])); s.J["nodes"][0].setdefault("children", []).append(len(s.J["nodes"]) - 1)
    N = [("mina", *tun(13.6, -5.2)), ("mina", *tun(13.6, 5.6)), ("mina", *tun(5.4, -7.6)), ("mue", 118., -30.02, -9.6), ("mue", 118., -29.9, -23.), ("plat", 33.2, .72, 11.), ("plat", 20.0, -.85, .5), ("plat", 31.6, -.12, 1.4), ("plat", 22.2, .32, 21.)]
    PT = [(CR + T, x, y, z) for _, x, y, z in N]
    for g, x, y, z in PT: v.pon(g, x, y - lo[1] * k, z, 0, k)
    if not hasattr(s, "guarda"): raise SystemExit
    # poste de la campana, en la banda de la cubierta
    x, z = 12.2, 25.6; y = sets2.cub(x, z); viga(s, (x, y - .05, z), (x, y + 2.75, z), .20, .20, palo, 1., "poste", (1, 0, 0)); viga(s, (x - .1, y + 2.55, z), (x + 1.0, y + 2.55, z), .15, .15, palo, 1., "brazo"); viga(s, (x, y + 1.9, z), (x + .6, y + 2.5, z), .10, .10, palo, 1., "tornapunta"); print("campana cuelga de", (x + .8, round(y + 2.48, 3), z))
    v.pon(CR + "deadminecannonballstack.glb", *(tun(7.2, 5.2)), 20, .8, apoya=False); v.pon("world/generic/human/passivedoodads/deadminepowderkeg/deadminepowderkeg.glb", *(tun(7.0, -5.0)), 30, 1.05)
    ya = {}      # las llamas: un triángulo de 1 cm con nombre en la punta de cada antorcha (luces_mundo no ve los nodos vacíos: las nueve estaban apagadas)
    for n, x, y, z in N: i = ya[n] = ya.get(n, -1) + 1; q = (float(x), float(y) + 1.82, float(z)); s.malla(np.array([[*q], [q[0] + .01, *q[1:]], [q[0], q[1] + .01, q[2]]]), np.tile([0, 1., 0], (3, 1)), np.zeros((3, 2)), np.array([[0, 1, 2]]), palo, f"{n}_{i}")
    v.cierra(); dobles(s); s.guarda(A + "/set/canon_set.glb")
    import json, struct; f = A + "/set/canon_set.glb"; b = open(f, "rb").read(); m = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + m]); r = b[20 + m:]
    # la antorcha del juego trae una tarjeta de resplandor (dos triángulos con textura de 32 px) que aquí salía como rectángulo amarillo: fuera
    ancho = lambda q: (lambda a: a["max"][0] - a["min"][0])(j["accessors"][q["primitives"][0]["attributes"]["POSITION"]])
    halo = {i for i, q in enumerate(j["meshes"]) if ancho(q) > 100 and j["accessors"][q["primitives"][0]["indices"]]["count"] == 6 * len(N)}; assert len(halo) == 1, halo
    for q in j["nodes"]:
        if q.get("mesh") in halo: q.pop("mesh")
    t = json.dumps(j).encode(); t += b" " * (-len(t) % 4); open(f, "wb").write(b[:8] + struct.pack("<II", 20 + len(t) + len(r), len(t)) + b"JSON" + t + r)
if __name__ == "__main__":
    for q in sys.argv[1:] or ("puertas", "canon", "tablas", "mazo", "campana", "mecha", "hielo", "fijo"): globals()[q]()
