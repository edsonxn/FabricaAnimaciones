# -*- coding: utf-8 -*-
"""Ajolote (29-dic): acantilados que cierran la salida al mar de la cala, para que por la boca no se vea media pantalla de cielo (§R87, tope 3 %). En el juego la cala es cerrada.
python ajo_risco.py ver   → previews/_ajo/risco_{dia,noche}.jpg (solo la pintura)
python ajo_risco.py pon   → cambia SOLO la imagen «ajo_cielo» dentro de set/ajo_cala_{dia,noche}_g.glb, sin hornear otra vez la cueva. La pintura de antes queda en previews/_ajo/telon0_*.png"""
import io, json, math, os, struct, sys, time
import numpy as np; from PIL import Image; from scipy.ndimage import gaussian_filter
A = os.path.dirname(os.path.abspath(__file__)); SOL = -22.
def lee(n):
    b = open(f"{A}/set/ajo_cala_{n}_g.glb", "rb").read(); L = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + L]); return j, b[28 + L:]
def imagen(j):
    m = [m for m in j["materials"] if m.get("name") == "ajo_cielo"][0]; return j["images"][j["textures"][m["emissiveTexture"]["index"]]["source"]]
def telon0(n):
    f = f"{A}/previews/_ajo/telon0_{n}.png"
    if not os.path.exists(f): j, B = lee(n); w = j["bufferViews"][imagen(j)["bufferView"]]; o = w.get("byteOffset", 0); Image.open(io.BytesIO(B[o:o + w["byteLength"]])).convert("RGB").save(f)
    return Image.open(f)
