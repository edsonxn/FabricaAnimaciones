"""Transcribe la mezcla FINAL con Whisper y la coteja frase por frase con el guion (R04-10). Uso: dentro de turno.py. Escribe _oir.txt"""
import json, os, re, sys, unicodedata, difflib, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "../../nucleo")
import torch  # noqa: F401  (dlls de cuda)
from faster_whisper import WhisperModel
src = sys.argv[1] if len(sys.argv) > 1 else "audio/final.wav"
N = lambda s: re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()).split()
wm = WhisperModel("large-v3", device="cuda", compute_type="float16")
seg, _ = wm.transcribe(src, language="es", word_timestamps=True, vad_filter=False, condition_on_previous_text=False)
W = [(w.start, w.end, w.word.strip()) for s in seg for w in s.words]
tl = json.load(open("timeline.json", encoding="utf8")); L = tl if isinstance(tl, list) else next(v for v in tl.values() if isinstance(v, list))
R = []
for p in L:
    for f in p["frases"]:
        oy = " ".join(w for a, b, w in W if a >= f["t0"] - .35 and b <= f["t1"] + .5)
        R.append((difflib.SequenceMatcher(None, N(f["texto"]), N(oy)).ratio(), f["t0"], f["key"], f["texto"], oy))
R.sort()
with open("_oir.txt", "w", encoding="utf8") as o:
    o.write(f"{src}: {len(R)} frases, media {sum(r[0] for r in R) / len(R):.3f}\n")
    for r in R: o.write(f"{r[0]:.2f} {r[1]:.1f} {r[2]}\n   GUION {r[3]}\n   OYE   {r[4]}\n")
print("OIDO LISTO", len(R))
