"""python oye_seco.py b2 b5 … (en turno.py): la misma línea, voz sola contra mezcla, con la probabilidad de cada palabra."""
import os, sys; os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE"); A = os.path.dirname(os.path.abspath(__file__)); os.chdir(A); sys.path.insert(0, A)
import librosa, post
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cuda", compute_type="int8_float16"); y, _ = librosa.load("audio/mezcla.wav", sr=16000)
for l in sys.argv[1:]:
    v, _ = librosa.load(f"audio/voz/{l}.wav", sr=16000)
    for n, x in (("voz sola", v), ("mezcla", y[int((post.T[l] - .15) * 16000):int((post.fin(l) + .15) * 16000)]), ("mezcla con contexto", y[int((post.T[l] - 3) * 16000):int((post.fin(l) + 2) * 16000)])):
        print(l, n, "·", " ".join(f"{w.word.strip()}({w.probability:.2f})" for s in m.transcribe(x, language="es", beam_size=5, word_timestamps=True, condition_on_previous_text=False)[0] for w in s.words), flush=True)
