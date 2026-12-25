"""Hoja por video de la bodega: un cuadro cada N s con su segundo (para elegir tramos).  python _hojas_bodega.py [id ...]
→ previews/bod_<id>.jpg (7 x 6 cuadros por hoja; videos largos, varias hojas)"""
import os, sys, glob, subprocess, json
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(D, "bodega"); C, R, W, H = 7, 6, 274, 154
def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout or 0)
def hoja(p):
    n = os.path.splitext(os.path.basename(p))[0]; d = dur(p); paso = max(3.0, d / (C * R * (1 if d < 240 else 2 if d < 700 else 3)))
    ini = float(n.split("@")[1].split("-")[0]) if "@" in n else 0
    ts = [paso * (k + .5) for k in range(int(d / paso))]
    def uno(t):
        r = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", p, "-frames:v", "1", "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        return Image.frombytes("RGB", (W, H), r) if len(r) == W * H * 3 else Image.new("RGB", (W, H))
    with ThreadPoolExecutor(3) as ex: ims = list(ex.map(uno, ts))
    for h in range(0, len(ims), C * R):
        S = Image.new("RGB", (C * W, R * H))
        for i, im in enumerate(ims[h:h + C * R]):
            dr = ImageDraw.Draw(im); dr.rectangle((0, 0, 46, 13), fill=(0, 0, 0)); dr.text((3, 1), f"{ts[h + i]:.0f}", fill=(255, 255, 0)); S.paste(im, ((i % C) * W, (i // C) * H))
        S.save(os.path.join(D, "previews", f"bod_{n}_{h // (C * R) + 1}.jpg"), quality=80)
    print(n, f"{d:.0f}s", (len(ims) - 1) // (C * R) + 1, "hojas", flush=True)
for p in ([os.path.join(B, a + ".mp4") for a in sys.argv[1:]] or sorted(glob.glob(os.path.join(B, "*.mp4")))):
    n = os.path.splitext(os.path.basename(p))[0]
    if sys.argv[1:] or not os.path.exists(os.path.join(D, "previews", f"bod_{n}_1.jpg")): hoja(p)
