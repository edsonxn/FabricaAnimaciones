import sys, glob, os
from PIL import Image, ImageDraw
c, sal, n, w = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
seg = lambda x: float(os.path.basename(x)[:-4].split("_")[-1])
f = sorted(glob.glob(c + "/a3d_*.jpg"), key=seg); f = [x for x in f if len(sys.argv) < 6 or any(abs(seg(x) - float(s)) < .02 for s in sys.argv[5:])]
h = w * 9 // 16; W = Image.new("RGB", (n * w, -(-len(f) // n) * h))
for i, x in enumerate(f):
    im = Image.open(x).convert("RGB").resize((w, h), 1); ImageDraw.Draw(im).text((5, 3), str(seg(x)), fill="#0f0"); W.paste(im, (i % n * w, i // n * h))
W.save(sal, quality=88); print(len(f), W.size)
