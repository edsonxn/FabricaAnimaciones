# -*- coding: utf-8 -*-
"""Clips de varios trozos (tras _bajar_enteros.py y _voz_juego.py): cada beat = lista de (video, desde, hasta qué palabra del beat | fin, recorte)."""
import json, os, re, subprocess
C = r"X:\FabricaPesados\videos\er_fia_atrocidades\_cache"
B = json.load(open("beats.json", encoding="utf-8")); T = json.load(open("timeline.json", encoding="utf-8"))
W = [w for e in T["escenas"] for f in e["frases"] for w in f["words"]]
def en(b, frase):
    p = frase.split()
    for i, w in enumerate(W):
        if b["t0"] - .3 <= w["s"] <= b["t1"] and [x["w"] for x in W[i:i + len(p)]] == p: return w["s"] - b["t0"] - .1
    raise SystemExit("no encuentro " + frase)
M = {"un cuadrito rojo": [("07wmTGMUfFE", 6.0, "Lo único", 0), ("YctMvuLZ1e4", .3, "un cuadrito", 0), ("YctMvuLZ1e4", 3.05, None, 0, 2.35)],
     "Hubo quien jugó horas": [("YctMvuLZ1e4", 8.05, "sin saber", 0, 4.2), ("YctMvuLZ1e4", 21.2, None, 0)],
     "Y no, no se acumula": [("07wmTGMUfFE", 0, None, 0)],
     "Es un cinco, una sola vez": [("07wmTGMUfFE", 24.45, None, 0, 7.55)],
     "si quieres entrar en el Sueño": [("nReubH6aluA", 9, 7.1, 0), ("nReubH6aluA", 22.75, None, 0)],
     "Lo único que consigue decir": [("9L65TnnUPS4", 110, "Así que", .04), ("WGfS93gnrpY", 34.5, None, 0)],
     "D murió por una daga": [("9L65TnnUPS4", 43, "Fia murió", .04), ("WGfS93gnrpY", 53.5, None, 0)],
     "La primera vez que te abrazó": [("S4oRav4LUR0", 65.3, "La primera", .04), ("VUTabmk_AXY", 21, None, 0)]}
fu = json.load(open("fuentes.json", encoding="utf-8"))
for t, segs in M.items():
    b, = [x for x in B if t in x["texto"]]; n = b["t1"] - b["t0"] + .3; a = 0; inp = []; fc = ""; k = len(segs)
    for i, (v, d, h, r, *usa) in enumerate(segs):   # usa = segundos del original que se estiran a la duración del trozo
        z = n if h is None else (h if isinstance(h, (int, float)) else en(b, h)); L = z - a
        inp += ["-ss", f"{d}", "-t", f"{usa[0] if usa else L:.3f}", "-i", os.path.join(C, v + ".mp4")]
        k_ = L / usa[0] if usa else 1
        fc += f"[{i}:v]setpts={k_:.4f}*PTS,crop=iw*{1-2*r}:ih*{1-2*r},scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,setsar=1,trim=0:{L:.3f}[v{i}];[{i}:a]aresample=48000,apad,atrim=0:{L:.3f},aformat=channel_layouts=stereo,afade=t=in:d=0.08[a{i}];"
        print(b["id"], v, d, round(L, 2)); a = z
    fc += "".join(f"[v{i}][a{i}]" for i in range(k)) + f"concat=n={k}:v=1:a=1[v][a]"
    r = subprocess.run(["ffmpeg", "-y", "-v", "error"] + inp + ["-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", f"{n:.3f}"] +
        "-c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -threads 4 -c:a aac -b:a 160k -ar 48000 -ac 2".split() + [f"medios/{b['id']}.mp4"], capture_output=True, text=True)
    assert not r.returncode, r.stderr[-500:]
    fu[b["id"]] = dict(video=segs[0][0], desde=segs[0][1], url=f"https://youtu.be/{segs[0][0]}?t={int(segs[0][1])}", fijo=True, nota="montado por _montados.py: " + " + ".join(f"{s[0]} {s[1]}" for s in segs))
json.dump(fu, open("fuentes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
