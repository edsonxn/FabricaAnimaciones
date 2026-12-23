# -*- coding: utf-8 -*-
"""Comprueba el MASTER terminado: a) el cuerpo baja con el bajo de la canción (medido en el mp4, no en el código), b) negros y congelados, c) empalme del bucle."""
import json, subprocess, numpy as np
FF = r"C:\ffmpeg\bin\ffmpeg.exe"; M = "salida/wow_baile_clika_MASTER.mp4"; W, H, FPS = 270, 480, 60
v = np.frombuffer(subprocess.run([FF, "-v", "error", "-i", M, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout, np.uint8).reshape(-1, H, W, 3).astype(np.int16)
a = np.frombuffer(subprocess.run([FF, "-v", "error", "-i", M, "-ac", "1", "-ar", "22050", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
print("cuadros", len(v), "audio %.3f s" % (len(a) / 22050))
import librosa
S = np.abs(librosa.stft(a, n_fft=1024, hop_length=64)); f = librosa.fft_frequencies(sr=22050, n_fft=1024); d = np.maximum(0, np.diff(np.log1p(S[(f > 40) & (f < 170)].sum(0)), prepend=0)); ta = np.arange(len(d)) * 64 / 22050
G = json.load(open("golpes.json"))["golpes"]; gx = np.arange(len(G)) - 2
def fase(s, t, m): p = np.interp(t[m], G, gx); z = np.sum((s[m] - s[m].mean()) * np.exp(-2j * np.pi * p)); return np.angle(z) / (2 * np.pi), abs(z) / (np.abs(s[m] - s[m].mean()).sum() + 1e-9)
tv = np.arange(len(v)) / FPS; yy = np.arange(H)[:, None]
blanco = (v.min(3) > 235) & (yy > 152) & (yy < 306); cy = (blanco * yy).sum((1, 2)) / np.maximum(blanco.sum((1, 2)), 1)      # orilla blanca del sticker grande: sube y baja con el cuerpo
T = lambda b: float(np.interp(b, gx, G))
for n, i, j in [("orco", 0, 7.4), ("murloc", 9, 15.4), ("tauren", 17, 19.4), ("elfa", 21, 23.4), ("enano", 25, 27.4), ("no-muerto", 29, 31.2)]:
    # signo: fase() da −p0; cerca de 0 = en el golpe
    m = (tv >= T(i)) & (tv <= T(j)); ma = (ta >= T(i)) & (ta <= T(j)); fv, k = fase(cy, tv, m); fa, ka = fase(d, ta, ma); dif = ((fv - fa + .5) % 1 - .5)
    print(f"{n:10s} cuerpo abajo {fv:+.2f} golpe (claridad {k:.2f}) · bajo {fa:+.2f} (claridad {ka:.2f}) · desfase {dif * 330:+.0f} ms")
vf = v[:, 296:330]; verde = (vf[..., 1] > vf[..., 0] + 15) & (vf[..., 1] > vf[..., 2] + 15); xx = np.arange(W); c = verde.sum((1, 2)) + 1e-9; mx = (verde * xx).sum((1, 2)) / c
ab = np.sqrt(np.maximum((verde * xx ** 2).sum((1, 2)) / c - mx ** 2, 0)); m = (tv >= T(0)) & (tv <= T(7.4)); fv, k = fase(ab, tv, m); print(f"orco       pies más abiertos {fv:+.2f} golpe (claridad {k:.2f})")
mov = np.abs(np.diff(v, axis=0)).mean((1, 2, 3)); print("brillo mínimo %.0f · movimiento mínimo entre cuadros %.2f · cuadros iguales %d" % (v.mean((1, 2, 3)).min(), mov.min(), (mov < .05).sum()))
print("empalme fin→inicio %.2f (movimiento normal: mediana %.2f, máx %.2f)".replace("→", " a ") % (np.abs(v[0] - v[-1]).mean(), np.median(mov), mov.max()))
print(subprocess.run([FF, "-hide_banner", "-i", M, "-vf", "blackdetect=d=0.03,freezedetect=n=-60dB:d=0.1", "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Press")[-1][-700:])
