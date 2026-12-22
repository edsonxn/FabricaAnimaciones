# -*- coding: utf-8 -*-
"""audio/musica.mp3 desde la biblioteca (jch_gorditas__antes_lyria_tramo2, sin usar): Lyria dio 402 (sin saldo) el 21-dic.
Se calla en «falso» y en «cero» (el remate cae en silencio) y vuelve a empezar con el dinero, porque la pieza se apaga a los 80 s."""
import json, os, subprocess, numpy as np
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); SR = 48000
F = json.load(open(os.path.join(V, "codigo", "tiempos.json"), encoding="utf-8")); D = F["dur"] + 1.6; F = F["frases"]
w = lambda f, p: [x[1] for x in F[f]["palabras"] if x[0].lower().startswith(p)][-1]
src = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", "E:/FabricaAnimaciones/musica_biblioteca/jch_gorditas__antes_lyria_tramo2.mp3", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
N = int(D * SR); out = np.zeros((N, 2), np.float32); s = np.arange(N) / SR
fal, cero, din = w("gancho_1", "falso"), w("mujeres_1", "cero"), F["dinero_0"]["t0"] - .15
c = int(cero * SR); out[:c] = src[:c]; j = int(din * SR); out[j:] = src[:N - j]
g = np.ones(N); h = lambda t0, t1, b, a: np.clip(np.maximum((t0 - s) / b, (s - t1) / a), 0, 1)
g *= h(fal - .05, fal + .75, .12, .25) * h(cero - .02, din, .15, .05)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-b:a", "256k", os.path.join(V, "audio", "musica.mp3")], input=(out * g[:, None]).astype(np.float32).tobytes(), check=True)
print(f"musica {D:.1f} s · silencio en «falso» {fal:.2f} y «cero» {cero:.2f} · vuelve {din:.2f}")
