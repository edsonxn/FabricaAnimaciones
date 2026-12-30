# 3 cuadros por TRAMO de los planos corregidos → previews/clips_corregidos.jpg
import json, subprocess, sys
from PIL import Image, ImageDraw
import _cortar as C
ks = [int(k) for k in sys.argv[1:]]; F = []
for k in ks:
    b = C.NB[k]; t = 0; T = C.CORTES[k]
    for a, s, d in T:
        if d >= .5: F.append((k, a, s, [t + d * x for x in (.1, .5, .9)]))
        t += d
W = Image.new("RGB", (3 * 330 * 2, (len(F) + 1) // 2 * 204)); D = ImageDraw.Draw(W)
for i, (k, a, s, ts) in enumerate(F):
    x0, y0 = (i % 2) * 990, i // 2 * 204; D.text((x0 + 4, y0 + 3), f"{k}  {a} {s}", fill="yellow")
    for c, t in enumerate(ts):
        p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", f"medios/scene-{k:03d}.mp4", "-frames:v", "1", "-vf", "scale=328:184", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        if len(p) == 328 * 184 * 3: W.paste(Image.frombytes("RGB", (328, 184), p), (x0 + c * 330, y0 + 18))
W.save("previews/clips_corregidos.jpg", quality=88); print(len(F), "tramos")
