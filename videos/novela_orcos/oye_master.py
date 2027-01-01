# -*- coding: utf-8 -*-
"""Whisper sobre la mezcla FINAL, español e inglés → audio/oido_master.json. Dentro de turno.py."""
import json
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cuda", compute_type="int8_float16"); R = {}
for l, f in (("es", "audio/mezcla_MASTER.wav"), ("en", "audio/en/mezcla_MASTER.wav")):
    s, _ = m.transcribe(f, language=l, vad_filter=True, vad_parameters=dict(min_silence_duration_ms=250, threshold=.35), condition_on_previous_text=False, beam_size=5)
    R[l] = [[round(x.start, 2), round(x.end, 2), x.text.strip(), round(x.avg_logprob, 2)] for x in s]
json.dump(R, open("audio/oido_master.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0); print("FIN")
