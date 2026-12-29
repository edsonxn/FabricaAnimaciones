"""python _tira.py salida id t0 t1 paso [id t0 t1 paso …] → previews/zz_<salida>.jpg con el recorte de _cortar.FIL aplicado"""
import subprocess, sys
from PIL import Image, ImageDraw
from _cortar import FIL
L = []; a = sys.argv[2:]
for i in range(0, len(a), 4):
    t = float(a[i + 1])
    while t <= float(a[i + 2]) + .01: L.append((a[i], t)); t += float(a[i + 3])
H = Image.new("RGB", (5 * 372, (len(L) + 4) // 5 * 210)); d = ImageDraw.Draw(H)
for n, (f, t) in enumerate(L):
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t}", "-i", f"bodega/{f}.mp4", "-frames:v", "1", "-vf", FIL(f, t) + ",scale=370:208", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    x, y = n % 5 * 372, n // 5 * 210
    if len(p) == 370 * 208 * 3: H.paste(Image.frombytes("RGB", (370, 208), p), (x, y))
    d.rectangle((x, y, x + 62, y + 12), fill="black"); d.text((x + 2, y), f"{t:.1f}", fill="yellow")
H.save(f"previews/zz_{sys.argv[1]}.jpg", quality=85); print(len(L))
