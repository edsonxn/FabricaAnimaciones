"""Corta las tomas elegidas de ElevenLabs (NLM Thralldos) para la escena 1 → audio/guia/g1-g5.wav y dur1.json. (toma, trozos, pausa entre trozos)"""
import json, numpy as np, soundfile as sf, scipy.signal as S
R = 48000; E = {"g1": ("eleven_v4_turbo_7", [(.05, 1.27), (1.51, 2.60)], .02), "g2": ("eleven_v4_turbo_7", [(.12, 1.09), (1.35, 2.68)], .04), "g3": ("eleven_v4_turbo_21", [(1.66, 2.38)], 0), "g4": ("eleven_v4_turbo_21", [(.12, .86)], 0)}; D = {}
for k, (t, T, p) in E.items():
    a, r = sf.read(f"audio/eleven/{t}_{k}.mp3"); a = a if a.ndim == 1 else a.mean(1); a = S.resample_poly(a, 160, 147) if r == 44100 else a; o = []; n = R // 100
    for i, (u, v) in enumerate(T):
        x = a[int(u * R):int(v * R)].copy(); x[:n] *= np.linspace(0, 1, n); x[-2 * n:] *= np.linspace(1, 0, 2 * n); i and (o.append(np.zeros(int(p * R))), D.update({"ley" if k == "g2" else "hor": round(sum(map(len, o)) / R, 2)})); o.append(x)
    x = np.concatenate(o); x = x / np.abs(x).max() * .9; D[k] = round(len(x) / R, 2); [sf.write(f"audio/guia/{q}.wav", np.stack([x, x], 1), R, subtype="PCM_16") for q in ((k, "g5") if k == "g1" else (k,))]
json.dump(D, open("audio/guia/dur1.json", "w")); print(D)
