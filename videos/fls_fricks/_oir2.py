# -*- coding: utf-8 -*-
"""Segunda escucha: trozos dudosos de la mezcla final, sueltos y con beam 5, sin arrastrar el texto anterior."""
import os
import subprocess

os.chdir(os.path.dirname(os.path.abspath(__file__)))
from faster_whisper import WhisperModel

T = [(80.5, 90), (169, 178), (350, 359.5), (374, 384), (408.5, 415), (438.5, 447.5), (468, 478), (492, 502.8)]
m = WhisperModel("large-v3", device="cuda", compute_type="int8_float16")
for a, b in T:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", "audio/final.wav", "-ac", "1", "-ar", "16000", "audio/_o2.wav"], check=True)
    s, _ = m.transcribe("audio/_o2.wav", language="en", beam_size=5, condition_on_previous_text=False)
    print(f"{a:6.1f}  " + " ".join(f"{x.text.strip()} [{x.avg_logprob:.2f}]" for x in s), flush=True)
os.remove("audio/_o2.wav")
