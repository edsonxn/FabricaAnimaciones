"""Cara de cada modelo con SUS ojos: python exp/caras.py → toma/_caras.json (t 0-1 abiertos, 1-2 a medias, 2-3 cerrados)"""
import sys; sys.path[:0] = ["."]; from base_o import *
KS = sys.argv[1].split(","); sys.argv = ["x", "540"]
T = Toma("creacion", 0, 3 * len(KS)); H = {}
for i, k in enumerate(KS):
    a = pj(T, k); H[k] = a
    for j, l in enumerate((0, .5, 1)): t = 3 * i + j; a.plano(t, t + 1, (0, 0), 0, clip=[(t, "Stand", dict(k=[[t, .5]]))], ojos=[[t, 1, .8, 0, 0, l]])
    e = ESC[k]; hy, hx = {"tomas": (2.02, .55), "trolon": (2.02, .55), "sinsu": (2.02, .55), "sinsu60": (2.02, .55), "orca": (1.88, .1), "curita": (2.1, .1), "trola": (2.1, .1)}.get(k, (1.86, .45)); hy *= e; Y = T.a(0, 0)
    fija(T, 3 * i, (hx + 1.25, Y + hy, -.28), (hx - .1, Y + hy - .05, 0), 30)
cierra(T, "_caras", [0, 3 * len(KS)], ap=12)
