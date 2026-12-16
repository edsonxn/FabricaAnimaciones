# -*- coding: utf-8 -*-
"""pega la voz (voz/final/<frase>.wav en su t0 del timeline) a un render de toma: python con_voz.py T1 → atlas/render/T1_voz.mp4"""
import json, os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
import tomas_def as TD
n = sys.argv[1]; a, b = TD.TOMAS[n]
TL = json.load(open(os.path.join(V, "timeline.json"), encoding="utf-8"))
ins, fil = [], []
for e in TL["escenas"]:
    for fr in e["frases"]:
        if fr["t1"] > a and fr["t0"] < b:
            k = len(fil)
            ins += ["-i", os.path.join(V, "voz", "final", fr["key"] + ".wav")]
            d = max(0, int((fr["t0"] - a) * 1000))
            fil.append(f"[{k + 1}:a]adelay={d}|{d}[a{k}]")
mix = "".join(f"[a{k}]" for k in range(len(fil))) + f"amix=inputs={len(fil)}:normalize=0[voz]"
src = os.path.join(AQUI, "render", n + ".mp4"); out = os.path.join(AQUI, "render", n + "_voz.mp4")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, *ins, "-filter_complex", ";".join(fil + [mix]), "-map", "0:v",
                "-map", "[voz]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
print(out)
