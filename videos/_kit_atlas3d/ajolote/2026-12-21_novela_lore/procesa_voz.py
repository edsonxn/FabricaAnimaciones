# -*- coding: utf-8 -*-
"""audio/casting → audio/voz/<linea>.wav (48 kHz: silencios largos recortados, tono del orco, volumen parejo) + voz.json con la duración,
las pausas y la apertura de la boca a 30 cuadros por segundo."""
import json, os, subprocess, sys
import numpy as np, soundfile as sf, librosa
from scipy.ndimage import gaussian_filter1d
A = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(A, "audio", "voz"); os.makedirs(V, exist_ok=True)
#         toma del casting, ritmo, tono (1 = igual), pausa máxima s
ELIGE = json.load(open(os.path.join(A, "voces_elegidas.json"), encoding="utf-8"))
SR, out = 48000, {}
for lid, (arch, ritmo, tono, pausa) in ELIGE.items():
    y, _ = librosa.load(os.path.join(A, "audio", "casting", arch), sr=SR); y, _ = librosa.effects.trim(y, top_db=38)
    trozos = librosa.effects.split(y, top_db=36, frame_length=2048, hop_length=256); p = []; cola = int(.05 * SR)
    for i, (a, b) in enumerate(trozos):
        a2, b2 = max(0, a - cola // 2), min(len(y), b + cola); s = y[a2:b2].copy(); f = min(240, len(s) // 4); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f); p.append(s)
        if i < len(trozos) - 1: p.append(np.zeros(max(0, int(min((trozos[i + 1][0] - b) / SR, pausa) * SR) - cola - cola // 2)))
    y = np.concatenate(p); t = os.path.join(V, lid + "_.wav"); w = os.path.join(V, lid + ".wav"); sf.write(t, y, SR)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", t, "-af", f"rubberband=tempo={ritmo}:pitch={tono}:formant=shifted:pitchq=quality,highpass=f=70,acompressor=threshold=-22dB:ratio=3:attack=6:release=120:makeup=4dB,alimiter=limit=.89", "-ar", str(SR), "-ac", "1", w], check=True); os.remove(t)
    y, _ = sf.read(w); n = int(np.ceil(len(y) / SR * 30)); r = np.array([np.sqrt(np.mean(y[int(i * SR / 30):int((i + 1) * SR / 30) + 1] ** 2) + 1e-12) for i in range(n)])
    r = r / np.percentile(r, 92); b = np.clip((r - .10) / .8, 0, 1) ** .75; b = np.clip(gaussian_filter1d(b, .55), 0, 1)
    q = librosa.effects.split(y, top_db=30, frame_length=2048, hop_length=256); h = [round((q[i][1] + q[i + 1][0]) / 2 / SR, 2) for i in range(len(q) - 1) if (q[i + 1][0] - q[i][1]) / SR > .12]
    out[lid] = dict(dur=round(len(y) / SR, 3), pausas=h, boca=[round(float(x), 3) for x in b]); print(lid, out[lid]["dur"], "pausas", h)
json.dump(out, open(os.path.join(A, "voz.json"), "w"))
