# -*- coding: utf-8 -*-
"""Monta con SU AUDIO los beats donde la voz manda escuchar a Gideon (scene-001/002 = intro_0, scene-124 = p1b_2).
Los crudos de _bodega.py vienen SIN audio: aquí se usa bodega/_voz/<id>.m4a (audio del video entero, yt-dlp -f ba).
  python _voz_juego.py   · tras `colocar` · luego medir en dB. ambiente_por = .9 en guion.py para esos beats.
SRC: beat -> (id, segundo del original en que EMPIEZA la línea, segundo en que acaba, segundo del timeline en que debe empezar)"""
import json, glob, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
SRC = {"scene-001": ("QiBbpaIssO0", 816.5, 822.1, 6.95), "scene-002": ("QiBbpaIssO0", 816.5, 822.1, 6.95),
       "scene-124": ("0P6s22aqOnc", 49.45, 56.0, 928.4)}      # «But perhaps it would be safer to destroy it. Miquella is the one thing that remains a mystery to me...»
RECORTE = {"0P6s22aqOnc": "crop=iw*.935:ih:iw*.0325:0,"}      # barras negras a los lados
NIVEL = "highpass=f=80,acompressor=threshold=-26dB:ratio=3:attack=8:release=160:makeup=5dB,alimiter=limit=0.8:level=0"
ENC = "-c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -threads 4 -c:a aac -b:a 192k -ar 48000 -ac 2".split()
B = {b["id"]: b for b in json.load(open("beats.json", encoding="utf-8"))}


def crudo(v, ini, n):
    for q in glob.glob(f"bodega/_crudo/{v}@*.mp4"):
        i, f = (float(x) for x in os.path.basename(q)[:-4].rsplit("@", 1)[1].split("-"))
        if i <= ini and f >= ini + n: return q, i
    raise SystemExit(f"sin crudo de {v} para {ini:.1f}-{ini + n:.1f}")


for s, (v, a, z, t) in SRC.items():
    if a is None or (len(sys.argv) > 1 and s not in sys.argv[1:]): print(s, "sin segundos o no pedido"); continue
    b = B[s]; n = b["t1"] - b["t0"] + .4; ini = a - (t - b["t0"])
    r0 = t - b["t0"]; r1 = r0 + z - a       # dónde cae la línea dentro del beat; fuera de ahí, mudo (que no hable debajo del narrador)
    p, i0 = crudo(v, ini, n)
    af = f"{NIVEL},volume='if(between(t,{r0 - .12:.2f},{r1 + .18:.2f}),1,0)':eval=frame,aresample=48000:async=1:first_pts=0,apad,atrim=0:{n:.3f}"
    c = ["ffmpeg", "-y", "-v", "error", "-ss", f"{ini - i0:.3f}", "-t", f"{n:.3f}", "-i", p, "-ss", f"{ini:.3f}", "-t", f"{n:.3f}", "-i", f"bodega/_voz/{v}.m4a",
         "-map", "0:v", "-map", "1:a", "-vf", RECORTE.get(v, "") + "scale=1920:1080,fps=30,setsar=1", "-af", af, "-t", f"{n:.3f}", *ENC, f"medios/{s}.mp4"]
    r = subprocess.run(c, capture_output=True, text=True); assert not r.returncode, r.stderr[-500:]
    F = json.load(open("fuentes.json", encoding="utf-8")); F[s] = dict(F.get(s, {}), video=v, desde=round(ini, 1), fijo=True, nota="montado por _voz_juego.py")
    json.dump(F, open("fuentes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(s, "ok", round(ini, 2), round(r0, 2), round(r1, 2))
