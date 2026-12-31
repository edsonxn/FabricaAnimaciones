# -*- coding: utf-8 -*-
"""29-dic (Edson: «que no se vea básico»): el SUELO del juego tal como lo pinta el .esm: cada casilla LAND trae su textura base y sus capas (tierra, grava, pasto seco, asfalto) con opacidad por vértice.
   → diorama/<n>_pin2.jpg (8192 px)  y  diorama/<n>_pasto.json = [[x, y, tipo, tam, giro]…] donde el juego siembra pasto (LTEX → GRAS).      python -X utf8 _suelo_real.py <n> [px]"""
import sys, os, json, struct, io, glob, numpy as np, cv2
from PIL import Image
AQ = os.path.dirname(os.path.abspath(__file__)) + "/"; sys.path.insert(0, AQ + "../../../nucleo/atlas3d/bethesda"); import esm, bsa
n = sys.argv[1]; PX = int(sys.argv[2]) if len(sys.argv) > 2 else 4096; D = json.load(open(AQ + f"diorama/{n}.json")); cx, cy = D["centro"][:2]; R = (D["caja"][2] - D["caja"][0]) * 100 / D["escala"] / 2; print("medio lado", R)
import pueblos as PU_; REFS_ = PU_.SITIOS[n]["refs"]; MUNDO_ = {"mis_freeside": b"freesideworld", "mal_strip": b"thestripworldnew"}.get(REFS_, b"wastelandnv")
B = bsa.abrir(glob.glob("C:/Program Files (x86)/Steam/steamapps/common/Fallout New Vegas/Data/Fallout - Textures*.bsa")); L = esm.Lector("fo")
def lee(r):
    for b in B:
        try: return np.array(Image.open(io.BytesIO(b.lee(r))).convert("RGBA"))
        except Exception: pass
    print("  falta", r)
LT, TX, GR = {}, {}, {}
for t, f, fl, i, tam, _ in L.recorre(lambda e: e in (b"LTEX", b"TXST", b"GRAS")):
    s = list(esm.subregistros(esm.datos(L.buf, i, tam, fl))); d = {}
    for a, b in s: d.setdefault(a, b)
    if t == b"LTEX": LT[f] = (d.get(b"EDID", b"").rstrip(b"\0").decode("latin-1"), struct.unpack("<I", d[b"TNAM"])[0] if b"TNAM" in d else 0, [struct.unpack("<I", b)[0] for a, b in s if a == b"GNAM"])
    if t == b"TXST" and b"TX00" in d: TX[f] = "textures/" + d[b"TX00"].rstrip(b"\0").decode("latin-1").replace("\\", "/").lower()
    if t == b"GRAS": GR[f] = (d[b"MODL"].rstrip(b"\0").decode("latin-1").replace("\\", "/").lower(), d[b"DATA"][0], d.get(b"EDID"))
