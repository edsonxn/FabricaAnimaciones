# -*- coding: utf-8 -*-
"""Mezcla del doblaje ES de nfl_philly_special (receta de mc_farlands/doblaje_es/mezcla.log). Correr DENTRO de turno.py,
después de que el MASTER inglés dejó audio/fx.wav:  python -X utf8 videos/nfl_philly_special/doblaje_es/mezclar.py"""
import os
import shutil
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
R = os.path.dirname(os.path.dirname(V))
for f in ("fx.wav", "musica.wav"):
    shutil.copy2(os.path.join(V, "audio", f), os.path.join(AQUI, "audio", f))
env = dict(os.environ, PYTHONPATH=os.path.join(R, "nucleo"), PYTHONIOENCODING="utf-8")
subprocess.check_call([sys.executable, "-X", "utf8", "-m", "mezcla"], cwd=AQUI, env=env)
os.makedirs(os.path.join(V, "salida"), exist_ok=True)
subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(AQUI, "audio", "final.wav"), "-c:a", "aac", "-b:a", "100k",
                       os.path.join(V, "salida", "philly_audio_es.m4a")])
subprocess.check_call([sys.executable, "-X", "utf8", os.path.join("nucleo", "idioma_voz.py"), "nfl_philly_special/doblaje_es"], cwd=R, env=env)
print("doblaje ES listo: salida/philly_audio_es.m4a")
