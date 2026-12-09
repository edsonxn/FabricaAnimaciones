# -*- coding: utf-8 -*-
"""R04-10: lo que la voz manda escuchar SE OYE en la mezcla FINAL (las 3 pausas de _pausa.py) + previews/citas_audio.mp3."""
import subprocess
from faster_whisper import WhisperModel
wm = WhisperModel("large-v3", device="cuda", compute_type="float16")
for n, lang in (("voz", "en"), ("lib", None), ("tema", None)):
    segs, info = wm.transcribe(f"sfx/_src/cita_{n}.wav", language=lang)
    print(n, info.language, round(info.language_probability, 2), "|", " ".join(s.text.strip() for s in segs))
subprocess.run(["C:/ffmpeg/bin/ffmpeg", "-v", "error", "-y", "-i", "sfx/_src/cita_voz.wav", "-i", "sfx/_src/cita_lib.wav", "-i",
                "sfx/_src/cita_tema.wav", "-filter_complex", "[0][1][2]concat=n=3:v=0:a=1", "previews/citas_audio.mp3"], check=True)
print("previews/citas_audio.mp3 listo")
