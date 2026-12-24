# -*- coding: utf-8 -*-
"""Oye el MASTER completo (voz + música + SFX) y lo compara frase por frase con el guion; deja la copia ligera para Facebook."""
import difflib, json, os, re, subprocess, sys
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")); V = os.path.join(R, "videos", "jch_calle_presidencia"); sys.path.insert(0, V)
import guion
from faster_whisper import WhisperModel
M = os.path.join(V, "salida", "jch_calle_presidencia_MASTER.mp4"); T = json.load(open(os.path.join(V, "codigo", "tiempos.json"), encoding="utf-8"))["frases"]
T_DUR = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", M], capture_output=True, text=True).stdout)
wm = WhisperModel("large-v3", device="cpu", compute_type="int8"); segs, inf = wm.transcribe(M, language="es", beam_size=5, word_timestamps=True)
W = [(w.word, w.start) for s in segs for w in s.words]; n = lambda s: re.sub(r"[^a-z0-9áéíóúñü ]", "", s.lower()).split()
for e in guion.ESCENAS:
    for i, f in enumerate(e["frases"]):
        k = f"{e['id']}_{i}"; t = T[k]; o = " ".join(w for w, s in W if t["t0"] - .3 <= s < t["t1"] + .1)
        print(f"{difflib.SequenceMatcher(None, n(f), n(o)).ratio():.2f} {k} · {o.strip()}")
sal = os.path.join(R, "_subir_fb", "jch_calle_presidencia_fb.mp4"); os.makedirs(os.path.dirname(sal), exist_ok=True)
# Claude in Chrome sube ≤ 10 MB por archivo: 720x1280 en dos pasadas a ~9 MB, como los reels anteriores
os.chdir(os.path.join(V, "salida")); b = int(9.0e6 * 8 / T_DUR - 100e3)
for n_, x in ((1, ["-an", "-f", "null", "NUL"]), (2, ["-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", sal])):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", M, "-vf", "scale=720:1280:flags=lanczos:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "veryslow", "-b:v", str(b), "-pass", str(n_), "-passlogfile", "fb2p"] + x, check=True)
[os.remove(q) for q in os.listdir(".") if q.startswith("fb2p")]; print("copia", round(os.path.getsize(sal) / 1e6, 1), "MB")
