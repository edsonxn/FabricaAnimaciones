# -*- coding: utf-8 -*-
"""Recorta las láminas (rembg CPU) fotos/_crudo → fotos/*.png + _medir/fotos_hoja.jpg. Correr con turno.py."""
import os, subprocess, sys
from PIL import Image, ImageDraw
os.environ["OMP_NUM_THREADS"] = "6"
A = os.path.dirname(os.path.abspath(__file__)); C = A + "/fotos/_crudo/"; F = A + "/fotos/"
# salida: (crudo, caja relativa o None, modo)  modo: ia = rembg isnet, alfa = ya trae transparencia, disco = círculo inscrito
T = {"fia_pie": ("fia_arte", None, "ia"), "fia_sentada": ("fia_mesa", None, "ia"), "fia_raices": ("fia_juego2", None, "ia"), "fia_busto": ("fia_busto", None, "ia"), "fia_cara": ("fia_cara", (.10, 0, 1, 1), "ia"),
     "fia_abrazo": ("fia_abrazo", None, "ia"), "fia_lecho": ("fia_lecho", None, "ia"), "d_pie": ("d_arte", (0, 0, .62, 1), "ia"), "d_juego": ("d_pie", None, "ia"), "d_busto": ("d_busto", None, "ia"), "d_sentado": ("d_juego", None, "ia"),
     "casco_d": ("casco_d", None, "alfa"), "armadura_d": ("armadura_d", None, "alfa"), "gemelo": ("devin", None, "ia"), "gemelo_juego": ("devin_juego", None, "ia"), "rogier_pie": ("rogier_velo", None, "ia"), "rogier_busto": ("rogier_busto", None, "ia"),
     "godwyn_cuerpo": ("godwyn_cuerpo", None, "ia"), "godwyn_principe": ("godwyn_arte", None, "ia"), "fortissax": ("fort_r0", None, "ia"), "fortissax_cabeza": ("fort_r3", None, "ia"), "ranni_cadaver": ("ranni_arte2", (0, 0, 1, .485), "ia"), "ranni_marca": ("ranni_arte2", (0, .515, 1, 1), "ia"),
     "ranni_torre": ("ranni_torre", None, "ia"), "ranni": ("ranni_npc", (.28, 0, 1, 1), "ia"), "campeon1": ("campeon1", None, "ia"), "campeon2": ("campeon2", None, "ia"), "campeon3": ("campeon3", None, "ia"), "campeon_rogier": ("campeon_rogier", None, "ia"), "campeon_lionel": ("campeon_lionel", None, "ia"),
     "daga": ("daga", None, "alfa"), "marca": ("marca", None, "alfa"), "runa_reparadora": ("runa_reparadora", None, "alfa"), "mesa_disco": ("mesa_render", None, "disco"), "estatua": ("estatua_doncella", None, "ia")}
from rembg import new_session, remove
s = new_session("isnet-general-use", providers=["CPUExecutionProvider"]); ims = []; pide = set(sys.argv[1:])
for k, (c, b, m) in T.items():
    dst = F + k + ".png"
    if pide and k not in pide and os.path.exists(dst): ims.append((k, Image.open(dst))); continue
    im = Image.open(C + c + ".png").convert("RGBA")
    if b: im = im.crop([int(b[i] * im.size[i % 2]) for i in range(4)])
    im.thumbnail((1600, 1600), Image.LANCZOS)
    if m == "ia": im = remove(im, session=s)
    if m == "disco": a = Image.new("L", im.size, 0); w, h = im.size; ImageDraw.Draw(a).ellipse((w * .035, h * .035, w * .965, h * .965), fill=255); im.putalpha(a)
    g = im.getchannel("A").point(lambda a: 255 if a > 12 else 0).getbbox(); im = im.crop(g) if g else im; im.save(dst); ims.append((k, im)); print(k, im.size, flush=True)
H = Image.new("RGB", (7 * 270, -(-len(ims) // 7) * 270), "#5a6f8a"); d = ImageDraw.Draw(H)
for i, (k, im) in enumerate(ims): m = im.copy(); m.thumbnail((262, 248)); x, y = i % 7 * 270, i // 7 * 270; H.paste(m, (x + 4, y + 18), m); d.text((x + 4, y + 3), f"{k} {im.size}", fill="white")
H.save(A + "/_medir/fotos_hoja.jpg", quality=88)
