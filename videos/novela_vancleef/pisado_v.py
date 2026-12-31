# -*- coding: utf-8 -*-
"""Tierra pisada donde anda la gente y matas bajas en su orilla (Edson, 29-dic: «ese suelo se ve muy mal»).
  python pisado_v.py colina [arroyo camino] → suelo/<set>_mascara2.png (la usa suelo_v.capa) + set/matas_<set>.glb (anexo en comun1.LUGAR)
Por dónde anda la gente sale de previews/cielo/cam_<escena>.json (mide_camara.py): si cambian los caminos, volver a medir y correr esto."""
import json, math, os, sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, label, zoom
from scipy.spatial import cKDTree
import lugar as L, insp_glb
from sets1 import nuevo
A = os.path.dirname(os.path.abspath(__file__)); LADO = dict(colina=75, arroyo=85, camino=75)
#  ancho = medio ancho pisado alrededor de cada paso · focos = (x, z, radio) · sendas = ([(x, z)…], medio ancho)
P = dict(
 colina=dict(esc=("sopa", "tomas", "sopa2"), ancho=.95, focos=((19, -13.5, 2.5), (16.15, -13.2, 2.2), (25.2, -8.9, 1.5), (30., -8.6, 1.5), (22, -14, 2.2), (27, -13.6, 1.8)), sendas=(([(38, -13.5), (42, -8), (40, 0), (34, 3)], .9), ([(14, -12.5), (6, -15), (-6, -14), (-20, -19), (-30, -20)], .75), ([(24, -11), (25, -4), (30, 2)], .7)), quemado=((19.1, -13.46, 1.0),), n=2600),
 arroyo=dict(esc=("escolta",), ancho=.7, focos=(), sendas=(), n=1500),
 camino=dict(esc=("camino",), ancho=.6, focos=(), sendas=(), n=0))
