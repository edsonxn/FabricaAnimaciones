"""Hoja de prueba: python _hoja.py nombre t1 t2 ... → previews/hoja_<nombre>.jpg (4 columnas, 480×270). Reparte los cuadros en 4 procesos."""
import sys, time; sys.path.insert(0, "../../nucleo")
import numpy as np, cv2
from multiprocessing import Pool
def uno(t):
    cv2.setNumThreads(2)
    import escenas
    t0 = time.time(); im = escenas.cuadro(t)
    im = cv2.resize((np.clip(im, 0, 1)[..., ::-1] * 255).astype(np.uint8), (480, 270), interpolation=cv2.INTER_AREA)
    cv2.putText(im, f"{t:.2f}", (6, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    return im
if __name__ == "__main__":
    ts = [float(x) for x in sys.argv[2:]]
    t0 = time.time()
    with Pool(min(5, len(ts))) as p: ims = p.map(uno, ts, chunksize=1)
    while len(ims) % 4: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(f"previews/hoja_{sys.argv[1]}.jpg", np.vstack([np.hstack(ims[i:i + 4]) for i in range(0, len(ims), 4)]), [cv2.IMWRITE_JPEG_QUALITY, 86])
    print(f"{time.time() - t0:.0f} s en total")
