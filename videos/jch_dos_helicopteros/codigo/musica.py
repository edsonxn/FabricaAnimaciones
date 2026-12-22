# -*- coding: utf-8 -*-
"""audio/musica.mp3 desde la biblioteca (jch_gorditas__antes_lyria_tramo2, libre: solo se usó en el reel descartado). Se calla en los remates."""
import json, os, subprocess, numpy as np
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); SR = 48000
F = json.load(open(os.path.join(V, "codigo", "tiempos.json"), encoding="utf-8")); D = F["dur"] + 1.6; F = F["frases"]
w = lambda f, p: [x[1] for x in F[f]["palabras"] if x[0].lower().startswith(p)][-1]
src = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "E:/FabricaAnimaciones/musica_biblioteca/jch_gorditas__antes_lyria_tramo2.mp3", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
N = int(D * SR); out = np.zeros((N, 2), np.float32); s = np.arange(N) / SR
c = int((F["canon_0"]["t0"] - .2) * SR); c = min(c, N, len(src)); out[:c] = src[:c]; m = min(N - c, len(src)); out[c:c + m] = src[:m]  # vuelve a empezar en el cañón: la pieza se apaga a los ~80 s
h = lambda t0, t1, b=.15, a=.3: np.clip(np.maximum((t0 - s) / b, (s - t1) / a), 0, 1)
R = [(w("precio_1", "ni") - .1, F["quincena_0"]["t0"] - .2), (w("quincena_1", "la") - .1, F["piso_0"]["t0"] - .3), (w("piso_1", "ni") - .1, F["canon_0"]["t0"] - .25), (w("canon_0", "vino") - .1, F["encuesta_0"]["t0"] - .3)]
g = np.ones(N)
for a, b in R: g *= h(a, max(b, a + .6))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-b:a", "256k", os.path.join(V, "audio", "musica.mp3")], input=(out * g[:, None]).astype(np.float32).tobytes(), check=True)
print(f"musica {D:.1f} s · silencios", [(round(a, 2), round(b, 2)) for a, b in R])
