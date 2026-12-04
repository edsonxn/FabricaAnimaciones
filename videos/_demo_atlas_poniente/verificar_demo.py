# -*- coding: utf-8 -*-
"""verificar de la DEMO (= nucleo/verificar.py adaptado: la demo no tiene timeline.json ni audio/final.wav).
(1) Whisper frase por frase sobre la mezcla FINAL (salida/mezcla.wav) con el CER contra voz/frases.json,
(2) duración y desfase audio del MASTER vs la mezcla, (3) hoja de 12 cuadros decodificados del MASTER.
Usa la GPU (Whisper): python nucleo/atlas3d/turno.py --yo _demo_atlas_poniente "python videos/_demo_atlas_poniente/verificar_demo.py"
"""
import json
import os
import subprocess
import sys

import cv2
import librosa
import numpy as np
import soundfile as sf

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
from qa import cer  # noqa: E402

M = os.path.join(AQUI, "salida", "demo_atlas_poniente_MASTER.mp4")
MEZ = os.path.join(AQUI, "salida", "mezcla.wav")
PREV = os.path.join(AQUI, "previews"); os.makedirs(PREV, exist_ok=True)
FR = json.load(open(os.path.join(AQUI, "voz", "frases.json"), encoding="utf-8"))

# (1) inteligibilidad sobre la mezcla final
from faster_whisper import WhisperModel  # noqa: E402
y, sr = sf.read(MEZ)
m16 = librosa.resample(y.mean(1).astype(np.float32), orig_sr=sr, target_sr=16000)
wm = WhisperModel("large-v3", device="cuda", compute_type="float16")
cs, malas = [], []
for f in FR:
    a, b = int(max(0., f["inicio"] - .15) * 16000), int((f["inicio"] + f["dur"] + .15) * 16000)
    segs, _ = wm.transcribe(m16[a:b], language="es", beam_size=5)
    hyp = " ".join(s.text for s in segs).strip()
    c = cer(f["texto"], hyp); cs.append(c)
    if c > .02:
        malas.append((f["i"], round(c, 3), hyp))
print(f"Inteligibilidad (Whisper sobre la mezcla final): CER medio {np.mean(cs):.4f}, frases con CER>2%: {len(malas)}")
for m in malas:
    print("   ", m)

# (2) duración y desfase
info = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration,width,height,r_frame_rate",
                       "-of", "compact", M], capture_output=True, text=True).stdout.strip()
print("MASTER:", M, "\n", info)
tmp = os.path.join(PREV, "_audio_master.wav")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", M, "-vn", "-ac", "1", "-ar", "48000", tmp], check=True)
a = y.mean(1).astype(np.float32)
b, _ = sf.read(tmp, dtype="float32")
seg = slice(int(20 * 48000), int(30 * 48000))
from scipy.signal import correlate  # noqa: E402
c = correlate(b[seg], a[seg], mode="full", method="fft")
lag = int(np.argmax(c) - (len(a[seg]) - 1))
print(f"Desfase audio MP4 vs mezcla: {lag} muestras ({lag / 48:.2f} ms)")
os.remove(tmp)

# (3) hoja de 12 cuadros decodificados del MASTER
total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", M],
                             capture_output=True, text=True).stdout.strip())
tiles = []
for t in np.linspace(2.0, total - 1.5, 12):
    out = os.path.join(PREV, f"_f_{t:07.2f}.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", M, "-frames:v", "1", "-vf", "scale=640:360",
                    out], check=True)
    im = cv2.imread(out)
    cv2.putText(im, f"{t:.1f}s", (8, 350), cv2.FONT_HERSHEY_SIMPLEX, .6, (0, 0, 0), 3, cv2.LINE_AA)
    cv2.putText(im, f"{t:.1f}s", (8, 350), cv2.FONT_HERSHEY_SIMPLEX, .6, (255, 255, 255), 1, cv2.LINE_AA)
    tiles.append(im)
    os.remove(out)
cv2.imwrite(os.path.join(PREV, "final_hoja.jpg"), np.vstack([np.hstack(tiles[i:i + 3]) for i in range(0, 12, 3)]),
            [cv2.IMWRITE_JPEG_QUALITY, 88])
print(os.path.join(PREV, "final_hoja.jpg"))
