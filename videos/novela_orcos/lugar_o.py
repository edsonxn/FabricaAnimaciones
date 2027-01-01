# -*- coding: utf-8 -*-
"""El Valle de los Retos de Classic (Kalimdor), casillas reales: python lugar_o.py plano | valle → set/valle.glb"""
import os, sys, math, glob, numpy as np; A = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"); sys.path.insert(0, A + "/../novela_vancleef")
import lugar as L; L.A = A; L.ADT = L.E + "/maps/kalimdor"; CAS = [c for c in ("40_33", "39_33", "40_32", "39_32", "40_34", "39_34") if os.path.exists(f"{L.ADT}/_{c}.ok")]
def altura():
    P = np.concatenate([q[3].reshape(-1, 3) for t in CAS for q in L.obj(f"{L.ADT}/adt_{t}.obj")]); return P
def plano():
    "vista de arriba: relieve + textura, para escoger el llano de la fila"
    from PIL import Image, ImageDraw; from scipy.interpolate import griddata; P = altura(); print("rango", P.min(0), P.max(0)); x0, z0 = P[:, 0].min(), P[:, 2].min(); W = 1200; e = W / max(np.ptp(P[:, 0]), np.ptp(P[:, 2]))
    g = np.linspace(0, W / e, W); X, Z = np.meshgrid(x0 + g, z0 + g); H = griddata(P[::3, [0, 2]], P[::3, 1], (X, Z), "nearest"); gy, gx = np.gradient(H, 1 / e); pend = np.hypot(gx, gy); im = np.zeros((W, W, 3), np.uint8); im[..., 0] = np.clip(pend * 300, 0, 255); im[..., 1] = np.clip((H - np.percentile(H, 2)) * 1.5, 0, 255); im[..., 2] = (H % 10) * 20; im = Image.fromarray(im); d = ImageDraw.Draw(im)
    for v in range(int(x0 // 50 + 1) * 50, int(P[:, 0].max()), 50): u = (v - x0) * e; d.line((u, 0, u, W), fill=(90, 90, 90)); d.text((u + 2, 2), str(v), fill=(255, 255, 255))
    for v in range(int(z0 // 50 + 1) * 50, int(P[:, 2].max()), 50): u = (v - z0) * e; d.line((0, u, W, u), fill=(90, 90, 90)); d.text((2, u + 2), str(v), fill=(255, 255, 255))
    u, v = (L.MAX - 21318.3 - x0) * e, (L.MAX - 17685 - z0) * e; d.ellipse((u - 6, v - 6, u + 6, v + 6), fill=(255, 255, 0)); im.save(A + "/previews/plano.jpg"); np.savez_compressed(A + "/exp/relieve.npz", H=H, x0=x0, z0=z0, e=e)
def busca(n=8, cerca=(L.MAX - 21318.3, L.MAX - 17685.), radio=170):
    """el llano de la fila: x −62…12, z −3…9 del lugar (la cámara mira hacia z −); pide suelo parejo, nada plantado encima y cerro alto detrás. → exp/llano.json"""
    from scipy.interpolate import LinearNDInterpolator as LI; import json
    P = altura(); k = (abs(P[:, 0] - cerca[0]) < 430) & (abs(P[:, 2] - cerca[1]) < 430); P = np.unique(P[k].round(2), axis=0); f = LI(P[:, [0, 2]], P[:, 1]); st = 2.; g0, g1 = P[:, 0].min(), P[:, 2].min(); X, Z = np.meshgrid(np.arange(g0, P[:, 0].max(), st), np.arange(g1, P[:, 2].max(), st)); H = f(X, Z)
    from scipy.ndimage import map_coordinates as mc
    h = lambda x, z: mc(H, [(z - g1) / st, (x - g0) / st], order=1, mode="constant", cval=np.nan)
    O_ = []
    for t in CAS:
        for w in L.filas(t):
            r = 26 if w["Type"] == "wmo" else 3.5 if "tree" in w["ModelFile"].lower() else 1.8 * float(w["ScaleFactor"] or 1); O_.append((L.MAX - float(w["PositionX"]), L.MAX - float(w["PositionZ"]), r))
    O_ = np.array(O_); sx, sz = np.meshgrid(np.arange(-62, 13, 3.), np.arange(-3, 10, 3.)); fx, fz = np.meshgrid(np.arange(-70, 25, 8.), np.arange(-190, -8, 6.)); R_ = []
    for g in range(0, 360, 15):
        c, s = math.cos(math.radians(g)), math.sin(math.radians(g)); W = lambda x, z: (x * c - z * s, x * s + z * c)          # del lugar al mapa (= ry(−g), la inversa del giro de lugar.arma)
        for dx in range(-radio, radio + 1, 10):
            for dz in range(-radio, radio + 1, 10):
                cx, cz = cerca[0] + dx, cerca[1] + dz; u, v = W(sx, sz); q = h(cx + u, cz + v)
                if np.isnan(q).any(): continue
                des = np.ptp(q); pen = max(np.abs(np.diff(q, axis=0)).max(), np.abs(np.diff(q, axis=1)).max()) / 3
                if pen > .22 or des > 5: continue
                lx, lz = O_[:, 0] - cx, O_[:, 1] - cz; ax, az = lx * c + lz * s, -lx * s + lz * c; est = int(((ax > -62 - O_[:, 2]) & (ax < 13 + O_[:, 2]) & (az > -3 - O_[:, 2]) & (az < 9 + O_[:, 2])).sum())
                u, v = W(fx, fz); y = h(cx + u, cz + v); an = np.degrees(np.arctan2(np.where(np.isnan(y), -50, y) - np.median(q) - 1.4, 7 - fz)).max(0); R_.append((float(np.percentile(an, 15) - 2.2 * est - 12 * pen - .8 * des), g, cx, cz, float(np.percentile(an, 15)), est, round(float(pen), 2), round(float(des), 1)))
    R_.sort(reverse=True); E = []
    for r in R_:
        if all(math.hypot(r[2] - q[2], r[3] - q[3]) > 35 or abs((r[1] - q[1] + 180) % 360 - 180) > 40 for q in E): E.append(r)
        if len(E) == n: break
    print(len(R_), "candidatos · nota, giro, x, z, grados de cerro detrás, estorbos, pendiente, desnivel"); [print([round(v, 1) for v in r]) for r in E]; json.dump(E, open(A + "/exp/llano.json", "w"))
def suelo_duro(X, Z, muestra, uv=(4.6, 5.2)):
    "color del mapa × grano de la tierra de Durotar; en lo gris, roca"
    c = muestra(X, Z); mx, mn = c.max(-1), c.min(-1); gris = np.clip(((1 - (mx - mn) / np.maximum(mx, .01)) - .5) / .18, 0, 1)[..., None]; ppy = X.shape[1] / (X.max() - X.min()); Q = []
    for t, e in (("durotardirt", uv[0]), ("durotardirtsmooth", uv[0] * 1.7), ("durotarrock", uv[1])):
        m = int(e * ppy); im = np.asarray(L.Image.open(f"{L.WX}/tileset/durotar/{t}.png").convert("RGB").resize((m, m), L.Image.LANCZOS), np.float32) / 255; im = im / im.mean((0, 1)); i, j = np.indices(X.shape); Q.append(im[i % m, j % m])
    gr = Q[0] * .55 + Q[1].mean(-1, keepdims=True) * .45; return np.clip(c * (gr ** .75 * (1 - gris) + Q[2] * gris) * 1.02, 0, 1)
PUEBLO = [  # modelo, x, z, giro, escala: el campamento detrás de la fila (la cámara mira hacia z −); nada entre z −6 y 10
 ("durotartree03", -13, -27, 20, .52), ("durotartree05", -46, -31, 80, .5), ("durotartree03", 20, -27, 200, .46), ("durotartree05", -72, -26, 140, .42), ("durotartree04", 2, -19, 0, .8), ("durotartree04", -34, -22, 90, .75),
 ("durotarrock04", -60, -30, 30, .55), ("durotarrock03", 7, -36, 120, .5), ("durotarrock05", 31, -14, 60, .7), ("durotarrock07", -37, -33, 10, .8), ("durotarrock06", 21, -8, 40, .9), ("durotarrock06", -25, -23, 150, .9), ("durotarrock08", -57, -11, 0, 1), ("durotarrock08", 13, -12, 70, 1),
 ("orctent01", -21, -17, 90, .8), ("durotarorctent02", -7.5, -15, 60, .95), ("centaurtent01", -42, -17, 120, .7), ("orcwagon03", -52, -14, 25, .9), ("travois", -32, -11.5, 40, .9), ("orctoolrackburningsteppes", -2.5, -11, 90, .9),
 ("hordebanner02", -14.5, -10.5, 90, .8), ("clanbanner", 4.5, -9.5, 90, .9), ("clanbanner", -47, -10, 90, .9), ("hordebanner02", -64, -13, 90, .8), ("orcsignpost03", 10, -9, 30, .8),
 ("orcbrazier_lightpostbarrens", -9.5, -9, 0, .8), ("orcbrazier_lightpostbarrens", -26.5, -9.5, 60, .8), ("orcbrazier_lightpostbarrens", -54, -9.2, 0, .8), ("orcfence", -37.5, -9.5, 90, .55), ("orcfence", -41.5, -9.7, 90, .55), ("orcfence", 15, -10, 90, .55), ("orcfencepost", 18, -10.5, 90, .55),
 ("orcbarrel03", -17.5, -9.8, 0, .8), ("orcbarrel04", -19, -10.4, 40, .8), ("orccrate03", -5.2, -9.6, 15, .8), ("orccrate09", -23, -10.5, 60, .8), ("orccrate01", -5.0, -8.6, 80, 1), ("taurensack01", -12, -10, 0, .8), ("taurensack03", -30, -9.5, 0, .9), ("rawmeatrack01", -16.5, -14, 0, .9), ("animalcage01", 7, -10.5, 20, .9), ("orcspear02", -7.8, -8.8, 0, 1), ("orcspear01", -21.4, -9.2, 0, 1),
 ("orcsleepmat01", -11.5, -12.5, 20, .9), ("orcsleepmat01", -27.5, -13, 70, .9), ("largebasket01", -34.5, -9.3, 0, .6), ("cauldronempty", -24.6, -12.6, 0, .9), ("bloodymeat01", 1.0, -10.5, 0, .7),
 # cerros de fondo: tapan el cielo (R87)
 ("durotarcliffrock05", -118, -6, 20, 1.0), ("durotarcliffrock06", -100, -62, 100, 1.0), ("durotarcliffrock05", -45, -84, 60, .95), ("durotarcliffrock06", 12, -86, 10, 1.0), ("durotarcliffrock05", 72, -66, 150, .95), ("durotarcliffrock06", 104, -6, 80, 1.0), ("durotarcliffrock05", 88, 62, 200, .9), ("durotarcliffrock06", 20, 92, 0, .95), ("durotarcliffrock05", -52, 90, 40, .9), ("durotarcliffrock06", -112, 50, 130, .95),
 # al final de la fila
 ("durotarorctent02", -58.5, -17, 100, .95), ("orctent01", -69, -9, 30, .7), ("orccrate03", -55.6, -8.2, 20, .8), ("orcbarrel03", -57.4, -8.6, 0, .8), ("taurensack02", -56.6, -7.6, 0, 1), ("orcspear02", -60.5, -8.4, 0, 1), ("orcfence", -50.5, -9.4, 90, .55), ("durotartree04", -61.5, -23, 50, .9), ("animalcage01", -62.8, -8.6, 30, .9), ("durotarrock08", -72, 6, 0, 1.2), ("orcbrazier_lightpostbarrens", -66.5, -3.5, 0, .8),
 ("durotartree05", 38, 24, 30, .5), ("durotartree03", -30, 38, 70, .5), ("durotarrock03", 44, 2, 0, .45), ("durotarrock05", 8, 36, 0, .7), ("durotarrock04", -66, 34, 0, .5), ("durotartree04", 26, 14, 0, .8), ("durotarrock06", -14, 24, 0, .9), ("durotarrock08", 20, 6.5, 0, 1), ("hordebanner02", 24, 1.5, 0, .8), ("orcbrazier_lightpostbarrens", 17, -2.5, 0, .8), ("durotarorctent02", 30, -3, 200, .95)]
def pueblo(nombre, lista, semilla=7, matas=((-78, 40, -48, -8.5, 70), (-78, 44, 12, 46, 46), (15, 44, -8, 12, 16)), libre=()):
    "agrega cosas reales del juego (las que ya vienen en las casillas) en coordenadas del lugar; las matas y cactos se riegan solos"
    import random; R = random.Random(semilla); M = {}; v0 = L.filas
    for t in CAS:
        for w in v0(t): M.setdefault(os.path.basename(w["ModelFile"].replace("\\", "/"))[:-4], w)
    P = [q for q in lista]; ch = ["durotarbush01", "durotarbush02", "durotarbush03", "durotarbush04", "badlandscactus_1", "badlandscactus_3", "badlandscactus_4", "badlandscactus_5", "badlandscactus_8", "badlandscactus_9", "blastedlandsrock01", "durotarbush01"]
    for x0, x1, z0, z1, n in matas:
        for _ in range(n):
            x, z = R.uniform(x0, x1), R.uniform(z0, z1)
            if any(math.hypot(x - q[1], z - q[2]) < (4.5 if q[4] < .6 or "tent" in q[0] else 1.9) for q in P) or any(a < x < b and c < z < d for a, b, c, d in libre): continue
            P.append((R.choice(ch), x, z, R.uniform(0, 360), R.uniform(.7, 1.05)))
    H = L.alto(nombre); return P, M, H
def menos_rojo(im, k=.60, luz=1.10):
    "31-dic: el borrador salía 58 % naranja-rojo («se ve muy rojo todo»). A lo rojo-naranja del ESCENARIO se le baja la saturación y se le sube la luz; verdes, azules y personajes quedan igual"
    al = im.getchannel("A") if im.mode == "RGBA" else None; h = np.asarray(im.convert("RGB").convert("HSV"), np.float32).copy(); g = h[..., 0] * 360 / 255; d = np.minimum(np.abs(g - 14), 360 - np.abs(g - 14)); w = np.clip((34 - d) / 14, 0, 1)
    h[..., 1] *= 1 - (1 - k) * w; h[..., 2] = np.clip(h[..., 2] * (1 + (luz - 1) * w), 0, 255); h[..., 0] = np.where(w > 0, (h[..., 0] + w * 5) % 255, h[..., 0])
    o = L.Image.fromarray(h.astype(np.uint8), "HSV").convert("RGB")
    if al is not None: o.putalpha(al)
    return o
def destine():
    S, v = L.nuevo(); K = type(S)
    if not hasattr(K, "_tx0"): K._tx0 = K.textura; K.textura = lambda s, im, nombre, *a, **k: K._tx0(s, menos_rojo(im), nombre, *a, **k)
def valle(i=0):
    "arma set/valle.glb con el candidato i de exp/llano.json: primero el terreno (da la altura) y luego el campamento"
    import json; _, g, cx, cz, *_r = json.load(open(A + "/exp/llano.json"))[int(i)]; L.suelo_cerca = suelo_duro; L.SECO = .92; L.matas = lambda *a, **k: None
    k = dict(R=82, lejos=330, casillas=CAS, menos_m2=("bird", "butterfly", "fish"), gira=g); L.arma("valle", (L.MAX - cx, L.MAX - cz), **k); P, M, H = pueblo("valle", PUEBLO); cy = float(np.load(A + "/set/valle_alto.npz")["c"][1]); RI = L.ry(g).T; v0 = L.filas; ex = []
    for n, x, z, gi, e, *dy in P:
        if n not in M: print("no hay", n); continue
        w = dict(M[n]); q = RI @ np.array([x, 0, z]); w.update(PositionX=L.MAX - (q[0] + cx), PositionY=H(x, z) + cy + sum(dy) + (26 if n.endswith("cliffrock05") else 18 if n.endswith("cliffrock06") else 0), PositionZ=L.MAX - (q[2] + cz), RotationX=0, RotationY=gi, RotationZ=0, ScaleFactor=e, lejos=1); ex.append(w)
    def filas(t):          # lo original que caiga sobre la fila o encima de lo nuestro se quita
        o = []
        for w in v0(t):
            q = L.ry(g) @ np.array([L.MAX - float(w["PositionX"]) - cx, 0, L.MAX - float(w["PositionZ"]) - cz])
            if w["Type"] != "wmo" and ((-70 < q[0] < 14 and -7 < q[2] < 11) or any(math.hypot(q[0] - p[1], q[2] - p[2]) < 3 for p in P)): continue
            o.append(w)
        return o + (ex if t == CAS[0] else [])
    L.filas = filas; L.arma("valle", (L.MAX - cx, L.MAX - cz), **k); L.filas = v0
def playa():
    "set/playa.glb: la bahía al este del valle; se entra al mar caminando hacia x − y del otro lado hay cerros (R87). y = 0 es la orilla"
    L.suelo_cerca = suelo_duro; L.SECO = .92; L.matas = lambda *a, **k: None; print("agua en y =", -L.arma("playa", (L.MAX + 3915, L.MAX + 825), R=60, lejos=330, casillas=CAS, menos_m2=("bird", "butterfly", "fish"))[1])
def cerro():
    "set/o_cerro.glb: pared de roca con árbol, para tapar el cielo de un contrapicado (se pone solo en ese plano)"
    S, v = L.nuevo(); M = {}; B_ = L.Bolsa((0, 0, 0), 400)
    for t in CAS:
        for w in L.filas(t): M.setdefault(os.path.basename(w["ModelFile"].replace("\\", "/"))[:-4], w)
    for n, x, y, z, g, e in (("durotarcliffrock06", 0, 8, 0, 100, .5), ("durotarcliffrock05", -6, 14, -26, 20, .5), ("durotarcliffrock05", -6, 14, 28, 160, .5), ("durotartree03", 8, -4, -7, 30, .34), ("durotartree05", 9, -4, 11, 200, .3)):
        B_.mete(L.ruta(L.ADT, M[n]), L.C @ L.rz(90 + g) @ L.C.T * e, np.array([x, y, z], float))
    B_.cierra(S); S.guarda(A + "/set/o_cerro.glb")
def _valle_pelon(i=0):
    "arma set/valle.glb con el candidato i de exp/llano.json"
    import json; _, g, cx, cz, *_r = json.load(open(A + "/exp/llano.json"))[int(i)]; L.suelo_cerca = suelo_duro; L.SECO = .92; L.matas = lambda *a, **k: None
    L.arma("valle", (L.MAX - cx, L.MAX - cz), R=82, lejos=330, casillas=CAS, menos_m2=("bird", "butterfly"), gira=g)
def matita():
    "set/o_mata1..3.glb: arbustos de Durotar sueltos, para que crezcan en cuadro"
    M = {}
    for t in CAS:
        for w in L.filas(t): M.setdefault(os.path.basename(w["ModelFile"].replace("\\", "/"))[:-4], w)
    for i, n in enumerate(("durotarbush01", "durotarbush03", "badlandscactus_5")):
        S, v = L.nuevo(); B_ = L.Bolsa((0, 0, 0), 400); B_.mete(L.ruta(L.ADT, M[n]), L.C @ L.C.T * 1., np.zeros(3)); print(n, B_.cierra(S)); S.guarda(A + f"/set/o_mata{i + 1}.glb")
if __name__ == "__main__": destine(); dict(matita=matita, plano=plano, busca=busca, valle=valle, cerro=cerro, playa=playa)[sys.argv[1]](*sys.argv[2:])
