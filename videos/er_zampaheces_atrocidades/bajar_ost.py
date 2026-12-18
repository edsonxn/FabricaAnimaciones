# -*- coding: utf-8 -*-
"""Baja la BANDA SONORA OFICIAL de Elden Ring a audio/ost/ (regla del 23-oct-2026: nada de Lyria en Runa Caída).
Zampaheces (18-dic-2026), molde Bayle/Midra (10-dic-2026): las carpetas ost de los er_* anteriores ya se limpiaron → todo se busca de nuevo en canales «- Topic» / subidas «Official Soundtrack».
    python bajar_ost.py   (desde la carpeta del video)
Cada búsqueda imprime canal | título | id | duración: revisar que sea la pista oficial correcta.
"""
import os
import shutil
import subprocess
import sys

OST = os.path.join("audio", "ost")
COPIAR = {}
FIJOS = {"mesa": "iRxpAnq3X9c", "leyndell": "qQGD67_mLkc", "liurnia": "_43OlSUHtLo", "godskin": "YCauPz3hyfM", "radagon": "R3R-hzDPi1A", "tema": "dJgfJL7-GC4"}   # oficiales elegidos a mano (18-dic; ytsearch1 falló)
BUSCAR = {   # er_zampaheces_atrocidades (18-dic-2026): Mesa Redonda, Leyndell, Morgott, Mohg, Liurnia; sin tema propio del Zampaheces
          "mesa": "Roundtable Hold Elden Ring Original Soundtrack",
          "leyndell": "Leyndell Royal Capital Elden Ring Original Soundtrack",
          "volcan": "Volcano Manor Elden Ring Original Soundtrack",
          "morgott": "Morgott the Omen King Elden Ring Original Soundtrack",
          "mohg": "Mohg Lord of Blood Elden Ring Original Soundtrack",
          "liurnia": "Liurnia of the Lakes Elden Ring Original Soundtrack",
          "godskin": "Godskin Apostles Elden Ring Original Soundtrack",
          "radagon": "Radagon of the Golden Order Elden Ring Original Soundtrack",
          "rennala": "Rennala Queen of the Full Moon Elden Ring Original Soundtrack",
          "tema": "Elden Ring Main Theme Official Soundtrack Tsukasa Saitoh"}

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
