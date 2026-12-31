"""Entonación (semitonos) de cada toma → rangos.json. Solo mide las que faltan."""
import glob, json, os
os.environ["OMP_NUM_THREADS"] = "1"
from multiprocessing import Pool
A = os.path.dirname(os.path.abspath(__file__))
def f(p):
    from elige import rango
    return os.path.basename(p), round(rango(p), 2)
if __name__ == "__main__":
    j = A + "/rangos.json"; R = json.load(open(j)) if os.path.exists(j) else {}
    with Pool(4) as x: R.update(x.map(f, [p for p in glob.glob(A + "/audio/casting/*.mp3") if os.path.basename(p) not in R], chunksize=8))
    json.dump(R, open(j, "w")); print(len(R), "medidas")
