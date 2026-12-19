# -*- coding: utf-8 -*-
"""Baja a audio/ost/ la OST OFICIAL de Skyrim (canal «Jeremy Soule - Topic») para «10 BUILDS de Skyrim tan rotas que parecen
TRAMPA» (18-dic-2026): la tanda de tes_tesoros_escondidos (3 videos atrás), ninguna de los 2 anteriores (recompensas, parejas).
Ids en audio/ost/_ids.json.   python _bajar_ost.py
"""
import json
import os
import subprocess

OUT = os.path.join("audio", "ost")
for slug, v in json.load(open(os.path.join(OUT, "_ids.json"), encoding="utf-8")).items():
    dest = os.path.join(OUT, slug + ".wav")
    if not os.path.exists(dest):
        subprocess.run(["python", "-m", "yt_dlp", "-q", "-x", "--audio-format", "wav", "-o", os.path.join(OUT, slug + ".%(ext)s"),
                        "https://youtu.be/" + v["id"]], capture_output=True)
    print("ok" if os.path.exists(dest) else "x", slug, v["id"], v["titulo"])
