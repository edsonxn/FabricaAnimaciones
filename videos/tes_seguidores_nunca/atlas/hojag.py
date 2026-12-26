"""hoja grande (2 columnas a 800 px) de una toma para mirar de verdad: python hojag.py <toma> [ini fin]"""
import sys, glob
from PIL import Image, ImageDraw
n = sys.argv[1]; L = sorted(glob.glob(f"rev/{n}/a3d_*.jpg")); a, b = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 99); L = L[a:b]
W = Image.new("RGB", (1600, 450 * ((len(L) + 1) // 2)))
for i, f in enumerate(L):
    im = Image.open(f).resize((800, 450)); ImageDraw.Draw(im).text((8, 432), f[-9:-4], fill=(255, 255, 0)); W.paste(im, (800 * (i % 2), 450 * (i // 2)))
W.save("rev/_z.jpg", quality=86)
