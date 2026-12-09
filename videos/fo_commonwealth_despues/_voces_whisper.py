# -*- coding: utf-8 -*-
"""Ubica con Whisper (palabras) las frases de Nick, DiMA y Codsworth en sfx/_src/*.wav para la pausa «la misma voz» (9-dic)."""
import json
from faster_whisper import WhisperModel
wm = WhisperModel("large-v3", device="cuda", compute_type="float16")
out = {}
for n in ("vnick", "vdima", "vcods"):
    segs, _ = wm.transcribe(f"sfx/_src/{n}.mp4", language="en", word_timestamps=True)
    out[n] = [dict(w=w.word, t0=round(w.start, 2), t1=round(w.end, 2)) for s in segs for w in s.words]
    print(n, out[n])
json.dump(out, open("sfx/_src/_whisper_v.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
