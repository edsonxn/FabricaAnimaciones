# -*- coding: utf-8 -*-
"""Golpes reales de la canción (el grupo toca en vivo: el tempo baja de 185 a 177, así que NO se usa un bpm fijo).
Escribe golpes.json: tramo elegido, y los tiempos de cada golpe de bajo en segundos del video."""
import json, librosa, numpy as np
SR, H, N0, N = 22050, 64, 73, 48            # empieza en el golpe 73 y dura 48 (12 compases de 4): el par de puntos que mejor empalma en bucle
y, sr = librosa.load("fuente/la_clika_acelerada.wav", sr=SR)
op = librosa.onset.onset_strength(y=librosa.effects.percussive(y, margin=2), sr=sr, hop_length=128)
_, b = librosa.beat.beat_track(onset_envelope=op, sr=sr, hop_length=128, start_bpm=183, tightness=200, units="time", trim=False)
S = np.abs(librosa.stft(y, n_fft=1024, hop_length=H)); f = librosa.fft_frequencies(sr=sr, n_fft=1024)
e = S[(f > 40) & (f < 170)].sum(0); d = np.maximum(0, np.diff(np.log1p(e), prepend=0)); t = np.arange(len(d)) * H / sr
bajo = []
for i in range(N0 - 2, N0 + N + 3):          # el bajo cae a media distancia entre dos tarolazos: se busca su ataque ahí
    c = (b[i] + b[i + 1]) / 2; m = abs(t - c) < .075; bajo.append(float(np.sum(t[m] * d[m] ** 2) / np.sum(d[m] ** 2)))
bajo = np.array(bajo); k = np.arange(len(bajo)); liso = np.polyval(np.polyfit(k, bajo, 5), k)
print("desvío del ajuste (ms):", np.round((bajo - liso) * 1000).astype(int).tolist())
bajo = .5 * bajo + .5 * liso
ini, fin = bajo[2] - .03, bajo[2 + N] - .03
json.dump(dict(inicio=round(ini, 4), fin=round(fin, 4), golpes=[round(x - ini, 4) for x in bajo]), open("golpes.json", "w"))
print("tramo %.3f-%.3f = %.3f s · bpm %.1f a %.1f" % (ini, fin, fin - ini, 60 / np.diff(liso)[2], 60 / np.diff(liso)[-3]))
