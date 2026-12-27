# -*- coding: utf-8 -*-
"""Transcribe el audio del MASTER (voz + música + efectos) y lo compara palabra por palabra con beats.json, por escena."""
import difflib, json, os, re, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "salida/fls_fricks_MASTER.mp4", "-vn", "-ac", "1", "-ar", "16000", "audio/_oir.wav"], check=True)
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cuda", compute_type="int8_float16")
segs, _ = m.transcribe("audio/_oir.wav", language="en", beam_size=1, word_timestamps=True)
W = [(w.word, w.start) for s in segs for w in s.words]
n = lambda t: re.findall(r"[a-z0-9']+", t.lower().replace("’", "'"))
A = [(p, b["id"], b["t0"]) for b in json.load(open("beats.json", encoding="utf-8")) for p in n(b["texto"])]
B = [(p, t) for w, t in W for p in n(w)]
s = difflib.SequenceMatcher(None, [a[0] for a in A], [b[0] for b in B], autojunk=False)
print(f"coincidencia {s.ratio():.3f} · guion {len(A)} palabras · oídas {len(B)}")
for op, i1, i2, j1, j2 in s.get_opcodes():
    if op != "equal":
        r = A[min(i1, len(A) - 1)]
        print(f"{r[1]} {B[min(j1, len(B) - 1)][1]:7.1f}s  guion «{' '.join(a[0] for a in A[i1:i2])}»  oído «{' '.join(b[0] for b in B[j1:j2])}»")
os.remove("audio/_oir.wav")
