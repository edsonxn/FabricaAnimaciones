# -*- coding: utf-8 -*-
"""_cpu.py T6 [--t 6 6.5 …] [--paso 1] [--de a] [--a b] [--sal nombre]  → previews/_camara/<T>_cpu.jpg
Visor por CPU (sin GPU ni turno): cámara, terreno, escenarios y modelos REALES con su textura; personajes en pose de enlace (brazos abiertos).
Sirve para encuadre, tamaños y tapados; no trae luces, efectos ni 2D. Tiempos LOCALES de la toma."""
import sys, os, json, math, re, numpy as np, cv2, trimesh
from numba import njit
AQ = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(AQ, "..", "..", ".."))
sys.path.insert(0, os.path.join(RAIZ, "nucleo", "atlas3d"))
import chequeo as Q
W, H = (960, 540) if '--g' in sys.argv else (480, 270)
from _pose import M as MP
VIVO = {}


def cl(k, t, d=0.0):
    return Q.claves(k, t, d)


def aruta(u):
    return os.path.join(RAIZ, u.lstrip("/").replace("/", os.sep))


@njit(cache=True)
def raster(P, UV, T, TX, TI, TO, tex, sh, zb, img, fx, cw, ch, cull):
    for i in range(T.shape[0]):
        a, b, c = T[i]
        z0, z1, z2 = P[a, 2], P[b, 2], P[c, 2]
        if z0 < .006 or z1 < .006 or z2 < .006: continue
        x0, y0 = cw / 2 + fx * P[a, 0] / z0, ch / 2 - fx * P[a, 1] / z0
        x1, y1 = cw / 2 + fx * P[b, 0] / z1, ch / 2 - fx * P[b, 1] / z1
        x2, y2 = cw / 2 + fx * P[c, 0] / z2, ch / 2 - fx * P[c, 1] / z2
        ar = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(ar) < 1e-9 or (cull and ar > 0): continue
        ax, bx = max(0, int(min(x0, x1, x2))), min(cw - 1, int(max(x0, x1, x2)) + 1)
        ay, by = max(0, int(min(y0, y1, y2))), min(ch - 1, int(max(y0, y1, y2)) + 1)
        m = TI[i]; tw, th, off = TX[m, 0], TX[m, 1], TO[m]
        for y in range(ay, by + 1):
            for x in range(ax, bx + 1):
                px, py = x + .5, y + .5
                w0 = ((x1 - px) * (y2 - py) - (x2 - px) * (y1 - py)) / ar
                w1 = ((x2 - px) * (y0 - py) - (x0 - px) * (y2 - py)) / ar
                w2 = 1 - w0 - w1
                if w0 < 0 or w1 < 0 or w2 < 0: continue
                iz = w0 / z0 + w1 / z1 + w2 / z2; z = 1 / iz
                if z >= zb[y, x]: continue
                u = (w0 * UV[a, 0] / z0 + w1 * UV[b, 0] / z1 + w2 * UV[c, 0] / z2) * z
                v = (w0 * UV[a, 1] / z0 + w1 * UV[b, 1] / z1 + w2 * UV[c, 1] / z2) * z
                tx = int((u - math.floor(u)) * tw) % tw; ty = int((v - math.floor(v)) * th) % th
                q = off + (ty * tw + tx) * 4
                if tex[q + 3] < 90: continue
                zb[y, x] = z; s = sh[i]
                img[y, x, 0] = tex[q] * s; img[y, x, 1] = tex[q + 1] * s; img[y, x, 2] = tex[q + 2] * s


class Banco:
    def __init__(s): s.tex, s.dim, s.off, s.n = [], [], [], 0
    def pon(s, im):
        s.tex.append(im.reshape(-1)); s.dim.append((im.shape[1], im.shape[0])); s.off.append(s.n); s.n += im.size; return len(s.dim) - 1


