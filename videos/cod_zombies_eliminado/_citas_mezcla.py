# -*- coding: utf-8 -*-
"""REGLA 10 (19-nov-2026): cada cita que la voz manda escuchar, extraída de la MEZCLA (audio/final.wav), por Whisper + nivel
contra la música. Junta todas en previews/citas_audio.mp3.   python _citas_mezcla.py"""
import json
import os
import subprocess

import numpy as np
import soundfile as sf
from faster_whisper import WhisperModel

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
import sys
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo")); sys.path.insert(0, AQUI)
import secuencia_fx
ESP = {"s_nikolai": "Nikolai (ruso/inglés)", "s_jugg": "Juggernog jingle", "s_firesale": "Fire Sale (anunciador)",
       "s_jfk": "JFK (Five)", "s_kaboom": "Kaboom + Instakill", "s_blundell": "Blundell (entrevista)"}
capa = secuencia_fx.cargar()
capa.lista()
tramos = [(d["sfx"], float(d["de"]), min(float(d["a"]), float(d["de"]) + sf.info(f"sfx/{d['sfx']}.mp3").duration + .3))
          for d in capa.pistas if d["sfx"] in ESP]   # "a" de una pista sin bucle llega al final del video
x, sr = sf.read("audio/final.wav", always_2d=True)
m = sf.read("audio/musica.wav", always_2d=True)[0]
wm = WhisperModel("medium", device="cuda", compute_type="float16")
os.makedirs("previews/_citas", exist_ok=True)
partes = []
for k, a, b in tramos:
    seg = x[int(a * sr):int(b * sr)]
    f = f"previews/_citas/{k}.wav"
    sf.write(f, seg, sr)
    rms = 20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-9)
    mus = m[int(a * 48000):int(b * 48000)]
    rmm = 20 * np.log10(np.sqrt(np.mean(mus ** 2)) + 1e-9) - 14   # la música va apartada −14 dB en el hueco
    segs, _ = wm.transcribe(f, vad_filter=False)
    txt = " ".join(s.text.strip() for s in segs)
    print(f"{k} {a:7.1f}-{b:7.1f}  mezcla {rms:6.1f} dBFS · música≈{rmm:6.1f}  → «{txt}»   (esperado: {ESP[k]})", flush=True)
    partes.append(f)
lista = "previews/_citas/lista.txt"
open(lista, "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in partes))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-ac", "2", "-b:a", "160k",
                "previews/citas_audio.mp3"], check=True)
print("previews/citas_audio.mp3")
