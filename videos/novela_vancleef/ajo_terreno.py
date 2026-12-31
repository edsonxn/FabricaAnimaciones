# -*- coding: utf-8 -*-
"""Ajolote, 27-dic: el terreno REAL de la cala (mapa 36, 4 casillas) en coordenadas del set del barco. CPU."""
import os, sys, csv, numpy as np
import lugar as L, sets1
E = "C:/tmp_gavilan/export/maps/deadminesinstance"; CAS = ("33_32", "33_31", "34_32", "34_31")
def base():
    r = next(q for q in csv.DictReader(open(f"{E}/adt_33_32_ModelPlacementInformation.csv", encoding="utf8"), delimiter=";") if "az_deadmines_b_" in q["ModelFile"])
    f = lambda k: float(r[k]); po = np.array([L.MAX - f("PositionX"), f("PositionY"), L.MAX - f("PositionZ")]); M = L.C @ (L.rz(90 + f("RotationY")) @ L.ry(f("RotationX")) @ L.rx(f("RotationZ"))) @ L.C.T
    return po, M
def al_set(P):
    """mundo exportado → set del barco"""
    po, M = base(); return (P - po) @ M + sets1.OF      # M ortonormal: su inversa es la traspuesta
def terreno():
    o = []
    for c in CAS:
        for g, tx, b, P, N, U, i in L.obj(f"{E}/adt_{c}.obj"): o.append((c, al_set(P), U))
    return o
if __name__ == "__main__":
    from PIL import Image
    sys.stdout.reconfigure(encoding="utf8"); T = terreno()
    for c, P, U in T: print(c, P.shape, P.reshape(-1, 3).min(0).round(), P.reshape(-1, 3).max(0).round(), "uv", U.reshape(-1, 2).min(0), U.reshape(-1, 2).max(0))
