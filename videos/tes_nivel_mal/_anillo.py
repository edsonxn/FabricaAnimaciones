"""pegatinas/anillo_oro.png: el Gold Ring de Skyrim (banda con dos rebordes) visto inclinado, con el agujero a la vista,
como lo enseña el menú de la fragua (scene-036). La vista de UESP parecía una olla."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
N, SS, W = 72, 3, 600
perfil = [(1.0, -.36), (1.05, -.30), (1.05, -.24), (.985, -.20), (1.0, 0), (.985, .20), (1.05, .24), (1.05, .30), (1.0, .36), (.88, .33), (.85, 0), (.88, -.33)]
tx, tz = math.radians(52), math.radians(-14)
Rx = np.array([[1, 0, 0], [0, math.cos(tx), -math.sin(tx)], [0, math.sin(tx), math.cos(tx)]])
Rz = np.array([[math.cos(tz), -math.sin(tz), 0], [math.sin(tz), math.cos(tz), 0], [0, 0, 1]])
R = Rz @ Rx
luz = np.array([-.45, .62, .65]); luz /= np.linalg.norm(luz); luz2 = np.array([.7, -.2, .55]); luz2 /= np.linalg.norm(luz2)
SUB = 1                                   # cada faceta en 6 tiras, para el degradado del metal
P = lambda r, h, a: R @ np.array([r * math.cos(a), h, r * math.sin(a)])
def esq(r, j, u, h):                      # punto sobre el lado recto entre las esquinas j y j+1
    a0, a1 = 2 * math.pi * j / N, 2 * math.pi * (j + 1) / N
    return P(r, h, a0) * (1 - u) + P(r, h, a1) * u
caras = []
for j in range(N):
    for k in range(len(perfil)):
        (r0, h0), (r1, h1) = perfil[k], perfil[(k + 1) % len(perfil)]
        n = np.cross(esq(r1, j, 0, h1) - esq(r0, j, 0, h0), esq(r0, j, 1, h0) - esq(r0, j, 0, h0)); n /= np.linalg.norm(n) + 1e-9
        for s in range(SUB):
            q = [esq(r0, j, s / SUB, h0), esq(r0, j, (s + 1) / SUB, h0), esq(r1, j, (s + 1) / SUB, h1), esq(r1, j, s / SUB, h1)]
            c = sum(q) / 4
            caras.append((c[2], q, n, c, k, s))
out = sum(1 for z, q, n, c, k, s in caras if k == 3 and np.dot(n, R @ np.array([1, 0, 0])) > 0)
im = Image.new("RGBA", (W * SS, W * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
esc = W * SS * .43; sg = 1 if np.dot(caras[SUB * 3][2], caras[SUB * 3][3]) > 0 else -1
for z, q, n, c, k, s in sorted(caras, key=lambda x: x[0]):
    n = n * sg
    if n[2] <= 0: continue
    v = n + .16 * c                        # normal algo redondeada
    v = v / np.linalg.norm(v)
    r = 2 * v[2] * v - np.array([0, 0, 1.0])               # reflejo de un taller: cielo claro arriba, suelo oscuro, dos ventanas
    amb = .34 + .42 * max(0, r[1]) + .30 * max(0, v @ luz)
    ven = math.exp(-((r[1] - .55) / .16) ** 2) * (.5 + .5 * math.cos(5 * r[0])) + .7 * math.exp(-((r[0] - .75) / .14) ** 2)
    col = np.array([232, 170, 54]) * (amb + .12) + np.array([255, 232, 160]) * .62 * ven
    if k in (2, 6): col *= .62             # surco entre la banda y el reborde
    p = [(W * SS / 2 + x[0] * esc, W * SS / 2 - x[1] * esc) for x in q]
    f = tuple(int(min(255, t)) for t in col) + (255,)
    d.polygon(p, fill=f, outline=f)
im = im.resize((W, W), Image.LANCZOS); im = im.crop(im.getbbox())
im.save("pegatinas/anillo_oro.png"); print(im.size)
