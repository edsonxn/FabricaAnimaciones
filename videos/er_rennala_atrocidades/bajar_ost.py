# -*- coding: utf-8 -*-
"""Baja la BANDA SONORA OFICIAL de Elden Ring a audio/ost/ (regla del 23-oct-2026: nada de Lyria en Runa Caída).
Rennala (19-dic-2026), molde Zampaheces (18-dic-2026), molde Bayle/Midra (10-dic-2026): las carpetas ost de los er_* anteriores ya se limpiaron → todo se busca de nuevo en canales «- Topic» / subidas «Official Soundtrack».
    python bajar_ost.py   (desde la carpeta del video)
Cada búsqueda imprime canal | título | id | duración: revisar que sea la pista oficial correcta.
"""
import os
import shutil
import subprocess
import sys

OST = os.path.join("audio", "ost")
Z = r"E:\FabricaAnimaciones\videos\er_zampaheces_atrocidades\audio\ost"
B = r"E:\FabricaAnimaciones\videos\er_bayle_atrocidades\audio\ost"
COPIAR = {"rennala": Z + r"\rennala.wav", "liurnia": Z + r"\liurnia.wav", "radagon": Z + r"\radagon.wav", "tema": Z + r"\tema.wav",
          "rellana": B + r"\rellana.wav"}
FIJOS = {}
BUSCAR = {   # er_rennala_atrocidades (19-dic-2026): Rennala, Academia, Liurnia, Loretta (Mansión de los Caria), Lobo rojo, Lágrima mimética
          "academia": "Academy of Raya Lucaria Elden Ring Original Soundtrack",
          "loretta": "Royal Knight Loretta Elden Ring Original Soundtrack",
          "lobo": "Red Wolf of Radagon Elden Ring Original Soundtrack",
          "mimic": "Mimic Tear Elden Ring Original Soundtrack",
          "ranni": "Ranni the Witch Elden Ring Original Soundtrack",
          "dragon": "Glintstone Dragon Elden Ring Original Soundtrack"}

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
