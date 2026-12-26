"""Hoja de las tomas Atlas renderizadas: python _hoja_atlas.py <salida.jpg> toma[:n] …  (cuadros repartidos en toda la toma)"""
import io, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
AQ = os.path.dirname(os.path.abspath(__file__))
L = []
for a in sys.argv[2:]:
    n, _, k = a.partition(":"); k = int(k or 8); f = os.path.join(AQ, "atlas", "render", n + ".mp4")
    D = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
    L += [(f, D * (i + .5) / k) for i in range(k)]
def g(x):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{x[1]:.2f}", "-i", x[0], "-frames:v", "1", "-f", "image2pipe", "-c:v", "mjpeg", "-q:v", "3", "-"], capture_output=True).stdout
    return Image.open(io.BytesIO(b)).resize((400, 225))
S = Image.new("RGB", (1600, 230 * -(-len(L) // 4)))
for r, m in enumerate(ThreadPoolExecutor(4).map(g, L)): S.paste(m, (r % 4 * 400, r // 4 * 230))
S.save(os.path.join(AQ, "previews", sys.argv[1]), quality=90)
