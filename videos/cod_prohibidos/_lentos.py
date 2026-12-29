# -*- coding: utf-8 -*-
"""Clips cuyo momento bueno dura un suspiro (correr UNA vez tras `bajar 57,62 --rehacer`): 57 = las piernas colgadas en péndulo lento; 62 = la frase en la pared."""
import subprocess, os
F = "-c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p"
MI = "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"
def r(c): subprocess.run("ffmpeg -y -v error " + c, shell=True, check=True)
r(f'-i medios/scene-057.mp4 -filter_complex "[0:v]split=2[a][b];[a]trim=0:3.6,setpts=PTS-STARTPTS[x];[b]trim=3.8:4.38,setpts=(PTS-STARTPTS)*3.6,{MI},split=3[p][q0][s];[q0]reverse[q];[x]fps=30,setsar=1[x1];[p]setsar=1[p1];[q]setsar=1[q1];[s]setsar=1[s1];[x1][p1][q1][s1]concat=n=4:v=1[o]" -map "[o]" -an {F} medios/_l57.mp4')
r(f'-t 4.1 -i medios/scene-062.mp4 -vf "setpts=PTS*2.05,{MI}" -an {F} medios/_l62.mp4')
os.replace("medios/_l57.mp4", "medios/scene-057.mp4"); os.replace("medios/_l62.mp4", "medios/scene-062.mp4")