def pinta(n):
    import ajo_cala as K; dia = n == "dia"; W, H = 3072, 2048; a = np.asarray(telon0(n).resize((W, H), Image.LANCZOS), np.float32).copy(); U = ((np.arange(W) + .5) / W - .5) * 300; Y = 150 - 210 * (np.arange(H) + .5) / H; g = math.radians(K.BOCA); fb = K.fbm; su = K.suave
    cielo = np.repeat((Y > 5)[:, None], W, 1)
    for capa, (sem, base, luzk, ne) in enumerate(((31, 3.0, .75, .62), (37, -4.2, 1., .24))):      # la de atrás, con bruma; la de adelante, cerca y con detalle
        r = fb(U / 26 + 5, U * 0 + sem, sem, 5, .55); r2 = fb(U / 5.5, U * 0 + sem, sem + 1, 4, .5); e = abs(U - SOL + 5 * (r2 - .5))
        if capa: h = np.where(U < SOL, 66, 72) * su(e, 5, 15) ** .4 + 34 * (r - .5) + 9 * (r2 - .5) - 40 * (1 - su(e, 4, 7.5))
        else: h = 25 + 26 * (r - .5) + 5 * (r2 - .5) - 21 * (1 - su(e, 2.5, 9))
        f = np.where(h > base)[0]; cielo &= Y[:, None] > np.where(h > base, h, -99)[None]; m = (Y[:, None] < h[None]) & (Y[:, None] > base + (3.6 * (fb(U / 9, U * 0, sem + 2, 5, .6) - .5) * capa)[None]); yy, xx = np.nonzero(m); y0, y1, x0, x1 = yy.min(), yy.max() + 1, xx.min(), xx.max() + 1; u, y = np.meshgrid(U[x0:x1], Y[y0:y1]); alto = np.clip((y - base) / np.maximum(h[None, x0:x1] - base, 1), 0, 1)
        d = 15 * fb(u / 15 + .012 * y, y / 70, sem + 3, 5, .5) + 5 * fb(u / 6, y / 9, sem + 4, 4, .5) - 9 * alto ** 1.5; d = gaussian_filter(d, 1.2); du = np.gradient(d, axis=1) / (300 / W); dy = -np.gradient(d, axis=0) / (210 / H); N = np.stack([-du, -dy, np.ones_like(d)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True)
        q = np.array([-math.sin(g), 0, math.cos(g)]); fr = np.array([-math.cos(g), 0, -math.sin(g)]); no = (N[..., :1] * q + N[..., 1:2] * np.array([0, 1, 0]) + N[..., 2:] * fr).astype(np.float32); p = np.stack([K.CX + math.cos(g) * 212 - math.sin(g) * u + fr[0] * d, y, K.CZ + math.sin(g) * 212 + math.cos(g) * u + fr[2] * d], -1).astype(np.float32); oc = np.clip(.75 + .05 * (d - gaussian_filter(d, 30)), .3, 1.2)[..., None].astype(np.float32)
        neb = K.lin((214, 190, 158) if dia else (38, 50, 78))
        def luz(P, nn, alb, hueco):
            uu = (P - np.array([K.CX + math.cos(g) * 212, 0, K.CZ + math.sin(g) * 212])) @ q; L = np.stack([SOL - uu, 16 - P[..., 1] * .35 + 12, np.full_like(uu, 10.)], -1); r_ = np.linalg.norm(L, axis=-1, keepdims=True); L = L / r_; w = np.stack([nn @ q, nn[..., 1], nn @ fr], -1); s = np.clip((w * L).sum(-1, keepdims=True), 0, 1) * np.exp(-(r_ / 85) ** 1.5); ci = .5 + .5 * w[..., 1:2]
            c = (s * np.array((1.75, 1.25, .74)) + ci * np.array((.44, .44, .48)) + .10) if dia else (s * np.array((.13, .20, .36)) + ci * np.array((.022, .032, .062)) + .006); c = alb * c * luzk * hueco; k = np.clip(ne + .30 * np.exp(-np.clip(P[..., 1:2], 0, 99) / 9) * (1 - ne), 0, 1); return c * (1 - k) + neb * k * (.75 + .35 * np.exp(-(uu / 60) ** 2))[..., None]
        z = np.zeros(p.shape, np.float32); mm = m[y0:y1, x0:x1]
        for i in range(0, p.shape[0], 128):
            z[i:i + 128] = K.pinta(p[i:i + 128], no[i:i + 128], oc[i:i + 128], luz, K.ALB * 1.35, .42)
        s = np.clip(gaussian_filter(mm.astype(np.float32), .8) * 1.0, 0, 1)[..., None]; a[y0:y1, x0:x1] = a[y0:y1, x0:x1] * (1 - s) + z * s
        if capa:      # espuma al pie y reflejo quebrado sobre el agua
            yb = int((150 - base) / 210 * H); prof = Y[:, None] < base; t = np.clip((base - Y[:, None]) / 26, 0, 1); vis = su(np.where(h > 12, e, 0), 9, 18)[None]; UU, YY = np.meshgrid(U, Y); o = fb(UU / 6, YY / .55, 44, 4, .55); a = np.where((prof & (t < 1))[..., None], a * (1 - (.5 * vis * (1 - t) ** 1.4 * np.clip(o * 1.9 - .35, 0, 1))[..., None]), a)
            es = np.exp(-((Y[:, None] - base + .5) / 1.1) ** 2) * np.clip((fb(UU / 4, YY / 1.2, 45, 4) - .42) * 4, 0, 1) * vis; a = a * (1 - .7 * es[..., None]) + np.array((226, 232, 230) if dia else (62, 78, 106)) * .7 * es[..., None]
    Image.fromarray(cielo).save(f"{A}/previews/_ajo/risco_cielo.png"); return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def pon(n, im):
    j, B = lee(n); m = imagen(j); w = m["bufferView"]; v = j["bufferViews"]; f = io.BytesIO(); im.save(f, "JPEG", quality=95, subsampling=0); f = f.getvalue(); N = b""; 
    for i, x in enumerate(v): o = x.get("byteOffset", 0); d = f if i == w else B[o:o + x["byteLength"]]; N += b"\0" * (-len(N) % 4); x["byteOffset"], x["byteLength"] = len(N), len(d); N += d
    N += b"\0" * (-len(N) % 4); m["mimeType"] = "image/jpeg"; j["buffers"][0]["byteLength"] = len(N); J = json.dumps(j, separators=(",", ":")).encode(); J += b" " * (-len(J) % 4); F_ = open(f"{A}/set/ajo_cala_{n}_g.tmp", "wb"); F_.write(struct.pack("<4sII", b"glTF", 2, 28 + len(J) + len(N)) + struct.pack("<I4s", len(J), b"JSON") + J + struct.pack("<I4s", len(N), b"BIN\0") + N); F_.close(); os.replace(F_.name, f"{A}/set/ajo_cala_{n}_g.glb")
if __name__ == "__main__":
    for n in ("dia", "noche"):
        t = time.time(); im = pinta(n); im.save(f"{A}/previews/_ajo/risco_{n}.jpg", quality=95); print(n, round(time.time() - t), "s", flush=True)
        if sys.argv[1] == "pon": pon(n, im)
