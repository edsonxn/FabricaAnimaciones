# -*- coding: utf-8 -*-
"""Whisper sobre cada frase del doblaje contra textos_es.json (dentro de turno.py)."""
import difflib, json, os, re, sys, unicodedata
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
from faster_whisper import WhisperModel
T = json.load(open("textos_es.json", encoding="utf-8"))
m = WhisperModel("large-v3", device="cuda", compute_type="int8_float16")
def n(s):
    s = unicodedata.normalize("NFD", re.sub(r"\[.*?\]", "", s).lower())
    return re.sub(r"[^a-z0-9 ]", "", "".join(c for c in s if unicodedata.category(c) != "Mn")).split()
for k, t in T.items():
    if sys.argv[1:] and k not in sys.argv[1:]: continue
    s, _ = m.transcribe(f"voz/final/{k}.wav", language="es", beam_size=5)
    o = " ".join(x.text for x in s)
    r = difflib.SequenceMatcher(None, n(t), n(o)).ratio()
    if r < 0.97 or sys.argv[1:]: print(f"{k} {r:.2f}\n   G {t}\n   O {o}", flush=True)
print("OIDO", len(T))
