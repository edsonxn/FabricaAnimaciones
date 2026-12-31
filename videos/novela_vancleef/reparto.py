# -*- coding: utf-8 -*-
"""Reparto de la parte 1. python reparto.py [clave…] → npc/<clave>.glb (texturas retocadas sobre los crudos) · python reparto.py hoja → previews/reparto_p1.jpg"""
import os, sys, numpy as np, cv2
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A); import modelos as M
N = M.N
def remiendo(a, x, y, w, h, g, c, G=1.):
    """parche de tela cosido a mano sobre la textura (coordenadas en píxeles)"""
    P = cv2.boxPoints(((x, y), (w, h), g)); m = np.zeros(a.shape[:2], np.float32); cv2.fillPoly(m, [P.astype(np.int32)], 1.); m = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]; r = np.random.default_rng(int(x + y)); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    t = (.82 + .10 * np.sin(xx * 1.5) + .08 * np.sin(yy * 1.7) + .10 * cv2.GaussianBlur(r.normal(0, 1, a.shape[:2]).astype(np.float32), (0, 0), 5) * 5)[..., None]; a[..., :3] = a[..., :3] * (1 - m) + np.array(c) * t * m
    q = np.clip(a[..., :3], 0, 255).astype(np.uint8).copy()
    for i in range(4):
        p, b = P[i], P[(i + 1) % 4]; n = max(3, int(np.linalg.norm(b - p) / 9)); d = (b - p) / np.linalg.norm(b - p); t = np.array((-d[1], d[0]))
        for z in range(n): o = p + (b - p) * (z + .5) / n; cv2.line(q, tuple(int(e) for e in o - t * 4), tuple(int(e) for e in o + t * 4 + d * 2), (196, 180, 148), 1, cv2.LINE_AA)
    a[..., :3] = q
def linea(a, pts, ancho, k, tono=(.72, .55, .48)):
    """arruga: surco suave (pts en píxeles) que oscurece k y aclara la orilla de abajo"""
    m = np.zeros(a.shape[:2], np.float32); p = np.array(pts, np.float32); u = np.linspace(0, 1, 40); t = np.linspace(0, 1, len(p)); c = np.stack([np.interp(u, t, p[:, 0]), np.interp(u, t, p[:, 1])], -1)
    c = np.stack([cv2.GaussianBlur(c[:, i:i + 1].astype(np.float32), (1, 9), 0, borderType=cv2.BORDER_REPLICATE)[:, 0] for i in (0, 1)], -1)
    for i in range(39): cv2.line(m, tuple(int(v * 16) for v in c[i]), tuple(int(v * 16) for v in c[i + 1]), float(np.sin(np.pi * (i + .5) / 39) ** .6), max(1, int(ancho)), cv2.LINE_AA, 4)
    s = cv2.GaussianBlur(m, (0, 0), ancho * .55)[..., None] * k; l = np.roll(s, int(ancho * 1.3), 0) * .35; a[..., :3] = a[..., :3] * (1 - s * (1 - np.array(tono))) * (1 + l * .5)
