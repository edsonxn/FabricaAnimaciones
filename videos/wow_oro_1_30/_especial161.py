# -*- coding: utf-8 -*-
"""scene-161 (25-dic): chiste de los enanos (Dun Morogh) hasta 4,75 s; al entrar el letrero N.º 1 pasa a la cueva de Rethban (§R69).
Dos sobrantes sin usar del mismo video de la cueva, aclarados como _aclara. Correr al final de todo (después de _aclara)."""
import math, os, subprocess, shutil, json
import cv2, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
O, B = "medios/scene-161.mp4", "medios_crudos/_scene-161_enanos.mp4"
if not os.path.exists(B): shutil.copy2(O, B)
C = "medios_crudos/IcfKo_537MM_1798210666_%s.mp4"; TR = [("1169.1", 12.15, 14.65), ("1114.1", 11.95, 14.4)]
def g(f, t):
    c = cv2.VideoCapture(f); c.set(0, t * 1000); im = cv2.resize(c.read()[1], (480, 270), interpolation=cv2.INTER_AREA)
    y = float(np.median(cv2.cvtColor(im[25:220, 90:400], cv2.COLOR_BGR2GRAY))); return 1.0 if y >= 58 else min(1.9, math.log(max(y, 8) / 255) / math.log(78 / 255))
def filtro(g):
    p = lambda x, m=1.0: f"{x}/{x ** (1 / g) * m:.3f}"
    return f"curves=all='0/0 0.03/{.03 + (g - 1) * .02:.3f} {p(.12, .88)} {p(.3, .96)} {p(.6)} 1/1',eq=saturation={1 + (g - 1) * .4:.2f}" if g > 1 else "null"
L, K = 10.3334, 4.75; k = (L - K) / sum(b - a for _, a, b in TR)
ent = ["-i", B] + [x for n, _, _ in TR for x in ("-i", C % n)]
f = f"[0:v]trim=0:{K},setpts=PTS-STARTPTS,scale=1920:1080,fps=30,setsar=1[v0];" + ";".join(
    f"[{i}:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{k:.4f},{filtro(g(C % n, a + 1))},scale=1920:1080:flags=lanczos,fps=30,setsar=1[v{i}]" for i, (n, a, b) in enumerate(TR, 1)) + ";[v0][v1][v2]concat=n=3:v=1,format=yuv420p[v]"
subprocess.run(["ffmpeg", "-v", "error", "-y"] + ent + ["-filter_complex", f, "-map", "[v]", "-an", "-t", str(L), "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "medios_crudos/_161n.mp4"], check=True)
shutil.copyfile("medios_crudos/_161n.mp4", O); os.remove("medios_crudos/_161n.mp4")
H = json.load(open("_aclarados.json")); H["scene-161"] = int(os.path.getmtime(O)); json.dump(H, open("_aclarados.json", "w"))
print("scene-161 listo", round(k, 3))
