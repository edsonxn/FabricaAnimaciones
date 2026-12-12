# -*- coding: utf-8 -*-
"""Citas de cod_mitos_zombies (9-dic-2026; copia de cod_zombies_eliminado/_citas.py): baja SOLO el tramo de audio de cada cita y lo
transcribe con palabras con tiempo (faster-whisper en CPU). Uso (dentro de turno.py): python _citas.py [slug ...]
-> audio/_citas/<slug>.m4a + tiempos. Segundos de investigacion.md § D, con margen."""
import os
import subprocess
import sys

from faster_whisper import WhisperModel

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audio", "_citas")
os.makedirs(D, exist_ok=True)
# slug: (video, desde, hasta, idioma)
TAREAS = {
    "dempsey": ("DMEh_O-T-sU", 1765, 1790, "en"),      # p17 «Good to see you, Mark III.» 29:30
    "gallina": ("Q2JyUIeT2DI", 165, 200, "en"),        # p09 cacareos de los archivos 2:51-3:17 (sin palabras: se elige a oído)
    "blundell": ("-3ryJzQ_MMw", 1330, 1365, "en"),     # p03 Blundell, solo audio, 22:19-22:40
    "apoticon": ("vFkADNoWASQ", 85, 120, "en"),        # p01 voz del Siervo 1:31-1:57 (el youtuber habla antes y después)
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
