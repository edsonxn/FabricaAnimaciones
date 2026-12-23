# -*- coding: utf-8 -*-
"""Citas de cod_cambios_zombies (18-dic-2026; plantilla de cod_sin_resolver/_citas.py): baja SOLO el tramo de audio de cada cita y lo
transcribe con palabras con tiempo (faster-whisper en CPU). Uso (dentro de turno.py): python _citas.py [slug ...]
-> audio/_citas/<slug>.m4a + tiempos. Segundos de investigacion.md § A (n.º 13), con margen."""
import os
import subprocess
import sys

from faster_whisper import WhisperModel

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audio", "_citas")
os.makedirs(D, exist_ok=True)
# slug: (video, desde, hasta, idioma)
TAREAS = {
    "nacht_bo1": ("szhGQHMCNXk", 40, 420, "en"),   # p13: los cuatro hablando en el Nacht de BO1 (audio del juego, sin comentario)
}
pedidas = sys.argv[1:] or list(TAREAS)
m = WhisperModel("medium", device="cpu", compute_type="int8")
for slug in pedidas:
    vid, a, b, lang = TAREAS[slug]
    out = os.path.join(D, slug + ".m4a")
    if not os.path.exists(out):
        subprocess.run(["yt-dlp", "-q", "--no-warnings", "-f", "bestaudio[ext=m4a]/bestaudio", "--download-sections", f"*{a}-{b}",
                        "-o", out, "https://youtu.be/" + vid])
    if not os.path.exists(out):
        print(slug, "SIN AUDIO")
        continue
    segs, _ = m.transcribe(out, language=lang, word_timestamps=True, vad_filter=False)
    print(f"== {slug} ({vid} desde {a} s)")
    for s in segs:
        print("   " + " ".join(f"{w.word.strip()}@{a + w.start:.1f}" for w in s.words))
    sys.stdout.flush()
