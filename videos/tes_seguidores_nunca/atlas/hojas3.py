"""python hojas3.py <toma> [desde] : hoja de 3 columnas en rev/_zz.jpg"""
import glob, sys
from PIL import Image, ImageDraw
L = sorted(glob.glob(f'rev/{sys.argv[1]}/a3d_*.jpg'))[int(sys.argv[2]) if len(sys.argv) > 2 else 0:]
w = Image.new('RGB', (1950, 368 * ((len(L) + 2) // 3)))
for i, f in enumerate(L): im = Image.open(f).resize((648, 365)); ImageDraw.Draw(im).text((5, 350), f[-9:-4], fill=(255, 255, 0)); w.paste(im, (650 * (i % 3), 368 * (i // 3)))
w.save('rev/_zz.jpg')
