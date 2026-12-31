# -*- coding: utf-8 -*-
"""Recortes de CARA (R44) desde pantallas/<x>_grande.jpg a pegatinas/<x>.png; los oscuros se aclaran un poco. Fracciones (x, y, lado)."""
from PIL import Image, ImageEnhance
R = {"mohg": ("mohg_grande", .545, .47, .27, 1.5), "morgott": ("morgott_grande", .50, .17, .38, 1.35), "malenia": ("malenia_grande", .68, .36, .40, 1.05),
     "rykard": ("rykard_grande", .66, .42, .56, 1.0), "godrick": ("godrick_grande", .52, .33, .34, 1.2)}
for s, (f, cx, cy, l, luz) in R.items():
    im = Image.open(f"pantallas/{f}.jpg").convert("RGB"); L = int(l * im.width)
    x = min(max(0, int(cx * im.width - L / 2)), im.width - L); y = min(max(0, int(cy * im.height - L / 2)), max(0, im.height - L))
    c = im.crop((x, y, x + L, min(im.height, y + L))); c.thumbnail((700, 700), Image.LANCZOS)
    ImageEnhance.Brightness(c).enhance(luz).save(f"pegatinas/{s}.png")
for s, luz in (("nepheli", 1.45), ("seluvis", 1.6), ("ensha", 1.35), ("lectora", 1.4), ("enia", 1.25), ("gideon", 1.25)):
    import os, shutil
    o = f"pegatinas/_orig/{s}.png"; os.makedirs("pegatinas/_orig", exist_ok=True)
    if not os.path.exists(o): shutil.copy2(f"pegatinas/{s}.png", o)
    a = Image.open(o).convert("RGBA"); al = a.getchannel("A"); b = ImageEnhance.Brightness(a.convert("RGB")).enhance(luz).convert("RGBA"); b.putalpha(al); b.save(f"pegatinas/{s}.png")
