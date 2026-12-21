# PnP con intrínsecos fijos (los de R1: misma cámara del juego) y la altura del objetivo fija
import numpy as np, json, sys
from scipy.optimize import least_squares
def proy(P, p):
    tx, tz, ty, d, yaw, pitch, vfov, ppx = p
    y, pi = np.radians(yaw), np.radians(pitch)
    fw = np.array([np.sin(y)*np.cos(pi), -np.sin(pi), -np.cos(y)*np.cos(pi)])
    C = np.array([tx, ty, tz]) - d*fw
    r = np.array([np.cos(y), 0, np.sin(y)]); up = np.cross(r, fw)
    f = 540/np.tan(np.radians(vfov)/2); v = np.asarray(P, float) - C
    z = v @ fw
    return np.stack([ppx + f*(v@r)/z, 540 - f*(v@up)/z], -1)
if __name__ == "__main__":
    af = json.load(open('af2.json'))['pose']
    print('test R1 Chonn', proy([[1694.77, 36.8, 1254.93]], af))
