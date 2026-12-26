"""montaje de cuadros sueltos: python monta.py salida.jpg [x0,y0,x1,y1] toma@s toma@s …"""
import glob, sys
from PIL import Image
R = "videos/tes_seguidores_nunca/atlas/rev/"; a = sys.argv[2:]; c = tuple(map(int, a.pop(0).split(","))) if "," in a[0] else None
im = Image.new("RGB", (1920, 540 * ((len(a) + 1) // 2)))
for i, q in enumerate(a):
    t, s = q.split("@"); f = min(glob.glob(R + t + "/*.jpg"), key=lambda x: abs(float(x[:-4].split("_")[-1]) - float(s)))
    q = Image.open(f); q = q.crop(c) if c else q; im.paste(q.resize((960, 540)), ((i % 2) * 960, (i // 2) * 540))
im.save(R + sys.argv[1], quality=86)
