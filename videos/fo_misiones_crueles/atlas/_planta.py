"""_planta.py <dio> x0 x1 y0 y1 paso [llano]: planta en letras (juego): # estorba a un cuerpo (9-105 u sobre el piso), . libre"""
import sys, json, numpy as np
A = sys.argv[1:]; sys.argv = ["x"]; import _choques as C, tomas as K
n = A[0]; x0, x1, y0, y1, p = map(float, A[1:6]); ll = "llano" in A; S = K.DIO(n); c = json.load(open(C.MF + f"sec_{n}.json"))["centro"]; g_ = "sec_" + n + ("_llano" if ll else "_abierto" if n == "gomorra_puerta" else "") + ".glb"; P, N, D = C.puntos(g_, None); O = {}

print("      " + "".join(str(int(x // 100) % 10) if int(x // p) % 2 == 0 else " " for x in np.arange(x0, x1, p)))
for y in np.arange(y1, y0, -p):
    r = ""
    for x in np.arange(x0, x1, p):
        X, Z = x - c[0], -(y - c[1]); J = []
        for a in range(int((X - p / 2) // 8), int((X + p / 2) // 8) + 1):
            for b in range(int((Z - p / 2) // 8), int((Z + p / 2) // 8) + 1): J += D.get((a, b), [])
        if n.startswith("gomorra") : g = 0
        else: g = 0 if ll else (K.suelo(S, K.pt(S, x, y)) - S["zocalo"]) / S["escala"] + S["hmin"] - c[2]
        h = P[J, 1] - g if J else np.zeros(1); r += "#" if ((h > 9) & (h < 105)).any() else "."
    print(int(y), r)
