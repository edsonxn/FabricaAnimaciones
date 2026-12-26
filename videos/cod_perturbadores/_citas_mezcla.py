# -*- coding: utf-8 -*-
"""REGLA DE ORO (10) (19-nov-2026): cada cita que la voz manda escuchar, sacada de la MEZCLA FINAL (audio/final.wav): nivel del
tramo de la cita (tras «Escucha.») contra el tramo de voz de antes, Whisper sobre el tramo y previews/citas_audio.mp3 para oírlas.
cod_perturbadores (25-dic-2026): las 4 citas son audio ORIGINAL por PISTAS (sfx/cita_*.mp3).     python _citas_mezcla.py"""
import json
import os
import subprocess

import numpy as np
import soundfile as sf
from faster_whisper import WhisperModel

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
tl = {s["id"] if "id" in s else s.get("escena"): s for s in json.load(open("beats.json", encoding="utf-8"))}
ESP = {"scene-002": "Sophia: I feel... nothing. What have you done to me?", "scene-066": "Banana: The mission has all gone south / Smokey", "scene-078": "Maxis: Stand up! / Kill it!", "scene-105": "May I see your arm? / I would never hurt you"}
x, sr = sf.read("audio/final.wav", always_2d=True)
FIN_VOZ = sorted(f["t1"] for e in json.load(open("timeline.json", encoding="utf-8"))["escenas"] for f in e.get("frases", []))
wm = WhisperModel("medium", device="cuda", compute_type="float16")
os.makedirs("previews/_citas", exist_ok=True)
partes = []


def db(a):
    return 20 * np.log10(np.sqrt(np.mean(a ** 2)) + 1e-9)


for k, esp in ESP.items():
    t0, t1 = float(tl[k]["t0"]), float(tl[k]["t1"])
    seg = x[int(t0 * sr):int(t1 * sr)]
    # el hueco sin voz = desde el final de la última palabra de la voz dentro del beat
    hueco = max([t0] + [f for f in FIN_VOZ if t0 <= f <= t1])   # fin de la última frase de la voz dentro del beat
    cita = x[int(hueco * sr):int(t1 * sr)]
    f = f"previews/_citas/{k}.wav"
    sf.write(f, seg, sr)
    g = f"previews/_citas/{k}_solo.wav"; sf.write(g, cita, sr)      # solo la cita: con «Escucha.» delante detectaba español y callaba el inglés
    segs, _ = wm.transcribe(g, vad_filter=False, language="en")
    txt = " ".join(s.text.strip() for s in segs)
    print(f"{k} {t0:7.1f}-{t1:7.1f}  hueco sin voz {hueco:7.1f}-{t1:7.1f} ({t1 - hueco:4.1f} s)  "
          f"cita {db(cita):6.1f} dBFS · beat {db(seg):6.1f} dBFS  → «{txt}»   (esperado: {esp})", flush=True)
    partes.append(f)
lista = "previews/_citas/lista.txt"
open(lista, "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in partes))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-ac", "2", "-b:a", "160k",
                "previews/citas_audio.mp3"], check=True)
print(len(partes), "citas → previews/citas_audio.mp3")
