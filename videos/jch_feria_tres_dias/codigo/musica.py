# -*- coding: utf-8 -*-
"""audio/musica.mp3 desde la biblioteca (mariquitas_casa__lyria_tramo1, sin usos registrados): Lyria no tiene saldo. Se calla en los remates."""
import json, os, subprocess, numpy as np
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); SR = 48000
F = json.load(open(os.path.join(V, "codigo", "tiempos.json"), encoding="utf-8")); D = F["dur"] + 1.6; F = F["frases"]
def w(f, p, n=0): return [x[1] for x in F[f]["palabras"] if x[0].lower().startswith(p)][n]
src = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "E:/FabricaAnimaciones/musica_biblioteca/mariquitas_casa__lyria_tramo1.mp3", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
N = int(D * SR); out = np.zeros((N, 2), np.float32); m = min(N, len(src)); out[:m] = src[:m]; s = np.arange(N) / SR; g = np.ones(N)
R = [(w("gancho_0", "tres") - .1, F["semana_0"]["t0"] - .2), (w("semana_1", "un", 1) - .1, w("semana_1", "m", -1) - .15), (w("cuatro_0", "facil") - .1, F["inspector_0"]["t0"] - .2),
     (w("inspector_0", "confirmado", 1) - .7, F["vip_0"]["t0"] - .25), (w("vip_0", "adelantito") - .1, F["dinero_0"]["t0"] - .25), (w("cierre_0", "fecha") - .1, F["cierre_1"]["t0"] - .2)]
for a, b in R: b = max(b, a + .6); g *= np.clip(np.maximum((a - s) / .15, (s - b) / .3), 0, 1)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-b:a", "256k", os.path.join(V, "audio", "musica.mp3")], input=(out * g[:, None]).astype(np.float32).tobytes(), check=True)
print(f"musica {D:.1f} s", [(round(a, 2), round(b, 2)) for a, b in R])
