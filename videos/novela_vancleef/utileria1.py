# -*- coding: utf-8 -*-
"""Utilería chica de la parte 1 (en yardas, centrada, apoyada en y = 0): python utileria1.py → set/{reloj,plato_sopa,hoja_mision,lista,sobre}.glb"""
import os, sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A); import sets1
from sets1 import nuevo, malla_reja, WX
FU = "C:/Windows/Fonts/"; rng = np.random.default_rng(8)
def metal(c, n=128): q = np.linspace(0, 1, n)[:, None]; b = (.62 + .5 * np.exp(-((q - .3) / .12) ** 2) + .22 * np.exp(-((q - .75) / .1) ** 2))[..., None]; a = np.clip(np.array(c) * b * (1 + rng.normal(0, .03, (n, n, 1))), 0, 255); return Image.fromarray(np.broadcast_to(a, (n, n, 3)).astype(np.uint8))
def giro(s, perfil, mat, nombre, c=(0, 0, 0), n=40, eje=None):
    """cuerpo de revolución: perfil [(radio, y)]"""
    P = np.array([[[r * math.cos(a), y, r * math.sin(a)] for r, y in perfil] for a in np.linspace(0, 2 * math.pi, n + 1)]); U = np.array([[[i / n, j / max(len(perfil) - 1, 1)] for j in range(len(perfil))] for i in range(n + 1)])
    if eje is not None: P = P @ eje.T
    malla_reja(s, P + np.array(c), U, mat, nombre)
def disco(s, r, y, mat, nombre, n=48, eje=None, c=(0, 0, 0)):
    a = np.linspace(0, 2 * math.pi, n, endpoint=False); P = np.array([[0, y, 0]] + [[r * math.cos(q), y, r * math.sin(q)] for q in a]); U = [[.5, .5]] + [[.5 + .5 * math.cos(q), .5 + .5 * math.sin(q)] for q in a]; N = np.array([0, 1., 0])
    if eje is not None: P = P @ eje.T; N = eje @ N
    s.malla((P + np.array(c)).tolist(), [N.tolist()] * (n + 1), U, [[0, 1 + (i + 1) % n, 1 + i] for i in range(n)], mat, nombre)
def toro(s, c, R_, r, eje, mat, n=16, k=8):
    P = np.array([[[(R_ + r * math.cos(b)) * math.cos(a), r * math.sin(b), (R_ + r * math.cos(b)) * math.sin(a) * 1.5] for b in np.linspace(0, 2 * math.pi, k + 1)] for a in np.linspace(0, 2 * math.pi, n + 1)]) @ eje.T + np.array(c); U = np.array([[[i / n, j / k] for j in range(k + 1)] for i in range(n + 1)]); malla_reja(s, P, U, mat, "eslabon")
