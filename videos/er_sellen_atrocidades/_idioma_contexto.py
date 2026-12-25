# -*- coding: utf-8 -*-
"""§R21 con contexto (molde: la 2.ª pasada del Zampaheces, 18-dic): idioma de la FRASE ENTERA (no del tramo de 1-3 s) y
transcripción forzada en español, beam 5, de cada voz/final/<key>.wav → voz/idioma_contexto.json. Va dentro de turno.py.
    python _idioma_contexto.py [key1,key2…]"""
import glob
import json
import os
import sys

from faster_whisper import WhisperModel

os.chdir(os.path.dirname(os.path.abspath(__file__)))
solo = set(sys.argv[1].split(",")) if len(sys.argv) > 1 else set()
wm = WhisperModel("large-v3", device="cuda", compute_type="float16")
out = {}
for p in sorted(glob.glob("voz/final/*.wav")):
    k = os.path.splitext(os.path.basename(p))[0]
    if k.startswith("_") or (solo and k not in solo):
        continue
    seg, info = wm.transcribe(p, beam_size=5)
    list(seg)
    seg_es, _ = wm.transcribe(p, beam_size=5, language="es")
    out[k] = dict(idioma=info.language, p=round(info.language_probability, 3),
                  p_es=round(dict(info.all_language_probs or []).get("es", 0.0), 3),
                  es=" ".join(s.text.strip() for s in seg_es))
    print(k, out[k]["idioma"], out[k]["p"], out[k]["p_es"], out[k]["es"][:90], flush=True)
json.dump(out, open("voz/idioma_contexto.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
bajas = {k: v for k, v in out.items() if v["p_es"] < 0.85}
print(f"{len(out)} frases; p(es) < 0,85 en la frase entera: {sorted(bajas) or 'ninguna'}")
