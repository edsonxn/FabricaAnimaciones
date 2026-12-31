# -*- coding: utf-8 -*-
"""Ingredientes SUELTOS de la miniatura (R85), todo por procesador. Desde la carpeta del video:  python miniatura_ing/_prepara.py"""
import os
os.environ["CUDA_VISIBLE_DEVICES"] = "-1"
from PIL import Image
from rembg import remove, new_session
O, P, C = "miniatura_ing/", "pegatinas/", "previews/_camara/"
SE = new_session("isnet-general-use", providers=["CPUExecutionProvider"])
def gris(ent, sal, caja=None, W=1200, H=1200, gam=1.0, corta=True):
    im = Image.open(ent).convert("RGB")
    if caja: im = im.crop(caja)
    k = min(3, 1100 / max(im.size)); im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    if corta:
        im = remove(im, session=SE); im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 60 else 0).getbbox())
    else: im = im.convert("RGBA")
    if gam != 1: a = im.getchannel("A"); im = im.convert("RGB").point(lambda p: int(255 * (p / 255) ** (1 / gam))).convert("RGBA"); im.putalpha(a)
    im.thumbnail((W - 80, H - 80), Image.LANCZOS)
    b = Image.new("RGB", (W, H), (128, 128, 128)); b.paste(im, ((W - im.width) // 2, (H - im.height) // 2), im); b.save(O + sal, quality=94)
gris(P + "p13_rey.png", "mc_rey.jpg", (180, 20, 720, 571), corta=False)                                             # Rey, captura de su ficha (fallout.wiki/Rey)
gris(C + "T1/a3d_T1_03.20.jpg", "mc_gibson.jpg", (680, 260, 1080, 980), 900, 1200, 1.25)   # Gibson, modelo del juego, cuerpo entero
gris(P + "p13_gibson.png", "mc_gibson_cara.jpg")                                  # cara, su ficha
gris(C + "T2/a3d_T2_18.54.jpg", "mc_chris.jpg", (1080, 340, 1440, 1075), 900, 1200, 1.15)
gris(P + "p15_chris.png", "mc_chris_cara.jpg")
gris(P + "p3_harold2.png", "mc_harold.jpg", corta=False)                          # Harold entero (el árbol), su ficha
gris(P + "p3_harold.png", "mc_harold_cara.jpg", corta=False)
gris(P + "p15_cohete.png", "mc_cohete.jpg")
def tal(ent, sal, caja=None, lado=1600, gam=1.0):
    im = Image.open(ent).convert("RGB"); im = im.crop(caja) if caja else im
    im = im.point(lambda p: int(255 * (p / 255) ** (1 / gam))) if gam != 1 else im
    im.thumbnail((lado, lado), Image.LANCZOS); im.save(O + sal, quality=93)
tal(C + "T1/a3d_T1_02.50.jpg", "mc_patio.jpg", gam=1.15)
tal(P + "p15_repconn.png", "mc_repconn.jpg")
tal("atlas/mapas/mojave_pip.jpg", "mc_mapa_mojave.jpg"); tal("atlas/mapas/yc_pip.jpg", "mc_mapa_capital.jpg")
tal(C + "T1/a3d_T1_14.50.jpg", "mc_plato.jpg", (480, 300, 1700, 1080))