def marda_mayor():
    """Marda cinco años después: canas, arrugas, piel más seca y las calzas de VanCleef (las MISMAS que trae Edwin), deslavadas y remendadas"""
    j, b = M.leer(N % "marda"); a = M.img(j, b, 0); je, be = M.leer(N % "edwin"); e = M.img(je, be, 0); H = a[:, 1024:].copy(); h = M.hsv(H); yy, xx = np.mgrid[0:1024, 0:1024]
    pelo = ((h[..., 0] > 28) & (h[..., 0] < 62) & (h[..., 1] > .28) & (h[..., 2] < .72) & (yy < 420)).astype(np.float32); pelo = cv2.GaussianBlur(cv2.morphologyEx(pelo, cv2.MORPH_CLOSE, np.ones((9, 9))), (0, 0), 1.5)[..., None]
    l = H[..., :3].mean(-1, keepdims=True); r = np.random.default_rng(5); v = cv2.GaussianBlur(r.normal(0, 1, (1024, 1024)).astype(np.float32), (0, 0), sigmaX=2.2, sigmaY=26); v = np.clip(.62 + v / v.std() * .22, .2, 1)[..., None]      # mechones: unos blancos, otros todavía castaños
    cana = l * np.array((1.12, 1.12, 1.10)) + 26; H[..., :3] = H[..., :3] * (1 - pelo) + (H[..., :3] * .80 * (1 - v) + cana * v) * pelo
    X = lambda x: (x - 700) / 700 * 1024; Y = lambda y: y / 700 * 1024; L = lambda *p: [(X(x), Y(y)) for x, y in p]      # medidas tomadas sobre la hoja a 700 px
    for p, w, k in ((L((1010, 122), (1060, 117), (1118, 119), (1180, 127)), 3, .55), (L((1020, 139), (1070, 134), (1125, 136), (1172, 143)), 3, .5), (L((1111, 147), (1108, 160), (1110, 174)), 3, .55), (L((1127, 147), (1131, 160), (1129, 174)), 3, .5),
                    (L((1008, 216), (1032, 226), (1062, 227), (1086, 216)), 4, .62), (L((1154, 216), (1180, 227), (1208, 226), (1234, 214)), 4, .62), (L((994, 194), (978, 186), (966, 182)), 3, .6), (L((994, 199), (976, 199), (964, 200)), 3, .6), (L((996, 205), (980, 212), (968, 219)), 3, .55), (L((1248, 194), (1264, 186), (1276, 182)), 3, .6), (L((1248, 199), (1266, 199), (1278, 200)), 3, .6), (L((1246, 205), (1262, 212), (1274, 219)), 3, .55),
                    (L((1068, 272), (1050, 288), (1042, 308), (1040, 326)), 5, .7), (L((1176, 272), (1194, 288), (1203, 308), (1205, 326)), 5, .7), (L((1062, 336), (1090, 344), (1122, 346), (1154, 343), (1184, 335)), 4, .35)): linea(H, p, w, k)
    piel = ((h[..., 0] < 34) & (h[..., 1] > .12) & (h[..., 1] < .62) & (h[..., 2] > .55) & (yy < 640)).astype(np.float32); piel = cv2.GaussianBlur(piel, (0, 0), 3)[..., None]; g = cv2.GaussianBlur(r.normal(0, 1, (1024, 1024)).astype(np.float32), (0, 0), 7); g = (g / g.std())[..., None]
    H[..., :3] *= 1 - piel * (.07 + .035 * g); a[:, 1024:] = H
    # calzas: la pierna de Edwin (mitad de abajo de la columna 2 de la hoja), sin tanto negro y con el anaranjado muerto
    q = e[384:656, 512:1024, :3]; s = np.s_[384:656, 512:1024]; lu = q.mean(-1, keepdims=True); f = q * np.array((.58, .56, .50)) + lu * np.array((.36, .34, .28)) + np.array((14, 12, 9)); a[s][..., :3] = f
    for x, y, w, hh, gi, c in ((600, 520, 74, 58, 8, (112, 78, 50)), (850, 470, 58, 70, -11, (88, 92, 78)), (720, 610, 66, 48, 14, (126, 106, 80)), (930, 600, 60, 56, -6, (104, 66, 48))): remiendo(a, x, y, w, hh, gi, c)
    M.guarda(N % "marda_mayor", j, b, {0: a}); cv2.imwrite(A + "/previews/_tx_marda_mayor.jpg", cv2.cvtColor(np.clip(a[..., :3], 0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
# ───────────────────────── de los crudos nuevos (exp/lote2.py)
CQ = "C:/tmp_gavilan/export/creatures/%s.glb"
MAS = "WABarrelHold WABarrelWalk WACrateHold WASackHold WAStandEat WAStandDrink WAHammerLoop WAScrubbing CookingLoop BarTendStand BarServerStand SitGround SitGroundDown SitGroundUp SitChairLow WASit01 WALean01 WACrierStand01 WACrierTalk WAGuardStand02 EmoteReadStart EmoteReadLoop EmoteReadEnd EmoteBeg EmoteCry EmoteShy EmoteCheer EmoteApplaud EmoteWave EmoteKneel EmoteShout ReadyBow AttackBow LoadBow ReadySpellDirected SpellCastDirected SpellCastOmni ChannelCastDirected StealthStand StealthWalk Jump JumpStart JumpEnd JumpLandRun Dodge ReadyUnarmed AttackUnarmed Sprint Sleep SleepUp Ready2H Attack2H Parry2H".split()
class P:
    def __init__(s, crudo, mas=()):
        s.t = N % ("_t_" + crudo); M.adelgazar(CQ % crudo, s.t, M.H + MAS + list(mas)); s.j, b = M.leer(s.t); s.b = bytearray(b); s.a = M.img(s.j, b, 0); s.nue = {}; s.adj = A + f"/exp/npc/{crudo}.adj.json"; s.n = crudo
        p = s.prims()[0][1]; q = p["attributes"]; s.V, s.N_, s.J, s.W, s.U = (s.arr(q[k]) for k in ("POSITION", "NORMAL", "JOINTS_0", "WEIGHTS_0", "TEXCOORD_0")); s.hu = [s.j["nodes"][k].get("name", "")[5:] for k in s.j["skins"][0]["joints"]]
    def prims(s): return [(n.get("name", ""), p) for n in s.j["nodes"] if "mesh" in n for p in s.j["meshes"][n["mesh"]]["primitives"]]
    def arr(s, i):
        c = s.j["accessors"][i]; v = s.j["bufferViews"][c["bufferView"]]; t = {5126: np.float32, 5121: np.uint8, 5123: np.uint16, 5125: np.uint32}[c["componentType"]]; k = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4)[c["type"]]; o = v.get("byteOffset", 0) + c.get("byteOffset", 0); st = v.get("byteStride", 0); assert st in (0, k * np.dtype(t).itemsize), "intercalado"
        a = np.frombuffer(s.b, t, c["count"] * k, o); return (a.reshape(-1, k) if k > 1 else a).copy()
    def nuevo(s, a, tipo, comp, **k):
        s.b += b"\0" * (-len(s.b) % 4); s.j["bufferViews"].append(dict(buffer=0, byteOffset=len(s.b), byteLength=a.nbytes)); s.b += a.tobytes(); s.j["accessors"].append(dict(bufferView=len(s.j["bufferViews"]) - 1, componentType=comp, count=len(a), type=tipo, **k)); return len(s.j["accessors"]) - 1
    def peso(s, re_):
        """cuánto pertenece cada vértice a los huesos que cumplen la expresión (0-1)"""
        import re; k = np.array([bool(re.search(re_, h)) for h in s.hu]); return (k[s.J] * s.W.astype(np.float32) / 255).sum(1)
    def usados(s, geo): import re; return np.unique(np.concatenate([s.arr(p["indices"]) for n, p in s.prims() if re.search(geo, n)]))
    def mancha(s, geo, w):
        """peso por vértice → máscara sobre la hoja de textura"""
        import re; h, an = s.a.shape[:2]; m = np.zeros((h, an), np.float32)
        for n, p in s.prims():
            if not re.search(geo, n): continue
            I = s.arr(p["indices"]).reshape(-1, 3)
            for t in I[(w[I] > .02).any(1)]: q = s.U[t] * (an, h); q = np.stack([q[:, 0] % an, q[:, 1] % h], -1) if (q.max(0) - q.min(0)).max() < 400 else q; cv2.fillPoly(m, [np.round(q).astype(np.int32)], float(w[t].mean()))
        return cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5))), (0, 0), 4)[..., None]
    def flaco(s, k):
        """adelgaza la malla: cada parte se encoge hacia el eje de su hueso. k = {expresión de huesos: fracción}"""
        ib = s.arr(s.j["skins"][0]["inverseBindMatrices"]) if s.j["accessors"][s.j["skins"][0]["inverseBindMatrices"]]["type"] != "MAT4" else None; V = s.V.copy(); o = np.unique(np.concatenate([s.usados(".")]))
        d = np.zeros(len(V), np.float32)
        for r, f in k.items(): d += s.peso(r) * f
        x = np.round(V, 4); _, inv = np.unique(x, axis=0, return_inverse=True); n = np.zeros((inv.max() + 1, 3)); np.add.at(n, inv, s.N_); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-6); dd = np.zeros(inv.max() + 1); c = np.bincount(inv); np.add.at(dd, inv, d); V -= (n[inv] * (dd / c)[inv, None]).astype(np.float32)
        for n_, p in s.prims():
            if p["attributes"]["POSITION"] == s.prims()[0][1]["attributes"]["POSITION"]: pass
        i = s.prims()[0][1]["attributes"]["POSITION"]; c = s.j["accessors"][i]; v = s.j["bufferViews"][c["bufferView"]]; o = v.get("byteOffset", 0) + c.get("byteOffset", 0); s.b[o:o + V.nbytes] = V.astype(np.float32).tobytes(); s.V = V
    def tinte(s, m, c, k=1.): l = s.a[..., :3].mean(-1, keepdims=True) / 255; m = m * k; s.a[..., :3] = s.a[..., :3] * (1 - m) + np.array(c) * (.35 + 1.05 * l) * m
    def quita(s, re_): import re; [n.pop("mesh") for n in s.j["nodes"] if "mesh" in n and re.search(re_, n.get("name", ""))]
    def capa(s, V, Nn, U, I, im, nombre, alfa=False, J=None, W=None):
        """prenda extra pegada al mismo esqueleto (mismos huesos y pesos de los vértices I)"""
        import io as _io; from PIL import Image as Im
        u, inv = np.unique(I, return_inverse=True); q = _io.BytesIO(); Im.fromarray(np.clip(im, 0, 255).astype(np.uint8)).save(q, "PNG"); q = q.getvalue(); s.b += b"\0" * (-len(s.b) % 4); s.j["bufferViews"].append(dict(buffer=0, byteOffset=len(s.b), byteLength=len(q))); s.b += q
        s.j["images"].append(dict(mimeType="image/png", bufferView=len(s.j["bufferViews"]) - 1)); s.j["textures"].append(dict(source=len(s.j["images"]) - 1, **({"sampler": 0} if s.j.get("samplers") else {}))); s.j["materials"].append(dict(name=nombre, doubleSided=True, **(dict(alphaMode="MASK", alphaCutoff=.5) if alfa else {}), pbrMetallicRoughness=dict(baseColorTexture=dict(index=len(s.j["textures"]) - 1), metallicFactor=0, roughnessFactor=.95)))
        P_ = V[u].astype(np.float32); at = dict(POSITION=s.nuevo(P_, "VEC3", 5126, min=P_.min(0).tolist(), max=P_.max(0).tolist()), NORMAL=s.nuevo(Nn[u].astype(np.float32), "VEC3", 5126), TEXCOORD_0=s.nuevo(U[u].astype(np.float32), "VEC2", 5126), JOINTS_0=s.nuevo((s.J if J is None else J)[u], "VEC4", s.j["accessors"][s.prims()[0][1]["attributes"]["JOINTS_0"]]["componentType"]), WEIGHTS_0=s.nuevo((s.W if W is None else W)[u], "VEC4", 5121, normalized=True))
        s.j["meshes"].append(dict(name=nombre, primitives=[dict(attributes=at, indices=s.nuevo(inv.astype(np.uint32).ravel(), "SCALAR", 5125), material=len(s.j["materials"]) - 1, mode=4)])); o = next(n for n in s.j["nodes"] if "skin" in n); s.j["nodes"].append(dict(name=nombre, mesh=len(s.j["meshes"]) - 1, skin=o["skin"])); k = next(i for i, n in enumerate(s.j["nodes"]) if n is o)
        pa = next((n for n in s.j["nodes"] if k in n.get("children", [])), None); (pa["children"] if pa else s.j["scenes"][0]["nodes"]).append(len(s.j["nodes"]) - 1)
    def fin(s, clave):
        M.guarda(N % clave, s.j, bytes(s.b), {0: s.a, **s.nue}); os.remove(s.t)
        if os.path.exists(s.adj): import shutil; shutil.copy(s.adj, N[:-4] % clave + ".adj.json")
