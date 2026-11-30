# -*- coding: utf-8 -*-
"""Muestra 5 · «Vitral»: la epopeya de la paloma en un vitral vivo. La luz del sol pasa por el vidrio (nubes que
cruzan), rayos de luz con polvo flotando, y la cámara viaja de la paloma santa al medallón de la paloma de guerra."""
import cv2
import numpy as np

from comun import FPS, H, W, Video, cubrir, img, suave, grano

DUR = 13.0
rng = np.random.default_rng(5)
F32 = np.float32
V = cubrir(img("p5a.jpg")).astype(F32)

# máscara de vidrio: lo saturado/luminoso dentro de la ventana (la piedra y el plomo quedan fuera)
hsv = cv2.cvtColor(V, cv2.COLOR_RGB2HSV)
sat, val = hsv[..., 1], hsv[..., 2]
VID = np.clip((val - 0.22) * 4, 0, 1) * np.clip((sat - 0.12) * 4 + (val - 0.75) * 4, 0, 1)
VID = cv2.GaussianBlur(VID.astype(F32), (0, 0), 1.0)
VID3 = VID[..., None]

# ruido de nubes (grande, se desplaza)
NUBE = cv2.resize(rng.random((9, 30)).astype(F32), (W * 3, H), interpolation=cv2.INTER_CUBIC)
NUBE = cv2.GaussianBlur(NUBE, (0, 0), 60)
NUBE = (NUBE - NUBE.min()) / (NUBE.max() - NUBE.min())

# polvo: partículas
NP = 260
PX = rng.uniform(0, W, NP).astype(F32)
PY = rng.uniform(0, H, NP).astype(F32)
PV = rng.uniform(4, 16, NP).astype(F32)
PS = rng.uniform(1.0, 2.6, NP).astype(F32)
PF = rng.uniform(0, 6.28, NP).astype(F32)

# puntos de la cámara (fracciones): paloma santa y medallón de la paloma de guerra (arriba-izq.)
SANTA = (0.50, 0.36)
GUERRA = (0.235, 0.44)


def camara(t):
    if t < 5.5:
        p = suave(t / 5.5)
        return 0.5 + (SANTA[0] - 0.5) * p, 0.5 + (SANTA[1] - 0.5) * p, 1.0 + 0.9 * p
    if t < 9.0:
        p = suave((t - 5.5) / 3.5)
        return SANTA[0] + (GUERRA[0] - SANTA[0]) * p, SANTA[1] + (GUERRA[1] - SANTA[1]) * p, 1.9 + 0.5 * p
    p = suave((t - 9.0) / 4.0)
    return GUERRA[0] + (0.5 - GUERRA[0]) * p, GUERRA[1] + (0.5 - GUERRA[1]) * p, 2.4 - 1.3 * p


def rayos(brillo, cx, cy):
    """Rayos de luz: desenfoque radial del vidrio iluminado hacia el espectador (centro abajo)."""
    pequeno = cv2.resize(brillo, (W // 3, H // 3))
    acc = np.zeros_like(pequeno)
    for k in range(10):
        s = 1 + k * 0.045
        M = cv2.getRotationMatrix2D((cx / 3, cy / 3), 0, s)
        acc += cv2.warpAffine(pequeno, M, (W // 3, H // 3)) * (1 - k / 11)
    acc = cv2.GaussianBlur(acc, (0, 0), 3) / 6.0
    return cv2.resize(acc, (W, H))


v = Video("m5_vitral")
N = int(DUR * FPS)
for i in range(N):
    t = i / FPS
    # luz del sol a través del vidrio: nubes que pasan + golpe de sol sobre el medallón de guerra (6-10 s)
    off = int(t * 140) % (W * 2)
    nube = NUBE[:, off:off + W]
    gan = 0.55 + 0.75 * nube
    yy, xx = np.ogrid[0:H, 0:W]
    foco = np.exp(-(((xx / W - GUERRA[0]) / 0.12) ** 2 + ((yy / H - GUERRA[1]) / 0.2) ** 2)).astype(F32)
    gan = gan + foco * 0.9 * suave((t - 6.0) / 1.5) * (1 - suave((t - 10.5) / 1.5))
    gan3 = gan[..., None]
    f = V * (1 - VID3) * 0.85 + V * VID3 * gan3
    brillo = (V * VID3 * gan3).mean(-1)
    bloom = cv2.GaussianBlur(V * VID3 * gan3, (0, 0), 18) * 0.55
    f = f + bloom
    # cámara
    cx, cy, z = camara(t)
    M = cv2.getRotationMatrix2D((cx * W, cy * H), 0, z)
    M[0, 2] += W / 2 - cx * W
    M[1, 2] += H / 2 - cy * H
    f = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    br = cv2.warpAffine(brillo, M, (W, H), flags=cv2.INTER_LINEAR)
    ry = rayos(np.clip(br - 0.35, 0, 1), W / 2, H * 1.25)
    col_ry = np.array([1.0, 0.86, 0.62], F32)
    f = f + ry[..., None] * col_ry * 0.9
    # polvo que flota en los rayos
    px = (PX + np.sin(t * 0.6 + PF) * 18) % W
    py = (PY - PV * t) % H
    capa = np.zeros((H, W), F32)
    for x_, y_, s_ in zip(px.astype(int), py.astype(int), PS):
        cv2.circle(capa, (x_, y_), int(s_), 1.0, -1, cv2.LINE_AA)
    capa = cv2.GaussianBlur(capa, (0, 0), 1.2)
    f = f + (capa * np.clip(ry * 2.5, 0, 1))[..., None] * col_ry * 0.8
    f = f + grano(f.shape, 0.01, rng)
    if t < 0.6:
        f = f * suave(t / 0.6)
    if t > 12.2:
        f = f * (1 - suave((t - 12.2) / 0.8))
    v.put(f)
    for et, tt in (("vitral completo", 1.0), ("paloma santa", 5.4), ("viaje", 7.0), ("paloma de guerra", 9.0),
                   ("regreso", 12.0)):
        if i == int(tt * FPS):
            v.guardar_cuadro(f, et)

v.cerrar([("heredera_cap2__viento.mp3", 0, -16, ""),
          ("duelo_cuerpo__campana.mp3", 0.3, -5, "aecho=0.8:0.7:400|900:0.35|0.2"),
          ("wow_estofado_poniente__aleteo.mp3", 4.6, -10, "aecho=0.8:0.8:300|700:0.4|0.25"),
          ("despertar_3am__peldano.mp3", 6.2, -6, ""),
          ("er_miquella_atrocidades__campana.mp3", 9.2, -14, "")], DUR)
print("ok", v.final)
