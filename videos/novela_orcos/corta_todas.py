"""Corta las tomas elegidas por línea, sin silencios → audio/lineas/<escena>_<plano>.wav (48 k, voz pareja) y dur.json. python corta_todas.py"""
import json, os, glob, sys; import numpy as np, soundfile as sf, scipy.signal as S; from voz_todas import D
TOMA = {"2": 33, "4": 12, "5": 12, "7": 12, "8": 5, "9": 5, "x": 5, "12": 33}   # toma base de cada escena
OTRA = {}                                                                          # (escena, plano): toma
SR = 48000; os.makedirs("audio/lineas", exist_ok=True); U = {}; O = json.load(open("audio/eleven/oido_todas.json", encoding="utf-8"))
def db(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
for e in D:
    for p, v, t in D[e]:
        s = OTRA.get((e, p), TOMA[e]); f = f"audio/eleven/e{e}_{s}"; a, sr = sf.read(f + ".mp3"); a = a if a.ndim == 1 else a.mean(1)
        g = [x for x in json.load(open(f + ".json"))["voice_segments"] if D[e][x["dialogue_input_index"]][0] == p]; a = a[int(g[0]["start_time_seconds"] * sr):int(g[-1]["end_time_seconds"] * sr)]
        a = S.resample_poly(a, 160, 147); n = SR // 100; k = len(a) // n; r = np.array([db(a[i * n:i * n + n]) for i in range(k)]); on = np.where(r > r.max() - 38)[0]; i, j = max(0, on[0] * n - n * 4), min(len(a), (on[-1] + 1) * n + n * 9)
        a = a[i:j].copy(); vz = r[r > r.max() - 22]; a *= 10 ** ((-20 - 10 * np.log10(np.mean(10 ** (vz / 10)))) / 20); pk = np.abs(a).max(); a *= min(1, .89 / pk); q = SR // 100; a[:q] *= np.linspace(0, 1, q); a[-3 * q:] *= np.linspace(1, 0, 3 * q)
        sf.write(f"audio/lineas/{e}_{p}.wav", a, SR); U[f"{e}_{p}"] = dict(voz=v, toma=s, dur=round(len(a) / SR, 2), pico=round(20 * np.log10(np.abs(a).max()), 1), nivel=round(float(db(a)), 1), texto=t, oido=next((x[7] for x in O.get(f"{e}_{s}", []) if x[0] == p), None))
json.dump(U, open("audio/lineas/dur.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, u in U.items(): print(k, u["voz"], u["toma"], u["dur"], u["pico"], u["nivel"], u["oido"])
