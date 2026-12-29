# -*- coding: utf-8 -*-
"""Abrazo: la mano de abajo se mete bajo un pliegue de la capa (acababa en punta dentada) y sin la vaina marrón. Original en _antes_rev3/."""
import os; import numpy as np; from PIL import Image, ImageDraw, ImageFilter
A = os.path.dirname(os.path.abspath(__file__)); im = Image.open(os.path.join(A, "_antes_rev3", "fia_abrazo_x3b.png")).convert("RGBA"); W, H = im.size
a = np.array(im).astype(np.float32); rgb, al = a[..., :3], a[..., 3]
def bez(p, n=60):
    p = np.array(p, float); t = np.linspace(0, 1, n)[:, None]; return (1 - t) ** 3 * p[0] + 3 * (1 - t) ** 2 * t * p[1] + 3 * (1 - t) * t * t * p[2] + t ** 3 * p[3]
def masc(poly, b):
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon([tuple(q) for q in poly], fill=255); return np.array(m.filter(ImageFilter.GaussianBlur(b))).astype(np.float32) / 255
# 1 · vaina: tela de al lado (145 px a la derecha), con el tono del sitio
m = masc([(392, 1100), (400, 1052), (470, 1052), (500, 1150), (560, 1300), (556, 1398), (492, 1404), (470, 1330), (410, 1140)], 7)[..., None]
src = np.roll(rgb, -145, axis=1); ref = (rgb[1000:1380, 360:398].mean((0, 1)) + rgb[1000:1380, 565:600].mean((0, 1))) / 2; src = np.clip(src + (ref - src[1060:1390, 400:550].mean((0, 1))), 0, 255); rgb = rgb * (1 - m) + src * m
# 2 · pliegue: la capa se dobla sobre la mano; el borde baja en S por la muñeca y muere en la espalda
borde = bez([(566, 440), (600, 470), (560, 510), (604, 566)]); pol = list(borde) + [(690, 590), (760, 560), (770, 480), (720, 446), (640, 436)]
sm = masc(list(borde + [-17, 3]) + pol[60:], 9)[..., None] * (rgb.mean(-1, keepdims=True) > 50); rgb = rgb * (1 - .78 * sm)       # sombra que el pliegue echa en la muñeca
tela = np.roll(rgb, (-112, -20), axis=(0, 1)); tela = tela * .55 + np.array([25, 27, 28]) * .45; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
bx = np.interp(yy[:, 0], borde[:, 1], borde[:, 0])[:, None]; d = xx - bx; luz = 30 * np.exp(-((d - 7) / 6) ** 2) + 13 * np.exp(-((d - 40) / 12) ** 2) - 11 * np.exp(-((d - 23) / 9) ** 2) + 9 * np.exp(-((d - 78) / 16) ** 2) - 6 * np.exp(-((d - 58) / 10) ** 2)
luz *= np.clip((620 - yy) / 90, 0, 1) * np.clip((yy - 430) / 25, 0, 1); tela = np.clip(tela + luz[..., None] * np.array([1.0, .86, .68]), 0, 255)
m = masc(pol, 1.3)[..., None]; der = np.clip((775 - xx) / 60, 0, 1)[..., None]; m = m * np.maximum(der, (rgb.mean(-1, keepdims=True) > 60)); rgb = rgb * (1 - m) + tela * m
out = np.dstack([rgb, al]).clip(0, 255).astype(np.uint8); Image.fromarray(out).save(os.path.join(A, "fia_abrazo_x3b.png"))
v = Image.new("RGB", (W, H), (60, 46, 36)); o = Image.fromarray(out); v.paste(o, (0, 0), o); z = Image.new("RGB", (1800, 1000)); z.paste(v.crop((300, 300, 900, 700)).resize((1200, 800)), (0, 0)); z.paste(v.resize((600, 776)), (1200, 0)); z.save(os.path.join(A, "..", "_medir", "z.jpg"))
