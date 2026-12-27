# python hoja_final.py → HOJA_antes_despues.jpg: antes (video publicado) a la izquierda, después a la derecha; usa el cuadro más nuevo de cada momento
import os
from PIL import Image, ImageDraw
A = os.path.dirname(os.path.abspath(__file__)); M = [('T1', 11.5), ('T1', 26), ('T2a', 1.5), ('T2a', 6.5), ('T2b', 6), ('T3a', 4), ('T3a', 13), ('T3b', 6), ('T3b', 12), ('T4a', 3), ('T4a', 11), ('T4b', 2), ('T5a', 3), ('T5b', 4), ('T6', 6), ('T6', 12)]
H = Image.new('RGB', (2580, 40 + 368 * ((len(M) + 1) // 2)), '#111'); d = ImageDraw.Draw(H)
for c in (0, 1): d.text((c * 1290 + 10, 8), 'ANTES', fill='white', font_size=24); d.text((c * 1290 + 650, 8), 'AHORA', fill='white', font_size=24)
for i, (n, t) in enumerate(M):
    b = next(f for r in ('r2c', 'r2b') if os.path.exists(f := f'{A}/cuadros/{r}/a3d_{n}_{t:05.2f}.jpg')); x, y = i % 2 * 1290, 40 + i // 2 * 368
    for j, f in enumerate((f'{A}/cuadros/antes/{n}_{t:05.2f}.jpg', b)): H.paste(Image.open(f).convert('RGB').resize((640, 360), Image.LANCZOS), (x + j * 642, y))
    d.text((x + 8, y + 330), f'{n} · {t} s', fill='yellow', stroke_width=3, stroke_fill='black', font_size=20)
H.save(f'{A}/HOJA_antes_despues.jpg', quality=88); print(H.size)
