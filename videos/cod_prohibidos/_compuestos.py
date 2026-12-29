# -*- coding: utf-8 -*-
"""Clips de un beat que nombra DOS cosas (R69): se unen dos tramos en medios/scene-NNN.mp4. Correr después de `bajar`."""
import os, subprocess, sys
sys.path[:0] = [os.path.join("..", "..", "nucleo"), "."]
import secuencia_yt as Y
import json
_b3 = next(x for x in json.load(open("beats.json", encoding="utf-8")) if x["id"] == "scene-003")
_w = [w for e in json.load(open("timeline.json", encoding="utf-8"))["escenas"] if e["id"] == "intro_b" for f in e["frases"] for w in f["words"]]
_i = next(i for i, w in enumerate(_w) if w["w"].lower().startswith("debajo"))
_c = round(float(_w[_i - 1]["s"]) - _b3["t0"] - .12, 2)   # donde la voz pasa de la torre a la puerta de Shadows
C = {  # beat: [(ID, desde, segundos, (izq, arriba, der, abajo)), …]; el último tramo va con 1 s de sobra
 "scene-003": [("k-njFRK56K4", 692, _c, (0, .06, .16, .1)), ("FYF03XFb0YE", 478, _b3["t1"] - _b3["t0"] - _c + 1, None)],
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
