# -*- coding: utf-8 -*-
"""Doblaje al español de nfl_philly_special (24-dic-2026; copia de mc_pack_seed): voz Damián en español por frase, recortada y ajustada a su hueco del video inglés.
Uso (desde esta carpeta, PYTHONPATH=nucleo):  python doblar.py [gen|ajustar]
  gen     → voz/crudo/<key>.mp3 (solo las que falten; 1 toma, seed fijo)
  ajustar → voz/final/<key>.wav 48 kHz mono: silencios fuera, atempo ≤ 1.12 si no cabe; lista las que siguen sin caber
"""
import json
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
sys.path.insert(0, AQUI)
REF = os.path.join(AQUI, "huecos.txt")   # key|dur_en|hueco (hasta la frase siguiente - 0,25 s)
SR = 48000
ATEMPO_MAX = 1.12

TEXTOS = json.load(open("textos_es.json", encoding="utf-8"))
HUECO = {}
for ln in open(REF, encoding="utf-8"):
    p = ln.rstrip("\n").split("|")
    if len(p) >= 3:
        HUECO[p[0]] = (float(p[1]), float(p[2]))


def gen():
    import tts_eleven as T
    os.makedirs("voz/crudo", exist_ok=True)
    total = 0
    for i, (k, t) in enumerate(TEXTOS.items()):
        dst = f"voz/crudo/{k}.mp3"
        if os.path.exists(dst):
            continue
        audio, costo = T.tts(T.sin_etiquetas(t), seed=1000 + i)
        open(dst, "wb").write(audio)
        total += costo
        print(f"{k}: {costo} cr", flush=True)
    print("créditos usados:", total)


def cargar(src):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def recortar(x, umbral_db=-42, margen=0.04):
    env = np.abs(x)
    u = 10 ** (umbral_db / 20) * max(env.max(), 1e-6)
    idx = np.where(env > u)[0]
    if not len(idx):
        return x
    a = max(0, idx[0] - int(margen * SR))
    b = min(len(x), idx[-1] + int(0.08 * SR))
    return x[a:b]


def atempo(x, f):
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                        "-af", f"atempo={f:.4f}", "-f", "f32le", "-"], input=x.tobytes(), capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32).copy()


def ajustar():
    os.makedirs("voz/final", exist_ok=True)
    malas = []
    filas = []
    for k in TEXTOS:
        x = recortar(cargar(f"voz/crudo/{k}.mp3"))
        dur = len(x) / SR
        dur_en, hueco = HUECO[k]
        f = 1.0
        if dur > hueco:
            f = dur / hueco
            if f > ATEMPO_MAX:
                malas.append((k, dur, hueco, f))
                f = ATEMPO_MAX
            x = atempo(x, f)
        sf.write(f"voz/final/{k}.wav", x, SR, subtype="FLOAT")
        filas.append(f"{k}|{dur:.2f}|{dur_en:.2f}|{hueco:.2f}|{f:.3f}")
    open("ajuste.txt", "w", encoding="utf-8").write("key|dur_es|dur_en|hueco|atempo\n" + "\n".join(filas) + "\n")
    print(f"{len(filas)} frases; con atempo: {sum(1 for r in filas if not r.endswith('1.000'))}; NO caben: {len(malas)}")
    for k, d, h, f in malas:
        print(f"  NO CABE {k}: {d:.2f}s en {h:.2f}s (×{f:.2f})")


if __name__ == "__main__":
    {"gen": gen, "ajustar": ajustar}[sys.argv[1] if len(sys.argv) > 1 else "gen"]()
