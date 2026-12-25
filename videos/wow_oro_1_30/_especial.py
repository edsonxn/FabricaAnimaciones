# -*- coding: utf-8 -*-
"""Cortes a mano que _bajar_lote no sabe hacer. Correr DESPUÉS de `--cortar --todo` y ANTES de _rellena/_franjas/_aclara.
scene-107 (campamento de Dun Morogh, MYGMlzBQL6g): se quita el mapa con flecha roja y el rótulo «TO TYPE - /SIT» del otro youtuber (§R71)."""
import glob, os, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
r = glob.glob("medios_crudos/MYGMlzBQL6g_*_3.1.mp4")[0]; L = 8.4; TR = [(.05, 3.5), (7.68, 11.12)]
k = L / sum(b - a for a, b in TR)                      # 6.9 s limpios estirados a lo que dura el plano
f = ";".join(f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{k:.4f}[v{i}]" for i, (a, b) in enumerate(TR)) + ";[v0][v1]concat=n=2:v=1,scale=1920:1080:flags=lanczos,fps=30[v]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", r, "-filter_complex", f, "-map", "[v]", "-an", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", "medios/scene-107.mp4"], check=True)
print("scene-107 listo")
