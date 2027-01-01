"""Cuerpo entero con su arma, de 3/4 y de lado (2 s cada uno) → toma/arm_p.json"""
import sys; sys.argv = [sys.argv[0], "360", "_p"]; from base_o import *
T = Toma("creacion", 0, 20); y = T.a(0, 0); L = [("orcon", "maza"), ("mio", "hacha"), ("trolon", "espada"), ("sabio", "baston"), ("orca", "hachon"), ("tomas", "daga"), ("trola", "maza"), ("curita", None), ("roko", "maza"), ("sinsu", "daga")]; C = []
for i, (k, a) in enumerate(L):
    p = pj(T, k, id=f"{k}{i}", arma=a, jarra=k == "curita"); p.plano(2 * i, 2 * i + 2, (0, 0), 0, clip=[(2 * i, "Stand", dict(desde=.6))]); h = 1.35
    fija(T, 2 * i, (3.6, y + 1.7, 3.4), (0, y + h, 0), 36); fija(T, 2 * i + 1, (.2, y + 1.6, 4.6), (.1, y + h, 0), 36); C += [2 * i, 2 * i + 1]
cierra(T, "arm", C)
