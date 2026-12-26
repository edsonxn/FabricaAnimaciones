# Hoja de cuadros de prueba con letreros: python hoja_pruebas.py <carpeta> <salida.jpg>
import glob, sys
from PIL import Image
f = sorted(glob.glob(sys.argv[1] + "/a3d_*.jpg"), key=lambda p: float(p[:-4].split("_")[-1])); W = Image.new("RGB", (640 * 4, 360 * -(-len(f) // 4)))
for i, p in enumerate(f): W.paste(Image.open(p).resize((640, 360), Image.LANCZOS), (i % 4 * 640, i // 4 * 360))
W.save(sys.argv[2], quality=90)
