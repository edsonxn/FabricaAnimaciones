# -*- coding: utf-8 -*-
"""Reparto de la segunda mitad: python reparto2.py salma saldean nina_ceniza → npc/*.glb"""
import io, json, os, struct, sys, numpy as np, cv2
from PIL import Image
import reparto; from reparto import A, simple
def salma(): simple("q_salma", "salma", .12, .95)
def saldean(): simple("q_saldean", "saldean", .12, .95)
def nina_ceniza():
    """la niña después del barco: tizne en cara, brazos y vestido, ceniza gris en el pelo; los ojos quedan limpios"""
    b = open(A + "/npc/nina.glb", "rb").read(); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); B = bytearray(b[28 + n:]); im = j["images"][0]; v = j["bufferViews"][im["bufferView"]]; o = v.get("byteOffset", 0); a = np.asarray(Image.open(io.BytesIO(bytes(B[o:o + v["byteLength"]]))).convert("RGBA"), np.float32).copy(); h, w = a.shape[:2]; k = h / 256; yy, xx = np.mgrid[0:h, 0:w] / k; r = np.random.default_rng(6)
    ru = lambda q, s: (lambda z: z / z.std())(cv2.GaussianBlur(r.normal(0, 1, (h, w)).astype(np.float32), (0, 0), q * k)) * s
    ojo = np.exp(-(((xx - 28) / 14) ** 2 + ((yy - 67) / 8) ** 2) ** 2)[..., None]; boca = np.exp(-(((xx - 18) / 9) ** 2 + ((yy - 106) / 6) ** 2) ** 2)[..., None]; cara = (xx < 70) & (yy < 135)
    m = np.clip(.34 + ru(9, .22) + ru(3, .13) + .16 * (~cara), .04, .82)[..., None] * (1 - .85 * ojo) * (1 - .5 * boca); c = a[..., :3]; l = c.mean(-1, keepdims=True); c = c * (1 - m) + (np.array((34, 31, 30)) + l * .16) * m      # tizne
    g = np.clip(ru(1.3, .5) + ru(7, .5) - .25, 0, 1)[..., None] * .42 * (1 - ojo) * (1 - boca); c = c * (1 - g) + np.array((136, 132, 128)) * g      # ceniza
    a[..., :3] = c; s = io.BytesIO(); Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(s, "PNG"); s = s.getvalue(); B += b"\0" * (-len(B) % 4); j["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=len(s))); im["bufferView"] = len(j["bufferViews"]) - 1; im["mimeType"] = "image/png"; B += s; B += b"\0" * (-len(B) % 4); j["buffers"][0]["byteLength"] = len(B)
    t = json.dumps(j).encode(); t += b" " * (-len(t) % 4); open(A + "/npc/nina_ceniza.glb", "wb").write(b"glTF" + struct.pack("<II", 2, 28 + len(t) + len(B)) + struct.pack("<I", len(t)) + b"JSON" + t + struct.pack("<I", len(B)) + b"BIN\0" + bytes(B)); print("nina_ceniza", len(j["images"]), "imagen(es)", w, h)
def panuelos(solo=None):
    """la fila con su pañuelo Defias (el Head_Item real de Tomás y del trampero): misma cara y mismo cuerpo, la pieza pegada al hueso de la cabeza y se prende con `prenda` → npc/<k>_p.glb"""
    import shutil, reparto as R, modelos as M
    def abre(f): p = object.__new__(R.P); p.j, b = M.leer(f); p.b = bytearray(b); q = p.prims()[0][1]["attributes"]; p.V, p.N_, p.J, p.W, p.U = (p.arr(q[k]) if k in q else None for k in ("POSITION", "NORMAL", "JOINTS_0", "WEIGHTS_0", "TEXCOORD_0")); p.hu = [p.j["nodes"][k].get("name", "")[5:] for k in p.j["skins"][0]["joints"]]; return p
    PZ = {}
    for sx, f, no in (("h", "tomas", "Head_Item15308"), ("m", "defias_c", "Head_Item8021")):
        p = abre(R.N % f); q = next(q for n, q in p.prims() if n.startswith(no)); a = q["attributes"]; ti = p.j["textures"][p.j["materials"][q["material"]]["pbrMetallicRoughness"]["baseColorTexture"]["index"]]["source"]; PZ[sx] = (p.arr(a["POSITION"]) + np.array(json.load(open(R.N[:-4] % f + ".adj.json"))["cabeza"]), p.arr(a["NORMAL"]), p.arr(a["TEXCOORD_0"]), p.arr(q["indices"]), np.asarray(M.img(p.j, bytes(p.b), ti))); print(sx, PZ[sx][0].min(0).round(3), PZ[sx][0].max(0).round(3), PZ[sx][4].shape)
    for k in solo or ["hope"] + ["pobre_" + x for x in "abcdefg"]:
        p = abre(R.N % k); V, Nn, U, I, im = PZ["m" if k.startswith("hope") or k[-1] in "cf" else "h"]; n = len(V); J = np.zeros((n, 4), p.J.dtype); J[:, 0] = p.hu.index("Head"); W = np.zeros((n, 4), np.uint8); W[:, 0] = 255; p.capa(V, Nn, U, I, im, "Head_Item_panuelo", True, J, W); M.guarda(R.N % (k + "_p"), p.j, bytes(p.b), {}); f = R.N[:-4] % k + ".adj.json"; shutil.copy(f, R.N[:-4] % (k + "_p") + ".adj.json") if os.path.exists(f) else None
def panuelo_hope(): panuelos(["hope_b"])
def tomas_viejo():
    """Tomás cinco años después: flaco, canoso, con ojeras y los cachetes sumidos; la ropa es la misma, más deslavada"""
    import reparto as R, modelos as M; p = R.P("q_tomas"); p.flaco({z: w * 1.55 for z, w in R.FLACO.items()}); R.deslava(p, gris=.45, osc=.80); H = p.a[:, 1024:].copy(); yy, xx = np.mgrid[0:1024, 0:1024]; r = np.random.default_rng(5)
    v = cv2.GaussianBlur(r.normal(0, 1, (1024, 1024)).astype(np.float32), (0, 0), sigmaX=2.0, sigmaY=16); v = np.clip(.62 + v / v.std() * .26, .1, 1)[..., None]; l = H[..., :3].mean(-1, keepdims=True); pelo = np.clip((92 - l[..., 0]) / 40, 0, 1) * (yy < 700) * ~((xx < 330) & (yy > 480)); pelo = cv2.GaussianBlur(pelo.astype(np.float32), (0, 0), 1.2)[..., None]
    cana = lambda l, v: (l * 2.1 + 58 + 62 * v) * np.array((1.0, .99, .96)); q = lambda z: (z[0] * 1024 / 900, z[1] * 1024 / 900)
    for P_, w, f in (([(380, 330), (396, 370), (404, 410)], 26, .50), ([(700, 330), (690, 370), (684, 410)], 26, .50), ([(395, 262), (438, 272), (482, 258)], 8, .60), ([(612, 258), (655, 272), (700, 262)], 8, .60), ([(420, 122), (540, 116), (660, 122)], 4, .5), ([(430, 146), (540, 140), (650, 146)], 4, .5), ([(532, 165), (529, 184), (533, 204)], 4, .55), ([(556, 165), (560, 184), (556, 204)], 4, .5), ([(470, 330), (440, 350), (418, 385)], 6, .7), ([(622, 330), (650, 350), (676, 385)], 6, .7), ([(384, 226), (362, 218), (344, 214)], 4, .55), ([(384, 236), (360, 238), (342, 240)], 4, .55), ([(706, 226), (728, 218), (746, 214)], 4, .55), ([(706, 236), (730, 238), (748, 240)], 4, .55)): R.linea(H, [q(z) for z in P_], w, f)
    H[..., :3] = H[..., :3] * (1 - pelo) + cana(l, v) * pelo; p.a[:, 1024:] = H
    im = M.img(p.j, bytes(p.b), 1); h, w = im.shape[:2]; l = im[..., :3].mean(-1, keepdims=True); u = cv2.resize(v[..., 0], (w, h))[..., None]; m = (((np.arange(w) % (w // 2)) < w * .345)[None, :] | (np.arange(h) > h * .22)[:, None])[..., None]; im[..., :3] = np.where(m, cana(l * .8, u), im[..., :3]); p.nue[1] = im; p.fin("tomas_viejo")
if __name__ == "__main__":
    for q in sys.argv[1:]: globals()[q]()
