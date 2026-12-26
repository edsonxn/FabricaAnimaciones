# -*- coding: utf-8 -*-
"""Clips de un beat que nombra DOS cosas (R69): se unen dos tramos en medios/scene-NNN.mp4. Correr después de `bajar`."""
import os, subprocess, sys
sys.path[:0] = [os.path.join("..", "..", "nucleo"), "."]
import secuencia_yt as Y
C = {  # beat: [(ID, desde, segundos, (izq, arriba, der, abajo)), …]; el último tramo va con 1 s de sobra
 "scene-003": [("uKBq0XNUL5I", 205, 6.85, None), ("zj_ZN5hNJsw", 284, 6.2, None)],
 "scene-061": [("S32uIMXM46M", 8.4, 3.0, (.05, .11, 0, .20)), ("TfY4NqetG3s", 39.5, 8.1, None)],
}
for b, L in C.items():
    fs = []
    for k, (v, s, d, r) in enumerate(L):
        f = f"medios/_c{k}.mp4"; e = Y._bajar_tramo(v, s, d, dict(alto=1080), f, f"medios/_tmp_c{k}")
        if e: raise SystemExit(f"{b} {v}: {e}")
        if r:
            g = f"medios/_r{k}.mp4"; w, h = 1 - r[0] - r[2], 1 - r[1] - r[3]
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f, "-vf", f"crop=iw*{w}:ih*{h}:iw*{r[0]}:ih*{r[1]},scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,fps=30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", g], check=True); os.replace(g, f)
        fs.append(f)
    n = len(fs)
    subprocess.run(["ffmpeg", "-y", "-v", "error"] + sum([["-i", f] for f in fs], []) + ["-filter_complex", "".join(f"[{i}:v]setsar=1[v{i}];" for i in range(n)) + "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1[o]", "-map", "[o]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", f"medios/{b}.mp4"], check=True)
    [os.remove(f) for f in fs]; print(b, "compuesto")