def carga(url, banco, cache={}):
    if url in cache: return cache[url]
    p = aruta(url)
    if not os.path.exists(p): print("falta", url); cache[url] = None; return None
    if "/vivo_" in url:                 # 25-dic: actores POSADOS (skinning por CPU con _pose.py)
        m = MP(p); VIVO[url] = m; V, U, T, I, N = [], [], [], [], []; n = 0
        for nd, v, uv, tr, im in m.malla():
            im = cv2.resize(im.astype(np.float32), (min(im.shape[1], 256), min(im.shape[0], 256)), interpolation=cv2.INTER_AREA); k = banco.pon(np.ascontiguousarray(im)); V.append(v); U.append(uv); T.append(tr + n); I.append(np.full(len(tr), k)); N += [nd] * len(tr); n += len(v)
        cache[url] = dict(V=np.vstack(V), U=np.vstack(U), T=np.vstack(T), I=np.concatenate(I), N=np.array(N)); return cache[url]
    s = trimesh.load(p, process=False, force="scene"); V, U, T, I, N = [], [], [], [], []; n = 0
    for nd in s.graph.nodes_geometry:
        M, g = s.graph[nd]; m = s.geometry[g]
        v = trimesh.transform_points(m.vertices, M); uv = getattr(m.visual, "uv", None); im = None
        mat = getattr(m.visual, "material", None); b = getattr(mat, "baseColorTexture", None)
        if b is not None:
            im = np.asarray(b.convert("RGBA")); im = cv2.resize(im, (min(im.shape[1], 128), min(im.shape[0], 128)), interpolation=cv2.INTER_AREA)
            if str(getattr(mat, "alphaMode", "OPAQUE")) in ("OPAQUE", "None"): im = im.copy(); im[..., 3] = 255
        else:
            f = getattr(mat, "baseColorFactor", None); f = [150, 150, 150, 255] if f is None else (np.array(f) * (255 if max(f) <= 1 else 1)).astype(int).tolist(); im = np.full((2, 2, 4), f, np.uint8); im[..., 3] = 255
        k = banco.pon(np.ascontiguousarray(im.astype(np.float32)))
        uv = np.zeros((len(v), 2)) if uv is None else np.column_stack([uv[:, 0], 1 - uv[:, 1]])
        V.append(v); U.append(uv); T.append(m.faces + n); I.append(np.full(len(m.faces), k)); N += [nd] * len(m.faces); n += len(v)
    r = dict(V=np.vstack(V), U=np.vstack(U), T=np.vstack(T), I=np.concatenate(I), N=np.array(N)); cache[url] = r
    return r


class Dio:
    def __init__(s, c, banco, D):
        s.c = c; u0, v0, u1, v1 = c["caja"]; s.D = D
        a = cv2.imread(aruta(c["altura"]), cv2.IMREAD_UNCHANGED); a = a if a.ndim == 2 else a[..., 0]
        a = cv2.GaussianBlur(a.astype(np.float32) / (65535 if a.dtype == np.uint16 else 255), (0, 0), max(.1, c.get("suavizar", 1.2)))
        m = np.zeros(a.shape, np.float32); hh, ww = a.shape
        cv2.fillPoly(m, [np.int32([[(u - u0) / (u1 - u0) * ww, (v - v0) / (v1 - v0) * hh] for u, v in c["poligono"]])], 1.0)
        m = cv2.GaussianBlur(m, (0, 0), c.get("borde", 2.2)); s.h = m * (c["zocalo"] + c["alto"] * a ** c.get("exagera", 1.15))
        n = 220; ii = np.linspace(0, hh - 1, n).astype(int); jj = np.linspace(0, ww - 1, n).astype(int)
        s.hs = s.h[np.ix_(ii, jj)]; uu, vv = np.meshgrid(u0 + jj / (ww - 1) * (u1 - u0), v0 + ii / (hh - 1) * (v1 - v0))
        s.xz = np.column_stack([(uu.ravel() - .5) * 100, (vv.ravel() - .5) * D]); s.UV = np.column_stack([(jj[None].repeat(n, 0) / (ww - 1)).ravel(), (ii[:, None].repeat(n, 1) / (hh - 1)).ravel()])
        q = np.arange((n - 1) * n).reshape(n - 1, n)[:, :-1].ravel(); T = np.vstack([np.column_stack([q, q + n, q + 1]), np.column_stack([q + 1, q + n, q + n + 1])])
        mk = m[np.ix_(ii, jj)].ravel(); s.T = T[(mk[T] > .02).all(1)]
        im = cv2.cvtColor(cv2.resize(cv2.imread(aruta(c["pintura"])), (1024, 1024)), cv2.COLOR_BGR2RGBA); im[..., 3] = 255; s.k = banco.pon(np.ascontiguousarray(im.astype(np.float32)))
    def rel(s, t): return cl(s.c.get("relieve"), t, 1) if cl(s.c.get("op"), t, 1) > .02 else 0
    def alt(s, u, v, t):
        u0, v0, u1, v1 = s.c["caja"]
        if not (u0 <= u <= u1 and v0 <= v <= v1): return 0
        return float(s.h[int((v - v0) / (v1 - v0) * (s.h.shape[0] - 1)), int((u - u0) / (u1 - u0) * (s.h.shape[1] - 1))]) * s.rel(t)


