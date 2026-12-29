# -*- coding: utf-8 -*-
"""scene-128 = el periódico (OMMXZEH6cJ0@846, 4.9 s) + la ventana del cuarto vista desde dentro (@828.35, 1.1 s en lento). Correr UNA vez con medios/_p128a.mp4 y el clip @828 recién bajado."""
import subprocess, os
f = ("[0:v]trim=0:4.9,setpts=PTS-STARTPTS,fps=30[a];[1:v]trim=0.35:1.45,setpts=(PTS-STARTPTS)*2.55,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,"
     "eq=gamma=1.45:contrast=1.04[b];[a][b]concat=n=2:v=1[v]")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "medios/_p128a.mp4", "-i", "medios/scene-128.mp4", "-filter_complex", f, "-map", "[v]", "-an", "-c:v", "libx264",
                "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "medios/_n128.mp4"], check=True)
os.replace("medios/_n128.mp4", "medios/scene-128.mp4"); os.remove("medios/_p128a.mp4")
