# 3.er recorte de Lusat y Azur (24-dic, revisor): sin picos de sierra en el borde; el manto gris de Azur baja de brillo para que no parezca una roca.
import os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, grey_opening
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fotos")
def disco(r): y, x = np.ogrid[-r:r + 1, -r:r + 1]; return x * x + y * y <= r * r
for n in ("lusat", "azur"):
    A = np.array(Image.open(os.path.join(F, n + "_capa.png")).convert("RGBA")).astype(float); H, W = A.shape[:2]; P = 40
    a = np.pad(A[..., 3] / 255, P); lum = np.pad(A[..., :3].max(2) / 255, P); suave = grey_opening(a, footprint=disco(9)); suave = np.clip((gaussian_filter(suave, 20) - .56) / .07, 0, 1) * np.clip(gaussian_filter(a, 1.2) * 1.0, 0, 1)
    yy = np.arange(H + 2 * P)[:, None] / H; claro = a * np.clip((gaussian_filter(lum, 1.5) - .22) / .10, 0, 1) * (yy < .62)     # cristales, casco y manos conservan su perfil
    al = np.maximum(np.minimum(suave, a + (suave > .5) * .0 + (a > .2) * 1.), claro)[P:-P, P:-P]
    if n == "azur":
        Y, X = np.mgrid[0:H, 0:W]; s = A[..., :3].max(2) - A[..., :3].min(2); m = np.clip((Y / H - .44) / .05, 0, 1) * np.clip(1 - s / 60, 0, 1); m = gaussian_filter(m, 3)[..., None]; A[..., :3] = A[..., :3] * (1 - m) + A[..., :3] * np.array([.30, .26, .24]) * m
        c = np.exp(-(((X / W - .50) / .16) ** 2 + ((Y / H - .17) / .14) ** 2))[..., None]; A[..., :3] = A[..., :3] * (1 + .55 * c)
    A[..., 3] = 255 * np.clip(al, 0, 1); Image.fromarray(A.clip(0, 255).astype(np.uint8)).save(os.path.join(F, n + "_capa2.png"))
T = Image.new("RGB", (1000, 720), (150, 120, 100)); x = 10
for n in ("lusat", "azur"): o = Image.open(os.path.join(F, n + "_capa2.png")); o.thumbnail((470, 700)); T.paste(o, (x, 10), o); x += 490
T.save(os.path.join(F, "capas_ver.jpg"))
