import sys, os
from PIL import Image, ImageDraw
d = sys.argv[1]; out = sys.argv[2]
fs = sorted(f for f in os.listdir(d) if f.endswith('.jpg'))
W, H = 320, 180; cols = 3; rows = (len(fs) + cols - 1) // cols
im = Image.new('RGB', (W * cols, H * rows))
for i, f in enumerate(fs):
    a = Image.open(os.path.join(d, f)).resize((W, H)); ImageDraw.Draw(a).text((4, 4), f.split('_')[-1][:-4], fill=(255, 255, 0))
    im.paste(a, ((i % cols) * W, (i // cols) * H))
im.save(out, quality=85)
