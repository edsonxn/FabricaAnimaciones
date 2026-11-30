# -*- coding: utf-8 -*-
"""Muestra 3 · «Partitura urbana»: el mundo de un zanate es SONIDO. Espectrograma real (STFT de las mismas pistas que
se oyen): el tráfico es niebla gris abajo, el canto del zanate son cintas de luz por encima del ruido. El ave en el
cable «escribe» su canto en el cabezal y la partitura corre hacia la izquierda."""
import os
import subprocess

import cv2
import numpy as np
from scipy.io import wavfile

from comun import FPS, H, W, SAL, SFX, Video, fuente, img, sobre, suave, texto_rgba

DUR = 13.0
SR = 48000
F32 = np.float32
TMP = os.path.join(SAL, "_m3")
os.makedirs(TMP, exist_ok=True)


def pista(salida, partes):
    args = ["ffmpeg", "-y", "-loglevel", "error"]
    fil = []
    for k, (arch, ini, db) in enumerate(partes):
        args += ["-i", os.path.join(SFX, arch)]
        ms = int(ini * 1000)
        fil.append(f"[{k}:a]aresample={SR},aformat=channel_layouts=mono,volume={db}dB,adelay={ms}[a{k}]")
    fil.append("".join(f"[a{k}]" for k in range(len(partes))) + f"amix=inputs={len(partes)}:normalize=0,"
               f"apad,atrim=0:{DUR}[o]")
    subprocess.run(args + ["-filter_complex", ";".join(fil), "-map", "[o]", "-ar", str(SR), salida], check=True)
    return wavfile.read(salida)[1].astype(F32)


TRA = pista(os.path.join(TMP, "trafico.wav"), [("llamada_domingo__auto_lucia.mp3", 0, 6),
                                                ("estres_cuerpo__camion.mp3", 3.5, -2),
                                                ("llamada_domingo__hospital_ext.mp3", 0.5, -4)])
ZAN = pista(os.path.join(TMP, "zanates.wav"), [("la_sena__zanates.mp3", 1.6, 0), ("la_sena__zanates.mp3", 7.2, 0)])

# ---------- STFT: una columna por cuadro de video ----------
NFFT, HOP = 4096, SR // FPS
win = np.hanning(NFFT).astype(F32)


