# -*- coding: utf-8 -*-
"""¿Qué pisa «Una sola noche de paga»? Mismo tramo (83.9-91.4 s) mezclado de varias formas y oído con Whisper."""
import json, os, re, subprocess, sys, numpy as np, soundfile as sf
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")); V = os.path.join(R, "videos", "jch_feria_2027"); C = os.path.join(V, "codigo")
from faster_whisper import WhisperModel
wm = WhisperModel("large-v3", device="cpu", compute_type="int8"); sj = os.path.join(C, "sfx.json"); orig = open(sj, encoding="utf-8").read(); L = json.loads(orig)
cerca = lambda f: 85.9 < f["t"] < 87
def oye(n, wav):
    a, sr = sf.read(wav, dtype="float32"); a = a if a.ndim > 1 else a[:, None]; q = os.path.join(V, "audio", "_p.wav"); sf.write(q, a[int(83.9 * sr):int(91.4 * sr)], sr)
    s, _ = wm.transcribe(q, language="es", beam_size=5); print(f"{n:26s} {' '.join(x.text for x in s).strip()}", flush=True); os.remove(q)
def mezcla(LL, mus=("-15", "-21")):
    open(sj, "w", encoding="utf-8").write(json.dumps(LL, ensure_ascii=False, indent=0)); subprocess.run([sys.executable, os.path.join(R, "nucleo", "face3d", "mezcla.py"), "jch_feria_2027", "--mus", *mus], check=True, capture_output=True); return os.path.join(V, "audio", "mezcla.wav")
try:
    oye("voz sola", os.path.join(V, "audio", "voz_reel.wav")); oye("actual", mezcla(L)); oye("sin musica", mezcla(L, ("-80", "-80")))
    for n in ("campana", "publico", "pop1"): oye("sin " + n, mezcla([f for f in L if not (cerca(f) and f["n"] == n)]))
    oye("sin los tres", mezcla([f for f in L if not cerca(f)])); oye("musica -25", mezcla(L, ("-15", "-25")))
finally:
    open(sj, "w", encoding="utf-8").write(orig)
