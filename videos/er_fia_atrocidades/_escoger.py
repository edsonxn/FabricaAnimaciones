# -*- coding: utf-8 -*-
"""Frases con dos tomas: mide el idioma oración por oración (como idioma_voz) y lo que se oye libre; aparta la peor a voz/cands_no/.
Se corre SIEMPRE dentro de nucleo/atlas3d/turno.py."""
import glob
import json
import os
import shutil

import librosa
from faster_whisper import WhisperModel

os.chdir(os.path.dirname(os.path.abspath(__file__)))
wm = WhisperModel("large-v3", device="cuda", compute_type="int8_float16")
os.makedirs("voz/cands_no", exist_ok=True)
out = {}
for p2 in sorted(glob.glob("voz/cands/*_s2.wav")):
    k = os.path.basename(p2)[:-7]
    res = {}
    for s in ("s1", "s2"):
        y, sr = librosa.load(f"voz/cands/{k}_{s}.wav", sr=16000)
        segs = list(wm.transcribe(y, language="es", beam_size=5)[0])
        ps = []
        for g in segs:
            z = y[int(max(0, g.start - .05) * sr):int((g.end + .05) * sr)]
            if len(z) < .9 * sr:
                continue
            _, i = wm.transcribe(z, beam_size=1)
            ps.append((round(dict(i.all_language_probs).get("es", 0), 2), g.text.strip()))
        lib, i = wm.transcribe(y, beam_size=5)
        lib = " ".join(g.text for g in lib)
        res[s] = dict(minp=min([q[0] for q in ps] or [0]), lp=round(sum(g.avg_logprob for g in segs) / max(1, len(segs)), 3),
                      partes=ps, libre=lib)
        print("##", k, s, res[s]["minp"], res[s]["lp"], ps, "\n   LIBRE", i.language, lib, flush=True)
    a, b = res["s1"], res["s2"]
    peor = "s1" if (min(b["minp"], .8), b["lp"]) > (min(a["minp"], .8), a["lp"]) else "s2"
    shutil.move(f"voz/cands/{k}_{peor}.wav", f"voz/cands_no/{k}_{peor}.wav")
    e = json.load(open("voz/eval.json", encoding="utf-8"))
    e.pop(f"{k}_{peor}.wav", None)
    json.dump(e, open("voz/eval.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("   -> fuera", peor, flush=True)
    out[k] = dict(fuera=peor, **res)
json.dump(out, open("voz/escoger.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
