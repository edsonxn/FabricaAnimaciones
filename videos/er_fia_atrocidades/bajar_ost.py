# -*- coding: utf-8 -*-
"""Baja la BANDA SONORA OFICIAL de Elden Ring a audio/ost/ (regla del 23-oct-2026: nada de Lyria en Runa Caída).
Sellen (24-dic-2026), molde Rennala, molde Zampaheces (18-dic-2026), molde Bayle/Midra (10-dic-2026): las carpetas ost de los er_* anteriores ya se limpiaron → todo se busca de nuevo en canales «- Topic» / subidas «Official Soundtrack».
    python bajar_ost.py   (desde la carpeta del video)
Cada búsqueda imprime canal | título | id | duración: revisar que sea la pista oficial correcta.
"""
import os
import shutil
import subprocess
import sys

OST = os.path.join("audio", "ost")
Z = r"C:\FabricaAnimaciones\videos\er_sellen_atrocidades\audio\ost"      # E: retirado (23-dic)
COPIAR = {n: Z + "\\" + n + ".wav" for n in ("liurnia", "tema", "dragon", "limgrave", "sorcerers", "caelid")}
FIJOS = {}
BUSCAR = {   # er_fia_atrocidades (28-dic-2026)
          "campeones": "Fia's Champions Elden Ring Original Soundtrack",
          "fortissax": "Lichdragon Fortissax Elden Ring Original Soundtrack",
          "raices": "Deeproot Depths Elden Ring Original Soundtrack",
          "mesa": "Roundtable Hold Elden Ring Original Soundtrack",
          "subsuelo": "Siofra River Elden Ring Original Soundtrack",
          "duskborn": "Elden Ring OST ending Age of the Duskborn theme Original Soundtrack"}

def bajar(nombre, url):
    if os.path.isfile(os.path.join(OST, nombre + ".wav")):
        return
    subprocess.run([sys.executable, "-m", "yt_dlp", "-x", "--audio-format", "wav", "--no-playlist", "--max-downloads", "1",
                    "--match-filter", "duration < 900",
                    "--print", "after_move:%(channel)s | %(title)s | %(id)s | %(duration)s",
                    "-o", os.path.join(OST, nombre + ".%(ext)s"), url], check=False)


os.makedirs(OST, exist_ok=True)
for n, r in COPIAR.items():
    if not os.path.isfile(os.path.join(OST, n + ".wav")) and os.path.isfile(r):
        shutil.copy(r, os.path.join(OST, n + ".wav"))
for n, i in FIJOS.items():
    bajar(n, "https://www.youtube.com/watch?v=" + i)
for n, q in BUSCAR.items():
    bajar(n, "ytsearch1:" + q)
print(sorted(os.listdir(OST)))
