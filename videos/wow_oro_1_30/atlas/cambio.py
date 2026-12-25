"""cambio.py viejo.mp4 nuevo.mp4 → segundos que cambiaron de verdad (cuadro a cuadro, 320x180)"""
import subprocess, sys, numpy as np
def lee(f): return np.frombuffer(subprocess.run([r"C:\ffmpeg\bin\ffmpeg.exe", "-v", "error", "-threads", "4", "-i", f, "-vf", "scale=320:180,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 180, 320).astype(np.int16)
a, b = lee(sys.argv[1]), lee(sys.argv[2]); n = min(len(a), len(b)); d = np.array([np.percentile(np.abs(a[i] - b[i]), 99.8) for i in range(n)]); m = d > 14; o = []; i = 0
while i < n:
    if m[i]:
        j = i
        while j + 1 < n and m[j + 1:j + 10].any(): j += 1
        o.append(f"{i / 30:.2f}-{(j + 1) / 30:.2f}"); i = j + 1
    else: i += 1
print(len(a), len(b), " · ".join(o) or "igual")
