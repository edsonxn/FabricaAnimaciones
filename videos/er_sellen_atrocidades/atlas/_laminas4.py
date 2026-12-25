# Sellen con luz (la lámina venía casi negra) y Azur con cristales delante del regazo (el manto en primer plano se leía como una roca). 24-dic, revisor.
import os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, binary_closing
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fotos")
A = np.array(Image.open(f"{F}/sellen_pie.png").convert("RGBA")).astype(float); H = A.shape[0]; y = np.arange(H)[:, None, None] / H
c = 1 - np.clip((y - .20) / .05, 0, 1); g = .50 * c + .74 * (1 - c); A[..., :3] = 255 * (A[..., :3] / 255) ** g; A[..., :3] = A[..., :3] * (1 + .10 * c); Image.fromarray(A.clip(0, 255).astype(np.uint8)).save(f"{F}/sellen_pie2.png")
Z = Image.open(f"{F}/azur_capa2.png").convert("RGBA"); W, H = Z.size; Q = np.array(Z).astype(float); R_, G_, B_ = Q[..., 0], Q[..., 1], Q[..., 2]
m = (G_ > R_ * 1.35) & (G_ > 45) & (Q[..., 3] > 100); m = binary_closing(m, iterations=5); al = np.clip(gaussian_filter(m.astype(float), 1.2) * 1.6 - .3, 0, 1); K = Q.copy(); K[..., 3] = 255 * al; K = Image.fromarray(K.astype(np.uint8))
from scipy.ndimage import label
def trozo(x0, y0, x1, y1, e, gira, espejo):                                       # racimo limpio: fuera lo que toque los bordes de arriba y los lados; el pie se desvanece
    t = np.array(K.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))).astype(float); L, n = label(t[..., 3] > 60)
    fuera = set(L[0]) - {0}; t[..., 3] *= ~np.isin(L, list(fuera)); h, w = L.shape; yy, xx = np.mgrid[0:h, 0:w]
    t[..., 3] *= np.clip((h - yy) / (h * .22), 0, 1) * np.clip(xx / 10, 0, 1) * np.clip((w - xx) / 10, 0, 1); t = Image.fromarray(t.astype(np.uint8))
    t = t.transpose(Image.FLIP_LEFT_RIGHT) if espejo else t; t = t.resize((int(t.width * e), int(t.height * e)), Image.LANCZOS); return t.rotate(gira, expand=True, resample=Image.BICUBIC)
S = Image.new("RGBA", (W + 160, H + 60)); S.paste(Z, (80, 0)); I, D_ = (.245, .10, .43, .38), (.60, .17, .97, .41)
for caja, e, gi, es, x, yy in [(I, .80, -6, True, .16, .47), (I, .95, 5, False, .33, .52), (I, .72, -9, True, .55, .57), (I, 1.05, 12, False, -.01, .58), (I, 1.10, -12, True, .76, .58), (I, 1.05, -3, True, .17, .66), (I, 1.15, 4, False, .52, .67), (I, .78, 8, False, .40, .79), (I, .70, -8, True, .06, .80), (I, .74, -4, True, .70, .80)]:
    S.alpha_composite(trozo(*caja, e, gi, es), (80 + int(x * W), int(yy * H)))
S = S.crop(S.getbbox()); S.save(f"{F}/azur_capa3.png")
T = Image.new("RGB", (900, 900), (150, 120, 100)); o = Image.open(f"{F}/sellen_pie2.png"); T.paste(o, (20, 0), o); T.paste(S, (340, 10), S); T.save(f"{F}/capas_ver.jpg")
