# hoja.py <salida.jpg> <columnas> <ancho> <cuadros…>: junta cuadros en una hoja
import sys
from PIL import Image
o, c, w, fs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
h = w * 9 // 16; H = Image.new("RGB", (w * c, h * -(-len(fs) // c)))
for i, f in enumerate(fs): H.paste(Image.open(f).convert("RGB").resize((w, h), 1), (i % c * w, i // c * h))
H.save(o, quality=90)
