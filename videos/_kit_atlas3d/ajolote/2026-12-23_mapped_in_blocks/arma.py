# -*- coding: utf-8 -*-
"""Prueba de 10 s: gancho de mc_farlands (4,9-14,9 s del MASTER, misma voz y misma cámara) con el kit nuevo.
toma T1 publicada → MC.corte → la misma toma con aire_mc/vida_mc → MC.cifra → MC.rotulo. Sin el MASTER (disco E:) sale muda."""
import os, subprocess, sys
AQ = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(AQ + "/../../../.."); sys.path.insert(0, R + "/nucleo")
import cv2, numpy as np, mg_mc as MC
INI, DUR, FPS, FF = 4.9, 10.0, 30, r"C:\ffmpeg\bin\ffmpeg.exe"
M = R + "/videos/mc_farlands/salida/mc_farlands_MASTER.mp4"
T = cv2.VideoCapture(AQ + "/T1p.mp4"); CL = cv2.VideoCapture(R + "/videos/mc_farlands/atlas/render/T1.mp4"); CL.set(cv2.CAP_PROP_POS_MSEC, INI * 1000)
VOZ = ["-ss", str(INI), "-t", str(DUR), "-i", M] if os.path.isfile(M) else ["-f", "lavfi", "-t", str(DUR), "-i", "anullsrc=r=48000:cl=stereo"]
# (pieza, de, a, marcas) en segundos de la prueba
FX = [(MC.corte(), .1, 1.0, []),
      (MC.cifra(12550821, "blocks from spawn", y=.24, dur_cuenta=1.2), 1.05, 3.6, [0.05]),
      (MC.rotulo("FULL OF HOLES", "The Swiss Cheese Wall", "block/stone.png"), 6.3, 8.4, [])]
sal = AQ + "/prueba_10s.mp4"
p = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1920x1080", "-r", str(FPS), "-i", "-",
                      *VOZ, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", sal], stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)):
    t = i / FPS; ok, f = T.read(); assert ok, f"T1p.mp4 se acabó en {t}"
    if t < .55:
        ok, f = CL.read(); f = cv2.resize(f, (1920, 1080))
    for fn, a, b, m in FX:
        if a <= t < b:
            o = fn(t - a, b - a, m); k = o[..., 3:].astype(np.float32) / 255; f = (f * (1 - k) + o[..., :3] * k).astype(np.uint8)
    p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); print(sal, os.path.getsize(sal) // 1024, "KB")
