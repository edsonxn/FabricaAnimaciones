"""31-dic: p6_2 decía «líder de los bandidos»; el juego en español dice «Líder bandido». Cambia solo ese trozo y conserva la duración."""
import sys, os, subprocess, shutil, numpy as np, soundfile as sf
sys.path[:0] = [os.path.abspath("."), os.path.abspath("../../nucleo")]
import tts_eleven as T
W = "voz/final/p6_2.wav"; B = "voz/_apartadas/p6_2_lider_de_los.wav"
if not os.path.exists(B): shutil.copy2(W, B)
a, sr = sf.read(B); A, Z = 5.36, 7.02                      # «líder de los bandidos» con su silencio antes y después
def db(x): return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
for s in (1, 2, 3):
    mp3 = f"voz/_apartadas/lider_{s}.mp3"
    if not os.path.exists(mp3): open(mp3, "wb").write(T.tts("Subes, limpias la torre, y llegas a la jefa. En pantalla dice: líder bandido.", s)[0])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-ar", str(sr), "-ac", "1", mp3[:-3] + "wav"], check=True)
    x, _ = sf.read(mp3[:-3] + "wav"); n = int(.02 * sr); e = np.array([db(x[i:i + n]) for i in range(0, len(x) - n, n)])
    voz = e > -42; fin = np.where(voz)[0][-1]; i = fin; h = 0
    while i > 0 and h < 7: i -= 1; h = 0 if voz[i] else h + 1    # primera pausa ≥ .14 s hacia atrás
    c = x[max(0, (i + h - 1) * n):(fin + 4) * n]; print(s, "dura", round(len(x) / sr, 2), "trozo", round(len(c) / sr, 2), "nivel", round(db(c), 1), "original", round(db(a[int(5.4 * sr):int(6.9 * sr)]), 1))
    c = c * 10 ** ((db(a[int(5.4 * sr):int(6.9 * sr)]) - db(c)) / 20); k = int(.01 * sr); c[:k] *= np.linspace(0, 1, k); c[-k:] *= np.linspace(1, 0, k)
    y = a.copy(); i0, i1 = int(A * sr), int(Z * sr); y[i0:i1] = 0
    if len(c) <= i1 - i0 + int(.3 * sr): y[i0:i0 + len(c)] = c; sf.write(f"voz/_apartadas/p6_2_nueva_{s}.wav", y, sr)
