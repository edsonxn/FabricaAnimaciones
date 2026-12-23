# -*- coding: utf-8 -*-
"""Junta la imagen (salida/wow_baile_clika_SIN_MUSICA.mp4) con el tramo de la canción → MASTER."""
import json, subprocess
G = json.load(open("golpes.json")); d = G["fin"] - G["inicio"]
subprocess.run([r"C:\ffmpeg\bin\ffmpeg.exe", "-v", "error", "-y", "-i", "salida/wow_baile_clika_SIN_MUSICA.mp4", "-i", "fuente/la_clika_acelerada.wav", "-filter_complex",
    f"[1:a]atrim={G['inicio']}:{G['fin']},asetpts=PTS-STARTPTS,afade=t=in:d=0.006,afade=t=out:st={d - .012}:d=0.012[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
    "-movflags", "+faststart", "salida/wow_baile_clika_MASTER.mp4"], check=True)
