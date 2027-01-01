"""Transcribe audio/en/*.mp3 con palabras → audio/en/oido.json (procesador; en carril_cpu.py)"""
import glob, json, os; from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=6); F = "audio/en/oido.json"; R = json.load(open(F, encoding="utf-8")) if os.path.exists(F) else {}
for f in sorted(glob.glob("audio/en/*.mp3")):
    b = os.path.basename(f)[:-4]
    if b in R: continue
    R[b] = [[w.word.strip(), round(w.start, 2), round(w.end, 2), round(w.probability, 2)] for x in m.transcribe(f, language="en", word_timestamps=True, condition_on_previous_text=False, beam_size=5)[0] for w in x.words]; print(b, " ".join(w[0] for w in R[b]), flush=True); json.dump(R, open(F, "w", encoding="utf-8"), ensure_ascii=False)
print("FIN")
