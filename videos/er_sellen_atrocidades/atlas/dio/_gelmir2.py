# Gelmir, 2.ª versión (24-dic): contorno roto y relieve de roca con cresta (el primero, de 8 vértices, parecía un tocón). Guarda gelmir_pol.json y gelmir_alt.png.
import json, os, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, zoom
D = os.path.dirname(os.path.abspath(__file__)); B = [.222, .295, .275, .350]; W, H = 1600, 1570
rng = np.random.default_rng(7)
P0 = [[0.2255, 0.301], [0.2262, 0.318], [0.2272, 0.334], [0.236, 0.344], [0.247, 0.3465], [0.2565, 0.3445], [0.263, 0.336], [0.2655, 0.325], [0.2632, 0.311], [0.2565, 0.3015], [0.247, 0.2985], [0.236, 0.2975]]
def parte(p, n, k):
    for i in range(n):
        q = []
        for a, b in zip(p, p[1:] + p[:1]):
            a, b = np.array(a), np.array(b); d = b - a; m = (a + b) / 2 + np.array([-d[1], d[0]]) * rng.normal(0, k); q += [a.tolist(), m.tolist()]
        p = q; k *= .95
    return p
pol = parte(P0, 4, .13); json.dump([[round(x, 5), round(y, 5)] for x, y in pol], open(os.path.join(D, "gelmir_pol.json"), "w"))
px = [((u - B[0]) / (B[2] - B[0]) * W, (v - B[1]) / (B[3] - B[1]) * H) for u, v in pol]
m = Image.new("L", (W, H)); ImageDraw.Draw(m).polygon(px, fill=255); m = np.array(m) / 255.
def ruido(e, s):
    n = np.random.default_rng(s).random((H // e + 3, W // e + 3)); z = zoom(n, e, order=3)[:H, :W]; return z
cresta = sum(a * (1 - np.abs(2 * ruido(e, s) - 1)) for a, e, s in ((.55, 330, 1), (.28, 160, 2), (.12, 78, 3), (.05, 38, 4)))
im = Image.open(r"C:\FabricaAnimaciones\videos\_kit_atlas3d\mapas\er\ti_mundo_8k.jpg").convert("RGB"); w, h = im.size
rec = np.array(im.crop((int(B[0] * w), int(B[1] * h), int(B[2] * w), int(B[3] * h))).resize((W, H), Image.LANCZOS)).astype(float)
lava = gaussian_filter(((rec[..., 0] - rec[..., 2] > 95) & (rec[..., 0] > 130)).astype(float), 26); lava = np.clip(lava * 2.2, 0, 1)
Y, X = np.mgrid[0:H, 0:W]; u = X / W * (B[2] - B[0]) + B[0]; v = Y / H * (B[3] - B[1]) + B[1]
masa = np.exp(-(((u - .2520) / .011) ** 2 + ((v - .3130) / .010) ** 2)) * .55 + np.exp(-(((u - .2330) / .006) ** 2 + ((v - .3080) / .007) ** 2)) * .35      # picos detrás (norte) de Azur
a = .26 + .42 * cresta * (.55 + masa) + masa * .40; a = a * (1 - .62 * lava) + .10 * lava
luz = gaussian_filter(rec.mean(2) / 255, 5) - gaussian_filter(rec.mean(2) / 255, 40); a += luz * .22
az = np.exp(-(((u - .2539) / .0042) ** 2 + ((v - .3275) / .0040) ** 2) ** 2); a = a * (1 - az) + .46 * az                                              # la repisa donde está sentado
a = gaussian_filter(np.clip(a, 0.02, 1), 3) * gaussian_filter(m, 5)
Image.fromarray((np.clip(a, 0, 1) * 65535).astype(np.uint16)).save(os.path.join(D, "gelmir_alt.png")); print(len(pol), a.max(), lava.mean())