def stft(x):
    x = np.pad(x, (NFFT // 2, NFFT))
    n = int(DUR * FPS)
    cols = np.stack([np.abs(np.fft.rfft(x[k * HOP:k * HOP + NFFT] * win)) for k in range(n)], 1)
    return 20 * np.log10(cols + 1e-6)


ST, SZ = stft(TRA), stft(ZAN)
freqs = np.fft.rfftfreq(NFFT, 1 / SR)
Y_BAJO, Y_ALTO = H - 250, 120
F_MIN, F_MAX = 90.0, 11000.0
ys = np.arange(Y_ALTO, Y_BAJO)
f_de_y = F_MIN * (F_MAX / F_MIN) ** ((Y_BAJO - ys) / (Y_BAJO - Y_ALTO))
idx = np.clip(np.searchsorted(freqs, f_de_y), 0, len(freqs) - 1)


def norm(S, piso, rango):
    return np.clip((S[idx] - piso) / rango, 0, 1)


ref = max(ST.max(), SZ.max())
NT = norm(ST, ref - 62, 50) ** 1.3
NZ = norm(SZ, ref - 58, 42) ** 1.1
# techo del ruido: frecuencia más alta donde el tráfico promedio aún pesa
perfil = NT.mean(1)
y_techo = Y_ALTO + int(np.argmax(perfil > 0.18))
ENERGIA_Z = NZ.mean(0)
ENERGIA_Z = ENERGIA_Z / (ENERGIA_Z.max() + 1e-6)

# color por altura para el canto: ámbar (grave) → turquesa (agudo)
tt = ((Y_BAJO - ys) / (Y_BAJO - Y_ALTO)).astype(F32)[:, None]
COL_Z = (np.array([1.0, 0.62, 0.18], F32) * (1 - tt) + np.array([0.25, 0.95, 0.9], F32) * tt)
COL_T = np.array([0.50, 0.53, 0.58], F32)

# ---------- fondo: partitura nocturna ----------
FONDO = np.ones((H, W, 3), F32) * np.array([0.035, 0.045, 0.085], F32)
gy = np.linspace(0, 1, H, dtype=F32)[:, None, None]
FONDO = FONDO + gy * np.array([0.02, 0.01, 0.03], F32)
for g0 in (170, 420):
    for k in range(5):
        y_ = g0 + k * 30
        FONDO[y_:y_ + 1, :] += 0.05
CLAVE = texto_rgba(200, 260, lambda d, im: d.text((10, -40), "𝄞", font=fuente("seguisym.ttf", 230),
                                                   fill=(255, 255, 255, 40)))
FONDO = sobre(FONDO, CLAVE, 30, 120)
CLAVE2 = texto_rgba(200, 260, lambda d, im: d.text((10, -40), "𝄞", font=fuente("seguisym.ttf", 230),
                                                    fill=(255, 255, 255, 40)))
FONDO = sobre(FONDO, CLAVE2, 30, 370)

# ---------- el zanate (silueta de Flow) ----------
P3 = img("p3a.jpg")
osc = (P3.mean(-1) < 0.45).astype(F32)
filas = osc.mean(1)
cable = filas > 0.6
y_cable = int(np.median(np.where(cable)[0])) if cable.any() else int(P3.shape[0] * 0.62)
m = osc.copy()
m[cable] = 0
m[:, :] = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
yy_, xx_ = np.where(m > 0)
x0b, x1b, y0b, y1b = xx_.min(), xx_.max(), yy_.min(), yy_.max()
ALFA = osc[y0b:y1b + 1, x0b:x1b + 1]
esc = 330 / ALFA.shape[0]
ALFA = cv2.resize(ALFA, None, fx=esc, fy=esc, interpolation=cv2.INTER_AREA)
pico_x = int(np.where(ALFA[: ALFA.shape[0] // 3].max(0) > 0.5)[0].min())  # punta del pico (lado izq.)
pico_y = int(np.where(ALFA[:, pico_x] > 0.5)[0].mean())
cable_en_ave = int((y_cable - y0b) * esc)
Y_CABLE = H - 110
CAB = int(W * 0.70)  # cabezal
AVE_X = CAB - pico_x + 6
AVE_Y = Y_CABLE - cable_en_ave
BORDE = cv2.GaussianBlur(ALFA, (0, 0), 9)

PX_POR_CUADRO = 6
ETQ = {}
fl, fs = fuente("bahnschrift.ttf", 30), fuente("consola.ttf", 20)
ETQ["ruido"] = texto_rgba(560, 46, lambda d, im: d.text((0, 0), "ruido de la ciudad", font=fl, fill=(200, 205, 215, 230)))
ETQ["canto"] = texto_rgba(760, 46, lambda d, im: d.text((0, 0), "canto del zanate · más agudo que el tráfico",
                                                          font=fl, fill=(255, 210, 140, 240)))
ETQ["techo"] = texto_rgba(360, 36, lambda d, im: d.text((0, 0), "techo del ruido", font=fs, fill=(220, 220, 230, 200)))
ETQ["hz"] = []
for hz in (250, 1000, 4000, 8000):
    y_ = Y_BAJO - (Y_BAJO - Y_ALTO) * np.log(hz / F_MIN) / np.log(F_MAX / F_MIN)
    txt = f"{hz // 1000} kHz" if hz >= 1000 else f"{hz} Hz"
    ETQ["hz"].append((int(y_), texto_rgba(140, 30, lambda d, im, txt=txt: d.text((0, 0), txt, font=fs,
                                                                                    fill=(150, 160, 180, 200)))))

v = Video("m3_partitura")
N = int(DUR * FPS)
hist = np.zeros((Y_BAJO - Y_ALTO, CAB, 3), F32)
glow_hist = np.zeros_like(hist)
for i in range(N):
    t = i / FPS
    # nueva columna en el cabezal
    col = NT[:, i:i + 1] * COL_T * 0.9 + NZ[:, i:i + 1] * COL_Z * 1.25
    hist = np.roll(hist, -PX_POR_CUADRO, axis=1)
    hist[:, -PX_POR_CUADRO:] = col[:, None, :] if col.ndim == 2 else col
    f = FONDO.copy()
    zona = f[Y_ALTO:Y_BAJO, :CAB]
    capa = hist
    glow = cv2.GaussianBlur(capa, (0, 0), 7)
    f[Y_ALTO:Y_BAJO, :CAB] = np.clip(zona + capa + glow * 0.9, 0, 1.4)
    # techo del ruido (línea punteada)
    for xq in range(60, CAB, 28):
        f[y_techo:y_techo + 2, xq:xq + 14] += 0.18
    # cabezal
    f[Y_ALTO - 20:Y_BAJO + 10, CAB - 1:CAB + 1] += 0.25
    e = ENERGIA_Z[i]
    f[Y_ALTO:Y_BAJO, CAB - 8:CAB + 8] += (cv2.GaussianBlur(NZ[:, i:i + 1].repeat(16, 1), (0, 0), 4)[..., None]
                                          * COL_Z[:, None, :] * 1.5)
    # cable y ave
    cv2.line(f, (0, Y_CABLE), (W, Y_CABLE + 6), (0.02, 0.02, 0.03), 4, cv2.LINE_AA)
    bob = -int(10 * e)
    ah, aw = ALFA.shape
    ay, ax = AVE_Y + bob, AVE_X
    reg = f[ay:ay + ah, ax:ax + aw]
    hh, ww = reg.shape[:2]
    a3 = ALFA[:hh, :ww, None]
    b3 = BORDE[:hh, :ww, None]
    reg[:] = reg * (1 - np.clip(b3 * 1.5, 0, 1) * 0) + b3 * np.array([1.0, 0.6, 0.2], F32) * 0.55 * e
    reg[:] = reg * (1 - a3) + a3 * np.array([0.01, 0.01, 0.02], F32)
    # etiquetas
    f = sobre(f, ETQ["ruido"], 90, Y_BAJO - 70, suave((t - 0.8) / 0.6))
    f = sobre(f, ETQ["canto"], 260, Y_ALTO + 8, suave((t - 3.2) / 0.6))
    f = sobre(f, ETQ["techo"], 60, y_techo - 30, suave((t - 5.0) / 0.6))
    for y_, c in ETQ["hz"]:
        f = sobre(f, c, CAB + 22, y_ - 12, 0.8)
    if t < 0.5:
        f = f * suave(t / 0.5)
    if t > 12.3:
        f = f * (1 - suave((t - 12.3) / 0.7))
    v.put(np.clip(f, 0, 1))
    for et, tt in (("ruido solo", 1.4), ("primer canto", 3.6), ("canto sobre el techo", 5.5), ("segundo canto", 9.0),
                   ("final", 12.0)):
        if i == int(tt * FPS):
            v.guardar_cuadro(np.clip(f, 0, 1), et)

# la mezcla que se oye = las MISMAS pistas del espectrograma
v.cerrar([(os.path.join(TMP, "trafico.wav"), 0, 0, ""), (os.path.join(TMP, "zanates.wav"), 0, 0, "")], DUR)
print("ok", v.final, "techo y", y_techo)
