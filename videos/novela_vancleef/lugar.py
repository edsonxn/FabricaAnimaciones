# -*- coding: utf-8 -*-
"""Lugares REALES del mapa: junta terreno, edificios y doodads de una casilla exportada con wow.export en UN GLB recortado (CPU, sin Blender).
lugar.arma("colina", (PX, PZ), R=70, lejos=230) → set/<n>.glb + set/<n>_alto.npz (alturas del suelo). El centro queda en x = z = 0 y el suelo de ahí en y = 0."""
import csv, json, math, os, sys, collections, functools, numpy as np
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A); import sets1
from sets1 import nuevo, WX
E = "C:/tmp_gavilan/export"; ADT = E + "/maps/azeroth"; MAX = 17066.0 + 2 / 3; T = 1600 / 3; C = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0.]])     # C: (x, y, z) z arriba → y arriba
def rx(g): c, s = math.cos(math.radians(g)), math.sin(math.radians(g)); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def ry(g): c, s = math.cos(math.radians(g)), math.sin(math.radians(g)); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def rz(g): c, s = math.cos(math.radians(g)), math.sin(math.radians(g)); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.]])
def quat(w, x, y, z): return np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
@functools.lru_cache(None)
def mtl(f):
    r, k = {}, None
    for l in open(f, encoding="utf8"):
        if l.startswith("newmtl"): k = l.split(None, 1)[1].strip()
        elif l.startswith("map_Kd"): r[k] = os.path.normpath(os.path.join(os.path.dirname(f), l.split(None, 1)[1].strip()))
    return r
@functools.lru_cache(None)
def obj(f):
    """[(grupo, textura, mezcla, P, N, U)] por triángulos sueltos"""
    V, VT, VN, L, g, m = [], [], [], [], "", ""
    for l in open(f, encoding="utf8"):
        if l.startswith("v "): V.append(l[2:].split())
        elif l.startswith("vt"): VT.append(l[3:].split()[:2])
        elif l.startswith("vn"): VN.append(l[3:].split())
        elif l.startswith("g "): g = l[2:].strip()
        elif l.startswith("usemtl"): m = l.split(None, 1)[1].strip(); L.append((g, m, []))
        elif l.startswith("f "):
            if not L: L.append((g, m, []))
            L[-1][2].append([[int(q or 0) for q in p.split("/")] for p in l[2:].split()[:3]])
    V, VT, VN = np.array(V, np.float32), np.array(VT, np.float32), np.array(VN, np.float32); mt = mtl(f[:-4] + ".mtl") if os.path.exists(f[:-4] + ".mtl") else {}; mez, dentro = collections.defaultdict(int), set()
    try:
        d = json.load(open(f[:-4] + ".json", encoding="utf8"))
        if d.get("fileType") == "wmo":
            for q in d["materials"]: mez[str(q["texture1"])] = q["blendMode"]
            pn = collections.defaultdict(list); [pn[q.get("groupName", "")].append(q["flags"]) for q in d["groups"]]; dentro = {n for n, fl in pn.items() if all(x & 0x2000 and not x & 8 for x in fl)}
        else:
            for u in d["skin"]["textureUnits"]:
                if u["materialLayer"] == 0: t = d["textures"][d["textureCombos"][u["textureComboIndex"]]]; mez[str(t["fileDataID"])] = d["materials"][u["materialIndex"]]["blendingMode"]
    except FileNotFoundError: pass
    R = []
    for g, m, F in L:
        if not F: continue
        F = np.array(F); t = mt.get(m, ""); b = mez[os.path.basename(t)[:-4]] if t else 0; R.append((g, t, b, V[F[:, :, 0] - 1], VN[F[:, :, 2] - 1] if len(VN) else None, VT[F[:, :, 1] - 1] if len(VT) else np.zeros((*F.shape[:2], 2), np.float32), any(g.startswith(n) and g[len(n):].isdigit() for n in dentro)))
    return R
