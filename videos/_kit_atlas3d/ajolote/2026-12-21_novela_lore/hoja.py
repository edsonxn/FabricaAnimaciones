# python hoja.py <salida.jpg> <columnas> <ancho> <patrón…>
import glob, sys, os
from PIL import Image, ImageDraw
s, c, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); F = [f for p in sys.argv[4:] for f in sorted(glob.glob(p))]; h = w * 9 // 16
im = Image.new("RGB", (w * c, h * -(-len(F) // c)))
for i, f in enumerate(F):
    a = Image.open(f).convert("RGB").resize((w, h), 1); d = ImageDraw.Draw(a); t = os.path.splitext(os.path.basename(f))[0].split("_")[-1]; d.rectangle([0, 0, 8 + 7 * len(t), 14], fill=0); d.text((4, 2), t, fill="yellow"); im.paste(a, (i % c * w, i // c * h))
im.save(s, quality=88)
