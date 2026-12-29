# -*- coding: utf-8 -*-
"""Tras _bajar_enteros.py: (1) scene-001 = abrazo limpio (VUTabmk 18) hasta justo antes de la frase + ocOp0Qd desde 58,5 (el original
lleva el rótulo «FF >>» en 56-58); (2) en 001 y 128 el audio del clip solo suena en la frase de Fia (fuera de ahí, mudo) para que no
hable debajo del narrador. Tiempos: _voz_juego.json. Repetible."""
import json, os, subprocess, sys
C = r"X:\FabricaPesados\videos\er_fia_atrocidades\_cache"
J = json.load(open("_voz_juego.json")); B = {b["id"]: b for b in json.load(open("beats.json", encoding="utf-8"))}
SRC = {"scene-001": (58.6, "ocOp0QdSeos"), "scene-128": (539.5, "ocOp0QdSeos")}
ENC = "-c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -threads 4 -c:a aac -b:a 192k -ar 48000 -ac 2".split()
SC = "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,setsar=1"
# 29-dic (Edson: «dices que escuche y hay silencio»): sin aresample el mp4 llevaba un HUECO de 6,1 s en los tiempos del audio;
# `ambiente` lo pasa a wav, el hueco se pierde y la frase caia en 0-3 s, debajo del narrador. NIVEL = la frase pareja y al frente.
NIVEL = "highpass=f=80,volume=16dB,acompressor=threshold=-26dB:ratio=3:attack=8:release=160:makeup=5dB,alimiter=limit=0.8:level=0"
def run(a):
    r = subprocess.run(["ffmpeg", "-y", "-v", "error"] + a, capture_output=True, text=True)
    assert not r.returncode, r.stderr[-600:]
for s, (ini, v) in SRC.items():
    if len(sys.argv) > 1 and s not in sys.argv[1:]: continue
    a, z = J[s]; n = round(B[s]["t1"] - B[s]["t0"] + .3, 3); f = os.path.join(C, v + ".mp4"); out = f"medios/{s}.mp4"
    af = f"volume='if(between(t,{a-.12:.2f},{z+.18:.2f}),1,0)':eval=frame,afade=t=in:st={a-.12:.2f}:d=0.1,afade=t=out:st={z+.03:.2f}:d=0.15"
    if s == "scene-001":
        k = a - .10                               # corte del plano: 0,1 s antes de la frase
        run(["-ss", "18", "-t", f"{k:.3f}", "-i", os.path.join(C, "VUTabmk_AXY.mp4"), "-ss", f"{ini-.10:.3f}", "-t", f"{n-k:.3f}", "-i", f,
             "-filter_complex", f"[0:v]{SC}[a];[1:v]{SC}[b];[a][b]concat=n=2:v=1[v];[1:a]{NIVEL},adelay={int(k*1000)}:all=1,aresample=48000:async=1:first_pts=0,apad,atrim=0:{n},{af}[u]",
             "-map", "[v]", "-map", "[u]", "-t", str(n)] + ENC + [out])
    else:
        run(["-ss", f"{ini-a:.3f}", "-t", str(n), "-i", f, "-vf", SC, "-af", af] + ENC + [out])
    fu = json.load(open("fuentes.json", encoding="utf-8")); fu.setdefault(s, {}).update(video=v, fijo=True, nota="montado por _voz_juego.py")
    json.dump(fu, open("fuentes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(s, "ok", a, z, n)
