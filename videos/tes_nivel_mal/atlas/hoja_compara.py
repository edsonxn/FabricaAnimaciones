# hoja de comparación: columna izquierda CON mejoras, derecha SIN
import glob
import os
import sys
from PIL import Image, ImageDraw

L = [sorted(glob.glob(d + "/*.png") + glob.glob(d + "/*.jpg")) for d in sys.argv[1:3]]
H = Image.new("RGB", (2 * 960, max(map(len, L)) * 540))
for j in (0, 1):
    for i, f in enumerate(L[j]):
        im = Image.open(f).convert("RGB").resize((960, 540))
        ImageDraw.Draw(im).text((10, 10), ("CON " if j == 0 else "SIN ") + os.path.basename(f), fill="yellow")
        H.paste(im, (j * 960, i * 540))
H.save(sys.argv[3], quality=88)
