# -*- coding: utf-8 -*-
"""ISLAS-MUNDO: recortes de N×N del MISMO sitio (la colina de pack.png, x 96-135 / z −51…−12) en semillas distintas, con el
generador real (betagen). La 0 es la semilla de pack.png; la 1, la del panorama de 2011; el resto, semillas cualesquiera
(son los «no es éste» de la búsqueda). → voxel/islas.bin (uint8 [tipo, x, z, y]) + islas.json. ids de betagen + 17 tronco, 18 hoja."""
import json, os, random, numpy as np, betagen as B
AQUI = os.path.dirname(os.path.abspath(__file__)); N, Y0, H = 40, 44, 60
SEM = [3257840388504953787, 2151901553968352745, 1, 12345, 8675309, 20100831, 404, 77777, 31415926, 271828, 1337, 900913]
R = random.Random(4)


def arbol(V, x, z, y, h):
    for dy in range(h - 3, h + 1):
        r = 1 if dy >= h - 1 else 2
        for i in range(-r, r + 1):
            for k in range(-r, r + 1):
                if abs(i) == r and abs(k) == r and (dy == h or R.random() < .5): continue
                if 0 <= x + i < N and 0 <= z + k < N and y + dy < H and not V[x + i, z + k, y + dy]: V[x + i, z + k, y + dy] = 18
    V[x, z, y:y + h] = 17


sal = []
for s_i, s in enumerate(SEM):
    T = B.terreno(s, 96, -52, N, N)[:, :, Y0:Y0 + H].copy()
    # panza de isla flotante: la piedra se va afilando hacia abajo
    for x in range(N):
        for z in range(N):
            m = min(x, z, N - 1 - x, N - 1 - z); piso = max(0, int(13 - m * .95 + 2.2 * R.random())); T[x, z, :piso] = 0
            if T[x, z, piso] in (0, 9): T[x, z, piso] = 3
    if s_i == 0:
        arb = [(120, -41, 6), (117, -36, 4), (133, -28, 5), (110, -38, 5), (105, -24, 5), (111, -16, 4), (113, -13, 5), (121, -13, 5), (111, -49, 5), (129, -14, 5)]
        T[115 - 96, -31 + 52, 72 - Y0:77 - Y0] = 9; T[116 - 96, -31 + 52, 76 - Y0] = 9
        for q in [(114, 71), (114, 70), (113, 70), (113, 69), (112, 69), (112, 68), (111, 68), (110, 68)]:
            if T[q[0] - 96, 21, q[1] - Y0] == 0: T[q[0] - 96, 21, q[1] - Y0] = 9
    else:
        arb = []
        for _ in range(R.choice((4, 14, 26, 40))):
            x, z = R.randrange(3, N - 3), R.randrange(3, N - 3)
            if all(abs(x - a[0]) + abs(z - a[1]) > 4 for a in arb): arb.append((x, z, R.choice((4, 5, 6))))
        arb = [(x + 96, z - 52, h) for x, z, h in arb]
    for x, z, h in arb:
        col = T[x - 96, z + 52]; y = int(np.nonzero(col)[0][-1])
        if col[y] == 2 and y + h + 2 < H: arbol(T, x - 96, z + 52, y + 1, h)
    sal.append(T); print(s, int((T > 0).any((0, 1)).nonzero()[0].max()) + Y0, len(arb), flush=True)
A = np.stack(sal).astype(np.uint8)
A.tofile(os.path.join(AQUI, "voxel", "islas.bin")); json.dump(dict(n=N, h=H, y0=Y0, tipos=len(SEM)), open(os.path.join(AQUI, "voxel", "islas.json"), "w"))