wid = None; cel = {}; LA = {}
for t, f, fl, i, tam, pila in L.recorre(lambda e: e == b"WRLD"):
    if t == b"WRLD": wid = f if next((b for a, b in esm.subregistros(esm.datos(L.buf, i, tam, fl)) if a == b"EDID"), b"").rstrip(b"\0").lower() == MUNDO_ else wid; continue
    if wid is None or next((struct.unpack("<I", e)[0] for e, g in pila if g == 1), None) != wid: continue
    if t == b"CELL":
        for a, b in esm.subregistros(esm.datos(L.buf, i, tam, fl)):
            if a == b"XCLC": cel[f] = struct.unpack_from("<ii", b)
    elif t == b"LAND":
        xy = cel.get(next((struct.unpack("<I", e)[0] for e, g in pila if g == 6), None))
        if xy is None or abs((xy[0] + .5) * 4096 - cx) > R + 2100 or abs((xy[1] + .5) * 4096 - cy) > R + 2100: continue
        Q = {q: [None, []] for q in range(4)}; ult = None
        for a, b in esm.subregistros(esm.datos(L.buf, i, tam, fl)):
            if a == b"BTXT": fo, q = struct.unpack_from("<IB", b); Q[q][0] = fo
            if a == b"ATXT": fo, q, _, ca = struct.unpack_from("<IBBh", b); ult = [ca, fo, np.zeros((17, 17), np.float32)]; Q[q][1].append(ult)
            if a == b"VTXT" and ult is not None:
                for k in range(0, len(b) - 7, 8): p, _, o = struct.unpack_from("<HHf", b, k); ult[2][p // 17, p % 17] = o
        LA[xy] = Q
print("casillas", len(LA))
G = int(np.ceil(R * 2 / 128)) + 34; P0 = (int(np.floor((cx - R) / 2048)) * 2048, int(np.floor((cy - R) / 2048)) * 2048); NQ = int(np.ceil((max(cx, cy) * 0 + 2 * R) / 2048)) + 2; W = {}      # peso por textura en rejilla de vértices (128 u)
def peso(fo): return W.setdefault(fo, np.zeros((NQ * 16 + 1, NQ * 16 + 1), np.float32))
for (a, b), Q in LA.items():
    for q, (base, capas) in Q.items():
        x0, y0 = a * 4096 + (q & 1) * 2048, b * 4096 + (q >> 1) * 2048; i, j = (y0 - P0[1]) // 128, (x0 - P0[0]) // 128
        if i < 0 or j < 0 or i + 17 > NQ * 16 + 1 or j + 17 > NQ * 16 + 1: continue
        z = np.s_[i:i + 17, j:j + 17]
        for w in W.values(): w[z] = 0
        peso(base or 0)[z] = 1
        for ca, fo, o in sorted(capas, key=lambda c: c[0]):
            for f2, w in W.items(): w[z] *= 1 - o
            peso(fo)[z] += o
s = (np.arange(PX, dtype=np.float32) + .5) / PX; gx = cx - R + 2 * R * s; gy = cy + R - 2 * R * s; o = np.zeros((PX, PX, 3), np.float32); T_ = 341.33
mx = np.tile(((gx - P0[0]) / 128)[None], (PX, 1)).astype(np.float32); my = np.tile(((gy - P0[1]) / 128)[:, None], (1, PX)).astype(np.float32); S = np.zeros((PX, PX), np.float32); pasto = []; rng = np.random.default_rng(5)
for fo, w in W.items():
    if w.max() < .02: continue
    ed, tx, gr = LT.get(fo, ("base", 0, [])); im = lee(TX.get(tx, "textures/landscape/dirtwasteland01.dds"))
    print(f"{ed:28s} {w.mean():.3f}", TX.get(tx), [GR.get(g) for g in gr])
    if im is None: continue
    t = cv2.cvtColor(im[..., :3], cv2.COLOR_RGB2BGR); H = t.shape[0]; esc = 2 * R / PX * H / T_
    if esc > 1.3: t = cv2.resize(t, (max(8, int(H / esc)),) * 2, interpolation=cv2.INTER_AREA); H = t.shape[0]
    ux = ((gx / T_ * H) % H).astype(np.float32); uy = ((-gy / T_ * H) % H).astype(np.float32); m = cv2.remap(w, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    lum = cv2.remap(t, np.tile(ux[None], (PX, 1)), np.tile(uy[:, None], (1, PX)), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP).astype(np.float32); g = lum.mean(2) / max(1, t.mean()); m = np.clip(m + (g - 1) * .35 * m * (1 - m) * 4, 0, 1)      # el borde entre dos suelos sigue el grano, no una línea
    o += lum * m[..., None]; S += m
    for gf in gr:
        if gf not in GR: continue
        N = int(4 * R * R * GR[gf][1] / 100 / 128 ** 2 * float(os.environ.get("MATAS", 5))); X, Y = cx + (rng.random(N) * 2 - 1) * R, cy + (rng.random(N) * 2 - 1) * R; pw = cv2.remap(w, ((X - P0[0]) / 128).astype(np.float32)[None], ((Y - P0[1]) / 128).astype(np.float32)[None], cv2.INTER_LINEAR)[0]; k = rng.random(N) < pw
        pasto += [[round(float(x)), round(float(y)), GR[gf][0], round(.7 + .6 * float(a), 2), round(float(c) * 360)] for x, y, a, c in zip(X[k], Y[k], rng.random(k.sum()), rng.random(k.sum()))]
o /= np.maximum(S, 1e-3)[..., None]
# color por vértice (VCLR) y manchones grandes: que el mosaico no se cuente
LD = json.load(open(AQ + "../../_kit_atlas3d/bethesda_crudo/fo/" + REFS_ + "_wl.json", encoding="utf-8"))["land"]; K = np.full((NQ * 16 + 1, NQ * 16 + 1, 3), 1, np.float32)
for k, c in LD.items():
    a, b = map(int, k.split(",")); i, j = (b * 4096 - P0[1]) // 128, (a * 4096 - P0[0]) // 128
    if c.get("col") and i > -33 and j > -33:
        q = np.array(c["col"], np.float32).reshape(33, 33, 3)[..., ::-1] / 255; i0, j0 = max(0, i), max(0, j); z = K[i0:i + 33, j0:j + 33]; z[:] = q[i0 - i:i0 - i + z.shape[0], j0 - j:j0 - j + z.shape[1]]
vc = cv2.remap(K, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); r = sum(cv2.resize(rng.random((k, k)).astype(np.float32), (PX, PX), interpolation=cv2.INTER_CUBIC) * p for k, p in ((9, .5), (23, .3), (61, .2)))
o = o * np.clip(vc, .35, 1.2) * (.78 + .44 * r)[..., None]; cv2.imwrite(AQ + f"diorama/{n}_pin2.jpg", np.clip(o * np.float32([.90, 1.0, 1.10]) * float(os.environ.get("LUZ", 2.3)), 0, 255).astype(np.uint8), [1, 88]); json.dump(pasto, open(AQ + f"diorama/{n}_pasto.json", "w")); print("medio", o.mean((0, 1)).round(), "matas", len(pasto))
cv2.imwrite(AQ + f"../previews/_camara/{n}_suelo.jpg", cv2.resize(cv2.imread(AQ + f"diorama/{n}_pin2.jpg"), (1000, 1000), interpolation=cv2.INTER_AREA))
