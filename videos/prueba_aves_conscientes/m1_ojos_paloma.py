# -*- coding: utf-8 -*-
"""Muestra 1 · «Ojos de paloma»: POV sensorial. Vista humana estrecha → parpadeo de membrana nictitante → panorámica
~340° con punto ciego y cabeceo «hold-and-thrust» → ultravioleta → campo magnético (hipótesis)."""
import cv2
import numpy as np

from comun import (FPS, H, W, Video, cubrir, fuente, img, sobre, suave, texto_rgba, vineta, grano)

DUR = 13.0
rng = np.random.default_rng(7)
A = cubrir(img("p1a.jpg"))
B = img("p1b.jpg")

# --- panorámica: B ensanchado con barril (ojo de pez) y cuñas de punto ciego en los bordes ---
ih, iw = B.shape[:2]
Bp = cv2.resize(B, (W, H), interpolation=cv2.INTER_CUBIC)
y, x = np.mgrid[0:H, 0:W].astype(np.float32)
nx, ny = (x - W / 2) / (W / 2), (y - H / 2) / (H / 2)
r2 = nx * nx * 0.55 + ny * ny * 0.45
k = 0.22
mapx = (nx / (1 + k * r2)) * (W / 2) * 0.93 + W / 2
mapy = (ny / (1 + k * r2)) * (H / 2) * 0.93 + H / 2
PAN = cv2.remap(Bp, mapx, mapy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
ciego = np.clip((np.abs(nx) - 0.86) / 0.14, 0, 1)
ciego = (1 - 0.92 * suave(ciego) ** 1.5)[..., None]
VIN = vineta(fuerza=0.35, radio=0.9).astype(np.float32)
VIN_H = vineta(fuerza=0.25).astype(np.float32)


def uv(f):
    """Visión con ultravioleta: falso color + comida (amarillos) que brilla."""
    R, G, Bc = f[..., 0], f[..., 1], f[..., 2]
    L = 0.3 * R + 0.55 * G + 0.15 * Bc
    t = L[..., None]
    c0, c1, c2 = (np.array([0.10, 0.02, 0.25], np.float32), np.array([0.75, 0.18, 0.85], np.float32),
                  np.array([0.80, 1.0, 1.0], np.float32))
    fc = np.where(t < 0.5, c0 + (c1 - c0) * (t / 0.5), c1 + (c2 - c1) * ((t - 0.5) / 0.5))
    cielo = np.clip((Bc - R) * 3, 0, 1)[..., None]
    fc = fc * (1 - cielo) + np.array([0.55, 0.25, 1.0], np.float32) * cielo * (0.6 + 0.4 * t)
    comida = np.clip((R - Bc - 0.18) * 5, 0, 1) * np.clip((R - 0.45) * 5, 0, 1) * np.clip((G - 0.3) * 4, 0, 1)
    comida[: int(H * 0.55)] = 0
    glow = cv2.GaussianBlur(comida, (0, 0), 14)[..., None]
    base = np.clip(fc * 0.8 + f * 0.2, 0, 1).astype(np.float32)
    luz = np.clip(glow * 2.2 + comida[..., None] * 0.9, 0, 1).astype(np.float32)
    return base, luz


UV_BASE, UV_LUZ = uv(PAN)
COL_LUZ = np.array([0.35, 1.0, 0.75], np.float32)


def campo(t):
    """Líneas del campo magnético: curvas tenues que respiran."""
    m = np.zeros((H, W), np.float32)
    xs = np.arange(0, W, 6)
    for i in range(9):
        y0 = 70 + i * 48
        ys = y0 + 26 * np.sin(xs / 260.0 + i * 0.7 + t * 0.8) + 10 * np.sin(xs / 90.0 - t * 1.3 + i)
        pts = np.stack([xs, ys], 1).astype(np.int32)
        cv2.polylines(m, [pts], False, 1.0, 2, cv2.LINE_AA)
    m = cv2.GaussianBlur(m, (0, 0), 1.2) + cv2.GaussianBlur(m, (0, 0), 6) * 1.5
    return m[..., None]


def etiqueta(lineas):
    def dib(d, im):
        f1, f2 = fuente("bahnschrift.ttf", 44), fuente("bahnschrift.ttf", 31)
        d.rectangle([0, 0, 7, 104], fill=(255, 255, 255, 220))
        d.text((22, 2), lineas[0], font=f1, fill=(255, 255, 255, 240))
        d.text((24, 60), lineas[1], font=f2, fill=(255, 255, 255, 190))
    return texto_rgba(980, 112, dib)


ET_H = etiqueta(["OJO HUMANO", "3 colores · unos 120° · todo a velocidad normal"])
ET_P = etiqueta(["OJO DE PALOMA", "casi 340° alrededor · solo un hueco ciego atrás"])
ET_U = etiqueta(["+ ULTRAVIOLETA", "un color que tú no tienes: la comida brilla"])
ET_M = etiqueta(["¿Y EL NORTE?", "posible: ver el campo magnético (hipótesis)"])


def membrana(f, p):
    """Parpadeo de la membrana nictitante: velo lechoso que barre de adelante (der.) hacia atrás (izq.)."""
    if p <= 0 or p >= 1:
        return f
    borde = W * (1.15 - 1.3 * p) if p < 0.5 else W * (1.15 - 1.3 * (1 - p))
    xx = np.arange(W, dtype=np.float32)
    a = np.clip((xx - borde) / 160, 0, 1)[None, :, None] if p < 0.5 else np.clip((xx - borde) / 160, 0, 1)[None, :, None]
    pq = cv2.resize(f, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    velo = cv2.resize(cv2.GaussianBlur(pq, (0, 0), 5), (W, H)) * 0.5 + np.array([0.85, 0.83, 0.78], np.float32) * 0.5
    return f * (1 - a * 0.92) + velo * a * 0.92


def cabeceo(t, t0):
    """Hold-and-thrust: quieto 0.45 s, empujón 0.15 s. Devuelve (zoom, desplazamiento_y) acumulados."""
    if t < t0:
        return 1.0, 0.0
    u = (t - t0) / 0.6
    n, fr = int(u), u - int(u)
    paso = 0.022
    n = min(n, 9)
    z = 1.0 + paso * n + (paso * suave((fr - 0.75) / 0.25) if fr > 0.75 else 0)
    dy = -6 * np.sin(np.pi * np.clip((fr - 0.75) / 0.25, 0, 1))
    return z, dy


v = Video("m1_ojos_paloma")
N = int(DUR * FPS)
for i in range(N):
    t = i / FPS
    if t < 2.6:  # vista humana: encuadre estrecho
        f = cv2.resize(A[160:160 + 760, 280:280 + 1350], (W, H))
        z = 1.0 + 0.03 * t
        M = cv2.getRotationMatrix2D((W / 2, H * 0.6), 0, z)
        f = cv2.warpAffine(f, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        f = f * VIN_H
        f = sobre(f, ET_H, 70, 900, suave(t / 0.5))
        if t > 2.0:
            f = membrana(f, (t - 2.0) / 0.6 * 0.5)
    else:
        z0, _ = cabeceo(t, 3.0)
        u_ = ((t - 3.0) / 0.6) % 1 if t >= 3.0 else 0
        nsub = 4 if u_ > 0.7 else 1
        pu = suave((t - 7.6) / 0.5) if t >= 7.6 else 0.0
        fuente_img = PAN if pu == 0 else PAN * (1 - pu) + UV_BASE * pu
        sub, subl = [], []
        for s_ in range(nsub):
            ts = t + s_ / (FPS * 4)
            z, dy = cabeceo(ts, 3.0)
            M = cv2.getRotationMatrix2D((W * 0.55, H * 0.86), 0, z)
            M[1, 2] += dy
            sub.append(cv2.warpAffine(fuente_img, M, (W, H), borderMode=cv2.BORDER_REFLECT))
            if pu > 0:
                subl.append(cv2.warpAffine(UV_LUZ, M, (W, H)))
        f = np.mean(sub, 0) if nsub > 1 else sub[0]
        if pu > 0:
            luz = (np.mean(subl, 0) if nsub > 1 else subl[0]).reshape(H, W, 1)
            f = np.clip(f + luz * COL_LUZ * pu * (0.75 + 0.25 * np.sin(t * 6)), 0, 1)
        if t >= 10.4:
            pm = suave((t - 10.4) / 0.8)
            f = np.clip(f + campo(t) * np.array([0.5, 1.0, 0.95], np.float32) * 0.55 * pm * (0.8 + 0.2 * np.sin(t * 5)), 0, 1)
        f = f * ciego * VIN
        if t < 7.4:
            f = sobre(f, ET_P, 70, 70, suave((t - 3.2) / 0.5))
        elif t < 10.3:
            f = sobre(f, ET_U, 70, 70, suave((t - 7.9) / 0.5))
        else:
            f = sobre(f, ET_M, 70, 70, suave((t - 10.6) / 0.5))
        if t < 3.2:
            f = membrana(f, 0.5 + (t - 2.6) / 0.6 * 0.5)
        if 7.0 <= t < 7.6:
            f = membrana(f, (t - 7.0) / 0.6)
        if t > 12.3:
            f = f * (1 - suave((t - 12.3) / 0.7))
    f = np.clip(f + grano(f.shape, 0.012, rng), 0, 1)
    v.put(f)
    for et, tt in (("vista humana", 1.5), ("membrana", 2.9), ("panorámica + punto ciego", 5.0), ("ultravioleta", 9.0),
                   ("campo magnético", 11.8)):
        if i == int(tt * FPS):
            v.guardar_cuadro(f, et)

v.cerrar([("llamada_domingo__plaza.mp3", 0, -4, ""),
          ("wow_estofado_poniente__aleteo.mp3", 2.3, -9, ""),
          ("estres_cuerpo__vidrio.mp3", 7.4, -8, "afade=t=in:d=0.6"),
          ("robotaller_4apps__lupa.mp3", 10.4, -14, "")], DUR)
print("ok", v.final)
