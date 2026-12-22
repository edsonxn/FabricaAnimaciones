# Transcribe el audio de las 3 grabaciones (¿hay voz?). Correr SOLO dentro de turno.py.
import json, os, sys
from faster_whisper import WhisperModel
D = os.path.dirname(os.path.abspath(__file__))
wm = WhisperModel("large-v3", device="cuda", compute_type="float16")
for k in ("A", "B", "C"):
    segs, info = wm.transcribe(os.path.join(D, "audio", k + ".wav"), language="es", vad_filter=True, beam_size=5)
    out = [{"t0": round(s.start, 1), "t1": round(s.end, 1), "txt": s.text.strip(), "nsp": round(s.no_speech_prob, 2)} for s in segs]
    json.dump(out, open(os.path.join(D, "audio", k + "_whisper.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(k, len(out), flush=True)
