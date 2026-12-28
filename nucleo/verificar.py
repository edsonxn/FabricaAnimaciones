# -*- coding: utf-8 -*-
"""Control de calidad final: (1) Whisper frase por frase sobre audio/final.wav (CER con el guion),
(2) duración y desfase audio/video del MASTER, (3) hoja de 12 cuadros decodificados del MASTER.
Uso: python fab.py <video> verificar"""
import glob
import json
import os
import subprocess

import cv2
import librosa
import numpy as np
import soundfile as sf

import config
from motor import VERTICAL as VERT
from qa import cer

TL = json.load(open("timeline.json", encoding="utf-8"))
os.makedirs("previews", exist_ok=True)

# (1) inteligibilidad sobre la mezcla final (un video sin voz no tiene frases que comprobar)
SIN_VOZ = not any(e["frases"] for e in TL["escenas"])
y, sr = sf.read("audio/final.wav")
malas, cs = [], []
if not SIN_VOZ:
    from faster_whisper import WhisperModel
    m16 = librosa.resample(y.mean(1).astype(np.float32), orig_sr=sr, target_sr=16000)
    _cpu = bool(os.environ.get("FAB_WHISPER_CPU"))   # como idioma_voz/tts_select: CPU cuando otra sesión llena la GPU (4-dic-2026:
    wm = WhisperModel("large-v3", device="cpu" if _cpu else "cuda",   # dos large-v3 en 8 GB tumbaron verificar con 0xC0000409)
                      compute_type="int8" if _cpu else ("int8_float16" if os.environ.get("FAB_WHISPER_INT8") else "float16"))   # INT8 en GPU: como idioma_voz
for e in ([] if SIN_VOZ else TL["escenas"]):
    for f in e["frases"]:
        a, b = int(max(0.0, f["t0"] - 0.15) * 16000), int((f["t1"] + 0.15) * 16000)
        prompt = "Número uno: el pan." if f["texto"].startswith("Número") else None
        segs, _ = wm.transcribe(m16[a:b], language=config.VOZ["idioma"], beam_size=5, initial_prompt=prompt)
        hyp = " ".join(s.text for s in segs).strip()
        c = cer(f["texto"], hyp)
        cs.append(c)
        if c > 0.02:
            malas.append((f["key"], round(c, 3), hyp))
if cs:
    print(f"Inteligibilidad (Whisper sobre la mezcla final): CER medio {np.mean(cs):.4f}, frases con CER>2%: {len(malas)}")
else:
    print("Video sin voz: se omite la comprobación con Whisper.")
for m in malas:
    print("   ", m)

# (2) y (3) sobre el MASTER
masters = glob.glob("salida/*_MASTER.mp4")
if not masters:
    print("Sin MASTER todavía: se omiten duración, desfase y cuadros.")
    raise SystemExit
M = masters[0]
info = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration,width,height,r_frame_rate",
                       "-of", "compact", M], capture_output=True, text=True).stdout.strip()
print("MASTER:", M, "\n", info)
tmp = "previews/_audio_master.wav"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", M, "-vn", "-ac", "1", "-ar", "48000", tmp], check=True)
a, _ = sf.read("audio/final.wav", dtype="float32")   # float32: con 29 min el float64 no cabía (15-nov-2026)
b, _ = sf.read(tmp, dtype="float32")
a = a.mean(1, dtype=np.float32)
seg = slice(int(20 * 48000), int(30 * 48000))
from scipy.signal import correlate
c = correlate(b[seg], a[seg], mode="full", method="fft")
lag = int(np.argmax(c) - (len(a[seg]) - 1))
print(f"Desfase audio MP4 vs master: {lag} muestras ({lag / 48:.2f} ms)")
os.remove(tmp)
PC = 6 if VERT else 3
tiles = []
for t in np.linspace(2.0, TL["total"] - 1.5, 12):
    out = f"previews/_f_{t:07.2f}.png"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", M, "-frames:v", "1", "-vf", "scale=%d:%d" % ((360, 640) if VERT else (640, 360)), out], check=True)
    im = cv2.imread(out)
    cv2.putText(im, f"{t:.1f}s", (8, im.shape[0] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 3, cv2.LINE_AA)
    cv2.putText(im, f"{t:.1f}s", (8, im.shape[0] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1, cv2.LINE_AA)
    tiles.append(im)
    os.remove(out)
cv2.imwrite("previews/final_hoja.jpg", np.vstack([np.hstack(tiles[i:i + PC]) for i in range(0, 12, PC)]),
            [cv2.IMWRITE_JPEG_QUALITY, 88])
print("previews/final_hoja.jpg")
