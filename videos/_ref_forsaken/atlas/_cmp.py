"""hoja referencia | nuestra: python _cmp.py <carpeta_cuadros> <prefijo> <desfase_global> <salida.jpg>"""
import glob, os, sys
from PIL import Image, ImageDraw
car, pre, off, sal = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
REF = r"C:\FabricaAnimaciones\canales\arte\cronicas_warcraft\ref_IA6dEQpchy8\cuadros\c_%03d.jpg"
fs = sorted(glob.glob(os.path.join(car, pre + "_*.jpg")), key=lambda f: float(f.rsplit("_", 1)[1][:-4]))
W, H = 480, 270
s = Image.new("RGB", (W * 2, H * len(fs)))
for i, f in enumerate(fs):
    tg = float(f.rsplit("_", 1)[1][:-4]) + off
    n = int(round(tg * 2)) + 1
    s.paste(Image.open(REF % n).resize((W, H)), (0, i * H)); s.paste(Image.open(f).resize((W, H)), (W, i * H))
    ImageDraw.Draw(s).text((W + 6, i * H + 6), f"{tg:.1f} s", fill="yellow")
s.save(sal, quality=85); print(len(fs), "cuadros")
