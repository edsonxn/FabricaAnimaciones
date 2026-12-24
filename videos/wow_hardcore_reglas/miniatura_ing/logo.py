# -*- coding: utf-8 -*-
"""logo real de WoW Forever arriba a la derecha, sobre el cielo.  python miniatura_ing/logo.py ent sal [x y ancho]"""
import sys
from PIL import Image, ImageFilter
ent, sal = sys.argv[1], sys.argv[2]
im = Image.open(ent).convert("RGB").resize((1280, 720), Image.LANCZOS)
lg = Image.open("pegatinas/logo_wow_forever.png").convert("RGBA"); lg = lg.crop(lg.getchannel("A").getbbox())
w = int(sys.argv[5]) if len(sys.argv) > 5 else 178; lg = lg.resize((w, int(lg.height * w / lg.width)), Image.LANCZOS)
sh = Image.new("RGBA", (lg.width + 40, lg.height + 40), (0, 0, 0, 0)); sh.paste((0, 0, 0, 255), (20, 24), lg.split()[3].point(lambda v: int(v * .8))); sh = sh.filter(ImageFilter.GaussianBlur(8))
x, y = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1280 - lg.width - 16, 14)
im.paste(sh, (x - 20, y - 20), sh); im.paste(lg, (x, y), lg); im.save(sal, quality=94, subsampling=0); print(sal, im.size)
