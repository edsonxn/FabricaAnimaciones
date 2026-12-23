# -*- coding: utf-8 -*-
"""Viste escenarios chicos hechos con piezas del juego (kit novelero): mucho detalle con pocas mallas.
    from viste import Viste; w = Viste(s, WX)            # s = Set (arma_set.py)
    w.pon("ruta/a/pieza.glb", x, y, z, giro, esc, incl)   # relleno: al cerrar se funde en UNA malla por textura
    w.regados([glb…], n, alt, zona, semilla, esc, libre)  # maleza, piedras, hongos sobre el terreno
    w.lejos([glb…], n, alt, r0, r1, semilla, esc, libre)  # 2.ª y 3.ª línea de árboles o casas: tarjetas cruzadas, 4 triángulos cada una
    w.luces([(x, y, z, giro)…])                           # ventanas encendidas a lo lejos
    w.cierra()
Una pieza también puede salir de otro escenario ya armado: "…/set/choza.glb#duskwoodtree06" (nombre del nodo). abre(glb) → Set con ese escenario
dentro, para vestirlo sin volver a armarlo; altura(glb) → alt(x, z) leída de su malla «suelo».
Lo que la dirección busca por nombre (faroles, velas, leña, mesas, sillas) se pone con s.pon, no aquí."""
import hashlib, io, math, os, re, sys
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from recorta_wmo import leer, datos

def _m(n):
    if "matrix" in n: return np.array(n["matrix"], float).reshape(4, 4).T
    x, y, z, w = n.get("rotation", [0, 0, 0, 1]); m = np.eye(4)
    m[:3, :3] = np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]]) * np.array(n.get("scale", [1, 1, 1]), float)
    m[:3, 3] = n.get("translation", [0, 0, 0]); return m
def _eje(e, g):
    x, y, z = e; c, s = math.cos(math.radians(g)), math.sin(math.radians(g)); k = 1 - c
    return np.array([[c+x*x*k, x*y*k-z*s, x*z*k+y*s], [y*x*k+z*s, c+y*y*k, y*z*k-x*s], [z*x*k-y*s, z*y*k+x*s, c+z*z*k]])
def giro3(giro=0, incl=(0, 0)): return _eje((0, 1, 0), giro) @ _eje((1, 0, 0), incl[0]) @ _eje((0, 0, 1), incl[1])

_C = {}
def piezas(ruta, oculta="housesmoke"):
    """[(P, N, U, I, material)] del GLB ya con sus nodos; material = (imagen en bytes, modo alfa, corte, dos caras, color)"""
    k = (ruta, oculta)
    if k in _C: return _C[k]
    arch, _, sub = ruta.partition("#"); j, B = leer(arch); L = []; reo = re.compile(oculta, re.I) if oculta else None
    def d(i): a = j["accessors"][i]; v = datos(j, B, i); return v / float(np.iinfo(v.dtype).max) if a.get("normalized") else v.astype(float)
    def mat(i):
        if i is None: return (None, "OPAQUE", .5, False, (1, 1, 1))
        m = j["materials"][i]; q = m.get("pbrMetallicRoughness", {}); t = q.get("baseColorTexture"); im = None
        if t and j.get("images"):
            x = j["textures"][t["index"]]; f = x.get("source", next((e["source"] for e in x.get("extensions", {}).values() if "source" in e), 0)); v = j["bufferViews"][j["images"][f]["bufferView"]]; o = v.get("byteOffset", 0); im = bytes(B[o:o + v["byteLength"]])
        return (im, m.get("alphaMode", "OPAQUE"), m.get("alphaCutoff", .5), m.get("doubleSided", False), tuple(q.get("baseColorFactor", (1, 1, 1))[:3]))
    def rec(i, Q):
        n = j["nodes"][i]
        if reo and reo.search(n.get("name", "")): return
        Q = Q @ _m(n)
        if "mesh" in n:
            for p in j["meshes"][n["mesh"]]["primitives"]:
                a = p["attributes"]; P = d(a["POSITION"]); N = d(a["NORMAL"]) if "NORMAL" in a else np.tile([0., 1, 0], (len(P), 1)); U = d(a["TEXCOORD_0"]) if "TEXCOORD_0" in a else np.zeros((len(P), 2)); I = datos(j, B, p["indices"]).ravel().astype(np.uint32) if "indices" in p else np.arange(len(P), dtype=np.uint32)
                G = np.linalg.inv(Q[:3, :3]).T; N = N @ G.T; N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
                if np.linalg.det(Q[:3, :3]) < 0: I = I.reshape(-1, 3)[:, ::-1].ravel()
                L.append((P @ Q[:3, :3].T + Q[:3, 3], N, U, I, mat(p.get("material"))))
        for h in n.get("children", []): rec(h, Q)
    raiz = j["scenes"][j.get("scene", 0)]["nodes"]
    if sub: raiz = next(n["children"] for n in j["nodes"] if n.get("name") == sub and n.get("children"))      # la pieza sin su posición en aquel escenario
    for i in raiz: rec(i, np.eye(4))
    _C[k] = L; return L
