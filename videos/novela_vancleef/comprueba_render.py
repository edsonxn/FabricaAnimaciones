# -*- coding: utf-8 -*-
"""Comprueba un render de escena contra su toma: python comprueba_render.py <escena> → cuadros y duración, tramos negros/congelados, franjas, y hoja de un cuadro cada 2 s en previews/f_<escena>.jpg"""
import json, os, subprocess as sp, sys
n = sys.argv[1]; A = os.path.dirname(os.path.abspath(__file__)); v = f"{A}/render/{n}.mp4"; t = json.load(open(f"{A}/toma_final/{n}.json", encoding="utf8")); esp = (t["a"] - t["de"]) * t["fps"]
r = json.loads(sp.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets,width,height,avg_frame_rate:format=duration", "-of", "json", v], capture_output=True, text=True).stdout); s = r["streams"][0]; c = int(s["nb_read_packets"])
print(f"{n}: {c} cuadros (toma {esp:.1f}) {'OK' if abs(c - esp) <= 1.5 else 'NO CUADRA'} · {float(r['format']['duration']):.3f} s · {s['width']}x{s['height']} {s['avg_frame_rate']}")
e = sp.run(["ffmpeg", "-hide_banner", "-i", v, "-vf", "blackdetect=d=0.1:pix_th=0.08,freezedetect=n=0.0006:d=0.4,cropdetect=limit=12:round=2:skip=0", "-an", "-f", "null", "-"], capture_output=True, text=True, encoding="utf8", errors="replace").stderr.splitlines()
for l in e:
    if "black_start" in l or "freeze_" in l: print("  ", l.split("] ")[-1])
k = [l.split("crop=")[1] for l in e if "crop=" in l]; print("   recorte detectado al final:", k[-1] if k else "nada")
w = 480; f = int(float(r["format"]["duration"]) // 2) + 1; sp.run(["ffmpeg", "-y", "-v", "error", "-i", v, "-vf", f"fps=1/2:round=up,scale={w}:-1,tile=5x{-(-f // 5)}", "-frames:v", "1", "-q:v", "3", f"{A}/previews/f_{n}.jpg"]); print(f"   previews/f_{n}.jpg")
