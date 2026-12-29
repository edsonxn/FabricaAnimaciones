# -*- coding: utf-8 -*-
"""28-dic: anclas de TODOS los cuadros (30 fps) por CPU, sin turno, para que las hojas decidan el LADO de cada rótulo igual que el render final (hud.lado_seguro mira el tramo entero).
  python -X utf8 _anclas_cpu.py T2 T3 …   → lista los marcadores que cambian de lado y los rótulos que tapan una cabeza;  con --contra: compara con las anclas reales (render/ o cuadros)
  anclas(T) → lista por cuadro {ancla: [x, y, visible]} (en caché en previews/_camara/<T>/_anclas_cpu.json; se rehace si cambió el .json de la toma)"""
import json, math, os, re, sys, numpy as np
A_ = sys.argv; sys.argv = ["x"]
import _cpu as C, hud as H
from _pose import M as MP
sys.argv = A_
def _mayus(D):
    for hs in D.values():
        for h in hs:
            for k in ("titulo", "sub", "texto", "l1", "l2", "falso", "real", "etiqueta"):
                if h.get(k): h[k] = H._rotulo(h[k])
            if h.get("tipo") == "terminal": h["lineas"] = [[l[0], H._rotulo(l[1])] + list(l[2:]) for l in h.get("lineas", [])]


if os.environ.get("FAB_TOMAS"): H.HUD = json.load(open(os.path.join(C.AQ, os.environ["FAB_TOMAS"], "_hud.json"), encoding="utf-8")); _mayus(H.HUD)      # 28-dic: en MAYÚSCULAS, como el final
cl, Q = C.cl, C.Q; D_ = os.path.join(H.V, "previews", "_camara")


class _B:
    tex, dim, off = [], [], []
    def pon(s, a): return 0


def _medidas(T):
    """dioramas, actores y objetos con ancla de la toma: solo lo que hace falta para proyectar"""
    d = json.load(open(os.path.join(C.AQ, os.environ.get("FAB_TOMAS", "tomas"), T + ".json"), encoding="utf-8")); im = C.cv2.imread(C.aruta(d["capas"][0]["textura"])); C.DM = D = 100 * im.shape[0] / im.shape[1]; b = _B()
    dios = [C.Dio(c, b, D) for c in d["capas"] if c["tipo"] == "diorama"]; mods = []
    for i, c in enumerate(d["capas"]):
        if c["tipo"] != "modelo" or not (c.get("ancla") or "vivo_" in c["gltf"]): continue
        m = C.carga(c["gltf"], b)
        if m is None: continue
        ok = np.ones(len(m["T"]), bool)
        if c.get("oculta"): r = re.compile(c["oculta"], re.I); vis = {x: not r.search(x) for x in set(m["N"])}; ok = np.array([vis[x] for x in m["N"]])
        V = m["V"][np.unique(m["T"][ok])]; lo, hi = V.min(0), V.max(0); e = c["ancho"] / max(hi[0] - lo[0], hi[2] - lo[2]) if c.get("ancho") else c["alto"] / (hi[1] - lo[1]) if c.get("alto") else c.get("escala", 1); mods.append((c, (hi[1] - lo[1]) * e, e))
    return d, D, dios, mods


def _cab(c, t, memo={}):
    """centro de la cabeza en la pose del clip (unidades del modelo, sin girar)"""
    an = [a for a in c["anims"] if a[0] <= t] or c["anims"][:1]; an = an[-1]; m = C.VIVO[c["gltf"]]; k = (c["gltf"], an[1])
    if k not in memo:
        n = next((i for i, x in enumerate(m.J["nodes"]) if x.get("name") == "Bip01 Head"), None); du = max(m.acc(s["input"]).max() for a in m.J["animations"] if a["name"] == an[1] for s in a["samplers"]); q = np.arange(0, du + .05, .1); memo[k] = None if n is None else (du, q, np.array([m.mundo(an[1], x)[n][:3, 3] for x in q]))
    if memo[k] is None: return None
    du, q, P = memo[k]; la = (t - an[0]) * (an[2] if len(an) > 2 else 1); la = la % du if (an[3] if len(an) > 3 else True) else min(la, du); return np.array([np.interp(la, q, P[:, j]) for j in range(3)])


