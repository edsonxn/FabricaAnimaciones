# -*- coding: utf-8 -*-
"""scene-166 = la cita «MANY WHELPS! HANDLE IT!» CON AUDIO (2-dic-2026). NO rebajarla con `bajar`: el motor no recorta el
audio y se colarían «Even side!» (bajo la voz) y el «FUCK!» de después.
Fuente: l7GoGIwLvhg («onyxia wipe 3.2.2 lololololol», 720p, Onyxia de Wrath 3.2.2 con el audio original de la grabación
de 2005). Whisper: «Many@45.40 whelps! Now, handle@47.46 it!@47.84». El clip empieza en 43.448 s (= desde 43.048 + 0.4),
dura t1-t0+0.3 y solo suena 1.70-5.30 s del clip (= 1421.25-1424.85 s del video, dentro del hueco de voz 1420.9-1425.5).
uso: python _cita_whelps.py   (baja la fuente a medios/_cita/ si falta y reescribe medios/scene-166.mp4)"""
import json, os, subprocess

os.chdir(os.path.dirname(os.path.abspath(__file__)))
VID, INICIO, A0, A1 = "l7GoGIwLvhg", 43.448, 1.70, 5.30
b = next(x for x in json.load(open("beats.json", encoding="utf-8")) if x["id"] == "scene-166")
L = round(b["t1"] - b["t0"] + 0.3, 3)
os.makedirs("medios/_cita", exist_ok=True)
src = "medios/_cita/l7.mp4"
if not os.path.exists(src):
    subprocess.run(["yt-dlp", f"https://www.youtube.com/watch?v={VID}", "-f", "bv*[height=720][vcodec^=avc1]+ba[ext=m4a]",
                    "--merge-output-format", "mp4", "-o", src, "--no-warnings", "--quiet"], check=True)
af = (f"volume=0:enable='lt(t,{A0})+gt(t,{A1})',afade=t=in:st={A0}:d=0.12,afade=t=out:st={A1 - 0.15:.2f}:d=0.15")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{INICIO}", "-i", src, "-t", f"{L}",
                "-vf", "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30", "-af", af,
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", "medios/scene-166.mp4"], check=True)
fu = json.load(open("fuentes.json", encoding="utf-8"))
fu["scene-166"] = dict(video=VID, desde=round(INICIO - 0.4, 3), titulo="onyxia wipe 3.2.2 lololololol (cita con audio)",
                       canal="YumfriesWOW", q="(fijado a mano: _cita_whelps.py)")
json.dump(fu, open("fuentes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"scene-166 lista: {L} s; suena {b['t0'] + A0:.2f}-{b['t0'] + A1:.2f} s del video")
