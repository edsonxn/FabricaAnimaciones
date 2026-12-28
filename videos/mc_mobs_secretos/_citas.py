"""Comprueba que cada sonido demo_* SE OYE en el MASTER (correlación con su archivo + nivel) y arma previews/citas_audio.mp3."""
import glob
import os
import re
import subprocess
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
SR = 16000


def pcm(f):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.float32)


ES = "es" in sys.argv[1:]                               # `_citas.py es` = lo mismo sobre la pista en español
m = AQUI + "/salida/mc_mobs_audio_es.m4a" if ES else glob.glob(AQUI + "/salida/*_MASTER.mp4")[0]
out = subprocess.run([sys.executable, "fab.py", "mc_mobs_secretos", "fx", "--seco"], cwd=RAIZ, capture_output=True,
                     text=True, encoding="utf-8", errors="replace").stdout
filas = [(float(a), b) for a, b in re.findall(r"^\s*([\d.]+)-\s*[\d.]+\s+\S+\s+SONIDO\s+(demo_\w+)", out, re.M)]
todo = pcm(m)
piezas, malos = [], 0
for t, n in sorted(filas):
    s = np.trim_zeros(pcm(f"{AQUI}/sfx/{n}.mp3")[:SR * 3])
    v = todo[max(0, int((t - .4) * SR)):int((t + 3.6) * SR)]
    if len(s) < 800 or len(v) <= len(s):
        print("CORTO", n)
        continue
    c = np.correlate(v, s, "valid")
    e = np.sqrt(np.maximum(np.convolve(v ** 2, np.ones(len(s)), "valid"), 0) * np.sum(s ** 2)) + 1e-9
    k = int(np.argmax(np.abs(c) / e))
    r = float(np.abs(c[k]) / e[k])
    niv = 20 * np.log10(np.sqrt(np.mean(v[k:k + len(s)] ** 2)) + 1e-9)
    propio = niv + 20 * np.log10(r + 1e-9)               # lo que pone el sonido solo, sin la voz que tenga encima
    ok = (r > .5 and niv > -34) or (abs(k / SR - .4) < .06 and propio > -31)   # siseo bajo la voz: en su sitio y no enterrado
    malos += not ok
    print(f"{'ok ' if ok else 'MAL'} {t:7.2f} {n:24s} corr {r:.2f} nivel {niv:.1f} dB, propio {propio:.1f} dB")
    piezas.append((max(0, t - 2.2), 5.2))
fc = "".join(f"[0:a]atrim={a:.2f}:{a + d:.2f},asetpts=PTS-STARTPTS[a{i}];" for i, (a, d) in enumerate(piezas))
fc += "".join(f"[a{i}]" for i in range(len(piezas))) + f"concat=n={len(piezas)}:v=0:a=1[o]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", m, "-filter_complex", fc, "-map", "[o]", "-b:a", "160k",
                AQUI + ("/previews/citas_audio_es.mp3" if ES else "/previews/citas_audio.mp3")], check=True)
print(len(piezas), "sonidos;", malos, "malos")