def filas(casilla): return list(csv.DictReader(open(f"{ADT}/adt_{casilla}_ModelPlacementInformation.csv", encoding="utf8"), delimiter=";"))
def ruta(base, r): return os.path.normpath(os.path.join(base, r["ModelFile"].replace("\\", "/")))
class Bolsa:
    """triángulos juntos por textura"""
    def __init__(s, c, R): s.c, s.R, s.d = np.array(c), R, collections.defaultdict(list)
    def mete(s, f, M, t, dentro=False, menos=(), sin_tx=()):
        for g, tx, b, P, N, U, inte in obj(f):
            if (inte and not dentro) or b >= 3 or not tx or not os.path.exists(tx) or any(q in g.lower() for q in menos) or any(q in os.path.basename(tx).lower() for q in (*sin_tx, "duskwoodtree01_web")): continue
            p = P @ M.T + t - s.c; k = np.hypot(p[..., 0], p[..., 2]).min(1) < s.R
            if not k.any(): continue
            e = np.cbrt(abs(np.linalg.det(M))); n = N[k] @ M.T / e if N is not None else np.cross(p[k][:, 1] - p[k][:, 0], p[k][:, 2] - p[k][:, 0])[:, None].repeat(3, 1); s.d[(tx, b)].append((p[k], n, U[k]))
    def cierra(s, S, luz=()):
        n = 0
        for (tx, b), L in s.d.items():
            P, N, U = (np.concatenate([q[i] for q in L]).reshape(-1, (3, 3, 2)[i]) for i in range(3)); U = U.copy(); U[:, 1] = 1 - U[:, 1]; V = np.concatenate([P.round(3), N.round(2), U.round(4)], 1).astype(np.float32); W, inv = np.unique(V, axis=0, return_inverse=True); im = Image.open(tx)
            if max(im.size) > 512: im = im.resize([max(1, int(q * 512 / max(im.size))) for q in im.size], Image.LANCZOS)
            m = S.textura(im, "tx_" + os.path.basename(tx)[:-4], .95, alfa=b in (1, 2)); q = S.J["materials"][m]; q["doubleSided"] = True
            if b in (1, 2): q.update(alphaMode="MASK", alphaCutoff=.5)
            nn = W[:, 3:6] / np.maximum(np.linalg.norm(W[:, 3:6], axis=1, keepdims=True), 1e-6); S.malla(W[:, :3], nn, W[:, 6:], inv.reshape(-1, 3), m, "g_" + os.path.basename(tx)[:-4]); n += len(P) // 3
        return n
def teja(n, lado):
    im = np.asarray(Image.open(f"{WX}/tileset/elwynn/{n}.png").convert("RGB").resize((lado, lado), Image.LANCZOS), np.float32) / 255; return im / im.mean((0, 1))
def suelo_cerca(X, Z, muestra, uv=(4.2, 5.)):
    """color del mapa × grano fino: pasto en lo amarillo, empedrado en lo gris; dos escalas para que no se note la repetición"""
    c = muestra(X, Z); mx, mn = c.max(-1), c.min(-1); gris = np.clip(((1 - (mx - mn) / np.maximum(mx, .01)) - .5) / .18, 0, 1)[..., None]; ppy = X.shape[1] / (X.max() - X.min()); L = []
    for t, e in (("elwynndirtbase", uv[0]), ("elwynngrassbase", uv[0] * 1.7), ("elwynncobblestonebase", uv[1])):
        n = int(e * ppy); q = teja(t, n); i, j = np.indices(X.shape); L.append(q[i % n, j % n])
    grano = L[0] * .5 + L[1].mean(-1, keepdims=True) * .5; return np.clip(c * (grano ** .55 * (1 - gris) + L[2] ** 1.1 * gris) * 1.02, 0, 1)
