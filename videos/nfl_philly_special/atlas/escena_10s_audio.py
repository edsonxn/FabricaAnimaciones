# -*- coding: utf-8 -*-
"""Sonido de la escena de 10 s [Tlacuache 21-dic-2026]: voz de Hank YA grabada (voz/final), efectos del video y golpes sintetizados.
  python atlas/escena_10s_audio.py  → previews/mejora_10s/audio.wav"""
import os
import subprocess

import numpy as np

V = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); SR = 48000; N = SR * 10
FF = r"C:\ffmpeg\bin\ffmpeg.exe"


def lee(p, ini=0.0, dur=None):
    a = [FF, "-v", "error", "-ss", str(ini)] + (["-t", str(dur)] if dur else []) + ["-i", os.path.join(V, p), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def pon(mix, s, t, g=1.0, ent=.01, sal=.05, pan=0.0):
    n = len(s); e, f = int(ent * SR), int(sal * SR); s = s * g
    s[:e] *= np.linspace(0, 1, e)[:, None]; s[-f:] *= np.linspace(1, 0, f)[:, None]
    s = s * np.array([1 - max(pan, 0), 1 + min(pan, 0)]); i = int(t * SR); m = min(n, N - i); mix[i:i + m] += s[:m]


def grave(f0, f1, dur, k):                       # golpe de grave que cae
    t = np.arange(int(dur * SR)) / SR; f = f1 + (f0 - f1) * np.exp(-t * 9)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * k); return np.stack([x, x], 1).astype(np.float32)


def aire(dur, pico, seed=3):                     # ruido filtrado que barre (balón en el aire)
    n = int(dur * SR); r = np.random.default_rng(seed).normal(size=(n, 2)); F = np.fft.rfft(r, axis=0); fr = np.fft.rfftfreq(n, 1 / SR)
    F *= np.exp(-((np.log2(np.maximum(fr, 20) / 900)) ** 2) / 1.4)[:, None]; x = np.fft.irfft(F, n, axis=0); x /= np.abs(x).max()
    u = np.linspace(0, 1, n); return (x * (np.exp(-((u - pico) / .22) ** 2) * (.75 + .25 * np.sin(u * 2 * np.pi * 13)))[:, None]).astype(np.float32)


fx = np.zeros((N, 2), np.float32); voz = np.zeros((N, 2), np.float32)
amb = np.zeros((N, 2), np.float32); mu = lee("sfx/multitud.mp3")
pon(amb, mu.copy(), 0, .30, .3, 1.2); pon(amb, mu.copy(), 6.4, .42, 1.2, .3)
# el ambiente se hunde durante el pase en cámara lenta y vuelve de golpe en la atrapada
t = np.arange(N) / SR; amb *= np.interp(t, [0, 4.9, 5.5, 7.6, 7.8, 10], [1, 1, .28, .22, 1.25, 1.1])[:, None]
pon(fx, lee("sfx/snap.mp3"), .66, 1.0); pon(fx, lee("sfx/balon.mp3"), 1.72, .75, pan=-.2); pon(fx, lee("sfx/balon.mp3"), 3.80, .7, pan=-.1)
pon(fx, lee("sfx/balon.mp3"), 7.70, 1.0); pon(fx, lee("sfx/rugido.mp3"), 7.74, .50, .12, .4)
pon(fx, aire(2.5, .62), 5.2, .42, pan=.15); pon(fx, aire(1.0, .5, 5), .75, .30); pon(fx, aire(.95, .5, 8), 2.95, .30)
pon(fx, grave(95, 42, .9, 5), .68, .50); pon(fx, grave(110, 34, 1.6, 3.2), 7.74, .85)
for k in range(4): pon(fx, grave(58, 44, .32, 14), 5.35 + k * .58, .34)               # latido en la cámara lenta
for a, i, d, tt in (("jugada_1", 2.06, 1.84, .04), ("jugada_4", 3.52, 2.60, 2.50), ("jugada_10", 2.70, 1.52, 5.28), ("jugada_11", 3.19, 0.82, 8.02)):
    pon(voz, lee(f"voz/final/{a}.wav", i, d), tt, 1.0, .02, .06)
voz *= 1.05 / np.abs(voz).max()
env = np.convolve(np.abs(voz).max(1), np.ones(4800) / 4800, "same"); duck = 1 - .68 * np.clip(env / .05, 0, 1)
mix = voz + (amb + fx * .8) * duck[:, None]; mix[-int(.35 * SR):] *= np.linspace(1, 0, int(.35 * SR))[:, None]
sal = os.path.join(V, "previews", "mejora_10s", "audio.wav"); os.makedirs(os.path.dirname(sal), exist_ok=True)
subprocess.run([FF, "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.2:LRA=11", "-ar", "48000", sal], input=mix.astype(np.float32).tobytes(), check=True)
print(sal)
