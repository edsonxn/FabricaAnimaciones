# -*- coding: utf-8 -*-
"""Parche de audio/final.wav: tras «Escúchala.» (scene-132) la música baja 13 dB para que se oiga a Sellen dentro de la bola.
Ajusta por mínimos cuadrados cuánto pesan ambiente y música en ese tramo y lo vuelve a sumar con la música abajo.
Volver a correrlo SOLO tras una `mezcla` nueva (parte de audio/final.wav recién mezclado)."""
import os, numpy as np, soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR = 48000; A, B = 1126.35, 1137.45; F = .45
def lee(n):
    i = sf.info(n); assert i.samplerate == SR, i
    return sf.read(n, start=int(A * SR), stop=int(B * SR), always_2d=True)[0]
fin, amb, mus = lee("audio/final.wav"), lee("audio/ambiente.wav"), lee("audio/musica.wav")
c0, c1 = SR, len(fin) - SR                                            # sin los bordes (cola de la voz)
M = np.stack([amb[c0:c1].ravel(), mus[c0:c1].ravel()], 1)
(a, b), *_ = np.linalg.lstsq(M, fin[c0:c1].ravel(), rcond=None)
res = fin[c0:c1].ravel() - M @ np.array([a, b])
db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
print(f"ganancias: ambiente {a:.2f} · música {b:.2f} · resto {db(res):.1f} dB frente a {db(fin):.1f}")
print(f"antes: Sellen {db(a * amb):.1f} dB, música {db(b * mus):.1f} dB")
g = 10 ** (4 / 20)
nuevo = a * g * amb + b * 10 ** (-13 / 20) * mus
p = np.abs(nuevo).max()
if p > .83: nuevo *= .83 / p
print(f"ahora: tramo {db(nuevo):.1f} dB, pico {np.abs(nuevo).max():.2f}")
n = int(F * SR); w = np.ones(len(fin)); r = .5 - .5 * np.cos(np.linspace(0, np.pi, n)); w[:n] = r; w[-n:] = r[::-1]
sal = fin * (1 - w[:, None]) + nuevo * w[:, None]
with sf.SoundFile("audio/final.wav", "r+") as h:
    h.seek(int(A * SR)); h.write(sal.astype(np.float32))
