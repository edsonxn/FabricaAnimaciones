"""Ajusta yaw/pitch/fov/altura de la cámara de pack.png (49.16, y, 0.72) contra el icono del juego (unknown_pack.png gris)."""
import math, json, sys
import numpy as np
from numba import njit, prange
from PIL import Image
T = np.load("voxel/_pack.npy")                       # x0=0, z0=-128
R = np.asarray(Image.open("../../_kit_atlas3d/modelos_mc/programmer_art/assets/minecraft/textures/misc/unknown_pack.png").convert("L")).astype(float)


@njit(cache=True)
def rayo(T, ex, ey, ez, dx, dy, dz, tmax=170.0):
    p = (ex, ey, ez); d = (dx, dy, dz); q = [int(np.floor(ex)), int(np.floor(ey)), int(np.floor(ez))]
    tm = [0.0, 0.0, 0.0]; dt = [0.0, 0.0, 0.0]; st = [0, 0, 0]
    for a in range(3):
        st[a] = 1 if d[a] > 0 else -1
        if abs(d[a]) < 1e-9: tm[a] = 1e9; dt[a] = 1e9
        else: tm[a] = (q[a] + (1 if d[a] > 0 else 0) - p[a]) / d[a]; dt[a] = abs(1 / d[a])
    while True:
        a = 0
        if tm[1] < tm[a]: a = 1
        if tm[2] < tm[a]: a = 2
        t = tm[a]; q[a] += st[a]; tm[a] += dt[a]
        if t > tmax or q[0] < 0 or q[0] >= T.shape[0] or q[2] < 0 or q[2] >= T.shape[1] or q[1] < 0 or q[1] >= 128: return 0, 0, 0, 0, 0.0
        b = T[q[0], q[2], q[1]]
        if b: return int(b), q[0], q[1], q[2], t


def direccion(u, v, yaw, pitch, fov):
    f = 1 / math.tan(math.radians(fov) / 2); cy, sy, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch)
    d = np.array([cy * cp * f - sy * u - cy * sp * v, sp * f + cp * v, sy * cp * f + cy * u - sy * sp * v])
    return d / np.linalg.norm(d)


@njit(parallel=True, cache=True)
def imagen(T, ey, yaw, pitch, fov, n, C=np.arange(0)):
    B = np.zeros((n, n), np.uint8)
    f = 1 / math.tan(math.radians(fov) / 2); cy, sy, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch)
    for j in prange(n):
        for q in range(len(C) if len(C) else n):
            i = C[q] if len(C) else q
            u = (i + .5) / n * 2 - 1; v = 1 - (j + .5) / n * 2
            d0, d1, d2 = cy * cp * f - sy * u - cy * sp * v, sp * f + cp * v, sy * cp * f + cy * u - sy * sp * v
            k = math.sqrt(d0 * d0 + d1 * d1 + d2 * d2)
            B[j, i] = rayo(T, 49.16, ey, 128.72, d0 / k, d1 / k, d2 / k)[0]
    return B


# referencia: perfil del cielo (128 px) en columnas SIN árbol + línea del agua
cols = {28: 48, 30: 46.5, 54: 40.5, 57: 39.5, 60: 38.8, 64: 38.8, 68: 40, 71: 42, 88: 53, 90: 55, 101: 62.5, 104: 66, 107: 69}
def error(B):
    n = B.shape[0]; e = []
    for c, y in cols.items():
        col = B[:, c]; s = np.argmax(col != 0) if col.any() else n
        e.append(min(abs(s - y), 12))
    ag = [np.argmax(B[:, c] == 9) for c in (8, 30, 60, 80)]
    return np.mean(np.square(e)) + 1.5 * np.mean([(min(abs(a - 104), 12)) ** 2 for a in ag])


if __name__ == "__main__":
    mejor = (1e9,)
    y0 = math.atan2(-31.7, 67)
    rng = np.random.default_rng(1)
    import time; t0 = time.time(); CC = np.array(sorted(set(cols) | {8, 30, 60, 80})); it = -1
    while time.time() - t0 < 45:
        it = int(9000 * (time.time() - t0) / 45)
        if it < 3000: q = (rng.uniform(65, 67.5), y0 + rng.uniform(-.2, .25), rng.uniform(-.05, .3), rng.uniform(26, 60))
        else:
            s = .3 * (1 - it / 9200) ** 1.5
            q = tuple(a + rng.normal() * b * s for a, b in zip(mejor[1], (1, .1, .1, 10)))
        e = error(imagen(T, *q, 128, CC))
        if e < mejor[0]: mejor = (e, q)
    e, q = mejor
    print("error", round(e, 2), "ojo y", round(q[0], 2), "yaw", round(math.degrees(q[1]), 2), "pitch", round(math.degrees(q[2]), 2), "fov", round(q[3], 2))
    json.dump(dict(y=q[0], yaw=q[1], pitch=q[2], fov=q[3]), open("cam_pack.json", "w"))
    B = imagen(T, *q, 640); P = np.zeros((640, 640, 3), np.uint8)
    import betagen
    for k, c in betagen.COL.items(): P[B == k] = c if k else (150, 180, 255)
    I = Image.new("RGB", (1920, 640)); I.paste(Image.fromarray(R.astype(np.uint8)).resize((640, 640), 0).convert("RGB"), (0, 0)); I.paste(Image.fromarray(P), (640, 0))
    M = np.asarray(Image.fromarray(R.astype(np.uint8)).resize((640, 640), 0)).astype(float)
    I.paste(Image.fromarray((P * .5 + M[:, :, None] * .5).astype(np.uint8)), (1280, 0)); I.save("../previews/_ajuste_pack.jpg")
