"""python oido.py (dentro de turno.py) → transcribe las tomas de audio/casting que falten en oido.json: {archivo: [idioma, texto]}"""
import glob, json, os
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")
A = os.path.dirname(os.path.abspath(__file__)); os.chdir(A)
from faster_whisper import WhisperModel
O = json.load(open("oido.json", encoding="utf-8")); F = [f for f in sorted(glob.glob("audio/casting/*.mp3")) if os.path.basename(f) not in O]; print(len(F), "por oír", flush=True)
m = WhisperModel("large-v3", device="cuda", compute_type="int8_float16")
for i, f in enumerate(F):
    s, inf = m.transcribe(f, beam_size=5, condition_on_previous_text=False); O[os.path.basename(f)] = [inf.language, " ".join(x.text.strip() for x in s)]
    if i % 50 == 49: json.dump(O, open("oido.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
json.dump(O, open("oido.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0); print("listo")
