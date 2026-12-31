# -*- coding: utf-8 -*-
"""python dado.py → set/dado_dec.glb (00-90) y set/dado_uni.glb (0-9): dados de hueso de diez caras; juntos dan el 1-100 del juego. Los del juego (7954265/6) son de juguete de colores.
cuaternion(cara, giro) → orientación final con esa cara arriba y el número derecho visto desde `giro` grados."""
import math, os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(A, "../novela_ermitano"))
H = 1.05; h = H * (1 - math.cos(math.pi / 5)) / (1 + math.cos(math.pi / 5)); E = [np.array([math.cos(k * math.pi / 5), h * (1 if k % 2 else -1), math.sin(k * math.pi / 5)]) for k in range(10)]
CARAS = [([np.array([0, H, 0.]), E[(2 * k - 1) % 10], E[2 * k], E[(2 * k + 1) % 10]]) for k in range(5)] + [([np.array([0, -H, 0.]), E[2 * k], E[(2 * k + 1) % 10], E[(2 * k + 2) % 10]]) for k in range(5)]
def marco(c):
    n = np.cross(c[1] - c[0], c[3] - c[0]); n /= np.linalg.norm(n); n = n if n @ c[0] > 0 else -n; y = c[0] - c[2]; y -= n * (y @ n); y /= np.linalg.norm(y); return np.cross(y, n), y, n      # x derecha, y hacia la punta, n afuera
def cuaternion(cara, giro=0):
    x, y, n = marco(CARAS[cara]); g = math.radians(giro); Y = np.array([-math.sin(g), 0, -math.cos(g)]); N = np.array([0, 1., 0]); X = np.cross(Y, N); M = np.stack([X, Y, N], 1) @ np.stack([x, y, n], 1).T
    w = math.sqrt(max(0, 1 + M[0, 0] + M[1, 1] + M[2, 2])) / 2
    if w > 1e-3: return [(M[2, 1] - M[1, 2]) / 4 / w, (M[0, 2] - M[2, 0]) / 4 / w, (M[1, 0] - M[0, 1]) / 4 / w, w]
    v = np.linalg.eigh((M + M.T) / 2)[1][:, -1]; return [*v.tolist(), 0.]
def hace(nom, txt):
    from arma_set import Set
    T = 256; im = Image.new("RGB", (T * 5, T * 2), (214, 196, 158)); r = np.random.default_rng(3); a = np.asarray(im, float); ru = np.asarray(Image.fromarray((r.random((40, 100)) * 255).astype(np.uint8)).resize(im.size, Image.BICUBIC), float)[..., None] / 255; im = Image.fromarray(np.clip(a * (.8 + .28 * ru), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); f = ImageFont.truetype("C:/Windows/Fonts/georgiab.ttf", 66 if len(txt[0]) == 1 else 50)
    P, N, U, I = [], [], [], []
    for k, c in enumerate(CARAS):
        x, y, n = marco(c); q = np.array([[p @ x, p @ y] for p in c]); q -= [0, q[:, 1].mean()]; e = T * .42 / np.abs(q).max(); cx, cy = (k % 5 + .5) * T, (k // 5 + .5) * T; uv = np.stack([cx + q[:, 0] * e, cy - q[:, 1] * e], 1)
        d.line([tuple(p) for p in uv] + [tuple(uv[0])], fill=(120, 96, 62), width=9); d.text((cx, cy + T * .07), txt[k], font=f, fill=(34, 18, 12), anchor="mm")
        if txt[k] in ("6", "9"): d.line([(cx - 15, cy + T * .22), (cx + 15, cy + T * .22)], fill=(34, 18, 12), width=7)
        i = len(P); P += list(c); N += [n] * 4; U += (uv / [T * 5, T * 2]).tolist(); t = [[0, 1, 2], [0, 2, 3]]
        if np.dot(np.cross(c[1] - c[0], c[2] - c[0]), n) < 0: t = [z[::-1] for z in t]
        I += [[i + z for z in w] for w in t]
    s = Set(); m = s.textura(im.filter(ImageFilter.GaussianBlur(.7)), "hueso"); s.malla(P, N, U, I, m, "dado"); s.guarda(os.path.join(A, f"set/{nom}.glb")); im.save(os.path.join(A, f"previews/_{nom}.png"))
UNI = "0 7 4 1 8 5 2 9 6 3".split(); DEC = "00 70 40 10 90 50 20 80 60 30".split()
if __name__ == "__main__": hace("dado_uni", UNI); hace("dado_dec", DEC)
