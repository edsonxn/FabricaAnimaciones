# Hoja de prueba de las MG nuevas (24-dic) sobre una captura del juego.  python _prueba_mg.py [nombre ...]
import sys, os
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "..", "nucleo")); sys.path.insert(0, D)
from PIL import Image, ImageDraw
from mg_datos import CASOS
fondo = Image.open(os.path.join(D, "pegatinas/p15_motel.png")).convert("RGBA").resize((1920, 1080))
sel = sys.argv[1:] or list(CASOS)
S = Image.new("RGB", (480 * 4, 270 * len(sel)))
for i, nom in enumerate(sel):
    fn, dur = CASOS[nom]()
    for j, t in enumerate((dur * .12, dur * .38, dur * .62, dur * .93)):
        a = fn(t, dur, []); im = Image.fromarray(a[..., [2, 1, 0, 3]]); bg = fondo.copy()
        bg.alpha_composite(im, (max(0, 960 - im.width // 2), max(0, 540 - im.height // 2)))
        c = bg.convert("RGB").resize((480, 270)); ImageDraw.Draw(c).text((6, 4), f"{nom} {t:.1f}", fill=(255, 255, 0)); S.paste(c, (j * 480, i * 270))
S.save(os.path.join(D, "previews/_prueba_mg.jpg"), quality=88); print("ok")
