# mide el centro de la cara de cada retrato de camafeo -> pegatinas/_caras.json + hoja
import re, json, cv2, numpy as np
from PIL import Image, ImageDraw
s = sorted(set(re.findall(r'cam\("[^"]+", "(\w+)"', open('efectos.py', encoding='utf8').read())))
c = [cv2.CascadeClassifier(cv2.data.haarcascades + n) for n in ('haarcascade_frontalface_default.xml', 'haarcascade_frontalface_alt2.xml', 'haarcascade_profileface.xml')]
C, H = {}, Image.new('RGB', (8 * 200, (len(s) + 7) // 8 * 220)); d = ImageDraw.Draw(H)
for i, n in enumerate(s):
    im = Image.open(f'pegatinas/{n}.png').convert('RGBA'); bg = Image.new('RGBA', im.size, (90, 90, 90, 255)); bg.alpha_composite(im); im = bg.convert('RGB')
    g = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2GRAY); W, h = im.size; best = None
    for k in c:
        r = k.detectMultiScale(g, 1.07, 4, minSize=(W // 12, W // 12))
        if len(r): best = max(r, key=lambda q: q[2]); break
    t = im.copy(); t.thumbnail((196, 196)); q = t.width / W
    H.paste(t, (i % 8 * 200, i // 8 * 220 + 18)); d.text((i % 8 * 200, i // 8 * 220 + 2), n + ('' if best is not None else ' ??'), fill='yellow')
    if best is not None:
        x, y, w, hh = [int(v) for v in best]; C[n] = [round((x + w / 2) / W, 3), round((y + hh / 2) / h, 3)]
        d.rectangle((i % 8 * 200 + x * q, i // 8 * 220 + 18 + y * q, i % 8 * 200 + (x + w) * q, i // 8 * 220 + 18 + (y + hh) * q), outline='lime', width=2)
json.dump(C, open('pegatinas/_caras.json', 'w'), indent=0); H.save('previews/caras.jpg', quality=85); print(len(s), C)
