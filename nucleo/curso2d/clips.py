# -*- coding: utf-8 -*-
"""Saca de los MASTER los tramos que usa un vertical: videos/<v>/clips.json {nombre: [pieza, inicio, segundos]} → videos/<v>/clips/<nombre>/0001.jpg…
  python nucleo/curso2d/clips.py <v> [--provisional]     (provisional = un cuadro liso si el MASTER aún no existe)"""
import json, os, shutil, subprocess, sys
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); v = sys.argv[1]; car = os.path.join(R, "videos", v)
for n, (p, a, d) in json.load(open(os.path.join(car, "clips.json"), encoding="utf-8")).items():
    m = os.path.join(R, "videos", "curso_" + p, "salida", f"curso_{p}_MASTER.mp4"); q = os.path.join(car, "clips", n); marca = os.path.join(q, "_de.txt")
    if not os.path.isfile(m):
        if "--provisional" not in sys.argv: sys.exit("falta " + m)
        firma = "provisional"
    else: firma = f"{a} {d} {os.path.getmtime(m)}"
    if os.path.isfile(marca) and open(marca).read() == firma: continue
    shutil.rmtree(q, ignore_errors=True); os.makedirs(q)
    if firma == "provisional":
        for i in range(1, int(d * 30) + 2): Image.new("RGB", (192, 108), (90, 100, 140)).save(os.path.join(q, f"{i:04d}.jpg"))
    else: subprocess.run([r"C:\ffmpeg\bin\ffmpeg.exe", "-v", "error", "-ss", str(a), "-i", m, "-t", str(d), "-r", "30", "-q:v", "2", os.path.join(q, "%04d.jpg")], check=True)
    open(marca, "w").write(firma); print(n, len(os.listdir(q)) - 1, firma)
