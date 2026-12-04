# -*- coding: utf-8 -*-
"""REGLA DE ORO (10) (19-nov-2026): cada cita que la voz manda escuchar, sacada de la MEZCLA FINAL (audio/final.wav), por Whisper
+ nivel contra la música. Las junta en previews/citas_audio.mp3 para oírlas antes de subir.   python _citas_mezcla.py
(patrón de videos/cod_zombies_eliminado/_citas_mezcla.py; las 10 citas de este video son sfx/s_*.mp3 en PISTAS voz=True)"""
import os
import subprocess
import sys

import numpy as np
import soundfile as sf
from faster_whisper import WhisperModel

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
sys.path.insert(0, AQUI)
import secuencia_fx  # noqa: E402

ESP = {"s_romero": "Richtofen: «A great man, Sam… souls»", "s_vonlist": "Von List (Vanguard)",
       "s_yuri": "Yuri: «She tell me you will be there too, Pernell»", "s_modi": "Modi: «…accomplished here!»",
       "s_avogadro": "El Avogadro: «Cornelius Pernell was a mortal name…»", "s_brutus": "Brutus: «…my life sentence»",
       "s_monty": "Monty: «He was my friend…»", "s_maxis": "Maxis: «You're too late»",
       "s_zykov": "Zykov: «My friends, you did it…»", "s_peck": "Strauss/Peck intel hasta «Oopsie»",
       "s_zykov_radio": "Zykov por la radio (Cold War), tras «sin saberlo»"}
capa = secuencia_fx.cargar()
capa.lista()
tramos = sorted((d["sfx"], float(d["de"]), min(float(d["a"]), float(d["de"]) + sf.info(f"sfx/{d['sfx']}.mp3").duration + .3))
                for d in capa.pistas if d["sfx"] in ESP)
tramos.sort(key=lambda t: t[1])
x, sr = sf.read("audio/final.wav", always_2d=True)
m, srm = sf.read("audio/musica.wav", always_2d=True)
wm = WhisperModel("medium", device="cuda", compute_type="float16")
os.makedirs("previews/_citas", exist_ok=True)
partes = []
for k, a, b in tramos:
    seg = x[int(a * sr):int(b * sr)]
    f = f"previews/_citas/{k}.wav"
    sf.write(f, seg, sr)
    rms = 20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-9)
    mus = m[int(a * srm):int(b * srm)]
    rmm = 20 * np.log10(np.sqrt(np.mean(mus ** 2)) + 1e-9) - 14   # la música va apartada −14 dB en el hueco
    segs, _ = wm.transcribe(f, vad_filter=False)
    txt = " ".join(s.text.strip() for s in segs)
    print(f"{k} {a:7.1f}-{b:7.1f}  mezcla {rms:6.1f} dBFS · música≈{rmm:6.1f}  → «{txt}»   (esperado: {ESP[k]})", flush=True)
    partes.append(f)
lista = "previews/_citas/lista.txt"
open(lista, "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in partes))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-ac", "2", "-b:a", "160k",
                "previews/citas_audio.mp3"], check=True)
print(len(partes), "citas → previews/citas_audio.mp3")
