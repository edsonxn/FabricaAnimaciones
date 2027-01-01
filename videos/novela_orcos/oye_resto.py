# -*- coding: utf-8 -*-
"""Qué se entiende en cada muestra de voz_resto.py, y su tono medio. python oye_resto.py <rol…> → audio/diseno/oido_<rol>.json"""
import sys, json, re, subprocess, difflib, unicodedata; ROL = sys.argv[1:]; sys.argv = sys.argv[:1]
import os; import numpy as np; import voz_resto as R; os.chdir(os.path.dirname(os.path.abspath(__file__)))
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4)
N = lambda s: re.findall(r"[a-zñ]+", "".join(c for c in unicodedata.normalize("NFD", re.sub(r"\[[^\]]*\]", "", s).lower()) if unicodedata.category(c) != "Mn"))
def tono(f):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32); H = []
    for i in range(0, len(x) - 1024, 800):
        y = x[i:i + 1024] * np.hanning(1024)
        if np.sqrt((y ** 2).mean()) < .02: continue
        a = np.correlate(y, y, "full")[1023:]; k = 40 + a[40:260].argmax()
        if a[k] > .45 * a[0]: H.append(16000 / k)
    return round(float(np.median(H))) if H else 0
for k in ROL:
    q = N(" ".join(R.V[k][1])); O = {}
    for i in (1, 2, 3):
        f = f"audio/diseno/{k}_{i}.mp3"; s, _ = m.transcribe(f, language="es", word_timestamps=True, vad_filter=False); W = [(w.word.strip(), round(w.start, 2), round(w.end, 2), round(w.probability, 2)) for x in s for w in x.words]
        o = N(" ".join(w[0] for w in W)); falta = [q[a:b] + ["→"] + o[c:d] for t, a, b, c, d in difflib.SequenceMatcher(None, q, o, False).get_opcodes() if t != "equal"]
        O[i] = dict(w=W, hz=tono(f)); print(k, i, "Hz", O[i]["hz"], "cambios:", " | ".join(" ".join(x) for x in falta) or "ninguno", flush=True)
    json.dump(O, open(f"audio/diseno/oido_{k}.json", "w", encoding="utf-8"), ensure_ascii=False)
