"""Hoja de armas, poses y caras del reparto sobre el escenario de la escena 1: python prueba_reparto.py → toma/rep_p.json (una pose por segundo)"""
import sys; sys.argv = [sys.argv[0], "540"]
from base_o import *
L = [("thral", "maza"), ("sabio", "baston"), ("mio", "hacha"), ("orcon", "espada"), ("orca", "hachon"), ("tomas", "daga"), ("sinsu", "daga"), ("trolon", "maza"), ("curita", None), ("trola", "baston")]
T = Toma("creacion", 0, 24)
CAB_ = dict(thral=(.32, 1.87), sabio=(.31, 1.84), mio=(.33, 1.95), orcon=(.35, 2.02), orca=(-.09, 1.79), tomas=(.34, 2.09), sinsu=(.34, 2.09), trolon=(.35, 2.19), curita=(-.04, 2.14), trola=(-.04, 2.14))
if __name__ == "__main__":
    y = T.a(0, 0)
    for i, (k, a) in enumerate(L):
        p = pj(T, k, arma=a, jarra=k == "curita"); p.plano(2 * i, 2 * i + 2, (0, 0), 0, clip=[(2 * i, "Stand", dict(k=[[2 * i, .1]]))], ojos=[1, .8, 0, 0]); hx, hy = CAB_[k]; X, Y = hx + .16, hy + .10
        fija(T, 2 * i, (X, Y, 2.2), (X, Y, 0), 24); fija(T, 2 * i + 1, (X + 2.2, Y, .001), (X, Y, 0), 24)
    j = T.actor("j", gltf=ON + "jabali.glb", esc=1.0, borde=["#ffcf9a", .4], sombra=[.7, .6], centro=.45, ojos=dict(OJ["jabali"], brillo=.14, color="#dcdcd4") if "jabali" in OJ else None)
    for t, c in ((20, ((1.15, 1.25, 2.2), (1.15, 1.25, 0), 24)), (21, ((2.75, 1.15, .35), (1.15, 1.25, 0), 24)), (22, ((2.6, y + 2.2, 1.4), (.9, y + 1.1, 0), 32)), (23, ((3.4, y + 1.6, 2.6), (0, y + .5, 0), 34))): j.plano(t, t + 1, (0, 0), 0, ojos=[1, .8, 0, 0]); fija(T, t, *c)
    cierra(T, "rep", list(range(25)), 8)
