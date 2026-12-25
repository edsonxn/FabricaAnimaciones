"""Frases con varias tomas: deja solo la que suena más a español oración por oración y mejor transcrita; las demás a voz/_descarte.
(24-dic: idioma_voz marcó 11 frases rozando 0,80.) Correr en turno.py antes de `seleccionar`."""
import glob, os, re, shutil, sys
sys.path[:0] = [".", "../../nucleo"]
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import librosa
from faster_whisper import WhisperModel
wm = WhisperModel("large-v3", device="cuda", compute_type="float16"); os.makedirs("voz/_descarte", exist_ok=True)
G = {}
for p in glob.glob("voz/cands/*.wav"): G.setdefault(re.sub(r"_s\d+$", "", os.path.basename(p)[:-4]), []).append(p)
for k, ps in sorted(G.items()):
    if len(ps) < 2: continue
    R = []
    for p in ps:
        y, sr = librosa.load(p, sr=16000); segs, _ = wm.transcribe(y, language="es", beam_size=5, vad_filter=True); m, tx = 1.0, []
        for s in segs:
            tx.append(s.text.strip()); a, b = max(0, s.start - .05), s.end + .05
            if b - a < .9: continue
            _, i = wm.transcribe(y[int(a * sr):int(b * sr)], language=None, beam_size=1); m = min(m, dict(i.all_language_probs or []).get("es", 0))
        R.append((m, p, " ".join(tx)))
    R.sort(reverse=True)
    for m, p, t in R: print(f"{k} {os.path.basename(p)} p={m:.2f} {t}", flush=True)
    for m, p, t in R[1:]: shutil.move(p, "voz/_descarte/" + os.path.basename(p))