def reloj(cadena=14, sale="reloj"):
    """reloj de bolsillo abierto, con cadena de 14 eslabones; R = .05 yd (un poco grande a propósito: tiene que leerse en la palma de una niña)"""
    s, v = nuevo(); oro = s.textura(metal((214, 164, 72)), "oro", .32); R_ = .05
    q = Image.new("RGB", (512, 512), (238, 228, 204)); d = ImageDraw.Draw(q); f = ImageFont.truetype(FU + "georgiab.ttf", 46); [d.ellipse((r, r, 511 - r, 511 - r), outline=(60, 44, 30), width=w) for r, w in ((14, 5), (60, 2))]
    for i, t in enumerate("XII I II III IV V VI VII VIII IX X XI".split()):
        a = math.radians(i * 30); im = Image.new("L", (190, 90)); ImageDraw.Draw(im).text((95, 45), t, 255, f, anchor="mm"); im = im.rotate(-i * 30, expand=True, resample=Image.BICUBIC); q.paste((40, 28, 20), (int(256 + 172 * math.sin(a) - im.width / 2), int(256 - 172 * math.cos(a) - im.height / 2)), im)
    for i in range(60): a = math.radians(i * 6); d.line([(256 + r * math.sin(a), 256 - r * math.cos(a)) for r in (228 if i % 5 else 218, 238)], fill=(40, 28, 20), width=2 if i % 5 else 5)
    for a, l, w in ((305, 105, 13), (40, 158, 8)): a = math.radians(a); d.polygon([(256 + w * math.cos(a), 256 + w * math.sin(a)), (256 + l * math.sin(a), 256 - l * math.cos(a)), (256 - w * math.cos(a), 256 - w * math.sin(a))], fill=(24, 18, 16))
    d.ellipse((240, 240, 272, 272), fill=(150, 104, 40)); q = q.rotate(-90)      # las doce hacia la corona (+x)
    giro(s, [(0, .0), (R_ * .8, .001), (R_, .007), (R_ * 1.02, .013), (R_, .019), (R_ * .93, .021), (R_ * .9, .018)], oro, "caja_reloj"); disco(s, R_ * .92, .0185, s.textura(q, "caratula", .5), "caratula")
    E = lambda g, ax: sets1.viste._eje(ax, g); T = E(112, (0, 0, 1)); b = np.array([-R_ * 1.02, .017, 0]); P = [(0, 0), (R_ * .8, -.001), (R_, -.006), (R_ * .96, -.009), (0, -.0075)]      # tapa abierta, bisagra en -x
    TT = [(r, y) for r, y in P]; M_ = T; giro(s, TT, oro, "tapa_reloj", tuple(b + M_ @ np.array([R_ * 1.02, 0, 0]) * np.array([1, 1, 1])), 40, M_)
    giro(s, [(0, 0), (.006, 0), (.0075, .003), (.0075, .009), (.005, .012), (0, .012)], oro, "corona", (R_ * 1.02, .012, 0), 14, E(-90, (0, 0, 1))); toro(s, (R_ * 1.02 + .02, .012, 0), .009, .0018, np.eye(3), oro)
    p = np.array([R_ * 1.02 + .038, .005, 0.]); a = 0
    for i in range(cadena): toro(s, tuple(p), .0062, .0019, E(math.degrees(-a) + 90, (0, 1, 0)) @ E(0 if i % 2 else 62, (0, 0, 1)), oro, 12, 6); a += .24 * math.sin(i * .55 + .4); p = p + np.array([math.cos(a), 0, math.sin(a)]) * .0145
    s.guarda(A + f"/set/{sale}.glb")
def reloj_cuelga():
    """el mismo reloj colgado de su cadena: el origen es el eslabón que va en el puño; para agarra modo 'cuelga'"""
    s, v = nuevo(); oro = s.textura(metal((214, 164, 72)), "oro", .32); E = lambda g, ax: sets1.viste._eje(ax, g)
    for i in range(10): toro(s, (0, -.004 - .0145 * i, 0), .0062, .0019, E(90, (0, 0, 1)).T @ E(0 if i % 2 else 90, (1, 0, 0)), oro, 12, 6)
    reloj(0, "_reloj_solo"); sets1.mete(v, A + "/set/_reloj_solo.glb", 0, -.225, 0, (0, 0, math.sin(math.pi / 4), math.cos(math.pi / 4)), 1.); v.cierra(); s.guarda(A + "/set/reloj_cuelga.glb")
def papel(nombre, w, h, pinta, onda=.004):
    s, v = nuevo(); W, H = 768, int(768 * h / w); n = np.zeros((H, W), np.float32)
    for k in (6, 14, 40, 120): n += np.asarray(Image.fromarray(rng.random((k, k)).astype(np.float32)).resize((W, H), Image.BICUBIC)) / k ** .25
    n = (n - n.min()) / np.ptp(n); im = Image.fromarray(np.clip(np.array((226, 206, 164)) * (.74 + .32 * n[..., None]), 0, 255).astype(np.uint8)); pinta(ImageDraw.Draw(im), W, H); g = np.stack(np.meshgrid(np.linspace(-1, 1, 12), np.linspace(-1, 1, 12)), -1)
    P = np.stack([g[..., 0] * w / 2, .004 + onda * (1 + np.sin(g[..., 0] * 3 + g[..., 1] * 2)) + onda * 2 * (abs(g[..., 0]) ** 6), g[..., 1] * h / 2], -1); m = s.textura(im, nombre, .95); s.J["materials"][m]["doubleSided"] = True; malla_reja(s, P, (g + 1) / 2, m, nombre, True); s.guarda(f"{A}/set/{nombre}.glb")
