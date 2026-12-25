# -*- coding: utf-8 -*-
"""Reescribe los nombres de los LISTONES (rotulos_mapa.py solo toca los rótulos sueltos): borra la letra manchada y la pinta con la fuente del juego.
python -X utf8 …/listones.py   → corrige atlas/mapas/<zona>_4k.jpg (guarda la copia sin tocar en mapas/_sin_liston/) y saca mapas/liston_<zona>.png (máscara de la letra)"""
import os, shutil, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
A = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(A, "mapas"); FZ = "C:/FabricaPesados/wowexport/fonts/frizqt__.ttf"
Z = {"elwynn": ("VENTORMENTA", (553, 566, 1342, 640)), "mulgore": ("CIMA DEL TRUENO", (1364, 709, 1872, 744)), "dun_morogh": ("FORJAZ", (2102, 770, 2458, 832)), "durotar": ("ORGRIMMAR", (1494, 98, 2350, 171))}     # caja de las letras en px del mapa de 4096
def main():
    os.makedirs(os.path.join(M, "_sin_liston"), exist_ok=True)
    for z, (txt, (x0, y0, x1, y1)) in Z.items():
        f, b = os.path.join(M, z + "_4k.jpg"), os.path.join(M, "_sin_liston", z + "_4k.jpg")
        if not os.path.exists(b): shutil.copy(f, b)
        im = Image.open(b).convert("RGB"); p = 16; h = y1 - y0; q = np.array(im.crop((x0 - 40, y0 - 40, x1 + 40, y1 + 40)))
        ms = np.zeros(q.shape[:2], np.uint8); ms[40 - p:-(40 - p), 40 - p:-(40 - p)] = 255                       # letra + su mugre: toda la franja
        lim = cv2.inpaint(cv2.cvtColor(q, cv2.COLOR_RGB2BGR), ms, 9, cv2.INPAINT_TELEA)[..., ::-1].astype(np.float32); r = np.random.default_rng(4)
        gr = cv2.GaussianBlur(r.normal(0, 1, ms.shape).astype(np.float32), (0, 0), 6) * 26 + cv2.GaussianBlur(r.normal(0, 1, ms.shape).astype(np.float32), (0, 0), 1.2) * 5       # grano de la madera: lo inpintado sale liso
        k = cv2.GaussianBlur(ms, (0, 0), 5)[..., None] / 255.; lim = np.clip(lim + gr[..., None] * k, 0, 255); base = Image.fromarray((q * (1 - k) + lim * k).astype(np.uint8))
        s = 4; L = Image.new("L", (base.width * s, base.height * s)); d = ImageDraw.Draw(L); n = 10
        while ImageFont.truetype(FZ, n + 1).getbbox("E")[3] - ImageFont.truetype(FZ, n + 1).getbbox("E")[1] <= h * s: n += 1
        F = ImageFont.truetype(FZ, n); an = [F.getlength(c) for c in txt]; sep = ((x1 - x0) * s - sum(an)) / max(len(txt) - 1, 1); x, top = 40 * s, F.getbbox("E")[1]
        for c, w in zip(txt, an): d.text((x, 40 * s - top), c, font=F, fill=255); x += w + sep
        L = L.resize(base.size, Image.LANCZOS); o = max(2, h // 18)
        som = L.filter(ImageFilter.MaxFilter(3 if o < 3 else 5)).filter(ImageFilter.GaussianBlur(o)); neg = Image.new("RGB", base.size, "#2a1606")
        base.paste(neg, (o, o), som.point(lambda v: int(v * .85))); base.paste(neg, (0, 0), som.point(lambda v: int(v * .55)))
        y = np.linspace(0, 1, base.height)[:, None, None]; oro = Image.fromarray(np.broadcast_to(np.array([250, 200, 62]) * (1 - y) + np.array([222, 146, 22]) * y, (base.height, base.width, 3)).astype(np.uint8)); base.paste(oro, (0, 0), L)
        im.paste(base, (x0 - 40, y0 - 40)); im.save(f, quality=95, subsampling=0); L.save(os.path.join(M, f"liston_{z}.png")); print(z, txt, "sep", round(sep / s, 1), "uv", [round((x0 - 40) / 4096, 5), round((y0 - 40) / 2732, 5), round((x1 + 40) / 4096, 5), round((y1 + 40) / 2732, 5)])
if __name__ == "__main__": main()
