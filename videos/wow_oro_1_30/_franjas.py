# -*- coding: utf-8 -*-
"""busca franjas negras fijas en medios/*.mp4 y (con --arregla; scene-0NN … = solo esos, sin nada tarda 2 min) recorta y amplía a 1920x1080 conservando 16:9."""
import cv2, glob, numpy as np, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def caja(f):
    c = cv2.VideoCapture(f); n = int(c.get(7)); M = None
    for i in np.linspace(3, max(4, n - 5), 9).astype(int):
        c.set(1, int(i)); ok, im = c.read()
        if ok: M = im.max(2).astype(int) if M is None else np.maximum(M, im.max(2))
    h, w = M.shape; col = np.percentile(M, 98, 0) > 28; fil = np.percentile(M, 98, 1) > 28
    x = np.where(col)[0]; y = np.where(fil)[0]
    return f, w, h, x[0], x[-1] + 1, y[0], y[-1] + 1
with ThreadPoolExecutor(6) as ex: R = list(ex.map(caja, [f"medios/{a}.mp4" for a in sys.argv[1:] if a.startswith("scene")] or sorted(glob.glob("medios/scene-*.mp4"))))
for f, w, h, x0, x1, y0, y1 in R:
    if x0 > 6 or w - x1 > 6 or y0 > 6 or h - y1 > 6:
        W, H = x1 - x0 - 8, y1 - y0 - 8; k = min(W / 16, H / 9); cw, ch = int(k * 16) // 2 * 2, int(k * 9) // 2 * 2
        cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
        print(os.path.basename(f), (w, h), "imagen", (int(x0), int(x1), int(y0), int(y1)), "zoom", round(w / cw, 2))
        if "--arregla" in sys.argv:
            t = f + ".tmp.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-threads", "4", "-i", f, "-vf", f"crop={cw}:{ch}:{cx - cw // 2}:{cy - ch // 2},scale=1920:1080:flags=lanczos",
                            "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-c:a", "copy", t], check=True); os.replace(t, f)
print(len(R), "clips")
