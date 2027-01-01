# -*- coding: utf-8 -*-
"""Comprueba las oraciones marcadas por idioma_voz: cada una sola y con su vecina, con idioma libre y forzado a español (en turno)."""
import json, os, sys, difflib, re
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding="utf-8")
import numpy as np, librosa
from faster_whisper import WhisperModel
M = WhisperModel("large-v3", device="cuda", compute_type="int8_float16", local_files_only=True)
I = json.load(open("voz/idioma.json", encoding="utf-8"))
for k in sys.argv[1:]:
    w, _ = librosa.load(f"voz/final/{k}.wav", sr=16000)
    S = I[k] if isinstance(I[k], list) else next(v for v in I[k].values() if isinstance(v, list))
    for s in S:
        if s["p"] >= .8: continue
        for nom, a, b in (("sola", s["t0"] - .1, s["t1"] + .15), ("con aire", s["t0"] - 4, s["t1"] + 4)):
            x = w[int(max(0, a) * 16000):int(b * 16000)].astype("float32")
            for L in (None, "es", "en"):
                g, inf = M.transcribe(x, language=L, temperature=0, condition_on_previous_text=False, beam_size=5)
                g = list(g); lp = np.mean([q.avg_logprob for q in g]) if g else -9
                top = [(q, round(v, 2)) for q, v in (inf.all_language_probs or [])[:3]]
                print(k, nom, L or "libre", inf.language, round(float(lp), 2), top, "|", " ".join(q.text.strip() for q in g)[:170])