def tizne(p, geo, w, k, sem=1):
    m = p.mancha(geo, w); r = np.random.default_rng(sem); g = cv2.GaussianBlur(r.normal(0, 1, p.a.shape[:2]).astype(np.float32), (0, 0), 7); g = np.clip(.75 + g / g.std() * .25, .25, 1)[..., None]; p.a[..., :3] = p.a[..., :3] * (1 - m * g * k) + np.array((26, 23, 22)) * m * g * k
def deslava(p, y0=0, gris=.35, osc=.85):
    """ropa percudida (mitad izquierda de la hoja = cuerpo)"""
    q = p.a[:, :1024, :3]; h = M.hsv(p.a[:, :1024]); piel = ((h[..., 0] < 32) & (h[..., 1] > .28) & (h[..., 1] < .62) & (h[..., 2] > .5)).astype(np.float32); piel = cv2.GaussianBlur(piel, (0, 0), 3)[..., None]; r = np.random.default_rng(3); g = cv2.GaussianBlur(r.normal(0, 1, q.shape[:2]).astype(np.float32), (0, 0), 14); g = (g / g.std())[..., None]
    f = (q * (1 - gris) + q.mean(-1, keepdims=True) * np.array((1.04, .98, .86)) * gris) * osc * (1 + .10 * g); p.a[:, :1024, :3] = q * piel + f * (1 - piel)
