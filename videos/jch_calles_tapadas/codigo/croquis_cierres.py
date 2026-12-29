"""Croquis del centro con nombres de calles, para que Edson marque las tapadas."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(__file__)); from rutas import Red, RA; from cierres import ROJAS, NARANJAS
from PIL import Image, ImageDraw, ImageFont
R = Red(); X0, X1, Y0, Y1, E = -290, 330, -800, -200, 3.4; W, H = int((X1 - X0) * E), int((Y1 - Y0) * E); im = Image.new('RGB', (W, H), '#f4f0e6'); d = ImageDraw.Draw(im); P = lambda q: ((q[0] - X0) * E, (Y1 - q[1]) * E)
f = lambda k: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', k)
for ex, col in ((5, '#8d8577'), (0, '#ffffff')):
    for t, p in R.calles:
        w = {0: 30, 1: 26, 7: 9, 6: 9, 8: 7}.get(t, 21) + ex; q = [P(a) for a in p]; c = '#f7d774' if t == 0 and not ex else col; d.line(q, fill=c, width=w, joint='curve')
        for a in (q[0], q[-1]): d.ellipse([a[0] - w / 2, a[1] - w / 2, a[0] + w / 2, a[1] + w / 2], fill=c)
for L, c in ((NARANJAS, '#f59a1c'), (ROJAS, '#d8261c')):
    for a, b in L: d.line([P(q) for q in R.ruta(a, b)[1]], fill=c, width=26, joint='curve')
puestos = []; 
for n, pr, l in sorted(R.nom, key=lambda q: -len(q[2])):
    p = [(l[i], l[i + 1]) for i in range(0, len(l), 2)]; pts = []
    for a, b in zip(p, p[1:]):
        k = max(1, int(math.dist(a, b) / 12)); pts += [(a[0] + (b[0] - a[0]) * i / k, a[1] + (b[1] - a[1]) * i / k, math.atan2(b[1] - a[1], b[0] - a[0])) for i in range(k)]
    F = f(19); tw = F.getlength(n); ult = None
    for x, y, a in pts:
        if not (X0 + 60 < x < X1 - 60 and Y0 + 40 < y < Y1 - 40): continue
        u, v = P((x, y))
        if ult and math.dist(ult, (u, v)) < 700: continue
        g = math.degrees(a); g = g - 180 if g > 90 else g + 180 if g < -90 else g; r = math.radians(g); caja = [(u + math.cos(r) * k, v - math.sin(r) * k) for k in range(int(-tw / 2), int(tw / 2) + 1, 14)]
        if any(math.dist(c, o) < 25 for c in caja for o in puestos): continue
        puestos += caja; ult = (u, v); T = Image.new('RGBA', (int(tw) + 12, 32), (0, 0, 0, 0)); ImageDraw.Draw(T).text((6, 3), n, font=F, fill='#26221c', stroke_width=3, stroke_fill='#ffffff'); T = T.rotate(g, expand=True, resample=Image.BICUBIC); im.paste(T, (int(u - T.width / 2), int(v - T.height / 2)), T)
D = json.load(open(os.path.join(RA, 'nucleo/face3d/canon/detalles.json'), encoding='utf8'))
for n, x, y in []:
    u, v = P((x, y)); F = f(20); w = F.getlength(n) / 2 + 9; d.rounded_rectangle([u - w, v - 16, u + w, v + 16], 8, fill='#b5371f'); d.text((u, v), n, font=F, fill='#fff', anchor='mm')
im.save(os.path.join(RA, 'videos/jch_calles_tapadas/fuente/tus_calles_tapadas.jpg'), quality=90); print(im.size, len(R.g))
