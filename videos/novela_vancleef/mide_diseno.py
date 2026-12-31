"""Tono medio, entonación, brillo, ruido y velocidad de cada voz diseñada (no es oírlas: solo descarta las que no cuadran)."""
import glob, os
os.environ["OMP_NUM_THREADS"] = "1"
from multiprocessing import Pool
def f(p):
    import librosa, numpy as np
    y, sr = librosa.load(p, sr=16000); y, _ = librosa.effects.trim(y, top_db=38); f0, v, _ = librosa.pyin(y, fmin=45, fmax=480, sr=sr); g = f0[v] if v.any() else np.array([1.]); c = librosa.feature.spectral_centroid(y=y, sr=sr)[0]; r = librosa.feature.rms(y=y)[0]
    return "%-10s %5.1fs  tono %3.0f  rango %4.1f  brillo %4.0f  sonoro %.2f  piso %5.1f dB" % (os.path.basename(p)[:-4], len(y) / sr, np.median(g), np.subtract(*np.percentile(12 * np.log2(g / np.median(g)), [95, 5])), np.median(c[r > r.max() * .1]), v.mean(), 20 * np.log10(np.percentile(r, 5) / r.max() + 1e-6))
if __name__ == "__main__":
    with Pool(4) as x: print("\n".join(x.map(f, sorted(glob.glob("audio/diseno/*.mp3")))))