SECO = .60      # saturación del pasto (1 = el amarillo canario del mapa; con luz real se veía de plástico)
# recortes (x0, y0, x1, y1 en sexcentésimas) de las matas propias de Páramos de Poniente y su alto en yardas
MATAS = [((2, 25, 152, 222), .62), ((455, 14, 596, 298), .72), ((305, 300, 446, 448), .46), ((305, 300, 446, 448), .40), ((455, 14, 596, 298), .55), ((158, 228, 298, 448), .5)]
def matas(S, alt, muestra, R=48, n=5200, limpio=()):
    """matitas cruzadas donde el suelo es pasto; limpio = [(x, z, radio)] sin matas (olla, mesa, paso de la gente)"""
    im = Image.open(WX + "/world/nodxt/detail/westfalldetaildoodads01.png"); a = np.asarray(im, np.float32); l = a[..., :3] @ np.array([.3, .59, .11], np.float32); a[..., :3] = (l[..., None] + (a[..., :3] - l[..., None]) * .74) * 1.45; m = S.textura(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), "matas", .95, alfa=True); q = S.J["materials"][m]; q.update(doubleSided=True, alphaMode="MASK", alphaCutoff=.42)
    r = np.random.default_rng(4); x, z = r.uniform(-R, R, (2, n)); g = np.sin(x * .31 + 1.7 * np.sin(z * .13)) + np.sin(z * .27 + 2 * np.sin(x * .11)); c = muestra(x[None], z[None])[0]; k = (g > r.uniform(-1.3, 1.6, n)) & ((c.max(-1) - c.min(-1)) / np.maximum(c.max(-1), .01) > .33)
    for q in limpio: k &= np.hypot(x - q[0], z - q[1]) > q[2] if len(q) == 3 else ~((x > q[0]) & (x < q[1]) & (z > q[2]) & (z < q[3]))      # (x, z, radio) o (x0, x1, z0, z1)
    x, z = x[k], z[k]; y = alt(x, z); P, N, U, I = [], [], [], []
    for i in range(len(x)):
        (x0, y0, x1, y1), h = MATAS[r.integers(len(MATAS))]; h *= r.uniform(.75, 1.2); w = h * (x1 - x0) / (y1 - y0) / 2; t = r.uniform(0, 3.14)
        for b in (t, t + 1.57):
            c_, s_ = math.cos(b) * w, math.sin(b) * w; o = len(P); P += [[x[i] - c_, y[i] - .03, z[i] - s_], [x[i] + c_, y[i] - .03, z[i] + s_], [x[i] + c_, y[i] + h, z[i] + s_], [x[i] - c_, y[i] + h, z[i] - s_]]; N += [[0, 1, 0]] * 4; U += [[x0 / 600, y1 / 600], [x1 / 600, y1 / 600], [x1 / 600, y0 / 600], [x0 / 600, y0 / 600]]; I += [[o, o + 1, o + 2], [o, o + 2, o + 3]]
    S.malla(P, N, U, I, m, "matas"); print(len(x), "matas")
