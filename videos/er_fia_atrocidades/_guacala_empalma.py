# -*- coding: utf-8 -*-
"""Empalma «guácala» (voz/_guacala/a2.wav) en voz/final/p4b_6.wav, de silencio a silencio y con el mismo largo total; corrige
timeline, timeline_beats, beats y voz/*.json. Repetible: parte siempre de voz/_guacala/p4b_6_vieja.wav."""
import io, json, re
import librosa, numpy as np, soundfile as sf
x, sr = sf.read("voz/_guacala/p4b_6_vieja.wav", dtype="float32"); n0 = len(x)
y, _ = librosa.load("voz/_guacala/a2.wav", sr=sr)
rms = lambda a: float(np.sqrt(np.mean(a[np.abs(a) > 1e-3] ** 2)))
g = rms(x[:int(4.15 * sr)]) / rms(y[:int(4.4 * sr)])                 # misma oración, mismo nivel
w = y[int(4.60 * sr):int(5.62 * sr)] * g; f = int(.012 * sr)
w[:f] *= np.linspace(0, 1, f); w[-f:] *= np.linspace(1, 0, f)
A, Z = int(4.24 * sr), int(5.66 * sr); ini = 4.32                      # el hueco entre «IA,» y «Raúl,»
x[A:Z] = 0; i = int(ini * sr); assert i + len(w) < Z; x[i:i + len(w)] += w
x[A - f:A] *= np.linspace(1, 0, f); assert len(x) == n0 and np.abs(x).max() < 1
sf.write("voz/final/p4b_6.wav", x, sr, subtype="FLOAT"); print("ganancia", round(20 * np.log10(g), 1), "dB; palabra", ini, "-", round(ini + len(w) / sr, 2))
for p in ("timeline.json", "timeline_beats.json", "beats.json", "voz/textos.json", "voz/palabras.json", "guion.py"):
    t = io.open(p, encoding="utf-8", newline="").read(); k = t.count("wakala")
    io.open(p, "w", encoding="utf-8", newline="").write(t.replace("wakala", "guácala")); print(p, k)
for p in ("timeline.json", "timeline_beats.json"):
    d = json.load(open(p, encoding="utf-8"))
    for e in d["escenas"]:
        for fr in e["frases"]:
            if fr["key"] == "p4b_6":
                for q in fr["words"]:
                    if q["w"].startswith("guácala"): q["s"], q["e"] = round(fr["t0"] + ini + .03, 3), round(fr["t0"] + ini + .92, 3)
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
