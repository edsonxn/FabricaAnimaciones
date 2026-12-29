# -*- coding: utf-8 -*-
"""Segunda oreja (large-v3 y medium con beam alto) para las frases dudosas: python _oye.py clave ... (dentro de turno.py)"""
import sys
from faster_whisper import WhisperModel
import glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for n in ("large-v3", "medium"):
    try:
        m = WhisperModel(n, device="cuda", compute_type="int8_float16", local_files_only=True)
    except Exception as x:
        print(n, "no está:", str(x)[:80]); continue
    for k in sys.argv[1:]:
        for f in sorted(glob.glob(f"voz/cands/{k}_s*.wav")):
            s, _ = m.transcribe(f, language="es", beam_size=8, word_timestamps=True, condition_on_previous_text=False)
            print(n, f[10:], "|", " ".join(f"{w.word.strip()}({w.probability:.2f})" if w.probability < .7 else w.word.strip() for x in s for w in x.words), flush=True)
    del m