def hace(n, N=1024):
    q = P[n]; r = LADO[n]; px = 2 * r / N; g = np.random.default_rng(11); C, pa = [], []
    for e in q["esc"]:
        D = json.load(open(f"{A}/previews/cielo/cam_{e}.json")); C += [k["c"] for _, k in D]; ant = {}
        for _, k in D:
            for a in k["act"]:
                p = np.array((a[1], a[3]), float)
                if np.abs(p).max() > r: continue
                o = ant.get(a[0]); d = 0 if o is None else np.hypot(*(p - o)); pa += [o + (p - o) * f for f in np.linspace(0, 1, int(d / .25) + 2)] if o is not None and d < 4 else [p]; ant[a[0]] = p
    pa = np.unique(np.round(np.array(pa), 1), axis=0); e = (np.arange(N) + .5) * px - r; X, Z = np.meshgrid(e, e); W = np.stack([X, Z], -1)
    F = cKDTree(pa).query(W)[0] - q["ancho"]
    for x, z, ra in q["focos"]: F = np.minimum(F, np.hypot(X - x, Z - z) - ra)
    for T, an in q["sendas"]:
        T = np.array(T, float); s = np.concatenate([a + (b - a) * np.linspace(0, 1, int(np.hypot(*(b - a)) / .3) + 1)[:, None] for a, b in zip(T, T[1:])]); s += np.stack([np.sin(s[:, 1] * .7 + s[:, 0] * .35), np.cos(s[:, 0] * .55)], -1) * .45; F = np.minimum(F, cKDTree(s).query(W)[0] - an)
    ru = lambda m: zoom(g.random((m, m)), N / m, order=3)[:N, :N] - .5
    F += ru(70) * 1.5 + ru(190) * .8 + ru(420) * .35; t = np.clip(.5 - F / 1.1, 0, 1); pis = t * t * (3 - 2 * t)      # orilla mordida, no un óvalo
    lb, nl = label(pis < .5); ch = np.bincount(lb.ravel()) * px * px < 14; ch[0] = False; ch = gaussian_filter(ch[lb].astype(float), .45 / px); F = np.where(ch > .02, np.minimum(F, -.6), F); pis = np.maximum(pis, np.clip(ch * 2.2, 0, 1)); print("  islas de paja quitadas:", int(nl))      # un manchón redondo de paja en plena tierra parece tapete
    M = np.asarray(Image.open(f"{A}/suelo/{n}_mascara.png").convert("RGB"), np.float32) / 255; M = M.copy(); M[..., 1] *= 1 - pis * .97; orla = np.exp(-((F - .75) / .55) ** 2); M[..., 1] = np.clip(M[..., 1] + orla * .35 * (1 - pis), 0, 1); 
    for x, z, ra in q.get("quemado", ()): d = np.hypot(X - x, Z - z) + ru(260) * .5; M[..., 2] = np.maximum(M[..., 2], np.clip((ra - d) / .45, 0, 1))      # tierra renegrida bajo la lumbre
    Image.fromarray((M * 255).astype(np.uint8)).save(f"{A}/suelo/{n}_mascara2.png"); print(n, "pisado", round(float(pis[pis > .5].size) * px * px), "yd²")
    if not q["n"]: return
    # matas bajas sembradas en la orilla: ni pisadas, ni dentro de una cosa, ni pegadas al lente
    K = insp_glb.cajas(f"{A}/set/{n}.glb"); ob = np.concatenate([k[4][0] + (k[2] or (0, 0, 0)) for k in K if k[4] and not str(k[0]).startswith(("suelo", "matas"))]); al = L.alto(n); m = (np.abs(ob[:, [0, 2]]) < r).all(1); ob = ob[m]; h = ob[:, 1] - al(ob[:, 0], ob[:, 2]); ko = cKDTree(ob[(h > -.2) & (h < 1.2)][:, [0, 2]]); kp = cKDTree(pa); C = np.array(C); kc = cKDTree(C[C[:, 1] - al(C[:, 0], C[:, 2]) < 1.6][:, [0, 2]])
    x, z = g.uniform(-min(r - 3, 52), min(r - 3, 52), (2, q["n"] * 60)); i, j = ((z + r) / px).astype(int), ((x + r) / px).astype(int); f = F[i, j]; gr = zoom(g.random((150, 150)), N / 150, order=3)[:N, :N][i, j]; k = (f > .15) & (f < 2.8) & (M[i, j, 0] < .25) & (gr > .50 + .10 * np.abs(f - .7)); x, z = x[k], z[k]
    k = (kp.query(np.stack([x, z], 1))[0] > .72) & (ko.query(np.stack([x, z], 1))[0] > .30) & (kc.query(np.stack([x, z], 1))[0] > 1.5); x, z = x[k][:q["n"]], z[k][:q["n"]]; y = al(x, z)
    S, v = nuevo(); im = Image.open(L.WX + "/world/nodxt/detail/westfalldetaildoodads01.png"); a = np.asarray(im, np.float32); l = a[..., :3] @ np.array([.3, .59, .11], np.float32); a[..., :3] = (l[..., None] + (a[..., :3] - l[..., None]) * .70) * np.array((2.05, 1.86, 1.42), np.float32); mt = S.textura(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), "matas_orilla", .95, alfa=True); S.J["materials"][mt].update(doubleSided=True, alphaMode="MASK", alphaCutoff=.42)
    V, Nn, U, I = [], [], [], []
    for i in range(len(x)):
        (x0, y0, x1, y1), hh = L.MATAS[(2, 3, 5, 0)[g.choice(4, p=(.38, .3, .2, .12))]]; hh = g.uniform(.17, .36); w = hh * (x1 - x0) / (y1 - y0) / 2 * g.uniform(1.0, 1.35); t = g.uniform(0, 3.14)
        for b in (t, t + 1.05, t + 2.1):
            c_, s_ = math.cos(b) * w, math.sin(b) * w; o = len(V); V += [[x[i] - c_, y[i] - .03, z[i] - s_], [x[i] + c_, y[i] - .03, z[i] + s_], [x[i] + c_, y[i] + hh, z[i] + s_], [x[i] - c_, y[i] + hh, z[i] - s_]]; Nn += [[0, 1, 0]] * 4; U += [[x0 / 600, y1 / 600], [x1 / 600, y1 / 600], [x1 / 600, y0 / 600], [x0 / 600, y0 / 600]]; I += [[o, o + 1, o + 2], [o, o + 2, o + 3]]
    S.malla(V, Nn, U, I, mt, "matas_orilla"); S.guarda(f"{A}/set/matas_{n}.glb"); print(n, len(x), "matas de orilla")
if __name__ == "__main__":
    for q in sys.argv[1:]: hace(q)
