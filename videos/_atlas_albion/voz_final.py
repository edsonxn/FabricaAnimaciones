# -*- coding: utf-8 -*-
"""Aprieta los silencios largos y sube el ritmo un 6 % (sin cambiar el tono) → voz/voz.wav + voz/palabras.json (segundos del video)."""
import json, subprocess, sys, numpy as np, soundfile as sf
FF = r"C:\ffmpeg\bin\ffmpeg.exe"; toma, ent, vel, hueco = sys.argv[1], .35, 1.06, .40
subprocess.run([FF, "-v", "error", "-y", "-i", f"voz/{toma}.mp3", "-ar", "48000", "-ac", "1", "voz/_c.wav"], check=True)
y, sr = sf.read("voz/_c.wav"); P = json.load(open(f"voz/{toma}.json", encoding="utf-8"))
tr, a, quit = [], max(P[0][1] - .06, 0), 0.; W = []; off = -a
for i, (w, s, e) in enumerate(P):
    W.append([w, s + off, e + off])
    if i + 1 < len(P) and P[i + 1][1] - e > hueco:
        s2 = P[i + 1][1]; c0, c1 = e + hueco * .62, s2 - hueco * .38; tr.append((a, c0)); a = c1; off -= c1 - c0
tr.append((a, P[-1][2] + .35)); f = int(.012 * sr); out = []
for a, b in tr:
    z = y[int(a * sr):int(b * sr)].copy(); z[:f] *= np.linspace(0, 1, f); z[-f:] *= np.linspace(1, 0, f); out.append(z)
sf.write("voz/_c.wav", np.concatenate(out), sr)
subprocess.run([FF, "-v", "error", "-y", "-i", "voz/_c.wav", "-af", f"atempo={vel},adelay={int(ent*1000)},loudnorm=I=-16:TP=-1.5:LRA=9", "-ar", "48000", "voz/voz.wav"], check=True)
W = [[w, round(s / vel + ent, 2), round(e / vel + ent, 2)] for w, s, e in W]; json.dump(W, open("voz/palabras.json", "w", encoding="utf-8"), ensure_ascii=False)
print(sf.info("voz/voz.wav").duration); print(" ".join(f"{w}@{s}" for w, s, e in W), W[-1])
