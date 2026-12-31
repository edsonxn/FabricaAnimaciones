"""python hoja.py <carpeta> <salida> [por hoja] → hojas de 2 columnas a 640x360"""
import glob, re, os, sys
from PIL import Image, ImageDraw
F = sorted(glob.glob(f"previews/{sys.argv[1]}/a3d*.jpg")); n = int((sys.argv + [8])[3]) if len(sys.argv) > 3 else 8
for k in range(0, len(F), n):
    q = F[k:k + n]; S = Image.new("RGB", (1280, 360 * ((len(q) + 1) // 2)))
    for i, f in enumerate(q): im = Image.open(f).convert("RGB").resize((640, 360)); ImageDraw.Draw(im).text((6, 4), f[-9:-4], fill=(255, 255, 0)); S.paste(im, (i % 2 * 640, i // 2 * 360))
    S.save(f"previews/{sys.argv[2]}_{k // n}.jpg", quality=88); print(k // n, len(q))
