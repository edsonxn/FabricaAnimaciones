# -*- coding: utf-8 -*-
"""Mezcla del doblaje ES de mc_ancient_city (receta de mc_pack_seed/doblaje_es/mezcla.log). Correr DENTRO de turno.py,
después de que el MASTER inglés dejó audio/fx.wav:  python -X utf8 videos/mc_ancient_city/doblaje_es/mezclar.py"""
import os
import shutil
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
R = os.path.dirname(os.path.dirname(V))
for f in ("fx.wav", "fx_voz.wav", "musica.wav"):   # fx_voz = los sonidos que la voz manda escuchar
    shutil.copy2(os.path.join(V, "audio", f), os.path.join(AQUI, "audio", f))
shutil.copy2(os.path.join(V, "timeline.json"), os.path.join(AQUI, "timeline.json"))
env = dict(os.environ, PYTHONPATH=os.path.join(R, "nucleo"), PYTHONIOENCODING="utf-8")
subprocess.check_call([sys.executable, "-X", "utf8", "-m", "mezcla"], cwd=AQUI, env=env)
if "--sin-idioma" not in sys.argv:
    subprocess.check_call([sys.executable, "-X", "utf8", os.path.join("nucleo", "idioma_voz.py"), "mc_ancient_city/doblaje_es"], cwd=R, env=env)
os.makedirs(os.path.join(V, "salida"), exist_ok=True)
subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(AQUI, "audio", "final.wav"), "-c:a", "aac", "-b:a", "100k",
                       os.path.join(V, "salida", "mc_ancient_audio_es.m4a")])
print("doblaje ES listo: salida/mc_ancient_audio_es.m4a")