def nuevo():
    """El Traidor de los Defias = Nuevo: el de verdad, flaco, percudido y con las manos negras de pólvora. El pañuelo es la pieza Head_Item: se pone y se quita desde la toma"""
    p = P("q_traidor"); p.flaco({"Spine|SpineLow|Chest|Pelvis|LoinBk": .040, "Arm1|Arm[LR]$|Elbow": .028, "Arm2": .016, "Leg1|Leg2": .026, "Shoulder|Neck1": .024, "^(4|8|10|17|18|19)$": .036}); deslava(p, gris=.4, osc=.82)
    tizne(p, "Glove|Geoset0|Torso", np.clip(p.peso("Hand|Finger|Thumb"), 0, 1), .88); tizne(p, "Glove|Geoset0|Torso", np.clip(p.peso("Arm2") * .8, 0, 1), .42, 2); p.fin("nuevo")
def lab(c, inv=False): c = np.asarray(c, np.float32); return cv2.cvtColor(c, cv2.COLOR_LAB2RGB) * 255 if inv else cv2.cvtColor(np.clip(c, 0, 255).astype(np.float32) / 255, cv2.COLOR_RGB2LAB)
def palida(p, f=.8):
    """lleva la piel a la de Edwin y la niña (mejilla con mejilla)"""
    je, be = M.leer(N % "edwin"); T1 = lab(M.img(je, be, 0)[345:400, 1472:1536, :3].mean((0, 1))[None, None])[0, 0]; a = p.a; h = M.hsv(a); T0 = lab(a[420:470, 1400:1450, :3].mean((0, 1))[None, None])[0, 0]
    m = ((h[..., 0] < 42) & (h[..., 1] > .22) & (h[..., 2] > .42)).astype(np.float32); m[:330, :512] = 0; m[250:, 512:1024] = 0; m[620:, 1024:1540] = 0; m = cv2.GaussianBlur(m, (0, 0), 1.5)[..., None]
    T = lab(a[..., :3]); T[..., 0] += (T1[0] - T0[0]) * f; T[..., 1] *= 1 - f + f * T1[1] / T0[1]; T[..., 2] *= 1 - f + f * T1[2] / T0[2]; a[..., :3] = a[..., :3] * (1 - m) + lab(T, True) * m
def ojos(p, H=112):
    """iris verdes como los de la niña"""
    for m in {q["material"] for n, q in p.prims() if "Eyes" in n}:
        k = p.j["textures"][p.j["materials"][m]["pbrMetallicRoughness"]["baseColorTexture"]["index"]]["source"]; a = p.a if k == 0 else p.nue.get(k, M.img(p.j, bytes(p.b), k)); h = M.hsv(a); s = np.s_[620:, 1400:] if k == 0 else np.s_[:]; w = ((h[..., 0] > 140) & (h[..., 0] < 260) & (h[..., 1] > .25))[s]; print("ojos: imagen", k, a.shape, int(w.sum())); h[s][..., 0][w] = H
        a[s][..., :3] = np.where(w[..., None], cv2.cvtColor(h, cv2.COLOR_HSV2RGB)[s] * 255, a[s][..., :3]); p.nue.update({k: a} if k else {})
