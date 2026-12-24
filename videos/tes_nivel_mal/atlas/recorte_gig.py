"""recortes GRANDES del gigante de at_p11: python recorte_gig.py salida.jpg x0 y0 x1 y1 [columnas]"""
import glob, sys
from PIL import Image, ImageDraw, ImageFont
R = "C:/FabricaAnimaciones/videos/tes_nivel_mal/atlas/rev/"; s, *b = sys.argv[1:6]; b = tuple(map(int, b)); K = int(sys.argv[6]) if len(sys.argv) > 6 else 5
F = sorted(glob.glob(R + "at_p11/a3d*.jpg")); w = 480; h = round(w * (b[3] - b[1]) / (b[2] - b[0])); o = Image.new("RGB", (w * K, h * -(-len(F) // K))); f = ImageFont.truetype("arial.ttf", 26)
for i, p in enumerate(F):
    I = Image.open(p); e = I.width / 1920; c = I.crop(tuple(int(q * e) for q in b)).resize((w, h), 3); ImageDraw.Draw(c).text((6, 4), p[-9:-4], fill="yellow", font=f, stroke_width=3, stroke_fill="black"); o.paste(c, (w * (i % K), h * (i // K)))
o.save(R + s, quality=90); print(o.size, len(F))
