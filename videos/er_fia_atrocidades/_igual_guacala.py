# -*- coding: utf-8 -*-
"""La frase de «guacala» (437,9-445,4 s) del MASTER nuevo contra el respaldo del 29-dic, que es la que Edson aprobo («suena bien», 30-dic). Uso: python _igual_guacala.py [mp4]"""
import os, subprocess, sys, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__))); SR = 16000; A, B = 437.9, 445.4
def saca(r, a, b): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", r, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float)
v = saca("salida/respaldo/er_fia_voz_29dic.mp4", A, B); n = saca(sys.argv[1] if len(sys.argv) > 1 else "salida/er_fia_atrocidades_MASTER.mp4", A - .2, B + .2)
k = int(.4 * SR); m = min(len(v), len(n) - k); v = v[:m]; c = [float(np.dot(v, n[i:i + m]) / (np.linalg.norm(v) * np.linalg.norm(n[i:i + m]) + 1e-9)) for i in range(0, k)]
i = int(np.argmax(c)); d = 20 * np.log10(np.linalg.norm(n[i:i + m]) / np.linalg.norm(v)); ok = c[i] > .98 and abs(i / SR - .2) < .03 and abs(d) < .5
print(f"parecido {c[i]:.4f} · corrida {1000 * (i / SR - .2):+.1f} ms · volumen {d:+.2f} dB ·", "IGUAL" if ok else "DISTINTA: oirla antes de subir"); sys.exit(not ok)
