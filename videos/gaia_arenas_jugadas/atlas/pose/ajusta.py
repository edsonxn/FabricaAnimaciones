# -*- coding: utf-8 -*-
"""Resuelve la pose de la cámara del juego en un cuadro: IoU entre la máscara de la PESTE del cuadro (verde saturado) y
la superficie del líquido proyectada (los patios del WMO llevados a la altura L). Gavilán, 20-dic-2026.
  python ajusta.py <cuadro.jpg> <glb> --centro x,z --salida <pref> [--semilla tx,tz,d,yaw,pitch,hfov,L]
Parámetros: T = punto que mira la cámara (jugador; x,z del GLB, y = suelo+2), d distancia, yaw/pitch (proyecta.Escena.rot),
hfov horizontal del área de juego (57-1811 px del cuadro), L altura del líquido."""
import json
import math
import sys

import cv2
import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, ".")
from proyecta import Escena  # noqa: E402

X0, X1 = 0, 1920              # cuadro completo; las franjas negras quedan fuera de `valido`
GW, GH = X1 - X0, 1080
S = 0.25                      # escala de trabajo
WMO = "pvp_lordaeron_arena"
HUD = [(360, 60, 630, 150), (705, 0, 960, 200), (1040, 0, 1175, 140), (1360, 0, 1610, 200), (1650, 0, 1812, 200),
       (1160, 290, 1590, 640), (600, 830, 1270, 1060), (1360, 745, 1475, 975), (1475, 960, 1812, 1060), (57, 820, 460, 1060),
       (885, 725, 1165, 750), (455, 365, 880, 565), (330, 625, 575, 675)]


def valido():
    v = np.ones((1080, 1920), bool)
    for x0, y0, x1, y1 in HUD:
        v[y0:y1, x0:x1] = False
    v[:, :60] = False
    v[:, 1808:] = False
    v = v[:, X0:X1].astype(np.uint8)
    return cv2.resize(v, (int(GW * S), int(GH * S)), interpolation=cv2.INTER_NEAREST) > 0


def mascara_juego(ruta):
    im = cv2.imread(ruta)[:, X0:X1]
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    mk = ((h[..., 0] > 30) & (h[..., 0] < 55) & (h[..., 1] > 150) & (h[..., 2] > 120)).astype(np.uint8)
    mk = cv2.morphologyEx(mk, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    return cv2.resize(mk, (int(GW * S), int(GH * S)), interpolation=cv2.INTER_AREA) > 0


class Ajuste:
    def __init__(self, E, centro):
        self.E = E
        T, col, N = E.T, E.col, E.N
        cen = T.mean(1)
        dentro = (np.hypot(cen[:, 0] - centro[0], cen[:, 2] - centro[1]) < 95)
        verde = col[:, 1] >= col[:, 0] * .97
        wmo = np.array([o.startswith(WMO) for o in E.org])
        dentro2 = np.hypot(cen[:, 0] - 1655, cen[:, 2] - 1290) < 62
        self.piso = T[dentro2 & wmo & verde & (N[:, 1] > .6) & (cen[:, 1] < 42)]
        # oclusores: lo alto (muros, tumba) — todo lo no-piso cuya parte alta pase de 40
        self.alto = T[dentro & ~(verde & (N[:, 1] > .6)) & (T[..., 1].max(1) > 40)]
        self.W, self.H = int(GW * S), int(GH * S)
        self.V = valido()

    def pose(self, p):
        tx, tz, d, yaw, pitch, vfov, L, ppx = p[:8]
        y0 = p[8] if len(p) > 8 else L + 2.0
        yr, pr = math.radians(yaw), math.radians(pitch)
        fwd = np.array([math.sin(yr) * math.cos(pr), -math.sin(pr), -math.cos(yr) * math.cos(pr)])
        C = np.array([tx, y0, tz]) - fwd * d
        f = (self.H / 2) / math.tan(math.radians(vfov) / 2)
        return C, f

    def mascara(self, p, ocluye=True):
        tx, tz, d, yaw, pitch, vfov, L, ppx = p[:8]
        C, f = self.pose(p)
        pp = (ppx * S, self.H / 2)
        img = np.zeros((self.H, self.W), np.uint8)
        P = self.piso[self.piso[..., 1].max(1) < L].copy()
        P[..., 1] = L
        uv, z = self.E.proyecta(P, C, yaw, pitch, f, pp)
        ok = (z > .5).all(1)
        if ok.any():
            cv2.fillPoly(img, list(np.round(uv[ok] * 4).astype(np.int32)), 1, shift=2)
        if ocluye and len(self.alto):
            uv2, z2 = self.E.proyecta(self.alto, C, yaw, pitch, f, pp)
            zl = z[ok].mean() if ok.any() else 1e9
            ok2 = (z2 > .5).all(1) & (z2.mean(1) < zl * 1.0)
            if ok2.any():
                cv2.fillPoly(img, list(np.round(uv2[ok2] * 4).astype(np.int32)), 0, shift=2)
        return img > 0

    def costo(self, p, G):
        m = self.mascara(p) & self.V
        self._m = m
        inter = (m & G).sum()
        uni = (m | G).sum()
        return 1 - inter / max(uni, 1)


def main():
    a = sys.argv[1:]
    cuadro, glb = a[0], a[1]
    op = dict(zip(a[2::2], a[3::2]))
    cen = [float(v) for v in op["--centro"].split(",")]
    pref = op["--salida"]
    E = Escena(glb, cen, 170)
    A = Ajuste(E, cen)
    G = mascara_juego(cuadro) & A.V
    rng = np.random.default_rng(1)
    lim = np.array([[cen[0] - 60, cen[0] + 60], [cen[1] - 70, cen[1] + 70], [10, 45], [0, 360], [25, 70], [40, 75], [33.5, 38], [900, 1100]])
    if "--semilla" in op:
        s0 = [float(v) for v in op["--semilla"].split(",")]
        mejores = [(A.costo(s0, G), s0)]
    else:
        mejores = []
        for i in range(int(op.get("--n", 30000))):
            p = lim[:, 0] + rng.random(8) * (lim[:, 1] - lim[:, 0])
            c = A.costo(p, G)
            mejores.append((c, list(p)))
        mejores.sort(key=lambda r: r[0])
        mejores = mejores[:12]
    res = []
    for c0, p0 in mejores:
        r = minimize(lambda p: A.costo(p, G), p0, method="Nelder-Mead",
                     options=dict(maxiter=3000, xatol=.05, fatol=1e-5))
        res.append((float(r.fun), [float(v) for v in r.x]))
        print("semilla %.3f -> %.3f" % (c0, r.fun), np.round(r.x, 2).tolist(), flush=True)
    res.sort(key=lambda r: r[0])
    json.dump(dict(cuadro=cuadro, mejores=res), open(pref + "_ajuste.json", "w"), indent=1)
    # hoja: máscara del juego (rojo) vs modelo (verde)
    for k, (c, p) in enumerate(res[:3]):
        m = A.mascara(p) & A.V
        v = np.zeros((A.H, A.W, 3), np.uint8)
        v[G] = (0, 0, 200)
        v[m] = (0, 200, 0)
        v[G & m] = (0, 230, 230)
        cv2.putText(v, "%.3f" % c, (5, 18), 0, .5, (255, 255, 255), 1)
        cv2.imwrite(pref + "_iou%d.png" % k, v)


if __name__ == "__main__":
    main()