def renglones(d, W, y, n, dy, marg, sem, tinta=(58, 40, 30)):
    r = np.random.default_rng(sem)
    for i in range(n):
        x = marg; fin = W - marg - (r.integers(0, W // 3) if i == n - 1 else r.integers(0, 40))
        while x < fin: l = r.integers(24, 90); p = [(x + t, y + i * dy + 5 * math.sin(t * .55 + r.uniform(0, 6)) - (12 if r.random() < .15 else 0)) for t in range(0, int(l), 4)]; d.line(p, fill=tinta, width=3); x += l + 16
def hoja_mision(d, W, H): f = ImageFont.truetype("C:/Windows/Fonts/georgiab.ttf", 52); d.text((W / 2, 110), "La hermandad", (70, 30, 20), f, anchor="mm"); d.text((W / 2, 172), "de los Defias", (70, 30, 20), f, anchor="mm"); renglones(d, W, 290, 11, 50, 80, 3); d.ellipse((W - 230, H - 230, W - 90, H - 90), fill=(136, 24, 20)); d.ellipse((W - 210, H - 210, W - 110, H - 110), outline=(96, 12, 12), width=8)
def lista(d, W, H): f = ImageFont.truetype("C:/Windows/Fonts/segoepr.ttf", 84); [d.text((70, 60 + i * 150), t, (50, 34, 26), f) for i, t in enumerate(("1. La paga", "2. La sopa", "3. Tomás"))]
def carta(d, W, H): renglones(d, W, 120, 15, 52, 84, 11)
def plato_sopa():
    s, v = nuevo(); v.pon("world/azeroth/westfall/passivedoodads/utensils/bowl.glb" if v.ruta("world/azeroth/westfall/passivedoodads/utensils/bowl.glb") else "world/generic/human/passivedoodads/plates/generaldirtyplate01.glb", 0, 0, 0, 0, 1, apoya=True); v.cierra(); lo, hi = sets1.viste.caja(v.ruta("world/azeroth/westfall/passivedoodads/utensils/bowl.glb")) if v.ruta("world/azeroth/westfall/passivedoodads/utensils/bowl.glb") else (np.zeros(3), np.ones(3)); print("tazón", (hi - lo).round(3))
    yy, xx = np.mgrid[-1:1:256j, -1:1:256j]; r = np.hypot(xx, yy); c = np.array((176, 104, 42)) * (1.1 - .35 * r ** 2)[..., None]; c = np.repeat(c[None], 1, 0)[0]
    for _ in range(26): x, y, t = *rng.uniform(-.75, .75, 2), rng.uniform(.04, .13); m = np.clip((t - np.hypot(xx - x, yy - y)) * 40, 0, 1)[..., None]; c = c * (1 - m) + np.array([(214, 120, 40), (118, 132, 52), (206, 176, 110), (150, 74, 34)][rng.integers(4)]) * m
    R_ = float(hi[0] - lo[0]) / 2; disco(s, R_ * .86, float(hi[1] - lo[1]) * .8, s.textura(Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)), "sopa", .25), "sopa", c=(float(hi[0] + lo[0]) / 2, 0, float(hi[2] + lo[2]) / 2)); s.guarda(A + "/set/plato_sopa.glb")
if __name__ == "__main__":
    if sys.argv[1:]: [globals()[n]() for n in sys.argv[1:]]; sys.exit()
    reloj(); reloj(8, "reloj_corto"); papel("hoja_mision", .30, .40, hoja_mision); papel("lista", .11, .13, lista, .002); papel("carta", .26, .34, carta); plato_sopa()
def pan():
    """hogaza: bola aplastada con corteza y tres cortes"""
    s, v = nuevo(); W_ = 256; yy, xx = np.mgrid[0:1:256j, 0:1:256j]; n = sum(np.asarray(Image.fromarray(rng.random((k, k)).astype(np.float32)).resize((W_, W_), Image.BICUBIC)) / 3 for k in (8, 24, 70)); c = np.array((178, 108, 48)) * (.72 + .5 * n[..., None])
    for u in (.12, .25, .38): m = np.exp(-((xx - u - .03 * np.sin(yy * 9)) / .016) ** 2)[..., None] * (yy < .42)[..., None]; c = c * (1 - m) + np.array((236, 200, 138)) * m
    c *= np.where(yy > .8, .6, 1)[..., None]; a, b = np.meshgrid(np.linspace(0, np.pi, 14), np.linspace(0, 2 * np.pi, 26)); q = np.sign(np.cos(a)) * abs(np.cos(a)) ** .8; P = np.stack([.24 * np.cos(b) * np.sin(a) ** .8, .085 + np.where(q > 0, .1, .085) * q, .14 * np.sin(b) * np.sin(a) ** .8], -1)
    malla_reja(s, P, np.stack([b / 2 / np.pi, a / np.pi], -1), s.textura(Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)), "pan", .85), "pan", True); s.guarda(A + "/set/pan.glb")
if __name__ == "__main__": pan()
