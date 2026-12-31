"""Comprueba idioma y texto de las voces dobladas (va en turno). Uso: _oye.py crudo | final"""
import glob, os, sys
from faster_whisper import WhisperModel
V = os.path.dirname(os.path.abspath(__file__)); m = WhisperModel(os.environ.get("W", "large-v3"), device="cuda", compute_type="int8_float16")
fs = [(l, f) for l in ("es", "de", "ru") for f in (sorted(glob.glob(f"{V}/doblaje_{l}/voz/final/*.wav")) if sys.argv[1] == "crudo" else [f"{V}/salida/gta_3612_audio_{l}.m4a"])]
for l, f in fs:
    s, i = m.transcribe(f, beam_size=3); t = " ".join(x.text.strip() for x in s)
    print("OK " if i.language == l and i.language_probability > .8 else "MAL", l, i.language, round(i.language_probability, 2), os.path.basename(f), t, flush=True)