def arma(nombre, centro, R=70, lejos=230, casillas=(), fuera=(), dentro=(), menos_m2=(), px=4096, tinte=(1, 1, 1), extra=None, limpio=(), gira=0, nivel=None, sin_grupos=(), obras=None):
    # gira = grados que se voltea TODO el lugar alrededor del centro (para que una puerta real quede donde ya llegan los actores) · nivel = (x, z) del punto que queda en y = 0 · sin_grupos = partes de un edificio que no se ven (cuevas de abajo)
    RG = ry(gira); RI = RG.T
    cx, cz = MAX - centro[0], MAX - centro[1]; S, v = nuevo(); tz, tex = [], {}
    for t in casillas:
        if not os.path.exists(f"{ADT}/adt_{t}.obj"): print("falta casilla", t); continue
        for g, tx, b, P, N, U, _ in obj(f"{ADT}/adt_{t}.obj"): tz.append((t, P, N, U))
        i, j = map(int, t.split("_")); im = Image.open(f"{ADT}/tex_{t}.png").convert("RGB"); tex[t] = im
    TP = np.concatenate([q[1] for q in tz]); pts = TP.reshape(-1, 3); nx, nz = (RI @ np.array([nivel[0], 0, nivel[1]]))[[0, 2]] if nivel else (0, 0); k = np.hypot(pts[:, 0] - cx - nx, pts[:, 2] - cz - nz).argsort()[:6]; cy = float(pts[k, 1].mean()); c = np.array([cx, cy, cz])
    ori = {t: (max(q[1][..., 0].max() for q in tz if q[0] == t), max(q[1][..., 2].max() for q in tz if q[0] == t)) for t in tex}; arr = {t: np.asarray(im, np.float32) / 255 for t, im in tex.items()}
    def muestra(X, Z):
        from scipy.ndimage import map_coordinates as mc
        X, Z = X * RI[0, 0] + Z * RI[0, 2], X * RI[2, 0] + Z * RI[2, 2]; o = np.zeros((*X.shape, 3), np.float32) + np.array((.62, .46, .12), np.float32)
        for t, (x0, z0) in ori.items():
            u, w = (x0 - (X + cx)) / T, (z0 - (Z + cz)) / T; m = (u >= 0) & (u <= 1) & (w >= 0) & (w <= 1)
            if m.any(): o[m] = np.stack([mc(arr[t][..., q], [w[m] * 2047, u[m] * 2047], order=1, mode="nearest") for q in range(3)], -1)
        g = o @ np.array([.3, .59, .11], np.float32); return (g[..., None] + (o - g[..., None]) * SECO) * np.array(tinte, np.float32)
    LC = R * 1.0; g = np.linspace(-LC, LC, px); X, Z = np.meshgrid(g, g); q = np.zeros((px, px, 3), np.uint8)
    for a in range(0, px, 512): pass
    q = (suelo_cerca(X, Z, muestra) * 255).astype(np.uint8); mc_ = S.textura(Image.fromarray(q), "suelo_cerca", .97); g = np.linspace(-lejos, lejos, 1024); XL, ZL = np.meshgrid(g, g); ml = S.textura(Image.fromarray((np.clip(muestra(XL, ZL), 0, 1) * 255).astype(np.uint8)), "suelo_lejos", .97)
    P = (TP - c) @ RG.T; N = np.concatenate([q[2] if q[2] is not None else np.zeros_like(q[1]) for q in tz]) @ RG.T; r = np.abs(P[..., [0, 2]]).max(-1); ce = r.max(1) <= LC; le = ~ce & (r.min(1) <= lejos)
    for m, mat, lado, n in ((ce, mc_, LC, "suelo_cerca"), (le, ml, lejos, "suelo_lejos")):
        V = np.concatenate([P[m].reshape(-1, 3), N[m].reshape(-1, 3)], 1).round(3); W, inv = np.unique(V, axis=0, return_inverse=True); U = (W[:, [0, 2]] / lado + 1) / 2; S.malla(W[:, :3], W[:, 3:], U, inv.reshape(-1, 3), mat, n)
    from scipy.interpolate import LinearNDInterpolator as LI
    p = P[ce].reshape(-1, 3); p = np.unique(p.round(3), axis=0); g = np.arange(-LC, LC + .1, 1.); GX, GZ = np.meshgrid(g, g); H = LI(p[:, [0, 2]], p[:, 1], fill_value=0)(GX, GZ); np.savez_compressed(f"{A}/set/{nombre}_alto.npz", H=H.astype(np.float32), x0=-LC, paso=1., c=c)
    matas(S, alto(nombre), muestra, limpio=limpio)
    BC, BL = Bolsa(c, R), Bolsa(c, lejos); cuenta = collections.Counter()
    for t in tex:
        base = ADT; vis = set()
        for w in filas(t):
            f = ruta(base, w); n = os.path.basename(f)[:-4]; po = np.array([MAX - float(w["PositionX"]), float(w["PositionY"]), MAX - float(w["PositionZ"])]); d = math.hypot(po[0] - cx, po[2] - cz); k = (n, tuple(po.round(1)))
            if k in vis or not os.path.exists(f) or any(q in n for q in fuera): continue
            vis.add(k); e = float(w["ScaleFactor"] or 1) or 1; Rb = rz(90 + float(w["RotationY"])) @ ry(float(w["RotationX"])) @ rx(float(w["RotationZ"])); M = RG @ C @ Rb @ C.T * e; po = RG @ (po - c) + c
            if w["Type"] == "wmo":
                if d > (obras or lejos): continue      # obras: más allá está la sierra; las casas asomaban como losas sueltas en el cerro
                abre = any(q in n for q in dentro); BL.mete(f, M, po, abre, sin_grupos); cuenta["wmo " + n] += 1; h = f[:-4] + "_ModelPlacementInformation.csv"
                if os.path.exists(h) and d < R * 1.6:
                    bb = [np.concatenate([q[3].reshape(-1, 3) for q in obj(f) if q[6]])] if any(q[6] for q in obj(f)) else []; lo, hi = (bb[0].min(0) - .1, bb[0].max(0) + .1) if bb else (None, None)
                    for y in csv.DictReader(open(h, encoding="utf8"), delimiter=";"):
                        g2 = ruta(os.path.dirname(f), y)
                        if not os.path.exists(g2) or any(q in g2.lower() for q in menos_m2): continue
                        D = C @ np.array([float(y["Position" + q]) for q in "XYZ"]); e2 = float(y["ScaleFactor"] or 1); Q = C @ quat(*[float(y["Rotation" + q]) for q in "WXYZ"]) @ C.T * e2
                        if lo is not None and not abre and ((D > lo) & (D < hi)).all(): continue
                        BC.mete(g2, M @ Q, po + M @ D)
            elif d < R * (1.0 if e < 3 else 1.2) or ("tree" in n and d < min(lejos * .8, obras or 1e9)):
                if any(q in n for q in menos_m2): continue
                (BL if "tree" in n else BC).mete(f, M, po, sin_tx=("gryphon_skin", "124303", "124306") if "gryphonroost" in n else ()); cuenta["m2"] += 1
    if extra: extra(S, v, c)
    n = BC.cierra(S) + BL.cierra(S); v.cierra() if v.__dict__.get("L") or extra else None; S.guarda(f"{A}/set/{nombre}.glb"); print(nombre, n // 1000, "mil triángulos", dict(cuenta), "centro", c.round(1)); return c
def alto(nombre):
    d = np.load(f"{A}/set/{nombre}_alto.npz"); H, x0 = d["H"], float(d["x0"])
    from scipy.ndimage import map_coordinates as mc
    return lambda x, z: mc(H, [np.atleast_1d(z) - x0, np.atleast_1d(x) - x0], order=1, mode="nearest").reshape(np.shape(x))
# 27-dic: la entrada de las Minas es el GRANERO (az_deadmines), no la casa de dos pisos. El pueblo va girado para que su puerta quede en (34.6, 2.9), donde ya llegaban los actores
ARROYO = dict(centro=(15542.35, 28106.9), R=85, lejos=230, casillas=("29_52", "28_52"), dentro=("",), sin_grupos=("cave1_", "cave2_", "mineshaft"), menos_m2=("bird",), gira=-90, nivel=(27, 3))
COLINA = dict(centro=(16058., 27590.), R=75, lejos=240, obras=122, casillas=("30_51", "29_51"))
FINCA = dict(centro=(16024.6, 27178.), R=75, lejos=240, casillas=("30_50", "30_51", "29_50", "29_51"), dentro=("westfall_humantwostory",), menos_m2=("bird", "butterfly"))      # granja de Saldean: camino de noche y cocina
if __name__ == "__main__":
    for q in sys.argv[1:]: arma(q, **dict(arroyo=ARROYO, colina=COLINA, finca=FINCA)[q])
