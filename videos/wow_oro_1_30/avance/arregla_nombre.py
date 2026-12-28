# -*- coding: utf-8 -*-
"""28-dic (Edson: «dice Nadie Li la Misión»): en trailer_0 la voz dijo «Li». Se injerta «Nadie Lee la Misión» de invita_0 (misma voz, bien dicho).
Idempotente: parte de voz/_descartadas/trailer_0_dice_li.wav. Misma duración exacta: no se mueve ningún tiempo."""
import os, shutil, numpy as np, soundfile as sf
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D)
A, V = "voz/final/trailer_0.wav", "voz/_descartadas/trailer_0_dice_li.wav"
if not os.path.exists(V): shutil.copy2(A, V)
inf = sf.info(V); a, sr = sf.read(V, always_2d=True); b, sb = sf.read("voz/final/invita_0.wav", always_2d=True); assert sr == sb and a.shape[1] == b.shape[1]
ia, ib, f = int(6.185 * sr), int(6.290 * sr), int(.012 * sr)            # ambos cortes en el silencio de antes de «Nadie» (≤ -60 dB)
r = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
g = 10 ** ((r(a[int(6.23 * sr):int(7.65 * sr)]) - r(b[int(6.33 * sr):int(7.75 * sr)])) / 20)   # mismo volumen que lo que sustituye
b = b[ib:] * g; w = np.linspace(0, 1, f)[:, None]
o = np.concatenate([a[:ia], a[ia:ia + f] * (1 - w) + b[:f] * w, b[f:]])
q = np.zeros_like(a); n = min(len(o), len(a)); o = o[:n]; o[-f:] *= w[::-1]; q[:n] = o
print("corte dB:", r(a[ia:ia + f]), r(b[:f]), "ganancia dB", 20 * np.log10(g), "largo", len(q) / sr, "sobra/falta s", (len(b) + ia - len(a)) / sr, "cola perdida dB", r(b[len(a) - ia:]) if len(b) > len(a) - ia else None)
sf.write(A, q, sr, subtype=inf.subtype)
