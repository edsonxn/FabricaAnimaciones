# -*- coding: utf-8 -*-
"""Nivel MEDIDO de cada frase del juego que la voz manda escuchar (29-dic; Edson no la oia y el reconocedor de voz si).
python _nivel_citas.py <audio o MASTER>  -> LUFS de la frase contra el narrador de justo antes, y cuanto sobresale de la musica
sola (lo que suena en los huecos). Sale con 1 si una frase queda a mas de 2 dB del narrador."""
import os, subprocess, sys
import numpy as np
import pyloudnorm as pyln
SR = 48000
CITAS = [("Fia, inicio", (0.3, 5.75), (6.05, 8.70)), ("Fia, final", (1078.0, 1088.3), (1088.75, 1093.35))]
ruta = sys.argv[1] if len(sys.argv) > 1 else "salida/er_fia_atrocidades_MASTER.mp4"
def lee(a, z):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(z - a), "-i", ruta, "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, 2)
M = pyln.Meter(SR); mal = 0
db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
for nom, narr, cita in CITAS:
    n, c = lee(*narr), lee(*cita); ln, lc = M.integrated_loudness(n), M.integrated_loudness(c)
    ok = abs(lc - ln) <= 2.0; mal += not ok
    print(f"{nom}: narrador {ln:.1f} LUFS / {db(n):.1f} dB · frase {lc:.1f} LUFS / {db(c):.1f} dB · diferencia {lc - ln:+.1f} {'OK' if ok else 'FUERA DE +-2 dB'}")
sys.exit(1 if mal else 0)
