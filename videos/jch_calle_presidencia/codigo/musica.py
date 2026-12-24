# -*- coding: utf-8 -*-
"""audio/musica.mp3 desde la biblioteca (arana_techo__lyria_tramo1: fagot y pizzicato pícaros). Se calla en los remates."""
import json, os, subprocess, numpy as np
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); SR = 48000; INI = 12.0
F = json.load(open(os.path.join(V, "codigo", "tiempos.json"), encoding="utf-8")); D = F["dur"] + 1.6; F = F["frases"]
def w(f, p, n=0): return [x[1] for x in F[f]["palabras"] if x[0].lower().startswith(p)][n]
def fin(f, p, n=0): return [x[2] for x in F[f]["palabras"] if x[0].lower().startswith(p)][n]
src = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(INI), "-i", "C:/FabricaPesados/musica_biblioteca/arana_techo__lyria_tramo1.mp3", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
N = int(D * SR); out = np.zeros((N, 2), np.float32); m = min(N, len(src)); out[:m] = src[:m]; s = np.arange(N) / SR; g = np.ones(N)
R = [(w("cierres_0", "pues") - .1, F["plan_0"]["t0"] - .2), (w("plan_0", "víspera") - .1, fin("plan_0", "nochebuena") + .1), (w("plan_0", "no", 1) - .1, F["vuelta_0"]["t0"] - .2),
     (w("vuelta_0", "afuera") - .1, F["obras_0"]["t0"] - .2), (w("obras_0", "no") - .1, w("obras_0", "teatro", 1) - .25), (w("obras_0", "sorpresa") - .15, F["cierre_0"]["t0"] - .2)]
for a, b in R: b = max(b, a + .6); g *= np.clip(np.maximum((a - s) / .15, (s - b) / .3), 0, 1)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-b:a", "256k", os.path.join(V, "audio", "musica.mp3")], input=(out * g[:, None]).astype(np.float32).tobytes(), check=True)
print(f"musica {D:.1f} s", [(round(a, 2), round(b, 2)) for a, b in R])
