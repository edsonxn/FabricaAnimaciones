# -*- coding: utf-8 -*-
"""Oye tramos sueltos del MASTER (sin arrastrar contexto) para descartar inventos del transcriptor. uso: oye_tramo.py a-b a-b …"""
import os, sys, librosa, subprocess, numpy as np
from faster_whisper import WhisperModel
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "salida", "jch_calle_presidencia_MASTER.mp4"); m = WhisperModel("large-v3", device="cuda", compute_type="int8_float16")
for r in sys.argv[1:]:
    a, b = map(float, r.split("-")); x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", M, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout, np.float32)
    print(r, "·", " ".join(s.text.strip() for s in m.transcribe(x, language="es", beam_size=5, condition_on_previous_text=False)[0]))
