# -*- coding: utf-8 -*-
"""REGLA DE ORO (10) §R04-10: cada frase en que la voz manda escuchar algo, sacada de la MEZCLA FINAL (audio/final.wav)
junto con la frase que sigue (la cita la dice nuestra voz, parafraseada del juego), Whisper sobre el tramo y
previews/citas_audio.mp3 para oírlas. er_zampaheces (18-dic-2026).     python _citas_mezcla.py"""
import json, os, re, subprocess, sys
import numpy as np
import soundfile as sf
from faster_whisper import WhisperModel

AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
from candados_entrega import _ESCUCHAR
tl = json.load(open("timeline.json", encoding="utf-8"))
FR = [(f["t0"], f["t1"], " ".join(w["w"] for w in f["words"])) for e in tl["escenas"] for f in e["frases"]]
FR.sort()
x, sr = sf.read("audio/final.wav", always_2d=True)
wm = WhisperModel("medium", device="cuda", compute_type="float16")
os.makedirs("previews/_citas", exist_ok=True)
partes = []
for i, (t0, t1, txt) in enumerate(FR):
    if not _ESCUCHAR.search(txt):
        continue
    fin = FR[min(i + 2, len(FR) - 1)][1]          # la frase que manda escuchar + las 2 que siguen (la cita)
    f = f"previews/_citas/c{len(partes) + 1:02d}_{int(t0)}.wav"
    sf.write(f, x[int(t0 * sr):int(fin * sr)], sr)
    segs, _ = wm.transcribe(f, language="es", vad_filter=False)
    oido = " ".join(s.text.strip() for s in segs)
    print(f"{t0:7.1f}-{fin:7.1f}  GUION «{txt[:90]}»\n           OÍDO  «{oido[:300]}»", flush=True)
    partes.append(f)
open("previews/_citas/lista.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in partes))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "previews/_citas/lista.txt", "-ac", "2",
                "-b:a", "160k", "previews/citas_audio.mp3"], check=True)
# el «¡Gracias por ver el video!» que Whisper oyó al final de p1b_2: ¿está en la mezcla o es alucinación?
p = [fr for fr in FR if "brillante de todos" in fr[2]]
if p:
    a, b = p[0][1] - 1.5, p[0][1] + 3.0
    sf.write("previews/_citas/p1b_2_cola.wav", x[int(a * sr):int(b * sr)], sr)
    segs, _ = wm.transcribe("previews/_citas/p1b_2_cola.wav", language="es", vad_filter=True)
    print(f"COLA p1b_2 {a:.1f}-{b:.1f}: «{' '.join(s.text.strip() for s in segs)}»")
print(len(partes), "citas → previews/citas_audio.mp3")
