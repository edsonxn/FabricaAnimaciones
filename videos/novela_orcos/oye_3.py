"""Palabras y segundos de las tomas de la plática de la escena 3: python oye_3.py 7 21 33"""
import sys, json; from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4)
for s in sys.argv[1:]: L, _ = m.transcribe(f"audio/eleven/d3_{s}.mp3", language="es", word_timestamps=True); print(s, " ".join(f"{w.word.strip()}@{w.start:.2f}-{w.end:.2f}" for x in L for w in x.words), flush=True)
