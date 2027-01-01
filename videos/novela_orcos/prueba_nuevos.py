"""Hoja de los personajes, bichos y cosas del segundo pedido: python prueba_nuevos.py → toma/nue_p.json (una vista por segundo)"""
import sys; sys.argv = [sys.argv[0], "540"]
from base_o import *
G = ["zog", "peon2", "kaltunk", "yarrog", "sinsu60"]; BI = [("diablillo", 1.4), ("lobo", 2.4), ("escorpido", 1.6)]
C = [("gorro", .7), ("hoguera", 4), ("tienda", 9), ("letrero", 3), ("pez", 1.4), ("platon", 1), ("tarro", .5), ("mesa", 3), ("banca", 3), ("fogon", 3), ("lena1", 2.5), ("lena3", 2.5), ("tocon", 2.5), ("pergamino", 1), ("pajaro", 1.5)]
if __name__ == "__main__":
    T = Toma("creacion", 0, 3 * len(G) + 2 * len(BI) + len(C)); y = T.a(0, 0); t = 0; F = []
    for k in G:
        h = 2.75 if "sinsu" in k else 2.2; p = pj(T, k); p.plano(t, t + 3, (0, 0), 0, clip=[(t, "Stand", dict(k=[[t, .1]]))], ojos=[1, .8, 0, 0])
        fija(T, t, (4.6, y + 1.5, 1.6), (0, y + h * .52, 0), 32); fija(T, t + 1, (2.2, y + h, .4), (.2, y + h - .15, 0), 26); fija(T, t + 2, (-3.6, y + 1.9, -2.6), (0, y + h * .5, 0), 34); t += 3
    for k, d in BI:
        a = T.actor(k, gltf=OC + k + ".glb", esc=1.0, borde=["#ffcf9a", .4], sombra=[.6, .6]); a.plano(t, t + 2, (0, 0), 0, clip=[(t, "Stand", dict(k=[[t, .1]]))])
        fija(T, t, (d * 1.6, y + d * .7, d * .9), (0, y + d * .32, 0), 34); fija(T, t + 1, (.1, y + d * .6, d * 1.9), (0, y + d * .32, 0), 34); t += 2
    for k, d in C:
        cosa(T, k, [[t, 0, y + (.5 if d < 1.2 else 0), 0]], (t, t + 1), u=OC); fija(T, t, (d * 1.2, y + d * .8 + .4, d * 1.1), (0, y + d * .25 + (.3 if d < 1.2 else 0), 0), 36); t += 1
    cierra(T, "nue", list(range(t)), 8); print(t)
