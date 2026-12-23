"""Ritmo real: python _ritmo.py → s/cuadro en cuadros SEGUIDOS (un proceso y 4 a la vez), en tres momentos."""
import sys, time; sys.path.insert(0, "../../nucleo")
from multiprocessing import Pool
def uno(a):
    import cv2; cv2.setNumThreads(1)
    import escenas
    t0, n = a
    escenas.cuadro(t0 - 0.05)
    c = time.time()
    for i in range(n): escenas.cuadro(t0 + i / 24)
    return (time.time() - c) / n
if __name__ == "__main__":
    print("1 proceso, 1 hilo:", f"{uno((88.0, 16)):.2f} s/cuadro")
    with Pool(6) as p: r = p.map(uno, [(20.0, 16), (60.0, 16), (88.0, 16), (175.0, 16), (228.0, 16), (262.0, 16)], chunksize=1)
    print("6 a la vez:", [round(x, 2) for x in r], "→", f"{sum(r) / 6 / 6:.3f} s/cuadro efectivos")
