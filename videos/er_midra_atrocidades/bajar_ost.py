# -*- coding: utf-8 -*-
"""Baja la BANDA SONORA OFICIAL de Elden Ring a audio/ost/ (regla del 23-oct-2026: nada de Lyria en Runa Caída).
Midra (10-dic-2026): las carpetas ost de los er_* anteriores ya se limpiaron → todo se busca de nuevo en canales «- Topic» / subidas «Official Soundtrack».
    python bajar_ost.py   (desde la carpeta del video)
Cada búsqueda imprime canal | título | id | duración: revisar que sea la pista oficial correcta.
"""
import os
import shutil
import subprocess
import sys

OST = os.path.join("audio", "ost")
COPIAR = {}
FIJOS = {}
BUSCAR = {   # er_midra_atrocidades (10-dic-2026): DLC Shadow of the Erdtree + 2 del juego base
          "midra": "Midra, Lord of Frenzied Flame Elden Ring Shadow of the Erdtree Original Soundtrack",
          "rellana": "Rellana Twin Moon Knight Elden Ring Shadow of the Erdtree OST Official Soundtrack",
          "belurat": "Belurat Tower Settlement Elden Ring Shadow of the Erdtree Original Soundtrack",
          "putrescente": "Putrescent Knight Elden Ring Shadow of the Erdtree Original Soundtrack",
          "avatar_umbrio": "Scadutree Avatar Elden Ring Shadow of the Erdtree Original Soundtrack",
          "romina": "Romina Saint of the Bud Elden Ring Shadow of the Erdtree Original Soundtrack",
          "messmer": "Messmer the Impaler Elden Ring Shadow of the Erdtree Original Soundtrack",
          "leon_danzante": "Divine Beast Dancing Lion Elden Ring Shadow of the Erdtree Original Soundtrack",
          "enir_ilim": "Enir-Ilim Elden Ring Shadow of the Erdtree Original Soundtrack",
          "consorte": "Promised Consort Radahn Elden Ring Shadow of the Erdtree Original Soundtrack",
          "metyr": "Metyr Mother of Fingers Elden Ring Shadow of the Erdtree Original Soundtrack",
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