def calcula(T):
    d, D, dios, mods = _medidas(T); K = d["camara"]; ks = [k["t"] for k in K]; suelo = lambda u, v, t: max([0] + [o.alt(u, v, t) for o in dios]); AN, CA = [], []
    for f_ in range(int(round(d["a"] * 30)) + 1):
        t = f_ / 30; c_ = lambda f, de: Q.curva_mono(ks, [k.get(f, de) if k.get(f) is not None else de for k in K], t)
        ty = Q.curva_mono(ks, [k["y"] if k.get("y") is not None else suelo(k["u"], k["v"], t) + (k.get("sobre") or 0) for k in K], t); u, v, di, inc, gi, fov = c_("u", 0), c_("v", 0), c_("dist", 0), math.radians(c_("incl", 0)), math.radians(c_("giro", 0)), c_("fov", 35)
        ob = np.array([(u - .5) * 100, ty, (v - .5) * D]); pos = ob + di * np.array([math.cos(inc) * math.sin(gi), math.sin(inc), math.cos(inc) * math.cos(gi)]); f = (ob - pos) / di; r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); R = np.stack([r, np.cross(r, f), f]); fx = 540 / math.tan(math.radians(fov / 2))
        def pr(p): q = R @ (p - pos); return [round(960 + fx * q[0] / q[2], 1), round(540 - fx * q[1] / q[2], 1), int(q[2] > .01)], fx / max(q[2], .01)
        an = {k: pr(np.array([(q[0] - .5) * 100, suelo(q[0], q[1], t) + (q[2] if len(q) > 2 else 0), (q[1] - .5) * D]))[0] for k, q in (d.get("anclas") or {}).items()}; ca = []
        for c, al, e in mods:
            viva = c.get("t0", -9) <= t <= c.get("t1", 1e9) and cl(c.get("op"), t, 1) >= .3
            if not viva and not c.get("ancla"): continue
            tt = min(max(t, c.get("t0", -9)), c.get("t1", 1e9)); uu, vv, gg = C.camina(c, tt); y = suelo(uu, vv, t) + cl(c.get("dy"), tt, 0); y = cl(c["yAbs"], tt, 0) if c.get("yAbs") is not None else y; z = cl(c.get("zoom"), tt, 1)
            if c.get("entra") == "sube": y -= (1 - Q.clamp((t - c["t0"]) / .7)) * al
            o = np.array([(uu - .5) * 100, y, (vv - .5) * D])
            if c.get("ancla"): p, _ = pr(o + [0, al * 1.08 * z, 0]); an[c["ancla"]] = p if viva else [p[0], p[1], 0]
            if viva and c.get("anims") and c["gltf"] in C.VIVO:
                h = _cab(c, t)
                if h is None: continue
                g = math.radians(gg); h = h * e * z; p, s = pr(o + [h[0] * math.cos(g) + h[2] * math.sin(g), h[1] + 5 * e, -h[0] * math.sin(g) + h[2] * math.cos(g)])
                if p[2] and -50 < p[0] < 1970 and 0 < p[1] < 1080: ca.append([os.path.basename(c["gltf"])[5:-4], c.get("ancla"), p[0], p[1], round(9 * e * s, 1)])      # radio de la cabeza ≈ 9 u
        AN.append(an); CA.append(ca)
    return AN, CA


def anclas(T, todo=False):
    j, s = os.path.join(C.AQ, os.environ.get("FAB_TOMAS", "tomas"), T + ".json"), os.path.join(D_, T, "_anclas_cpu.json"); os.makedirs(os.path.dirname(s), exist_ok=True)
    if not os.path.exists(s) or os.path.getmtime(s) < max(os.path.getmtime(j), os.path.getmtime(os.path.abspath(__file__))): json.dump(calcula(T), open(s, "w"))
    r = json.load(open(s)); return r if todo else r[0]


def caja(h, x, y, g):
    """caja del rótulo (título + subtítulo) como la dibuja hud.marcador"""
    from PIL import Image, ImageDraw
    d = ImageDraw.Draw(Image.new("RGB", (8, 8))); q = h.get("sube", 0); y -= float(np.interp(g, [k[0] for k in q], [k[1] for k in q])) if isinstance(q, list) else q; dy = -1 if h.get("_lado", h.get("lado", "arriba")) == "arriba" else 1; y2 = y + dy * (26 + h.get("largo", 90)); sub = h.get("sub")
    tw = max(d.textlength(h.get("titulo", ""), font=H.fb(40)), d.textlength(sub or "", font=H.fb(32))); xt = min(max(x, tw / 2 + 40), 1920 - tw / 2 - 40); yt = (y2 - 26 if dy < 0 else y2 + 24) - (34 if sub and dy < 0 else 0); yt = min(max(yt, H.ARRIBA_MIN + 30), H.ABAJO_MAX - (75 if sub else 30))
    return xt - tw / 2 - 14, yt - 26, xt + tw / 2 + 14, yt + (68 if sub else 24)


if __name__ == "__main__":
    for T in [a for a in sys.argv[1:] if not a.startswith("--")]:
        g0 = H.LISTA[T][0]; AN, CA = anclas(T, True); hud = H.HUD.get(T, []); print("==", T, len(AN), "cuadros"); H.lado_seguro(hud, AN, g0)
        if "--contra" in sys.argv:
            f = os.path.join(C.AQ, "render", T + ".anclas.json"); cu = os.path.join(D_, T, "cuadros.anclas.json"); re_ = dict(enumerate(json.load(open(f))["anclas"])) if os.path.exists(f) else {round(float(k) * 30): v for k, v in json.load(open(cu)).items()}; us = {h.get("ancla"): h for h in hud if h.get("ancla")}
            for a, h in us.items():
                e = [math.hypot(AN[k][a][0] - v[a][0], AN[k][a][1] - v[a][1]) for k, v in re_.items() if k < len(AN) and h["t0"] - g0 <= k / 30 <= h["t1"] - g0 and v.get(a) and v[a][2] and AN[k].get(a)]
                if e: print(f"   {a}: diferencia media {np.mean(e):.0f} px, máx {max(e):.0f} ({len(e)} cuadros)")
        for h in hud:
            if h["tipo"] != "marcador" or not h.get("ancla"): continue
            tapa = {}; n = 0
            for k in range(max(0, int((h["t0"] - g0 + .45) * 30)), min(len(AN), int((h["t1"] - g0) * 30))):
                p = AN[k].get(h["ancla"])
                if not p or not p[2] or not (-20 <= p[0] <= 1940 and 60 <= p[1] <= 1000): continue
                n += 1; x0, y0, x1, y1 = caja(h, p[0], p[1], g0 + k / 30)
                for nm, a, x, y, r in CA[k]:
                    if r > 9 and x0 - r * .6 < x < x1 + r * .6 and y0 - r * .6 < y < y1 + r * .6: tapa.setdefault(nm + (f"/{a}" if a else ""), []).append(k / 30)
            if tapa: print(f"   «{h.get('titulo')}» ({h.get('_lado', h.get('lado', 'arriba'))}) toca la cabeza de", {q: f"{len(v)}/{n} cuadros, {v[0]:.2f}-{v[-1]:.2f}" for q, v in tapa.items()})
