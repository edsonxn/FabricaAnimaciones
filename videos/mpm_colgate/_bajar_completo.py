# -*- coding: utf-8 -*-
"""Plan B de `bajar` (18-dic): el ffmpeg de yt-dlp --download-sections tronaba al azar (código 3436169992). Baja la fuente
COMPLETA una vez a medios/_src/<id>.mp4 (≤1080p, sin audio) y corta el tramo del beat en local, igual que _bajar_tramo.
Uso: python _bajar_completo.py 4 9 16 …   (toma url/desde de busquedas.json y registra en fuentes.json)"""
import json, os, re, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
bq = json.load(open(os.path.join(AQUI, "busquedas.json"), encoding="utf-8"))
bs = {b["id"]: b for b in json.load(open(os.path.join(AQUI, "beats.json"), encoding="utf-8"))}
fp = os.path.join(AQUI, "fuentes.json"); fu = json.load(open(fp, encoding="utf-8"))
src = os.path.join(AQUI, "medios", "_src"); os.makedirs(src, exist_ok=True)
for n in sys.argv[1:]:
    k = f"scene-{int(n):03d}"; e = bq[k]; vid = re.search(r"([\w-]{11})$", e["url"]).group(1)
    f = os.path.join(src, vid + ".mp4")
    if not os.path.exists(f):
        subprocess.run(["yt-dlp", e["url"], "-f", "bv*[height<=1080][vcodec^=avc1]/bv*[height<=1080]", "--remux-video", "mp4",
                        "-o", os.path.join(src, vid + ".%(ext)s"), "--quiet", "--no-warnings"], check=False)
    if not os.path.exists(f):
        print(k, "FALLÓ descarga", vid); continue
    L = round(bs[k]["t1"] - bs[k]["t0"] + .3, 3)
    dest = os.path.join(AQUI, "medios", k + ".mp4")
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(e["desde"] + .4), "-i", f, "-t", f"{L:.3f}", "-an",
                        "-vf", "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30", "-c:v", "libx264",
                        "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", dest], capture_output=True, text=True)
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", dest],
                             capture_output=True, text=True).stdout.strip() or 0)
    if r.returncode or d < .9 * L:
        print(k, "FALLÓ corte", vid, d, L, r.stderr[-150:]); continue
    fu[k] = dict(video=vid, desde=float(e["desde"]), titulo="(fijado a mano)", canal="", q="")
    json.dump(fu, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(k, "ok", vid, e["desde"], f"{d:.1f}s")
