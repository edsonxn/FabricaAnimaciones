# -*- coding: utf-8 -*-
"""Mide CADA sonido de tomas/_sonidos.json contra la VOZ REAL (timeline.json + voz/final), simulando la mezcla (nucleo/mezcla.py):
por palabra que pisa: dB de la voz por encima del sonido en la banda del habla (300-4000 Hz). Escribe tomas/_sonidos_medidos.json."""
import json, os, sys, subprocess, numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import butter, sosfilt
AQ = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(AQ); SR = 48000
TL = json.load(open(os.path.join(V, "timeline.json"), encoding="utf-8")); FR = [f for e in TL["escenas"] for f in e["frases"]]
N = int(460 * SR); voz = np.zeros(N)
for f in FR:
    if f["t0"] > 440: continue
    x, sr = sf.read(os.path.join(V, "voz", "final", f["key"] + ".wav")); assert sr == SR; x = x if x.ndim == 1 else x.mean(1); i = int(f["t0"] * SR); voz[i:i + len(x)] += x[:N - i]
voz *= 10 ** ((-16 - pyln.Meter(SR).integrated_loudness(voz)) / 20)
sos = butter(4, [300, 4000], "bandpass", fs=SR, output="sos"); vb = sosfilt(sos, voz); PAL = [(f["key"], w) for f in FR for w in f["words"]]
sys.path.insert(0, os.path.join(V, "..", "..", "nucleo")); sys.path.insert(0, V)
import guion as _G; from sinte import envolvente, butter_hp
_db, _hz = (getattr(_G, "MEZCLA", {}).get("fx_bajo_voz") or (0, 0)); _e = envolvente(voz, .03, .35); _e = _e / (np.percentile(_e[_e > 1e-4], 90) + 1e-9); _a = np.clip(_e / .25, 0, 1); _k = int(.02 * SR)
DUCK = 10 ** (-_db * np.concatenate([_a[_k:], np.zeros(_k)]) / 20)          # igual que nucleo/mezcla.py (fx_bajo_voz)
rms = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9) if len(x) else -180
P = json.load(open(os.path.join(AQ, "tomas", "_sonidos.json"), encoding="utf-8"))["PISTAS"]; C = {}; out = []
for p in P:
    n = p["sfx"]
    if n not in C:
        C[n] = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(AQ, "sonidos", n + ".mp3"), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
    x = C[n] * p["vol"] * 10 ** (-6 / 20); a = p["en"]; _i = int(a * SR); x = (butter_hp(x[None], _hz, 2)[0] if _db else x) * DUCK[_i:_i + len(x)]; xb = sosfilt(sos, x); b = a + len(x) / SR; L = []
    for k, w in PAL:
        s, e = max(a, w["s"]), min(b, w["e"])
        if e - s < .04: continue
        i0, i1 = int(s * SR), int(e * SR); j0 = int((s - a) * SR); L.append((round(float(rms(vb[i0:i1]) - rms(xb[j0:j0 + i1 - i0])), 1), w["w"], k)) if rms(vb[i0:i1]) > -42 else None
    w_ = int(.2 * SR); pk = max(rms(x[i:i + w_]) for i in range(0, max(1, len(x) - w_ + 1), w_ // 4)); L.sort()
    out.append(dict(sfx=n, en=a, fin=round(b, 2), vol=p["vol"], pico_db=round(pk, 1), pisa=len(L), min=L[0] if L else None, malas=[q for q in L if q[0] < 9][:5]))
json.dump(out, open(os.path.join(AQ, "tomas", "_sonidos_medidos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for i, o in enumerate(out): print(f"{i:2d} {o['sfx']:14s} {o['en']:7.2f} vol {o['vol']:.2f} pico {o['pico_db']:6.1f} pisa {o['pisa']:2d} min {o['min']} {o['malas'][1:]}")
