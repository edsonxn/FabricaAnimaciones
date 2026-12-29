# -*- coding: utf-8 -*-
"""Arma la plática de prueba con los tres repartos (versión 1, 2 y 3 de cada voz) → audio/prueba.wav + tiempos.json"""
import json, os, re, subprocess, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); D = A + "/audio/diseno/"; B = "C:/FabricaPesados/sfx_biblioteca/"; SR = 48000
def lee(p, af="anull"): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-af", af, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
N = dict(zog=5, roko=6, viejo=3)
def trozos(rol, v):
    p = f"{D}{rol}_{v}.mp3"; x = lee(p); e = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "silencedetect=n=-38dB:d=0.35", "-f", "null", "-"], capture_output=True, text=True).stderr
    H = list(zip(map(float, re.findall(r"silence_start: ([\d.]+)", e)), map(float, re.findall(r"silence_end: ([\d.]+)", e)))); H = sorted(sorted(H, key=lambda h: h[0] - h[1])[:N[rol] - 1])
    b = [0] + [h[1] for h in H]; f = [h[0] for h in H] + [len(x) / SR]; T = []
    for i, j in zip(b, f):
        s = x[int(max(0, i - .06) * SR):int((j + .12) * SR)]; k = int(.02 * SR); s[:k] *= np.linspace(0, 1, k); s[-k:] *= np.linspace(1, 0, k); T.append(s)
    g = .16 / np.sqrt(np.mean(np.concatenate(T)[np.abs(np.concatenate(T)) > .01] ** 2)); return [s * g for s in T]
def pico(x, a): return x / max(1e-6, np.abs(x).max()) * a
poc = pico(lee(B + "chinche_invierno__bonk_chi.mp3")[:SR], .8); ron = pico(lee(B + "robotaller_4apps__ronquido.mp3")[:int(2.4 * SR)], .35); ron[-4000:] *= np.linspace(1, 0, 4000); vie = pico(lee(B + "ramses_ii__viento_desierto.mp3"), .07)
# (quién, frase, pausa antes)
G = [("ron", 0, .5), ("viejo", 0, .2), ("roko", 0, .25), ("poc", 0, .05), ("zog", 0, .12), ("roko", 1, .25), ("zog", 1, .45), ("roko", 2, 1.1), ("viejo", 1, .5), ("roko", 3, .35), ("roko", 4, .9), ("zog", 2, .35), ("roko", 5, .5), ("zog", 3, .9), ("viejo", 2, 1.3), ("poc", 0, .35), ("zog", 4, .06)]
TX = dict(viejo=["En mis tiempos, los peones se despertaban solos.", "Nadie la lee.", "Hmm. Tiene sentido."], roko=["¡Despierta, peón!", "Es la misión.", "No.", "Para que cortes leña.", "¿Y para qué es tanta leña?", "¿Y para qué tantos garrotes?"], zog=["¡Ay! ¿Por qué me pegas?", "¿La leíste?", "Para hacer garrotes.", "Para despertarme.", "¡Ay!"])
S = np.zeros(SR * 150, np.float32); t = .8; L = []
for v in (1, 2, 3):
    V = {r: trozos(r, v) for r in N}; t0 = t; t += .8
    for q, i, p in G:
        t += p; s = dict(poc=poc, ron=ron).get(q); s = V[q][i] if s is None else s; k = int(t * SR); S[k:k + len(s)] += s
        if q in TX: L.append(dict(v=v, q=q, a=t, b=t + len(s) / SR, t=TX[q][i]))
        t += (.12 if q == "poc" else len(s) / SR)
    t += 1; L.append(dict(v=v, q="_", a=t0, b=t, t="")); t += .6
S = S[:int(t * SR)]; S += np.resize(vie, len(S)); np.clip(S, -.97, .97, S)
import soundfile as sf; sf.write(A + "/audio/prueba.wav", S, SR); json.dump(L, open(A + "/audio/tiempos.json", "w", encoding="utf8"), ensure_ascii=False, indent=0)
for v in (1, 2, 3): print(v, [f"{x['q']}:{x['b'] - x['a']:.1f}" for x in L if x["v"] == v])
print(round(t, 1), "s")
