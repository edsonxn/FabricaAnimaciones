# -*- coding: utf-8 -*-
"""La cobija enrollada y atada que Nuevo trae al hombro en `despedida` (30-dic; el costal del juego se veía como almohada de esquinas rectas): python cobija_atada.py → set/cobija_atada.glb
Eje del rollo = z (como el largo del costal), base en y = 0. Tela: la manta de lana a rayas del juego."""
import os, numpy as np
from PIL import Image
from utileria1 import nuevo; from sets1 import malla_reja
A = os.path.dirname(os.path.abspath(__file__)); WX = A + "/../_kit_atlas3d/wx/world/"; R, L, PASO, G = .205, .47, .036, .027      # radio, medio largo, separación entre vueltas y grueso de la tela
AMARRES = (-.25, .25)
def radio(a, z):
    """radio del lomo en el ángulo a (0 = donde acaba la tela, hacia atrás se enrolla) y a lo largo z: se hunde en los amarres, se vence por su peso y se cierra un poco en las puntas"""
    f = np.clip((R - PASO * a / 2 / np.pi) / R, 0, 1); apr = sum(.030 * np.exp(-((z - q) / .045) ** 2) for q in AMARRES)
    return (R - PASO * a / 2 / np.pi) - f ** 2 * (apr + .022 * (abs(z) / L) ** 6) + f ** 2 * .006 * np.sin(z * 17 + a * 2) * np.sin(a * 3 + z * 7)
def rollo():
    s, v = nuevo(); tela = Image.open(WX + "azeroth/burningsteppes/passivedoodads/orcsleepmats/clothmatt04.png").convert("RGB"); im = np.asarray(tela.resize((512, 512))).astype(np.float32) * (1.32, 1.24, 1.16); m = s.textura(Image.fromarray(im.clip(0, 255).astype(np.uint8)), "lana", .95); s.J["materials"][m]["doubleSided"] = True
    a = np.linspace(0, 2 * np.pi * 4.6, 230); punta = L + .010 * np.sin(a * .9) + .006 * np.sin(a * 2.3)      # las vueltas no quedan parejas en los extremos
    t = np.linspace(-1, 1, 41); q = np.linspace(-np.pi / 2, np.pi / 2, 9)      # corte de la tela: cara de afuera, orilla redonda, cara de adentro, orilla redonda
    per = [(k, G / 2, 0) for k in t] + [(1, G / 2 * np.cos(b), G / 2 * np.sin(b)) for b in np.linspace(0, np.pi, 9)[1:-1]] + [(k, -G / 2, 0) for k in t[::-1]] + [(-1, -G / 2 * np.cos(b), -G / 2 * np.sin(b)) for b in np.linspace(0, np.pi, 9)[1:-1]] + [(-1, G / 2, 0)]
    P, U = [], []
    for k, dr, dz in per: z = k * punta + dz; r = radio(a, z) + dr * np.clip(a / .25, .25, 1); P.append(np.stack([r * np.cos(a - 1.9), r * np.sin(a - 1.9) * .93, z], -1)); U.append(np.stack([.02 + .96 * a / a[-1] * 1.0, .5 + .47 * k + 0 * a], -1))
    P, U = np.stack(P, 1), np.stack(U, 1); U = U[..., ::-1]; yb = P[..., 1].min(); P[..., 1] -= yb; malla_reja(s, P, U, m, "rollo")
    c = np.asarray(Image.open(WX + "generic/dwarf/passivedoodads/excavationropestake/rope01.png").convert("RGB").resize((256, 64))); cu = s.textura(Image.fromarray(c), "cuerda", .9)
    def cuerda(C, r, n):
        C = np.array(C); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; N = np.cross(T, (0.13, .2, 1.)); N /= np.linalg.norm(N, axis=1)[:, None]; B = np.cross(T, N); b = np.linspace(0, 2 * np.pi, 9); largo = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]
        malla_reja(s, np.stack([C + r * (np.cos(w) * N + np.sin(w) * B) for w in b], 1), np.stack([np.repeat(largo[:, None] * 5, 9, 1), np.repeat(b[None] / 2 / np.pi, len(C), 0)], -1), cu, n)
    for i, z in enumerate(AMARRES):
        g = np.linspace(0, 2 * np.pi, 49)
        for j, dz in enumerate((-.012, .012)): r = np.interp((1.9 + g) % (2 * np.pi), np.linspace(0, 2 * np.pi, 200), radio(np.linspace(0, 2 * np.pi, 200), z)) + .020; r = np.minimum(r, np.roll(r[:-1], 1).tolist() + [r[0]]); r = np.convolve(np.r_[r[-9:-1], r, r[1:9]], np.ones(9) / 9, "same")[8:-8] + .003; cuerda(np.stack([r * np.cos(g), r * np.sin(g) * .93 - yb, z + dz + 0 * g], -1), .0115, f"am{i}{j}"); 
        h = 1.05; x0, y0 = (R - .004) * np.cos(h), (R - .004) * np.sin(h) * .93 - yb; k = np.linspace(0, 1, 14)      # el nudo y sus dos puntas sueltas
        cuerda(np.stack([x0 + .024 * np.cos(k * 9), y0 + .012 + .024 * np.sin(k * 9), z + (k - .5) * .05], -1), .0125, f"nu{i}")
        for l in (-1, 1): cuerda(np.stack([x0 + .02 + .055 * k, y0 + .015 - .11 * k ** 2 + .03 * k, z + l * (.012 + .055 * k)], -1), .009, f"pu{i}{l}")
    s.guarda(A + "/set/cobija_atada.glb"); print(P.reshape(-1, 3).min(0).round(3), P.reshape(-1, 3).max(0).round(3))
if __name__ == "__main__": rollo()
