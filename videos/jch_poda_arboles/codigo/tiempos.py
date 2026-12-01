# -*- coding: utf-8 -*-
"""Línea de tiempo APRETADA del reel (la de `fab.py tiempo` redondea cada escena al segundo y alarga ~7 s):
cada frase de voz/final/*.wav va tras la anterior con 0.3 s dentro de la escena y 0.5 s entre escenas.
Escribe codigo/tiempos.json: {frases: {clave: {t0, t1, palabras: [[palabra, s, e], ...]}}, escenas: {id: [t0, t1]}, dur}
y audio/voz_reel.wav (48 kHz, mono) con la voz colocada.
"""
import json
import os
import sys

import numpy as np
import soundfile as sf

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
sys.path.insert(0, V)
import guion  # noqa: E402

PAL = json.load(open(os.path.join(V, "voz", "palabras.json"), encoding="utf-8"))
SR = 48000
t = 0.0
frases, escenas, trozos = {}, {}, []
for ie, e in enumerate(guion.ESCENAS):
    t += e.get("pre", 0.5 if ie else 0.0)
    t0e = t
    for i, _ in enumerate(e["frases"]):
        k = f"{e['id']}_{i}"
        a, sr = sf.read(os.path.join(V, "voz", "final", k + ".wav"), dtype="float32")
        if a.ndim > 1:
            a = a.mean(1)
        if sr != SR:
            a = np.interp(np.arange(int(len(a) * SR / sr)) / SR, np.arange(len(a)) / sr, a).astype(np.float32)
        d = len(a) / SR
        frases[k] = {"t0": round(t, 3), "t1": round(t + d, 3),
                     "palabras": [[w["w"].strip(".,:;¿?¡!"), round(t + w["s"], 3), round(t + w["e"], 3)] for w in PAL[k]["words"]]}
        trozos.append((t, a))
        t += d + 0.3
    t -= 0.3
    escenas[e["id"]] = [round(t0e, 3), round(t, 3)]
    t += 0.0
dur = round(t + guion.ESCENAS[-1].get("post", 0.0), 2)
pista = np.zeros(int(dur * SR) + SR, np.float32)
for t0, a in trozos:
    i = int(t0 * SR); pista[i:i + len(a)] += a
os.makedirs(os.path.join(V, "audio"), exist_ok=True)
sf.write(os.path.join(V, "audio", "voz_reel.wav"), pista[:int(dur * SR)], SR)
json.dump({"frases": frases, "escenas": escenas, "dur": dur}, open(os.path.join(AQUI, "tiempos.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
for k, (a, b) in escenas.items():
    print(f"{k:10s} {a:6.2f} – {b:6.2f}")
print("duración", dur)