def caja(ruta, oculta="housesmoke"): v = np.concatenate([p[0] for p in piezas(ruta, oculta)]); return v.min(0), v.max(0)

def abre(ruta, Set):
    """Set (arma_set) con un escenario ya armado dentro"""
    s = Set(); j, B = leer(ruta); s.J = j; b = bytes(B); b += b"\0" * (-len(b) % 4); s.B = [b]; s.n = len(b); s.ex = set(j.get("extensionsUsed", []))
    for im in j["images"]: im.pop("name", None)
    return s
def altura(ruta, nombre="suelo"):
    j, B = leer(ruta); p = j["meshes"][next(n["mesh"] for n in j["nodes"] if n.get("name") == nombre)]["primitives"][0]; P = datos(j, B, p["attributes"]["POSITION"]); w = int(np.argmax(np.diff(P[:, 0]) < 0)) + 1; h = len(P) // w; Y = P[:, 1].reshape(h, w); x0, z0, dx, dz = P[0, 0], P[0, 2], P[1, 0] - P[0, 0], P[w, 2] - P[0, 2]
    def alt(X, Z):
        a, b = np.clip((np.asarray(X) - x0) / dx, 0, w - 1.001), np.clip((np.asarray(Z) - z0) / dz, 0, h - 1.001); i, k = a.astype(int), b.astype(int); a, b = a - i, b - k
        return (Y[k, i] * (1 - a) + Y[k, i + 1] * a) * (1 - b) + (Y[k + 1, i] * (1 - a) + Y[k + 1, i + 1] * a) * b
    return alt

_I = {}
def _foto(im, lado):
    k = (hashlib.md5(im).digest(), lado)
    if k not in _I: f = Image.open(io.BytesIO(im)).convert("RGBA"); f.thumbnail((lado * 2, lado * 2)); _I[k] = np.asarray(f)
    return _I[k]
