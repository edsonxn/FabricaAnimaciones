# -*- coding: utf-8 -*-
"""pega el logo real de WoW Forever arriba a la derecha (210 px, sombra suave) y deja 1280x720.  python _logo_mini.py ent sal"""
import sys
from PIL import Image, ImageFilter
ent, sal = sys.argv[1], sys.argv[2]
im = Image.open(ent).convert("RGB").resize((1280, 720), Image.LANCZOS)
lg = Image.open("pegatinas/logo_wow_forever.png").convert("RGBA")
w = 210; lg = lg.resize((w, int(lg.height * w / lg.width)), Image.LANCZOS)
sh = Image.new("RGBA", (lg.width + 40, lg.height + 40), (0, 0, 0, 0))
a = lg.split()[3].point(lambda v: int(v * .7))
sh.paste((0, 0, 0, 255), (20, 24), a); sh = sh.filter(ImageFilter.GaussianBlur(8))
x, y = 1280 - w - 34, 26
im.paste(sh, (x - 20, y - 20), sh); im.paste(lg, (x, y), lg)
im.save(sal, quality=93); print(sal, im.size)
