# 2.º recorte de Lusat y Azur (24-dic): los bordes rectos de la captura se vuelven capa de plumas rota (se veía un cuadro negro). Salen *_capa.png.
import os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d, gaussian_filter
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fotos")
def pluma(n, sem, amp, paso=9):                         # borde deshilachado: picos agudos + onda larga
    r = np.random.default_rng(sem); a = gaussian_filter1d(r.normal(0, 1, n), 42) * 8; b = np.interp(np.arange(n), np.arange(0, n + paso, paso), r.random(len(np.arange(0, n + paso, paso)))) ** 1.5; return a * amp * .35 + b * amp
def corta(nom, izq, der, aba, crop=1.):
    im = Image.open(os.path.join(F, nom + "_pie.png")).convert("RGBA"); im = im.crop((0, 0, im.width, int(im.height * crop))); A = np.array(im).astype(float); H, W = A.shape[:2]; y = np.arange(H) / H; x = np.arange(W) / W
    li = np.interp(y, *zip(*izq)) * W + pluma(H, 3, 26); ld = np.interp(y, *zip(*der)) * W - pluma(H, 5, 26) * (np.clip((y - .19) / .05, 0, 1) if nom == 'lusat' else 1); lb = np.interp(x, *zip(*aba)) * H - pluma(W, 8, 70, 7)
    X, Y = np.meshgrid(np.arange(W), np.arange(H)); m = np.clip((X - li[:, None]) / 3, 0, 1) * np.clip((ld[:, None] - X) / 3, 0, 1) * np.clip((lb[None] - Y) / 4, 0, 1)
    al = A[..., 3] / 255; al = np.where(al > .28, 1, al) if nom == "lusat" else al; A[..., 3] = 255 * m * al
    d = np.minimum(np.minimum(X - li[:, None], ld[:, None] - X), lb[None] - Y); A[..., :3] *= (.45 + .55 * np.clip(d / 60, 0, 1))[..., None]          # el borde se oscurece y redondea el bulto
    o = Image.fromarray(A.clip(0, 255).astype(np.uint8)); o = o.crop(o.getbbox()); o.save(os.path.join(F, nom + "_capa.png")); return o
L = corta("lusat", [(0, .30), (.17, .30), (.20, .17), (.26, .09), (.36, .045), (.55, .03), (.75, .05), (1, .03)], [(0, .84), (.02, .90), (.045, .945), (.08, .962), (.12, .960), (.155, .935), (.20, .93), (.25, .95), (.5, .985), (.60, .93), (.75, .78), (1, .80)], [(0, .93), (.4, .97), (1, .95)], .90)
A = corta("azur", [(0, 0), (.45, .02), (.62, .015), (.8, .06), (1, .16)], [(0, 1), (.34, .97), (.42, .93), (.55, .955), (.75, .93), (.9, .87), (1, .80)], [(0, .98), (.5, 1.05), (1, .96)])
T = Image.new("RGB", (900, 700), (150, 120, 100)); x = 10
for o in (L, A): o = o.copy(); o.thumbnail((420, 680)); T.paste(o, (x, 10), o); x += 440
T.save(os.path.join(F, "capas_ver.jpg"))
