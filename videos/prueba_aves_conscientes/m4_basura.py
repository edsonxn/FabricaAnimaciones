# -*- coding: utf-8 -*-
"""Muestra 4 · «Hecha de basura»: stop-motion de una paloma construida con desechos urbanos. Animación de reemplazo a
12 dibujos/s (poses de Flow), «hervido» de cuadro, cámara que avanza a pasos, parpadeo de exposición."""
import cv2
import numpy as np

from comun import FPS, H, W, Video, cubrir, img, suave, grano, vineta

DUR = 13.0
rng = np.random.default_rng(11)
F32 = np.float32


def grade(a):
    a = np.clip(a * np.array([1.05, 1.0, 0.9], F32) + np.array([0.02, 0.01, -0.01], F32), 0, 1)
    return a


P = {k: grade(cubrir(img(f))) for k, f in
     (("base", "p4a.jpg"), ("mira1", "pose1.jpg"), ("mira2", "pose2.jpg"), ("pica1", "pose3.jpg"),
      ("pica2", "pose4.jpg"), ("otro", "p4b.jpg"))}
VIN = vineta(fuerza=0.45, radio=0.75).astype(F32)

# guion de dibujos (12 por segundo): lista de (pose, n_dibujos)
SEQ = []
SEQ += [("base", 2)] * 18                                  # 0-3 s quieta, solo hierve
SEQ += [("base", 2), ("mira1", 2), ("mira2", 2), ("mira1", 3)]  # gira la cabeza
SEQ += [("mira1", 2), ("mira2", 2)] * 6                     # mira a cámara (hervido)
PIQ = [("mira1", 2), ("pica1", 2), ("pica2", 3), ("pica1", 2)]
SEQ += PIQ * 4                                              # picotea la colilla
SEQ += [("otro", 2)] * 26                                   # otro plano
DIB = []
for pose, n in SEQ:
    DIB += [pose] * n
ND = len(DIB)
# micro-desplazamiento por dibujo (el hervido) y parpadeo de exposición
JX = rng.normal(0, 1.6, ND)
JY = rng.normal(0, 1.2, ND)
JR = rng.normal(0, 0.12, ND)
EXP = 1 + rng.normal(0, 0.018, ND)
EXP[rng.choice(ND, 5, replace=False)] *= 1.07
PICOS = []  # instantes de cada picotazo para el sonido
acc = 0
for pose, n in SEQ:
    if pose == "pica2":
        PICOS.append(acc / 12)
    acc += n

v = Video("m4_basura")
N = int(DUR * FPS)
for i in range(N):
    t = i / FPS
    d = min(int(t * 12), ND - 1)
    pose = DIB[d]
    paso = int(t * 12 / 4)  # la cámara avanza a pasos cada 4 dibujos
    if pose == "otro":
        t_o = [k for k in range(ND) if DIB[k] == "otro"][0]
        z = 1.18 - 0.012 * ((d - t_o) // 4)
        cx, cy = 0.55, 0.55
    else:
        z = 1.0 + 0.008 * paso
        cx, cy = 0.5, 0.5
    M = cv2.getRotationMatrix2D((W * cx, H * cy), JR[d], z)
    M[0, 2] += JX[d] + (W * 0.5 - W * cx) * (z - 1) * 0
    M[1, 2] += JY[d]
    f = cv2.warpAffine(P[pose], M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    f = f * EXP[d] * VIN
    f = f + grano(f.shape, 0.018, np.random.default_rng(d))  # grano fijo por dibujo, no por cuadro
    if t < 0.4:
        f = f * suave(t / 0.4)
    if t > 12.3:
        f = f * (1 - suave((t - 12.3) / 0.7))
    v.put(f)
    for et, tt in (("quieta (hierve)", 1.5), ("mira a cámara", 4.5), ("picotea", 7.3), ("otro plano", 11.0)):
        if i == int(tt * FPS):
            v.guardar_cuadro(f, et)

pistas = [("llamada_domingo__puerta_dia.mp3", 0, -6, ""), ("robotaller_mes1__desliza2.mp3", 3.0, -10, "")]
pistas += [("sonic_exe__clic.mp3", p, -4, "") for p in PICOS]
pistas += [("guason_fumado__basura.mp3", 9.9, -12, "")]
v.cerrar(pistas, DUR)
print("ok", v.final, "dibujos", ND, "picos", PICOS)
