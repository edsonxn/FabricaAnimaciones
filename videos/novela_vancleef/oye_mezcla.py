# -*- coding: utf-8 -*-
"""python oye_mezcla.py [escenas] (dentro de turno.py): oye cada línea en audio/mezcla.wav, ya con música y efectos, y avisa las que no se entienden. §R04 (10)."""
import difflib, json, os, re, sys, unicodedata
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE"); A = os.path.dirname(os.path.abspath(__file__)); os.chdir(A); sys.path.insert(0, A)
import librosa
from faster_whisper import WhisperModel
import post; from libreto import E
NU = {"1": "uno", "2": "dos", "3": "tres", "6": "seis", "30": "treinta", "40": "cuarenta", "41": "cuarenta y uno", "60": "sesenta", "95": "noventa y cinco", "96": "noventa y seis", "97": "noventa y siete", "98": "noventa y ocho", "99": "noventa y nueve", "100": "cien"}
def nor(s): return "".join(NU.get(p, p) for p in re.sub(r"[^a-z0-9 ]", " ", unicodedata.normalize("NFD", re.sub(r"\[.*?\]", "", s).lower()).encode("ascii", "ignore").decode()).split()).replace(" ", "")
y, _ = librosa.load("audio/mezcla.wav", sr=16000); m = WhisperModel("large-v3", device="cuda", compute_type="int8_float16"); mal = n = 0
for e in sys.argv[1:] or E:
    for l in E[e]["lineas"]:
        i, j = post.T[l[0]] - .15, post.fin(l[0]) + .15; t = " ".join(s.text.strip() for s in m.transcribe(y[int(i * 16000):int(j * 16000)], language="es", beam_size=5, condition_on_previous_text=False)[0]); r = difflib.SequenceMatcher(None, nor(l[2]), nor(t)).ratio(); n += 1
        if r < .9: mal += 1; print(f"{e} {l[0]} {r:.2f} «{t}» · va: {l[2]}", flush=True)
print(f"{n} líneas oídas, por revisar: {mal}")