def tarjeta(ruta, alto=640, luz=(-.5, .7, .5), giro=0, oculta="housesmoke", oscuro=.8):
    """retrato del modelo con transparencia, visto de frente (+z): (imagen RGBA, ancho, alto, x0, y0 en yardas)"""
    R = giro3(giro); L = piezas(ruta, oculta); V = np.concatenate([p[0] for p in L]) @ R.T; a, b = V.min(0), V.max(0); a[1] = max(a[1], 0); W, H = b[0] - a[0], b[1] - a[1]; k = alto * 2 / max(H, W * .6, 1e-3); h, w = max(8, int(H * k)), max(8, int(W * k)); r = np.random.default_rng(1); X, Y, Z, C = [], [], [], []; l = np.array(luz) / np.linalg.norm(luz)
    for P, N, U, I, (im, modo, corte, _, col) in L:
        P, N = P @ R.T, N @ R.T; T = I.reshape(-1, 3); A, Bb, Cc = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]; ar = np.linalg.norm(np.cross((Bb - A)[:, :2], (Cc - A)[:, :2]), axis=-1) / 2 if False else np.abs(np.cross((Bb - A)[:, :2], (Cc - A)[:, :2])) / 2
        n = np.clip((ar * k * k * 2.2).astype(int) + 1, 1, 400000); q = np.repeat(np.arange(len(T)), n); u, v = r.random(len(q)), r.random(len(q)); f = u + v > 1; u[f], v[f] = 1 - u[f], 1 - v[f]; w3 = np.stack([1 - u - v, u, v], -1)
        p = sum(P[T[q, i]] * w3[:, i:i+1] for i in range(3)); t = sum(U[T[q, i]] * w3[:, i:i+1] for i in range(3)); nn = sum(N[T[q, i]] * w3[:, i:i+1] for i in range(3)); s = .55 + .45 * np.abs(nn @ l)
        if im: g = _foto(im, alto); c = g[(t[:, 1] % 1 * g.shape[0]).astype(int) % g.shape[0], (t[:, 0] % 1 * g.shape[1]).astype(int) % g.shape[1]].astype(float)
        else: c = np.full((len(q), 4), 255.) * [*col, 1]
        ok = (c[:, 3] > corte * 255) | (modo == "OPAQUE"); x = ((p[:, 0] - a[0]) * k).astype(int); y = ((b[1] - p[:, 1]) * k).astype(int); ok &= (x >= 0) & (x < w) & (y >= 0) & (y < h); X.append(x[ok]); Y.append(y[ok]); Z.append(p[ok, 2]); C.append(c[ok, :3] * s[ok, None] * oscuro)
    X, Y, Z, C = map(np.concatenate, (X, Y, Z, C)); o = np.argsort(Z, kind="stable"); F = np.zeros((h, w, 4)); F[Y[o], X[o], :3] = C[o]; F[Y[o], X[o], 3] = 255
    im = Image.fromarray(F.astype(np.uint8)); A = im.getchannel("A").filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3)); fo = im.convert("RGB"); base = fo                       # el color se corre hacia afuera: sin halo en el borde
    for z in (1, 2, 4, 8, 16, 32): m = np.asarray(im.getchannel("A").filter(ImageFilter.GaussianBlur(z)), float)[..., None]; c = np.asarray(fo.filter(ImageFilter.GaussianBlur(z)), float) * 255 / np.maximum(m, 1); vacio = np.asarray(im.getchannel("A"))[..., None] == 0; F[..., :3] = np.where(vacio & (m > 6) & (F[..., :3].sum(-1, keepdims=True) == 0), np.clip(c, 0, 255), F[..., :3])
    im = Image.fromarray(np.clip(F[..., :3], 0, 255).astype(np.uint8)).convert("RGBA"); im.putalpha(A); return im.resize((w // 2, h // 2), Image.LANCZOS), W, H, a[0], a[1]

_J, _D = {}, {}
def _nodos(q):
    if q not in _J: _J[q] = leer(q)[0]["nodes"]
    return _J[q]
def _busca(raiz, g):
    """índice por nombre corto de una carpeta de modelos"""
    if raiz not in _D: _D[raiz] = {f[:-4].lower(): os.path.join(b, f) for b, _, fs in os.walk(raiz) for f in fs if f.lower().endswith(".glb")}
    return _D[raiz].get(g.lower())
class Viste:
    """base: GLB del escenario sin vestir (para apoyar cosas encima de sus muebles). sitios: carpetas y escenarios donde buscar piezas por nombre corto"""
    def __init__(s, set_, wx, base=None, sitios=()): s.s, s.wx, s.G, s.T, s.n, s.falta, s.sitios, s.bb = set_, wx, {}, {}, 0, set(), sitios, []; s.tri = [p[0][p[3].reshape(-1, 3)] for p in piezas(base, None)] if base else []
    def ruta(s, g):
        if os.path.isabs(g): return g
        for q in s.sitios:
            if q.endswith(".glb"):
                if "/" not in g and any(n.get("name") == g and n.get("children") for n in _nodos(q)): return q + "#" + g
            else:
                r = _busca(q, g)
                if r: return r
        r = os.path.join(s.wx, g + ("" if g.endswith(".glb") else ".glb")); return r if os.path.exists(r) else None
    def hay(s, *g):
        """las que existen, como (pieza, factor de tamaño)"""
        return [x for x in ((x, 1.) if isinstance(x, str) else x for x in g) if s.ruta(x[0])]
    def encima(s, x, z, desde):
        """altura de lo primero que hay debajo de (x, desde, z): repisa, mesa, piso"""
        y = []
        while len(s.bb) < len(s.tri): T = s.tri[len(s.bb)]; s.bb.append((T[..., 0].min(), T[..., 0].max(), T[..., 2].min(), T[..., 2].max()) if len(T) else (9e9, -9e9, 0, 0))
        for T, (a, b, c, d) in zip(s.tri, s.bb):
            if not (a <= x <= b and c <= z <= d): continue
            A, B, C = T[:, 0], T[:, 1], T[:, 2]; d = (B[:, 2]-C[:, 2])*(A[:, 0]-C[:, 0]) + (C[:, 0]-B[:, 0])*(A[:, 2]-C[:, 2]); ok = np.abs(d) > 1e-7; e = np.where(ok, d, 1); u = ((B[:, 2]-C[:, 2])*(x-C[:, 0]) + (C[:, 0]-B[:, 0])*(z-C[:, 2])) / e; v = ((C[:, 2]-A[:, 2])*(x-C[:, 0]) + (A[:, 0]-C[:, 0])*(z-C[:, 2])) / e; m = ok & (u >= 0) & (v >= 0) & (u + v <= 1); h = u*A[:, 1] + v*B[:, 1] + (1-u-v)*C[:, 1]; h = h[m & (h <= desde)]
            if len(h): y.append(h.max())
        return float(max(y)) if y else None
    def sobre(s, glb, x, z, desde, giro=0, esc=1, incl=(0, 0), **k):
        """pone la pieza apoyada en lo primero que haya debajo de `desde`"""
        y = s.encima(x, z, desde)
        if y is None: print(f"viste: nada debajo de {glb} en ({x}, {z})"); return
        s.pon(glb, x, y + .005, z, giro, esc, incl, apoya=True, **k)
    def caja(s, g): return caja(s.ruta(g))
    def pon(s, glb, x, y, z, giro=0, esc=1, incl=(0, 0), tinte=1., oculta="housesmoke", apoya=False):
        """apoya: baja (o sube) la pieza para que su punto más bajo quede en y"""
        r = s.ruta(glb)
        if not r: s.falta.add(glb); return
        E = np.array(esc if isinstance(esc, (list, tuple)) else [esc] * 3, float); R = giro3(giro, incl); L = piezas(r, oculta); M = R * E; G = R / E
        if apoya: y -= min((p[0] @ M.T)[:, 1].min() for p in L)
        for P, N, U, I, m in L:
            k = (hashlib.md5(m[0] or b"").hexdigest(), m[1], m[3], str(np.round(tinte, 2)), m[4]); g = s.G.setdefault(k, dict(m=m, t=tinte, P=[], N=[], U=[], I=[], n=0)); n = N @ G.T; n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
            W = P @ M.T + [x, y, z]; s.tri.append(W[I.reshape(-1, 3)]); g["P"].append(W); g["N"].append(n); g["U"].append(U); g["I"].append(I + g["n"]); g["n"] += len(P)
        s.n += 1
    def regados(s, glbs, n, alt, zona, semilla=1, esc=(.8, 1.2), libre=None, hunde=.03, tinte=1., grupos=0, junto=1.2):
        """zona(r) → (x, z) al azar; `grupos` > 0: las piezas salen en manchas de radio `junto`, como crece la maleza"""
        glbs = s.hay(*glbs); r = np.random.default_rng(semilla); C = [zona(r) for _ in range(grupos)] if grupos else None; k = 0; v = 0
        while k < n and v < n * 12:
            v += 1; x, z = (np.array(C[r.integers(len(C))]) + r.normal(0, junto, 2)) if C else zona(r)
            if libre and libre(x, z): continue
            g, q = glbs[r.integers(len(glbs))]; e = r.uniform(*esc) * q; s.pon(g, x, float(alt(np.array(float(x)), np.array(float(z)))) - hunde, z, r.uniform(0, 360), e, tinte=tinte); k += 1
    def lejos(s, glbs, n, alt, r0, r1, semilla=2, esc=(.35, .5), libre=None, hunde=.5, tinte=.8, centro=(0, 0), junta=3.2, cruz=True, mira=False, nombre="lejos"):
        """anillo de tarjetas; mira=True: una sola cara vuelta al centro (casas)"""
        glbs = s.hay(*glbs); r = np.random.default_rng(semilla); V = []; v = 0
        while len(V) < n and v < n * 40:
            v += 1; a, d = r.uniform(0, 2 * math.pi), math.sqrt(r.uniform(r0 * r0, r1 * r1)); x, z = centro[0] + math.cos(a) * d, centro[1] + math.sin(a) * d
            if (libre and libre(x, z)) or any((x - p) ** 2 + (z - q) ** 2 < junta ** 2 for p, q in V): continue
            V.append((x, z)); g, q = glbs[r.integers(len(glbs))]; s.una_tarjeta(g, x, float(alt(np.array(x), np.array(z))) - hunde, z, r.uniform(0, 180) if not mira else math.degrees(math.atan2(centro[0] - x, centro[1] - z)), r.uniform(*esc) * q, tinte, cruz and not mira, nombre)
    def una_tarjeta(s, glb, x, y, z, giro, esc, tinte=.8, cruz=True, nombre="lejos", gira_modelo=0):
        k = (glb, tinte, nombre, gira_modelo)
        if k not in s.T: im, W, H, x0, y0 = tarjeta(s.ruta(glb), giro=gira_modelo, oscuro=tinte); s.T[k] = dict(im=im, W=W, H=H, x0=x0, y0=y0, P=[], N=[], U=[], I=[], n=0)
        t = s.T[k]
        for g in (giro, giro + 90) if cruz else (giro,):
            a = math.radians(g); c, q = math.cos(a), math.sin(a); X0, X1, H = t["x0"] * esc, (t["x0"] + t["W"]) * esc, t["H"] * esc; n = [q * .5, .86, c * .5]
            for u, X in ((0, X0), (1, X1)):
                for v, Y in ((1, 0), (0, H)): t["P"].append([x + X * c, y + Y, z - X * q]); t["N"].append(n); t["U"].append([u, v])
            i = t["n"]; t["I"] += [i, i + 2, i + 1, i + 1, i + 2, i + 3]; t["n"] += 4
    def _mat(s, im, nombre, corte=None, rug=.95, dos=True, brillo=None):
        i = s.s.textura(im, nombre, rug, alfa=corte is not None); m = s.s.J["materials"][i]
        if corte is not None: m["alphaMode"] = "MASK"; m["alphaCutoff"] = corte
        if dos: m["doubleSided"] = True
        if brillo: m["emissiveFactor"] = list(brillo); m["emissiveTexture"] = dict(index=m["pbrMetallicRoughness"]["baseColorTexture"]["index"])
        return i
    def luces(s, L, w=.7, h=1.0, color=(1, .62, .24)):
        """ventanas encendidas: (x, y centro, z, giro) — rectángulos con cruceta que brillan solos"""
        im = np.zeros((96, 64, 3)); im[:] = (255, 176, 84); yy, xx = np.mgrid[0:96, 0:64]; im *= (1 - .45 * np.hypot((xx - 32) / 40, (yy - 55) / 60))[..., None].clip(.2, 1); im[:, 30:34] = 18; im[46:50] = 18; im[:4] = im[-4:] = 18; im[:, :4] = im[:, -4:] = 18; P, N, U, I = [], [], [], []
        for x, y, z, g in L:
            a = math.radians(g); c, q = math.cos(a), math.sin(a); i = len(P)
            for u in (0, 1):
                for v in (1, 0): X, Y = (u - .5) * w, (.5 - v) * h; P.append([x + X * c, y + Y, z - X * q]); N.append([q, 0, c]); U.append([u, v])
            I += [i, i + 1, i + 2, i + 1, i + 3, i + 2]
        s.s.malla(P, N, U, I, s._mat(Image.fromarray(im.astype(np.uint8)), "ventana_lejos", brillo=color), "ventanas_lejos")
    def cierra(s):
        tri = 0
        for k, (n, g) in enumerate(s.G.items()):
            im, modo, corte, dos, col = g["m"]; f = Image.open(io.BytesIO(im)) if im else Image.new("RGB", (8, 8), (255,) * 3); alfa = modo != "OPAQUE"; f = f.convert("RGBA" if alfa else "RGB"); t = np.array(col) * (g["t"] if np.ndim(g["t"]) == 0 else np.r_[g["t"], 1][:len(col)])
            if min(t) < .99 or max(t) > 1.01: a = np.asarray(f, float).copy(); a[..., :3] = np.clip(a[..., :3] * t, 0, 255); f = Image.fromarray(a.astype(np.uint8))
            if max(f.size) > 512: f.thumbnail((512, 512), Image.LANCZOS)
            s.s.malla(np.concatenate(g["P"]), np.concatenate(g["N"]), np.concatenate(g["U"]), np.concatenate(g["I"]), s._mat(f, f"relleno_{k}", (corte if modo == "MASK" else .35) if alfa else None, dos=dos or alfa), f"relleno_{k}"); tri += sum(map(len, g["I"])) // 3
        for (glb, ti, nom, _), t in s.T.items(): s.s.malla(t["P"], t["N"], t["U"], t["I"], s._mat(t["im"], nom, .45), nom); tri += len(t["I"]) // 3
        print(f"viste: {s.n} piezas en {len(s.G)} mallas + {len(s.T)} de tarjetas, {tri / 1000:.0f} mil triángulos" + (f"; faltan: {' '.join(sorted(s.falta))}" if s.falta else ""))
