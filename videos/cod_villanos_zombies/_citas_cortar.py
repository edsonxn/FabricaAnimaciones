# -*- coding: utf-8 -*-
"""Recorta cada cita medida con _citas.py (Whisper, segundos ABSOLUTOS de la fuente) a sfx/s_<slug>.mp3 a −18 LUFS, con fundidos
cortos, y la vuelve a transcribir para comprobar que se oye la frase completa y nada más (3-dic-2026).
    python _citas_cortar.py [slug ...]"""
import os
import subprocess
import sys

from faster_whisper import WhisperModel

AQUI = os.path.dirname(os.path.abspath(__file__))
# fuente y segundo en que empieza cada archivo de audio/_citas (copiado de _citas.py, que corre al importarse)
TAREAS = {"romero": ("I3qHCKnYF8w", 35), "vonlist": ("yoxKN0o1KLY", 28), "yuri": ("uYDm6uAuIkg", 318), "modi": ("jXpaDHLfZK0", 0),
          "avogadro": ("NzGNqj1pVvc", 80), "maxis": ("OwHRVzN6i18", 55), "zykov": ("FcS91Id3nro", 0),
          "brutus": ("_inv/audio/brutus_monologo.ogg", 0), "monty": ("_inv/audio/monty_wisp5.ogg", 0),
          "peck": ("_inv/audio/peck_intel.mp3", 140)}

# slug: (inicio, fin) en segundos de la FUENTE (los de _citas.log) — lo que debe oírse
CORTES = {
    "romero": (45.7, 51.3),     # «A great man, Sam… souls»
    "vonlist": (39.1, 48.0),
    "yuri": (330.0, 334.8),     # «She tell me you will be there too, Pernell»
    "modi": (10.8, 14.55),      # termina en «…accomplished here!»; el «You are» que sigue no entra
    "avogadro": (99.4, 104.9),
    "maxis": (67.7, 70.2),
    "zykov": (10.2, 17.0),
    "brutus": (20.2, 26.9),
    "monty": (21.6, 25.6),
    "peck": (160.7, 173.0),     # termina en «Oopsie» (172.2): antes de la palabrota y del «Help!» (174.8)
}
os.makedirs(os.path.join(AQUI, "sfx"), exist_ok=True)
pedidas = sys.argv[1:] or list(CORTES)
wm = WhisperModel("medium", device="cpu", compute_type="int8")
for slug in pedidas:
    src, a = TAREAS[slug]
    ext = ".wav" if os.path.exists(os.path.join(AQUI, src)) else ".m4a"
    fuente = os.path.join(AQUI, "audio", "_citas", slug + ext)
    i, f = CORTES[slug]
    i0, dur = max(0.0, i - a - .12), (f - i) + .12 + .30
    out = os.path.join(AQUI, "sfx", f"s_{slug}.mp3")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{i0:.3f}", "-t", f"{dur:.3f}", "-i", fuente,
                    "-af", f"afade=t=in:d=0.04,afade=t=out:st={dur - .12:.3f}:d=0.12,loudnorm=I=-18:TP=-1.5:LRA=11",
                    "-ar", "48000", "-ac", "2", "-b:a", "192k", out], check=True)
    segs, _ = wm.transcribe(out, language="en", vad_filter=False)
    print(f"s_{slug:9s} {dur:5.2f} s  «{' '.join(s.text.strip() for s in segs)}»", flush=True)
