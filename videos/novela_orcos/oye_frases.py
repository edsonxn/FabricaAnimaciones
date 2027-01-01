# -*- coding: utf-8 -*-
"""Cada frase sola, recortada de la mezcla FINAL. Dentro de turno.py."""
import json, sys, soundfile as sf, numpy as np
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
m = WhisperModel("large-v3", device="cuda", compute_type="int8_float16"); N = [936, 639, 990, 855, 990, 840, 639, 1278, 807, 849, 639, 1212]; W = json.load(open("tiempos_voz.json", encoding="utf-8"))
A = {}
for l, f in (("es", "audio/mezcla_MASTER.wav"), ("en", "audio/en/mezcla_MASTER.wav")):
    x, r = sf.read(f, dtype="float32"); A[l] = resample_poly(x.mean(1), 1, 3).astype("float32")
for n in range(1, 13):
    for a, d, t in W[str(n)]:
        T = sum(N[:n - 1]) / 30 + a; o = []
        for l in ("es", "en"):
            c = A[l][int(max(0, T - .25) * 16000):int((T + d + .35) * 16000)]; c = np.pad(c, 8000); s, _ = m.transcribe(c, language=l, condition_on_previous_text=False, beam_size=5); o.append(" ".join(y.text.strip() for y in s))
        print(f"{n} {T:6.1f} | {t} | {o[0]} | {o[1]}", flush=True)