def delantal(p, y0, y1, cin, ancho, im, mas=None, cenido=False):
    """delantal de tela pegado al frente del cuerpo: peto de y1 a la cintura y falda hasta y0 (los modelos miran a +X)"""
    vis = p.usados("Geoset0|Torso|Trousers|Belt|Boots"); V, J, W = p.V[vis], p.J[vis], p.W[vis]; V, J, W = (np.concatenate(z) for z in zip((V, J, W), mas)) if mas else (V, J, W); G, K = 17, 40; ys = np.linspace(y1, y0, K); us = np.linspace(-1, 1, G); X = np.zeros((K, G)); Z = np.zeros((K, G)); jo, wo = np.zeros((K, G, 4), p.J.dtype), np.zeros((K, G, 4), np.uint8); pel = p.hu.index("EXP_C1_Pelvis1")
    for a, y in enumerate(ys):
        w = np.interp(y, [y0, cin, y1], [ancho[2], ancho[1], ancho[0]])
        for b, u in enumerate(us):
            z = w * u; c = V[(abs(V[:, 1] - y) < .06) & (abs(V[:, 2] - z) < .045)]; X[a, b] = c[:, 0].max() if len(c) else np.nan; Z[a, b] = z
            d = (V[:, 1] - y) ** 2 + (V[:, 2] - z) ** 2 + (V[:, 0] < 0) * .1; k = d.argmin(); g = {}
            for h, q in zip(J[k], W[k]): g[int(h)] = g.get(int(h), 0) + float(q) / 255
            t = np.clip((cin - y) / .15, 0, 1) * .5; g = {h: q * (1 - t) for h, q in g.items()}; g[pel] = g.get(pel, 0) + t; L = sorted(g.items(), key=lambda e: -e[1])[:4]; su = sum(q for _, q in L); q8 = [int(round(255 * q / su)) for _, q in L]; q8[0] += 255 - sum(q8); jo[a, b, :len(L)] = [h for h, _ in L]; wo[a, b, :len(L)] = q8
    f = X[ys < cin]; lle = np.nanmax(X[(ys < cin) & (ys > cin - .22)], 0); X[ys < cin] = np.fmax(f, lle * np.linspace(1, .93, len(f))[:, None]); X = np.where(np.isnan(X), np.nanmin(X, 1, keepdims=True), X); X = cv2.GaussianBlur(X.astype(np.float32), (0, 0), 1.1) + .022
    X += .022 * np.clip((cin - ys) / .12, 0, 1)[:, None]; X -= .030 * us[None] ** 2 * np.clip((y1 - ys) / .12, .3, 1)[:, None]; X += (np.cos(us * 13)[None] * .012 * np.clip((cin - ys) / .3, 0, 1)[:, None]); P_ = np.stack([X, np.broadcast_to(ys[:, None], X.shape), Z], -1); dy, dz = np.gradient(P_, axis=0), np.gradient(P_, axis=1); n = np.cross(dy, dz); n /= np.linalg.norm(n, axis=-1, keepdims=True); n *= np.sign(n[..., :1])
    if cenido:      # peto pegado al vestido (28-dic): cada punto se proyecta sobre el triángulo que tiene enfrente y hereda sus huesos; bajo el busto la tela cae derecha a la cintura
        import re; T = np.concatenate([p.arr(q["indices"]).reshape(-1, 3) for n_, q in p.prims() if re.search("Geoset0|Torso|Trousers|Belt|Boots", n_)]); A_, B_, C_ = (p.V[T[:, k]] for k in range(3)); det = (B_[:, 1] - A_[:, 1]) * (C_[:, 2] - A_[:, 2]) - (B_[:, 2] - A_[:, 2]) * (C_[:, 1] - A_[:, 1]); H = np.full((K, G), np.nan); JH = {}
        for a in range(K):
            if ys[a] < cin - .10: continue
            for b in range(G):
                dy_, dz_ = ys[a] - A_[:, 1], Z[a, b] - A_[:, 2]
                with np.errstate(all="ignore"): u = (dy_ * (C_[:, 2] - A_[:, 2]) - dz_ * (C_[:, 1] - A_[:, 1])) / det; w = ((B_[:, 1] - A_[:, 1]) * dz_ - (B_[:, 2] - A_[:, 2]) * dy_) / det
                k = np.where((abs(det) > 1e-10) & (u >= -1e-4) & (w >= -1e-4) & (u + w <= 1.0001))[0]
                if not len(k): continue
                x = A_[k, 0] + u[k] * (B_[k, 0] - A_[k, 0]) + w[k] * (C_[k, 0] - A_[k, 0]); m = x.argmax(); H[a, b] = x[m]; g = {}
                for v, f_ in zip(T[k[m]], (1 - u[k[m]] - w[k[m]], u[k[m]], w[k[m]])):
                    for h, q in zip(p.J[v], p.W[v]): g[int(h)] = g.get(int(h), 0) + float(q) / 255 * max(f_, 0)
                JH[a, b] = g
        H = np.where(np.isnan(H), X - .022, H); pecho = H.argmax(0); c_ = int(np.argmin(abs(ys - cin)))
        for b in range(G):
            m = min(int(np.argmax(np.where(ys > cin + .06, H[:, b], -9))), c_ - 1); r_ = np.arange(m, c_ + 1); H[r_, b] = np.maximum(H[r_, b], np.interp(r_, (m, c_), (H[m, b], X[c_, b] - .012)) - .006)
        s_ = np.clip((ys - (cin - .02)) / .06, 0, 1)[:, None]; X = np.where(s_ > 0, (H + .011) * s_ + X * (1 - s_), X); X = np.where(s_ > 0, np.maximum(cv2.GaussianBlur(X.astype(np.float32), (0, 0), .6), np.where(s_ >= 1, H + .009, -9)), X)
        for (a, b), g in JH.items():
            if ys[a] < cin: continue
            t = np.clip((cin + .10 - ys[a]) / .10, 0, 1); viejo = {}
            for h, q in zip(jo[a, b], wo[a, b]): viejo[int(h)] = viejo.get(int(h), 0) + float(q) / 255
            g = {h: g.get(h, 0) * (1 - t) + viejo.get(h, 0) * t for h in {*g, *viejo}}; L = sorted(g.items(), key=lambda e: -e[1])[:4]; su = sum(q for _, q in L); q8 = [int(round(255 * q / su)) for _, q in L]; q8[0] += 255 - sum(q8); jo[a, b] = 0; wo[a, b] = 0; jo[a, b, :len(L)] = [h for h, _ in L]; wo[a, b, :len(L)] = q8
        P_ = np.stack([X, np.broadcast_to(ys[:, None], X.shape), Z], -1); dy, dz = np.gradient(P_, axis=0), np.gradient(P_, axis=1); n = np.cross(dy, dz); n /= np.linalg.norm(n, axis=-1, keepdims=True); n *= np.sign(n[..., :1])
    U = np.stack(np.meshgrid(np.linspace(0, 1, G), np.linspace(0, 1, K)), -1); i = np.arange(K * G).reshape(K, G); q = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 3); r = lambda e: e.reshape(-1, e.shape[-1])
    p.capa(r(P_), r(n), r(U), q, im, "delantal", J=r(jo), W=r(wo))
