"""31-dic: el chichón de Zog se confundía con un peinado liso: punta colorada y dos tiritas cruzadas. python exp/chichon.py"""
import sys, os; sys.path.insert(0, "."); import numpy as np
src = open("utileria_o.py", encoding="utf-8").read().split("\nS = Set()")[0]; __file__ = os.path.abspath("utileria_o.py"); fin = open("utileria_o.py", encoding="utf-8").read(); exec(compile(src, "u", "exec")); i = fin.index("def degrada"); exec(compile(fin[i:fin.index("\nS = Set()", i)], "d", "exec"))
S = Set(); m = doble(S, S.textura(degrada((214, 62, 44), (172, 138, 60)), "chichon", .38)); PF = [(.003, .100), (.034, .096), (.060, .078), (.074, .046), (.078, 0), (.062, -.03)]; v, n, u, i = rev(PF, 18); v_, u = np.asarray(v, float), np.array(u, float); u[:, 1] = np.clip((v_[:, 1].max() - v_[:, 1]) / np.ptp(v_[:, 1]), .02, .98); S.malla(v, n, u, i, m, "chichon")
tira = doble(S, S.textura(degrada((244, 222, 190), (226, 196, 158)), "tirita", .8)); gasa = doble(S, S.textura(degrada((255, 250, 240), (246, 238, 224)), "gasa", .85)); H = np.array(PF)[::-1]
def punto(a, h, o): r = np.interp(h, H[:, 1], H[:, 0]) + o; return [r * np.cos(a), h, r * np.sin(a)]
def parche(largo, ancho, g, o, mat, nombre, a0=0., h0=.040):
    "rectángulo pegado a la bola, girado g grados, al frente (+x)"
    N, M = 14, 4; P, Q, I = [], [], []; c, s = np.cos(np.radians(g)), np.sin(np.radians(g))
    for a in range(N + 1):
        for b in range(M + 1):
            x, y = (a / N - .5) * largo, (b / M - .5) * ancho; X, Y_ = x * c - y * s, x * s + y * c; p = punto(a0 + X / .075, np.clip(h0 + Y_, -.028, .096), o * (1 if 0 < b < M and 0 < a < N else .35)); P.append(p); q = np.array([p[0], .03, p[2]]); Q.append((q / np.linalg.norm(q)).tolist())
    for a in range(N):
        for b in range(M): k = a * (M + 1) + b; I += [k, k + 1, k + M + 1, k + 1, k + M + 2, k + M + 1]
    S.malla(np.array(P), np.array(Q), np.array([[.5, .5]] * len(P)), np.array(I), mat, nombre)
for g, o in ((38, .0035), (-38, .0055)): parche(.115, .026, g, o, tira, f"t{g}")
parche(.030, .026, 0, .0075, gasa, "gasa"); sal(S, "chichon")
