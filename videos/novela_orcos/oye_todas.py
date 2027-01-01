"""Transcribe las tomas de voz_todas.py línea por línea y las compara con el libreto → audio/eleven/oido_todas.json (procesador)"""
import json, glob, re, unicodedata, difflib, os, sys; import soundfile as sf, numpy as np, scipy.signal as S; from faster_whisper import WhisperModel; from voz_todas import D
def n(t): t = re.sub(r"\[.*?\]", "", t).lower(); t = unicodedata.normalize("NFD", t); return " ".join(re.sub(r"[^a-z0-9 ]", " ", "".join(c for c in t if not unicodedata.combining(c))).split())
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4); F = "audio/eleven/oido_todas.json"; R = json.load(open(F, encoding="utf-8")) if os.path.exists(F) else {}
for f in sorted(x for e in D for x in glob.glob(f"audio/eleven/e{e}_[0-9]*.mp3")):
    b = os.path.basename(f)[1:-4]; e, s = b.split("_")
    if b in R or not os.path.exists(f[:-4] + ".json"): continue
    a, sr = sf.read(f); a = a if a.ndim == 1 else a.mean(1); a = S.resample_poly(a, 160, 441).astype(np.float32); R[b] = []
    for g in json.load(open(f[:-4] + ".json"))["voice_segments"]:
        p, v, t = D[e][g["dialogue_input_index"]]; i, j = g["start_time_seconds"], g["end_time_seconds"]; L, _ = m.transcribe(np.concatenate([np.zeros(4800, np.float32), a[int(i * 16000):int(j * 16000)], np.zeros(8000, np.float32)]), language="es", word_timestamps=True); W = [w for x in L for w in x.words]; o = "".join(w.word for w in W).strip(); k = difflib.SequenceMatcher(None, n(t), n(o)).ratio()
        R[b].append([p, v, round(i, 2), round(j, 2), round(W[0].start - .3 + i, 2) if W else None, round(W[-1].end - .3 + i, 2) if W else None, round(k, 2), o]); k < .9 and print(b, p, v, round(k, 2), n(t), "→", o, flush=True)
    json.dump(R, open(F, "w", encoding="utf-8"), ensure_ascii=False)
print("listo", len(R))
