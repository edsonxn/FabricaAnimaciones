# -*- coding: utf-8 -*-
"""Citas de cod_villanos_zombies (3-dic-2026): baja SOLO el tramo de audio de cada cita (o lee el audio original del juego de
_inv/audio/) y lo transcribe con palabras con tiempo (faster-whisper en CPU: la GPU puede estar renderizando).
Uso: python _citas.py [slug ...]  -> audio/_citas/<slug>.m4a + tiempos."""
import os
import subprocess
import sys

from faster_whisper import WhisperModel

AQUI = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(AQUI, "audio", "_citas")
os.makedirs(D, exist_ok=True)
# slug: (video de YouTube o archivo local, desde, hasta, idioma) — segundos de investigacion.md con margen
TAREAS = {
    "romero": ("I3qHCKnYF8w", 35, 60, "en"),
    "vonlist": ("yoxKN0o1KLY", 28, 60, "en"),
    "yuri": ("uYDm6uAuIkg", 318, 345, "en"),
    "modi": ("jXpaDHLfZK0", 0, 20, "en"),
    "avogadro": ("NzGNqj1pVvc", 80, 115, "en"),
    "maxis": ("OwHRVzN6i18", 55, 90, "en"),
    "zykov": ("FcS91Id3nro", 0, 25, "en"),
    "brutus": ("_inv/audio/brutus_monologo.ogg", 0, 50, "en"),
    "monty": ("_inv/audio/monty_wisp5.ogg", 0, 40, "en"),
    "peck": ("_inv/audio/peck_intel.mp3", 140, 175, "en"),
}
pedidas = sys.argv[1:] or list(TAREAS)
m = WhisperModel("medium", device="cpu", compute_type="int8")
for slug in pedidas:
    src, a, b, lang = TAREAS[slug]
    local = os.path.exists(os.path.join(AQUI, src))
    out = os.path.join(D, slug + (".wav" if local else ".m4a"))
    if not os.path.exists(out):
        if local:
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(a), "-to", str(b), "-i", os.path.join(AQUI, src),
                            "-ar", "48000", "-ac", "2", out])
        else:
            subprocess.run(["yt-dlp", "-q", "--no-warnings", "-f", "bestaudio[ext=m4a]/bestaudio", "--download-sections",
                            f"*{a}-{b}", "-o", out, "https://youtu.be/" + src])
    if not os.path.exists(out):
        print(slug, "SIN AUDIO")
        continue
    segs, _ = m.transcribe(out, language=lang, word_timestamps=True, vad_filter=False)
    print(f"== {slug} ({src} desde {a} s)")
    for s in segs:
        print("   " + " ".join(f"{w.word.strip()}@{a + w.start:.1f}" for w in s.words))
    sys.stdout.flush()
