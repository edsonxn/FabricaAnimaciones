# baja en 360p las fuentes candidatas y hace una hoja de cuadros con el segundo de cada uno (previews/_ref_<id>.jpg)
# Copiado de fo_mojave_despues/_ref.py (9-dic-2026). CPU suave (otra sesión usa la GPU): 2 descargas a la vez con 1 fragmento
# cada una, y 2 ffmpeg a la vez con 1 hilo cada uno. Uso: python _ref.py [ids extra…]
import subprocess, os, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R = r"C:\FabricaAnimaciones\videos\fo_commonwealth_despues\_ref"
os.makedirs(R, exist_ok=True)
# _meta.txt: tema | id | título | canal | duración | altura  (un id por línea; los largos > 45 min se bajan solo hasta 40 min)
DUR = {}
for l in open("_meta.txt", encoding="utf-8"):
    p = l.rstrip("\n").split(" | ")
    if len(p) >= 5 and "ERR" not in l:
        try: DUR[p[1]] = float(p[-2])
        except ValueError: DUR[p[1]] = 0
ids = list(dict.fromkeys(list(DUR) + sys.argv[1:]))
def baja(i):
    out = os.path.join(R, i + ".mp4")
    if not os.path.exists(out):
        corte = ["--download-sections", "*0-2400"] if DUR.get(i, 0) > 2700 else []
        try:
            subprocess.run(["yt-dlp", "-q", "--no-warnings", "-N", "1", "-f", "bv*[height<=360][ext=mp4]/bv*[height<=360]/b[height<=360]",
                            "--downloader-args", "ffmpeg:-threads 1", *corte, "-o", out, "https://youtu.be/" + i], timeout=1800)
        except Exception as e:
            print("ERR", i, e)
    return i
def hoja(i):
    src = os.path.join(R, i + ".mp4"); dst = f"previews/_ref_{i}.jpg"
    if not os.path.exists(src) or os.path.exists(dst): return
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                             capture_output=True, text=True).stdout.strip() or 0)
    n = 20; C = 5; W, H = 220, 124
    S = Image.new("RGB", (C * W, (n // C) * (H + 16)), (20, 20, 20)); dr = ImageDraw.Draw(S)
    f = ImageFont.truetype("arialbd.ttf", 13)
    for k in range(n):
        t = d * (k + 0.5) / n
        tmp = os.path.join(R, f"_{i}_{k}.jpg")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-threads", "1", "-ss", f"{t:.1f}", "-i", src, "-frames:v", "1",
                        "-vf", f"scale={W}:{H}", tmp])
        if os.path.exists(tmp):
            x, y = (k % C) * W, (k // C) * (H + 16)
            S.paste(Image.open(tmp), (x, y)); os.remove(tmp)
            dr.text((x + 3, y + H), f"{t:.0f}s", fill=(255, 220, 0), font=f)
    S.save(dst, quality=75)
def uno(i):   # cada hilo baja y en seguida hace su hoja: así las hojas salen mientras sigue la descarga
    baja(i); hoja(i)
    print("listo", i, flush=True)
if __name__ == "__main__":
    with ThreadPoolExecutor(2) as ex:
        list(ex.map(uno, ids))
    print("hojas:", len([i for i in ids if os.path.exists(f"previews/_ref_{i}.jpg")]), "de", len(ids))
