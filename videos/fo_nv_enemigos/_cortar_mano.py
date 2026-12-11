"""11-dic: beats que `bajar` no pudo (403 del reto «n» con --download-sections): baja el video COMPLETO (≥720p) a _full/
y corta el tramo con ffmpeg; anota la fuente en fuentes.json. Uso: python -X utf8 _cortar_mano.py 20 26 43 …"""
import json, subprocess, sys, os
from pathlib import Path
os.chdir(Path(__file__).parent)
B = {b["id"]: b for b in json.load(open("beats.json", encoding="utf-8"))}
Q = json.load(open("busquedas.json"))
F = json.load(open("fuentes.json", encoding="utf-8"))
Path("_full").mkdir(exist_ok=True)
for n in sys.argv[1:]:
    k = "scene-%03d" % int(n); v = Q[k]["url"][-11:]; d = float(Q[k]["desde"])
    L = B[k]["t1"] - B[k]["t0"] + .3
    full = Path("_full") / f"{v}.mp4"
    if not full.exists():
        subprocess.run(["yt-dlp", "-f", "bv*[height>=720][height<=1080][ext=mp4]/bv*[height>=720][height<=1080]", "--remux-video", "mp4",
                        "-o", str(full), "https://youtu.be/" + v], check=False)
    if not full.exists():
        print(k, "✗ no bajó", v); continue
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(d + .4), "-i", str(full), "-t", f"{L:.2f}", "-an", "-vf",
                        "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30", "-c:v", "libx264",
                        "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", f"medios/{k}.mp4"])
    if r.returncode == 0:
        F[k] = {"video": v, "desde": d, "titulo": "(fijado a mano)", "canal": "", "q": ""}
        print(k, "✔", v, d)
json.dump(F, open("fuentes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
