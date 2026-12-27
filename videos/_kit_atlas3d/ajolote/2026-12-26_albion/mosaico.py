# python mosaico.py <ronda> T1 2 14 -- T3a 4   → cuadros/m.jpg: parejas antes|después, dos parejas por renglón
import sys, prueba as p
from PIL import Image
r, G = sys.argv[1], p.grupos(sys.argv[2:]); p.hoja(r, G); a = Image.open(f'{p.A}/cuadros/hoja_{r}.jpg'); n = a.size[1] // 360
o = Image.new('RGB', (2560, 360 * ((n + 1) // 2)))
for i in range(n): o.paste(a.crop((0, i * 360, 1280, i * 360 + 360)), ((i % 2) * 1280, (i // 2) * 360))
o.save(f'{p.A}/cuadros/m.jpg', quality=88)
