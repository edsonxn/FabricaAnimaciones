# -*- coding: utf-8 -*-
"""Whisper sobre la frase de Raúl: la toma vieja contra la mezcla nueva (¿la escribe «guácala»?). Dentro de turno.py."""
import soundfile as sf
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cuda", compute_type="int8_float16")
x, sr = sf.read("audio/final.wav", always_2d=True)
sf.write("voz/_guacala/mezcla.wav", x[int(437.9 * sr):int(445.4 * sr)], sr)
v, sv = sf.read("voz/_guacala/p4b_6_vieja.wav")
sf.write("voz/_guacala/vieja_corta.wav", v[:int(6.9 * sv)], sv)
for f in ("vieja_corta", "a2", "mezcla"):
    s, _ = m.transcribe(f"voz/_guacala/{f}.wav", language="es", beam_size=5)
    print(f"{f}: {' '.join(q.text.strip() for q in s)}", flush=True)
