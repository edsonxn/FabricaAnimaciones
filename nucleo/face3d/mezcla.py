# -*- coding: utf-8 -*-
"""Kit Face 3D: mezcla = voz + música bajo la voz + los SFX que el propio reel.js declaró (codigo/sfx.json, lo escribe render.py --revisa).
  python nucleo/face3d/mezcla.py <v> [--mus -15 -21] [--final]   → audio/mezcla.wav ; --final une con el mudo → salida/<v>_MASTER.mp4
Los SFX se buscan en videos/<v>/sfx/<n>.mp3 (o .wav); el que falte se dice, no se calla."""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
v = sys.argv[1]; V = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "videos", v)); SR = 48000
FX = json.load(open(os.path.join(V, "codigo", "sfx.json"), encoding="utf-8")); TI = json.load(open(os.path.join(V, "codigo", "tiempos.json"), encoding="utf-8"))
a = sys.argv; hueco, bajo = (float(a[a.index("--mus") + 1]), float(a[a.index("--mus") + 2])) if "--mus" in a else (-15, -21)
mudo = os.path.join(V, "salida", v + "_mudo.mp4"); db = lambda x: 10 ** (x / 20)
DUR = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mudo], capture_output=True, text=True).stdout) if os.path.exists(mudo) else TI["dur"] + 1.6
N = int(DUR * SR)
def leer(p): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
voz = leer(os.path.join(V, "audio", "voz_reel.wav")); P = np.zeros((N, 2), np.float32); n = min(N, len(voz)); P[:n] += voz[:n]
k = int(.25 * SR); env = np.convolve(np.pad(np.abs(voz[:, 0]), (0, max(0, N - len(voz))))[:N][::16], np.ones(k // 16) / (k // 16), "same"); habla = np.interp(np.arange(N), np.arange(len(env)) * 16, np.clip(env / .02, 0, 1))
mus = leer(os.path.join(V, "audio", "musica.mp3")); mus = np.concatenate([mus] * (N // max(1, len(mus)) + 1))[:N] if len(mus) < N else mus[:N]
s = np.arange(N) / SR; P += mus * (db(hueco + (bajo - hueco) * habla) * np.clip(s / .6, 0, 1) * np.clip((DUR - s) / 2, 0, 1))[:, None].astype(np.float32)
S, falta = {}, set()
for f in FX:
    if f["n"] not in S:
        r = [q for q in (os.path.join(V, "sfx", f["n"] + x) for x in (".mp3", ".wav")) if os.path.exists(q)]; S[f["n"]] = leer(r[0]) if r else None
    x = S[f["n"]]; i = int(f["t"] * SR)
    if x is None: falta.add(f["n"]); continue
    if 0 <= i < N:
        x = x / max(1e-6, np.abs(x).max()); j = min(N, i + len(x)); x = x[:j - i]      # todos al mismo pico: «v» manda
        if len(x) > SR: x = x * (1 - .5 * habla[i:j] * np.clip((np.arange(len(x)) / SR - .25) / .2, 0, 1))[:, None].astype(np.float32)   # la cola larga se agacha bajo la voz
        P[i:j] += x * db(f["v"] + 8)
pico = float(np.abs(P).max()); P *= min(1, .97 / pico); out = os.path.join(V, "audio", "mezcla.wav"); sf.write(out, P, SR); print(f"mezcla {DUR:.2f} s · pico {pico:.2f} · {len(FX)} sfx · faltan: {sorted(falta) or 'ninguno'}")
if "--final" in a:
    M = os.path.join(V, "salida", v + "_MASTER.mp4"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mudo, "-i", out, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-15:TP=-1.5:LRA=9", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", M], check=True); print("MASTER", M)