def tirantes(p, y0, y1, z0, z1, im, an=.030, K=26):
    """dos tirantes de tela del peto (y0, ±z0) al hombro (y1, ±z1), proyectados sobre el vestido y con sus mismos huesos"""
    import re; T = np.concatenate([p.arr(q["indices"]).reshape(-1, 3) for n_, q in p.prims() if re.search("Geoset0|Torso|Trousers|Belt|Boots", n_)]); A_, B_, C_ = (p.V[T[:, k]] for k in range(3)); det = (B_[:, 1] - A_[:, 1]) * (C_[:, 2] - A_[:, 2]) - (B_[:, 2] - A_[:, 2]) * (C_[:, 1] - A_[:, 1])
    for lado in (-1, 1):
        ys = np.linspace(y0, y1, K); X = np.full((K, 3), np.nan); Z = np.zeros((K, 3)); jo, wo = np.zeros((K, 3, 4), p.J.dtype), np.zeros((K, 3, 4), np.uint8)
        for a, y in enumerate(ys):
            for b in range(3):
                z = lado * np.interp(a, (0, K - 1), (z0, z1)) + (b - 1) * an / 2; Z[a, b] = z; dy_, dz_ = y - A_[:, 1], z - A_[:, 2]
                with np.errstate(all="ignore"): u = (dy_ * (C_[:, 2] - A_[:, 2]) - dz_ * (C_[:, 1] - A_[:, 1])) / det; w = ((B_[:, 1] - A_[:, 1]) * dz_ - (B_[:, 2] - A_[:, 2]) * dy_) / det; k = np.where((abs(det) > 1e-10) & (u >= -1e-4) & (w >= -1e-4) & (u + w <= 1.0001))[0]
                if not len(k): continue
                x = A_[k, 0] + u[k] * (B_[k, 0] - A_[k, 0]) + w[k] * (C_[k, 0] - A_[k, 0]); m = x.argmax(); X[a, b] = x[m]; v = T[k[m]][int(np.argmax((1 - u[k[m]] - w[k[m]], u[k[m]], w[k[m]])))]; jo[a, b], wo[a, b] = p.J[v], p.W[v]
        ok = ~np.isnan(X).any(1); n_ok = len(ok) if ok.all() else int(np.argmin(ok)); print("tirante", lado, n_ok, "de", K); X, Z, ys, jo, wo = X[:n_ok], Z[:n_ok], ys[:n_ok], jo[:n_ok], wo[:n_ok]; X = cv2.GaussianBlur(X.astype(np.float32), (1, 0), 0) if 0 else X
        X = np.maximum(X, np.stack([np.convolve(np.pad(X[:, b], 2, "edge"), np.ones(5) / 5, "valid") for b in range(3)], 1)) + .010
        P_ = np.stack([X, np.broadcast_to(ys[:, None], X.shape), Z], -1); dy, dz = np.gradient(P_, axis=0), np.gradient(P_, axis=1); n = np.cross(dy, dz); n /= np.linalg.norm(n, axis=-1, keepdims=True); n *= np.sign(n[..., :1]); U = np.stack(np.meshgrid(np.linspace(.30, .42, 3), np.linspace(.42, .05, n_ok)), -1); i = np.arange(n_ok * 3).reshape(n_ok, 3); q = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 3); r = lambda e: e.reshape(-1, e.shape[-1]); p.capa(r(P_), r(n), r(U), q, im, "delantal", J=r(jo), W=r(wo))
