# -*- coding: utf-8 -*-
"""Comprueba los avisos de idioma_voz: p(es) de la frase ENTERA y transcripción LIBRE (sin forzar idioma) del trozo y de la frase."""
import json
import librosa
from faster_whisper import WhisperModel
wm = WhisperModel("large-v3", device="cuda", compute_type="int8_float16")
D = json.load(open("voz/idioma.json", encoding="utf-8")); R = {}
for k, ps in D.items():
    malas = [p for p in ps if p["p"] < .80]
    if not malas: continue
    y, sr = librosa.load(f"voz/final/{k}.wav", sr=16000)
    s, i = wm.transcribe(y, language=None, beam_size=5); libre = " ".join(x.text.strip() for x in s)
    R[k] = {"p_frase": round(dict(i.all_language_probs)["es"], 3), "idioma": i.language, "libre": libre, "trozos": []}
    for p in malas:
        a, b = max(0, p["t0"] - 1.2), p["t1"] + 1.2     # el trozo con 1,2 s de contexto a cada lado
        s, i2 = wm.transcribe(y[int(a * sr):int(b * sr)], language=None, beam_size=5)
        R[k]["trozos"].append({"p_solo": p["p"], "p_contexto": round(dict(i2.all_language_probs)["es"], 3), "idioma": i2.language, "libre": " ".join(x.text.strip() for x in s)})
json.dump(R, open("voz/idioma_contexto.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in R.items(): print(k, v["p_frase"], v["idioma"], v["libre"][:160], "\n    ", v["trozos"])
