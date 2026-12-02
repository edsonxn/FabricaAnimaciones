# -*- coding: utf-8 -*-
"""Baja la BANDA SONORA OFICIAL de Elden Ring a audio/ost/ (regla del 23-oct-2026: nada de Lyria en Runa Caída).
Copia lo ya bajado en Maliketh y busca lo nuevo para Márika (1-dic-2026) en canales «- Topic» / subidas «Official Soundtrack».
    python bajar_ost.py   (desde la carpeta del video)
Cada búsqueda imprime canal | título | id | duración: revisar que sea la pista oficial correcta.
"""
import os
import shutil
import subprocess
import sys

OST = os.path.join("audio", "ost")
ML = "../er_maliketh_atrocidades/audio/ost/"
COPIAR = {n[:-4]: ML + n for n in os.listdir(ML) if n.endswith(".wav")} if os.path.isdir(ML) else {}
FIJOS = {}
BUSCAR = {
          "radagon": "Radagon of the Golden Order Elden Ring Original Soundtrack",
          "bestia_elden": "Elden Beast Elden Ring Original Soundtrack",
          "belurat": "Belurat Tower Settlement Elden Ring Shadow of the Erdtree Original Soundtrack",
          "leon_danzante": "Divine Beast Dancing Lion Elden Ring Shadow of the Erdtree Original Soundtrack",
          "metyr": "Metyr Mother of Fingers Elden Ring Shadow of the Erdtree Original Soundtrack",
          "avatar": "Erdtree Avatar Elden Ring Original Soundtrack",
          "consorte": "Promised Consort Radahn Elden Ring Shadow of the Erdtree Original Soundtrack"}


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