def arruga(im, sem=2):
    """arrugas, trama y dobladillo pintados: sin eso el peto se veía de lámina"""
    r = np.random.default_rng(sem); h, w = im.shape[:2]; m = np.zeros((h, w), np.float32); f = np.ones((h, w), np.float32)
    for x0, y0, x1, y1, g, k in ((60, 40, 190, 380, 9, .5), (452, 40, 320, 390, 9, .5), (120, 60, 160, 420, 7, .4), (400, 70, 350, 420, 7, .4), (256, 170, 236, 420, 8, .35), (300, 110, 288, 400, 6, .3), (200, 90, 214, 330, 6, .3), (40, 210, 180, 300, 7, .35), (470, 230, 330, 310, 7, .35)):
        t = np.linspace(0, 1, 24); P_ = np.stack([x0 + (x1 - x0) * t + 9 * np.sin(t * 5 + x0), y0 + (y1 - y0) * t], -1).astype(np.int32); q = np.zeros((h, w), np.float32); cv2.polylines(q, [P_], False, float(k), g); m = np.maximum(m, q)
    s = cv2.GaussianBlur(m, (0, 0), 6); l = np.roll(cv2.GaussianBlur(m, (0, 0), 5), 11, 1); f *= 1 - .62 * s + .30 * l; g = cv2.GaussianBlur(r.normal(0, 1, (h, w)).astype(np.float32), (0, 0), 2.2); f *= 1 + .05 * g / g.std(); f[30:36] *= .55; f[:30] *= 1.06; f[:, 14:18] *= .7; f[:, -18:-14] *= .7; p_ = (np.arange(w) // 9 % 2 == 0); f[24:27, p_] *= .6
    o = im.copy(); o[..., :3] = np.clip(o[..., :3] * f[..., None] * np.array((1.03, .97, .86)), 0, 255); return o
def falda(p, y0, y1, im, vuelo=.10, G=56, K=30):
    """falda entera, en redondo, de la cintura (y1) casi al tobillo (y0): nunca por dentro del cuerpo, se abre hacia abajo y la mueven la cadera y las dos piernas repartidas. Regresa (V, J, W) para que el delantal vaya por fuera"""
    vis = p.usados("Geoset0|Torso|Trousers|Belt|Boots"); V = p.V[vis]; cx = float(V[(abs(V[:, 1] - y1) < .06) & (abs(V[:, 2]) < .2)][:, 0].mean()); an = np.linspace(0, 2 * np.pi, G + 1); ys = np.linspace(y1, y0, K); R = np.zeros((K, G))
    for a, y in enumerate(ys):
        c = V[(abs(V[:, 1] - y) < .05) & (abs(V[:, 2]) < .32)]; x, z = c[:, 0] - cx, c[:, 2]
        for b in range(G): d = np.stack([np.cos(an[b]), np.sin(an[b])]); R[a, b] = max((x * d[0] + z * d[1]).max(), .06) if len(c) else 0
    R = np.maximum.accumulate(R, 0); R = np.concatenate([R] * 3, 1); R = cv2.GaussianBlur(R.astype(np.float32), (0, 0), 1.6)[:, G:2 * G]; t = np.linspace(0, 1, K)[:, None]; R = R + .012 + vuelo * t ** 1.2 + .016 * np.sin(an[None, :G] * 11) * t + .008 * np.sin(an[None, :G] * 5 + 1) * t; R = np.concatenate([R, R[:, :1]], 1)
    P_ = np.stack([cx + R * np.cos(an), np.broadcast_to(ys[:, None], R.shape), R * np.sin(an)], -1).astype(np.float32); dy, da = np.gradient(P_, axis=0), np.gradient(P_, axis=1); n = np.cross(dy, da); n /= np.linalg.norm(n, axis=-1, keepdims=True); fu = np.stack([np.cos(an), 0 * an, np.sin(an)], -1)[None]; n *= np.sign((n * fu).sum(-1, keepdims=True)); m = (n[:, 0] + n[:, -1]) / 2; n[:, 0] = n[:, -1] = m
    hu = {k: p.hu.index(k) for k in p.hu if k}; pel = p.hu.index("EXP_C1_Pelvis1"); pie = lambda l, i: p.hu.index(f"EXP_{l}1_Leg{i}Twist{3 if i == 1 else 1}"); jo = np.zeros((K, G + 1, 4), p.J.dtype); wo = np.zeros((K, G + 1, 4), np.uint8); lz = {l: p.V[(p.J[:, 0] == pie(l, 1)) & (p.W[:, 0] > 60)][:, 2].mean() for l in "LR"}; sg = np.sign(lz["L"])
    for a, tt in enumerate(t[:, 0]):
        k = np.clip((tt - .10) / .9, 0, 1) * .62; baja = np.clip((tt - .62) / .38, 0, 1) * .45
        for b in range(G + 1): li = .5 + .5 * np.clip(np.sin(an[b]) * sg * 1.1, -1, 1); q = [1 - k, k * li * (1 - baja), k * (1 - li) * (1 - baja), k * baja]; jo[a, b] = [pel, pie("L", 1), pie("R", 1), pie("L" if li > .5 else "R", 2)]; w = [int(round(255 * e)) for e in q]; w[0] += 255 - sum(w); wo[a, b] = w
    U = np.stack(np.meshgrid(np.linspace(0, 3, G + 1), np.linspace(0, 1, K)), -1); i = np.arange(K * (G + 1)).reshape(K, G + 1); q = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 3); r = lambda e: e.reshape(-1, e.shape[-1]); T_ = r(P_)[q[len(q) // 2]]; q = q if (np.cross(T_[1] - T_[0], T_[2] - T_[0]) * r(n)[q[len(q) // 2][0]]).sum() > 0 else q[:, ::-1]
    p.capa(r(P_), r(n), r(U), q, im, "falda", J=r(jo), W=r(wo)); return r(P_), r(jo), r(wo)
def tela(c, w=512, h=1024, sem=4, manchas=9, franja=.42):
    r = np.random.default_rng(sem); yy, xx = np.mgrid[0:h, 0:w]; g = cv2.GaussianBlur(r.normal(0, 1, (h, w)).astype(np.float32), (0, 0), 30); g /= g.std(); t = 1 + .05 * np.sin(xx * 1.6) + .04 * np.sin(yy * 1.6) + .07 * g + .07 * np.cos(xx / w * 26) * np.clip(yy / h - .35, 0, 1) * 2; a = np.array(c) * t[..., None]
    m = np.zeros((h, w), np.float32)
    for _ in range(manchas): cv2.ellipse(m, (int(r.uniform(.15, .85) * w), int(r.uniform(.25, .9) * h)), (int(r.uniform(12, 45)), int(r.uniform(10, 34))), r.uniform(0, 180), 0, 360, float(r.uniform(.2, .5)), -1)
    m = cv2.GaussianBlur(m, (0, 0), 7)[..., None]; a = a * (1 - m) + np.array((118, 84, 48)) * m; b = np.minimum(np.minimum(xx, w - 1 - xx) / 14, np.minimum(yy, h - 1 - yy) / 14)[..., None]; a = a * np.where((b > .8) & (b < 1.1), .62, 1.); c = np.exp(-((yy - h * franja) / 9.) ** 2)[..., None]; a = a * (1 - .45 * c); return np.dstack([a, np.full((h, w), 255.)])
def hope(clave="hope", cenido=False):
    """Vanessa a los 20, sirviendo sopa: el modelo oficial de «Hope Saldean», con la piel de la niña, ropa de lana café y delantal manchado. SIN pañuelo"""
    p = P("q_hope"); palida(p, .5); ojos(p); q = p.a[:, :1024]; h = M.hsv(q); tel = ((h[..., 0] > 42) & (h[..., 0] < 220) | (h[..., 1] < .2)).astype(np.float32); tel[330:, :512] = 0; tel[740:, 512:] = 0; tel = cv2.GaussianBlur(tel, (0, 0), 2)[..., None]; l = q[..., :3].mean(-1, keepdims=True) / 255
    q[..., :3] = q[..., :3] * (1 - tel) + (np.array((40, 30, 24)) + np.array((150, 122, 96)) * l * 1.15) * tel; im = tela((178, 166, 142)); remiendo(im, 170, 720, 96, 80, 7, (120, 98, 76)); remiendo(im, 380, 560, 70, 78, -9, (134, 122, 104)); fa = tela((122, 94, 72), sem=9, manchas=4, franja=9.); fa[:62, :, :3] = im[300:362, :, :3] * .92; fa[60:64, :, :3] *= .5; delantal(p, .62, 1.50, 1.16, (.10, .19, .25), arruga(im) if cenido else im, falda(p, .30, 1.17, fa), cenido); tirantes(p, 1.485, 1.72, .088, .115, arruga(im)) if cenido else None; p.fin(clave)
def hope_b():
    """la misma, con el peto del delantal pegado al vestido (sopa, 28-dic)"""
    hope("hope_b", True)
def simple(crudo, clave, gris=0., osc=1.): p = P(crudo); deslava(p, gris=gris, osc=osc) if gris else None; p.fin(clave)
def gryan(): simple("q_gryan", "gryan")
def verdetez(): simple("q_verdetez", "verdetez")
def sombra(): simple("q_sombra", "sombra")
def ines(): simple("q_ines", "ines")
def fendrel(): simple("q_fendrel", "fendrel")
def tomas(): simple("q_tomas", "tomas", .3, .9)
def defias(): [simple("q_" + a, b, .25, .88) for a, b in (("looter", "defias_a"), ("capataz", "defias_b"), ("trapper", "defias_c"), ("sombra_b", "defias_d"))]
def olmo(): import shutil; shutil.copy(A + "/exp/npc/p_olmo.glb", N % "olmo"); [shutil.copy(f, N[:-4] % "olmo" + ".adj.json") for f in [A + "/exp/npc/p_olmo.adj.json"] if os.path.exists(f)]; shutil.copy(A + "/../_kit_atlas3d/wx/creatures/o1_oso.glb", N % "oso")
FLACO = {"Spine|SpineLow|Chest|Pelvis|LoinBk": .036, "Arm1|Arm[LR]$|Elbow": .026, "Arm2": .015, "Leg1|Leg2": .024, "Shoulder|Neck1": .020, "^(4|8|10|17|18|19)$": .032}
def hilo(p):
    """hilo rojo que asoma en la orilla de la manga: lo que queda de un pañuelo Defias descosido"""
    q = np.clip(p.a[..., :3], 0, 255).astype(np.uint8).copy(); r = np.random.default_rng(2); x = np.linspace(0, 512, 90)
    for y0, g in ((186, 3),): P_ = np.stack([x, y0 + 4 * np.sin(x * .09) + 3 * np.sin(x * .23)], -1).astype(np.int32); cv2.polylines(q, [P_ + (2, 3)], False, (30, 14, 12), g + 1, cv2.LINE_AA); cv2.polylines(q, [P_], False, (196, 24, 22), g, cv2.LINE_AA)
    p.a[..., :3] = q
def pobres(solo="abcdefg"):
    """la fila del hambre: gente real de Páramos (refugiados del Cataclismo), más flacos y percudidos; el b lleva el hilo rojo"""
    for k in solo:
        if not os.path.exists(CQ % ("q_pobre_" + k)): print("falta pobre", k); continue
        p = P("q_pobre_" + k); p.flaco(FLACO); deslava(p, gris=.4, osc=.82); hilo(p) if k == "b" else None; p.fin("pobre_" + k)
def mas_defias(): [simple("q_" + a, b, .25, .88) for a, b in (("henchman", "defias_e"), ("highwayman", "defias_f"), ("knuckle", "defias_g"))]
def cocinitas():
    """múrloc: el GLB trae solo el brillo; la piel salió aparte por su aspecto 1305 (exp/lote5.py)"""
    import modelos as M; from PIL import Image; j, b = M.leer(A + "/exp/npc/q_cocinitas.glb"); im = np.asarray(Image.open(A + "/exp/crudo/piel_murloc/1113057.png").convert("RGB")); j["materials"][0].update(name="piel", doubleSided=True); j["materials"][0]["pbrMetallicRoughness"]["roughnessFactor"] = .7; M.guarda(A + "/npc/cocinitas.glb", j, b, {0: im})
def mamporro(): simple("q_mamporro", "mamporro")
HOJA = (("Hope (Vanessa)", "hope"), ("Marda, 5 años después", "marda_mayor"), ("Marda", "marda"), ("Edwin VanCleef", "edwin"), ("Vanessa niña", "nina"), ("Don Mamporro", "mamporro"), ("Capitán Verdetez", "verdetez"), ("Nuevo", "nuevo"), ("Tomás", "tomas"), ("Cocinitas", "cocinitas"), ("Gryan Mantorrecio", "gryan"), ("Sombra (Eustaquio)", "sombra"), ("Olmo", "olmo"), ("El oso de Olmo", "oso"), ("Inés", "ines"), ("Fendrel", "fendrel"),
        *[("Defias " + k, "defias_" + k) for k in "abcdefg"], *[("Fila " + k, "pobre_" + k) for k in "abcdefg"])
def hoja():
    import traza; from PIL import Image, ImageDraw, ImageFont; oc = "EyeGlow|-hand|Shoulder|Shield|Head_Item"; W, H, C = 236, 268, 8; n = len(HOJA); S = Image.new("RGB", (W * C, H * ((n + C - 1) // C)), (24, 25, 29)); d = ImageDraw.Draw(S); f = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 16)
    for k, (t, m) in enumerate(HOJA):
        x, y = W * (k % C), H * (k // C); r = N % m
        if os.path.exists(r): S.paste(traza.cara(r, 440, 440, giro=18, cuerpo=m == "oso", oculta=oc).resize((W - 6, W - 6), Image.LANCZOS), (x + 3, y + 3))
        else: d.text((x + 60, y + 100), "falta", (230, 90, 80), f)
        d.text((x + 8, y + W + 3), t, (255, 226, 150), f)
    S.save(A + "/previews/reparto_p1.jpg", quality=90)
if __name__ == "__main__":
    for k in sys.argv[1:]: globals()[k]()