def camina(c, t):
    k = c.get("camina")
    if not k: return c["u"], c["v"], cl(c.get("giro"), t, 0)
    if len(k) == 1: return k[0][1], k[0][2], c.get("frente", -90)
    i = 0
    while i < len(k) - 2 and t > k[i + 1][0]: i += 1
    a, b = k[i], k[i + 1]; s = min(max((t - a[0]) / max(b[0] - a[0], 1e-6), 0), 1)
    return a[1] + (b[1] - a[1]) * s, a[2] + (b[2] - a[2]) * s, math.degrees(math.atan2((b[1] - a[1]) * 100, (b[2] - a[2]) * DM)) + c.get("frente", -90)


DM = 100.0


def main():
    global DM
    A = sys.argv[1:]; n = A[0]; op = lambda k, d: float(A[A.index(k) + 1]) if k in A else d
    d = json.load(open(os.path.join(AQ, os.environ.get("FAB_TOMAS", "tomas"), n + ".json"), encoding="utf-8")); banco = Banco()
    im = cv2.imread(aruta(d["capas"][0]["textura"])); DM = D = 100 * im.shape[0] / im.shape[1]
    im = cv2.cvtColor(cv2.resize(im, (4096, int(4096 * D / 100)), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGBA); im[..., 3] = 255; km = banco.pon(np.ascontiguousarray(im.astype(np.float32)))
    g = np.linspace(0, 1, 61); gu, gv = np.meshgrid(g, g); mV = np.column_stack([(gu.ravel() - .5) * 100, np.zeros(3721), (gv.ravel() - .5) * D]); mU = np.column_stack([gu.ravel() * .9999, gv.ravel() * .9999])
    q = np.arange(60 * 61).reshape(60, 61)[:, :-1].ravel(); mT = np.vstack([np.column_stack([q, q + 61, q + 1]), np.column_stack([q + 1, q + 61, q + 62])])
    dios = [Dio(c, banco, D) for c in d["capas"] if c["tipo"] == "diorama"]
    mods = [(i, c, carga(c["gltf"], banco)) for i, c in enumerate(d["capas"]) if c["tipo"] == "modelo"]
    tie = []
    for c in d["capas"]:
        if c["tipo"] != "tierra_s15": continue
        a = cv2.cvtColor(cv2.resize(cv2.imread(aruta(c["tex"]))[..., :3], (int(c["tam"] / c["rx"] / 2 * 1024),) * 2), cv2.COLOR_BGR2RGB); hh = int(1024 * c["ry"] / c["rx"]); n_ = 1024 // a.shape[0] + 2
        a = np.tile(a, (max(n_, hh // a.shape[0] + 2), n_, 1))[:hh, :1024]; m_ = np.zeros((hh, 1024), np.uint8); cv2.ellipse(m_, (512, hh // 2), (430, int(hh * .42)), 0, 0, 360, 255, -1)
        tie.append((c, banco.pon(np.ascontiguousarray(np.dstack([a, m_]).astype(np.float32)))))
    som = []
    for c in d["capas"]:
        if c["tipo"] == "sombra_s15":
            a = cv2.imread(aruta(c["tex"]), cv2.IMREAD_UNCHANGED); a = cv2.resize(a, (160, 256)); som.append((c, banco.pon(np.ascontiguousarray(np.dstack([np.full(a.shape[:2] + (3,), 12, np.uint8), a[..., 3]]).astype(np.float32)))))
    tex = np.concatenate(banco.tex); dim = np.array(banco.dim); off = np.array(banco.off)
    if "--t" in A:
        j = A.index("--t") + 1; ts = []
        while j < len(A) and not A[j].startswith("--"): ts.append(float(A[j])); j += 1
    else: ts = list(np.arange(op("--de", 0), op("--a", d["a"]) + .01, op("--paso", 1.0)))
    suelo = lambda u, v, t: max([0] + [o.alt(u, v, t) for o in dios])
    K = d["camara"]; fijos = {}
    for i, c, m in mods:
        if m is None: continue
        ok = np.ones(len(m["T"]), bool)
        if c.get("oculta"):
            r = re.compile(c["oculta"], re.I); vis = {x: not r.search(x) for x in set(m["N"])}; ok = np.array([vis[x] for x in m["N"]])
        if not ok.any(): continue
        T = m["T"][ok]; V = m["V"][np.unique(T)]; lo, hi = V.min(0), V.max(0)
        e = c["ancho"] / max(hi[0] - lo[0], hi[2] - lo[2]) if c.get("ancho") else c["alto"] / (hi[1] - lo[1]) if c.get("alto") else c.get("escala", 1)
        X = m["V"] * e; X[:, 1] = m["V"][:, 1] * e * (c.get("estiraY") or 1) - c.get("nivel", lo[1]) * e * (c.get("estiraY") or 1)
        if c.get("ancho") or c.get("centrar"): X[:, 0] -= (lo[0] + hi[0]) / 2 * e; X[:, 2] -= (lo[2] + hi[2]) / 2 * e
        fijos[i] = (X, T, m["I"][ok], (hi[1] - lo[1]) * e)
    sale = []
    for t in ts:
        ks = [k["t"] for k in K]; C = lambda f, de: Q.curva_mono(ks, [k.get(f, de) if k.get(f) is not None else de for k in K], t)
        ty = Q.curva_mono(ks, [k["y"] if k.get("y") is not None else suelo(k["u"], k["v"], t) + (k.get("sobre") or 0) for k in K], t)
        u, v, di, inc, gi, fov = C("u", 0), C("v", 0), C("dist", 0), math.radians(C("incl", 0)), math.radians(C("giro", 0)), C("fov", 35)
        ob = np.array([(u - .5) * 100, ty, (v - .5) * D]); pos = ob + di * np.array([math.cos(inc) * math.sin(gi), math.sin(inc), math.cos(inc) * math.cos(gi)])
        if "--cam" in A:            # cámara a mano: u v sobre dist incl giro fov
            j = A.index("--cam") + 1; u, v, so, di, inc, gi, fov = map(float, A[j:j + 7]); inc, gi = math.radians(inc), math.radians(gi)
            ob = np.array([(u - .5) * 100, suelo(u, v, t) + so, (v - .5) * D]); pos = ob + di * np.array([math.cos(inc) * math.sin(gi), math.sin(inc), math.cos(inc) * math.cos(gi)])
        f = (ob - pos) / di; r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); up = np.cross(r, f); Rm = np.stack([r, up, f])
        zb = np.full((H, W), 1e9); img = np.zeros((H, W, 3), np.float32); img[:] = (30, 34, 30); fx = H / 2 / math.tan(math.radians(fov / 2))
        def pinta(X, UV, T, I, cull=False):
            a, b, c_ = X[T[:, 0]], X[T[:, 1]], X[T[:, 2]]; N = np.cross(b - a, c_ - a); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12
            sh = .45 + .65 * np.clip(np.abs(N @ np.array([.55, .7, .45])), 0, 1); raster((X - pos) @ Rm.T, UV, T, dim, I, off, tex, sh, zb, img, fx, W, H, cull)
        pinta(mV, mU, mT, np.full(len(mT), km))
        for c, k_ in tie:
            if cl(c["op"], t, 0) < .3: continue
            x0, z0 = (c["u"] - .5) * 100, (c["v"] - .5) * D; gx, gz = np.meshgrid(np.linspace(-1, 1, 41), np.linspace(-1, 1, 41)); q_ = np.arange(40 * 41).reshape(40, 41)[:, :-1].ravel()
            pinta(np.column_stack([x0 + gx.ravel() * c["rx"], np.full(1681, .01), z0 + gz.ravel() * c["ry"]]), np.column_stack([(gx.ravel() + 1) / 2 * .9999, (gz.ravel() + 1) / 2 * .9999]), np.vstack([np.column_stack([q_, q_ + 41, q_ + 1]), np.column_stack([q_ + 1, q_ + 41, q_ + 42])]), np.full(3200, k_))
        for o in dios:
            k = o.rel(t)
            if k > .01: pinta(np.column_stack([o.xz[:, 0], o.hs.ravel() * k, o.xz[:, 1]]), o.UV, o.T, np.full(len(o.T), o.k))
        for c, k_ in som:
            if cl(c["op"], t, 0) < .3: continue
            va = lambda K: [np.interp(t, [q[0] for q in K], [q[m] for q in K]) for m in (1, 2)]
            p_, h_ = np.array(va(c["pies"])), np.array(va(c["cabeza"])); dd = h_ - p_; LL = np.hypot(*dd); nn = np.array([-dd[1], dd[0]]) / LL; XX = []; UU = []
            for j_ in range(41):
                for i_ in range(5):
                    s_ = j_ / 40; w_ = (i_ / 4 - .5) * c["ancho"] / 100 * (1 + (c["ensancha"] - 1) * s_); q = p_ + dd * s_ + nn * w_; XX.append([(q[0] - .5) * 100, suelo(q[0], q[1], t) + .02, (q[1] - .5) * D]); UU.append([i_ / 4 * .999, (1 - s_) * .999])
            q_ = np.arange(40 * 5).reshape(40, 5)[:, :-1].ravel(); pinta(np.array(XX), np.array(UU), np.vstack([np.column_stack([q_, q_ + 5, q_ + 1]), np.column_stack([q_ + 1, q_ + 5, q_ + 6])]), np.full(320, k_))
        eti = []; AN = {}
        for k_, q_ in (d.get('anclas') or {}).items():
            q = Rm @ (np.array([(q_[0] - .5) * 100, suelo(q_[0], q_[1], t) + (q_[2] if len(q_) > 2 else 0), (q_[1] - .5) * D]) - pos); AN[k_] = [960 + 1920 / W * fx * q[0] / q[2], 540 - 1920 / W * fx * q[1] / q[2], int(q[2] > .01)]
        for i, c, m in mods:
            if m is None or not (c.get("t0", -9) <= t <= c.get("t1", 1e9)) or cl(c.get("op"), t, 1) < .3: continue
            if i not in fijos: continue
            X, T, I, al = fijos[i]; uu, vv, gg = camina(c, t); y = suelo(uu, vv, t) + cl(c.get("dy"), t, 0)
            if c.get("yAbs") is not None: y = cl(c["yAbs"], t, 0)
            if c.get("entra") == "sube": y -= (1 - Q.clamp((t - c["t0"]) / .7)) * al
            if c["gltf"] in VIVO and c.get("anims"):
                an = [a for a in c["anims"] if a[0] <= t] or c["anims"][:1]; pv = an[-2] if len(an) > 1 else None; an = an[-1]; mm = VIVO[c["gltf"]]; w_ = (t - an[0]) / c.get("fundido", .18); mm.mez = (pv[1], (t - pv[0]) % 1, 1 - w_) if pv and w_ < 1 else None; du = max(mm.acc(s["input"]).max() for a in mm.J["animations"] if a["name"] == an[1] for s in a["samplers"][:1]); la = max(0, t - an[0]) * (an[2] if len(an) > 2 else 1)
                bu = an[3] if len(an) > 3 else not re.search("death|dead|muer", an[1], re.I); X = np.vstack([q[1] for q in mm.malla(an[1], la % du if bu else min(la, du - .001))]) * c.get("escala", 1); X[:, 1] -= c.get("nivel", 0) * c.get("escala", 1)
            X = X * cl(c.get("zoom"), t, 1)
            if c.get("tumba"):
                b = math.radians(-cl(c["tumba"], t, 0)); X = np.column_stack([X[:, 0], X[:, 1] * math.cos(b) - X[:, 2] * math.sin(b), X[:, 1] * math.sin(b) + X[:, 2] * math.cos(b)])
            b = math.radians(gg); X = np.column_stack([X[:, 0] * math.cos(b) + X[:, 2] * math.sin(b), X[:, 1], -X[:, 0] * math.sin(b) + X[:, 2] * math.cos(b)])
            o3 = np.array([(uu - .5) * 100, y, (vv - .5) * D]); pinta(X + o3, m["U"], T, I, True)
            if c.get("ancla"):
                q = Rm @ (o3 + [0, al * 1.08, 0] - pos); AN[c["ancla"]] = [960 + 1920 / W * fx * q[0] / q[2], 540 - 1920 / W * fx * q[1] / q[2], int(q[2] > .01)]
            if not c.get("decorado") and "--hud" not in A:
                q = Rm @ (o3 + [0, al, 0] - pos)
                if q[2] > .01: eti.append((W / 2 + fx * q[0] / q[2], H / 2 - fx * q[1] / q[2], f"{i} " + os.path.basename(c["gltf"])[:-4].replace("vivo_", "")))
        im8 = np.clip(img, 0, 255).astype(np.uint8)[..., ::-1].copy()
        for x, y, s in eti:
            if -40 < x < W and 0 < y < H: cv2.putText(im8, s, (int(x), int(y) - 2), 0, .32, (0, 255, 255), 1, cv2.LINE_AA)
        if "--hud" in A:                                                      # capa 2D encima, para ver qué tapan los rótulos sin gastar GPU
            import hud as HU
            if os.environ.get("FAB_TOMAS"): HU.HUD = json.load(open(os.path.join(AQ, os.environ["FAB_TOMAS"], "_hud.json"), encoding="utf-8"))
            n2 = A[A.index("--hud") + 1]
            for h_ in HU.HUD.get(n2, []):
                if h_.get("ancla"): AN.setdefault(h_["ancla"], [-999, -999, 0])
            im8 = cv2.resize(HU.cuadro(cv2.resize(im8, (1920, 1080)), AN, HU.LISTA[n2][0] + t, HU.HUD.get(n2, [])), (W, H), interpolation=cv2.INTER_AREA)
        hs = suelo(pos[0] / 100 + .5, pos[2] / D + .5, t); cv2.putText(im8, f"{t:.2f}  d{di:.2f} i{math.degrees(inc):.0f}" + ("  BAJO TIERRA" if pos[1] < hs + .02 else ""), (5, H - 6), 0, .42, (0, 0, 255) if pos[1] < hs + .02 else (255, 255, 255), 1, cv2.LINE_AA)
        sale.append(im8)
    nc = 2 if '--g' in A else 4
    while len(sale) % nc: sale.append(np.zeros_like(sale[0]))
    nom = A[A.index("--sal") + 1] if "--sal" in A else n + "_cpu"
    p = os.path.join(AQ, "..", "previews", "_camara", nom + ".jpg"); cv2.imwrite(p, np.vstack([np.hstack(sale[i:i + nc]) for i in range(0, len(sale), nc)]), [1, 82]); print(os.path.abspath(p), len(ts))


if __name__ == "__main__":
    main()
