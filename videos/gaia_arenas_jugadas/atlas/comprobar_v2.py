# -*- coding: utf-8 -*-
"""Comprueba un render V2: python comprobar_v2.py T0 carpeta. Tamaño, fps, duración, .anclas.json, negros, congelados y (en R*) que abre y cierra en la misma pose."""
import json, os, re, subprocess, sys
import numpy as np
T, D = sys.argv[1:3]; AQUI = os.path.dirname(os.path.abspath(__file__)); v = f"{D}/{T}.mp4"; mal = []
dur = json.load(open(AQUI + "/duraciones_v2.json", encoding="utf-8"))[T]["dur"]
p = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=width,height,r_frame_rate,nb_read_packets", "-of", "json", v], capture_output=True, text=True).stdout)["streams"][0]
n = int(p["nb_read_packets"])
if (p["width"], p["height"], p["r_frame_rate"]) != (1920, 1080, "30/1"): mal.append(f"formato {p}")
if abs(n / 30 - dur) > .05: mal.append(f"dura {n / 30:.2f} s y debe durar {dur}")
a = len(json.load(open(f"{D}/{T}.anclas.json"))["anclas"])
if a != n: mal.append(f"{a} anclas para {n} cuadros")
e = subprocess.run(["ffmpeg", "-hide_banner", "-i", v, "-vf", "blackdetect=d=0.03:pix_th=0.06,freezedetect=n=-60dB:d=0.7", "-f", "null", "-"], capture_output=True, text=True, errors="replace").stderr
for x in re.findall(r"black_start:\S+ black_end:\S+", e): mal.append("negro " + x)
cong = re.findall(r"freeze_start: (\S+)", e)
if cong: mal.append("congelado desde " + ", ".join(cong))
if T[0] == "R":
    c = lambda k: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{k / 30 + .001:.4f}", "-i", v, "-frames:v", "1", "-vf", "scale=480:270", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout, np.uint8).astype(float)
    ini, fin = c(0), c(n - 2); d = abs(ini - fin).mean(); print(f"  {T}: diferencia primer/último cuadro {d:.2f} de 255")
    if d > 6: mal.append(f"no abre y cierra en la misma pose ({d:.1f})")
print(f"{T}: {n / 30:.2f} s, {n} cuadros ·", "BIEN" if not mal else "MAL: " + " · ".join(mal)); sys.exit(bool(mal))
