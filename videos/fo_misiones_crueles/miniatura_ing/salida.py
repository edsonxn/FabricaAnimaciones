"""Elegidas de Flow (miniatura_ing/flow) → salida/ a 1280x720 y hoja previews/miniaturas.jpg a 320x180.
Correr desde la carpeta del video: python miniatura_ing/salida.py"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
V = Path(__file__).resolve().parents[1]
E = {'miniatura': 'N_b', 'miniatura_A1': 'A1_a', 'miniatura_A2': 'A2_c',
     'miniatura_en': 'N_en_a', 'miniatura_A1_en': 'A1_en_b', 'miniatura_A2_en': 'A2_en_a',
     'miniatura_pt': 'N_pt_a', 'miniatura_A1_pt': 'A1_pt_a', 'miniatura_A2_pt': 'A2_pt_a',
     'miniatura_ar': 'N_ar_a', 'miniatura_id': 'N_id_a', 'miniatura_ru': 'N_ru_a'}
(V/'salida').mkdir(exist_ok=True); (V/'previews').mkdir(exist_ok=True)
f = ImageFont.truetype('arial.ttf', 14)
H = Image.new('RGB', (3*330+10, 4*210+10), (24, 24, 24)); d = ImageDraw.Draw(H)
for i, (n, o) in enumerate(E.items()):
    im = Image.open(V/'miniatura_ing'/'flow'/f'{o}.jpg').convert('RGB').resize((1280, 720), Image.LANCZOS)
    s = V/'salida'/f'{n}.jpg'; im.save(s, quality=93, subsampling=0)
    assert s.stat().st_size < 2_000_000, s
    x, y = 10+i % 3*330, 10+i//3*210
    H.paste(im.resize((320, 180), Image.LANCZOS), (x, y)); d.text((x, y+183), f'{n}.jpg  ({o})', font=f, fill='white')
    print(s.name, im.size, s.stat().st_size//1024, 'KB')
H.save(V/'previews'/'miniaturas.jpg', quality=93)
