# -*- coding: utf-8 -*-
"""Corta el AUDIO de cada bloque de gameplay propio (guion.GAMEPLAY) a sfx/g_<bloque>.mp3, normalizado a -16 LUFS.
La grabación de OBS trae una sola pista (micrófono + juego) a -35 LUFS: compresión suave + loudnorm para que el jugador y
los NPC queden parejos junto al Profeta. Las PISTAS de efectos.py (voz=True) los ponen al terminar la frase que abre el post.
  python _cortar_audio.py
"""
import os
import subprocess

os.chdir(os.path.dirname(os.path.abspath(__file__)))
import guion  # noqa: E402

os.makedirs("sfx", exist_ok=True)
FF = r"C:\ffmpeg\bin\ffmpeg.exe"
for nom in guion.GAMEPLAY:
    src, a, b = guion.bloque(nom)   # 3.er elemento de GAMEPLAY = grabación (OBS, OBS2, OBS3)
    out = os.path.join("sfx", f"g_{nom}.mp3")
    af = ("highpass=f=70,acompressor=threshold=-30dB:ratio=3:attack=10:release=200:makeup=2,"
          "loudnorm=I=-16:TP=-1.5:LRA=9,afade=t=in:d=0.08,afade=t=out:st=%.2f:d=0.25" % (b - a - 0.25))
    if nom == "final":   # casi todo silencio: loudnorm no llega; misma ganancia fija que reciben los demás (~+19 dB)
        af = ("highpass=f=70,acompressor=threshold=-30dB:ratio=3:attack=10:release=200:makeup=2,volume=17dB,"
              "alimiter=limit=0.84,afade=t=in:d=0.08,afade=t=out:st=%.2f:d=0.25" % (b - a - 0.25))
    subprocess.run([FF, "-y", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", src, "-vn", "-af", af,
                    "-ar", "48000", "-ac", "2", "-b:a", "256k", out], check=True)
    print(f"{out}  {b - a:5.1f} s")
