# Oye solo un tramo del MASTER ya mezclado: python oye_tramo.py t0 t1 [...]
import os, subprocess, sys
from faster_whisper import WhisperModel
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); m = WhisperModel("large-v3", device="cpu", compute_type="int8"); a = list(map(float, sys.argv[1:]))
for t0, t1 in zip(a[::2], a[1::2]):
    w = os.path.join(V, "audio", "_tramo.wav"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t0), "-t", str(t1 - t0), "-i", os.path.join(V, "salida", "jch_dos_helicopteros_MASTER.mp4"), "-vn", "-ac", "1", "-ar", "16000", w], check=True)
    print(t0, t1, " ".join(s.text for s in m.transcribe(w, language="es", beam_size=5)[0])); os.remove(w)
