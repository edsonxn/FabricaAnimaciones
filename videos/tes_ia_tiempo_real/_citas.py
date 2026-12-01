"""Regla de oro 10 (19-nov): lo que la voz manda oír SE OYE en la mezcla FINAL. Cada bloque de gameplay (PISTA g_<bloque>) se saca
del MASTER en su sitio real (fin de la frase de POST + 0,15 s, igual que efectos.py), se mide contra la música y Whisper comprueba que
ahí hablan los NPC (y no hay silencio). Los bloques que la voz anuncia con «Escucha…/lo que vas a oír» se unen en
previews/citas_audio.mp3 para escucharlos. 1-dic-2026"""
import json
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
from secuencia_fx import _norm  # noqa: E402

MASTER = os.environ.get("CITAS_DE", "salida/tes_ia_tiempo_real_MASTER.mp4")
CITADOS = ["frio", "tienda", "corte", "lento"]       # la voz dice «vas a oír» / «Escucha»
TRAMO = 9.0                                         # s de cada bloque que se revisan


def db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


def post():
    src = open("efectos.py", encoding="utf-8").read()
    i = src.index("POST = {")
    j = src.index("}", i)
    return eval(src[i + 7:j + 1])


def fin_de(frase, pal):
    ag = [w for w in (_norm(x) for x in frase.split()) if w]
    for i in range(len(pal) - len(ag) + 1):
        if all(pal[i + k][0] == ag[k] for k in range(len(ag))):
            return pal[i + len(ag) - 1][2]
    raise SystemExit(f"la voz no dice «{frase}»")


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def main():
    if not os.path.exists(MASTER):
        sys.exit("falta el MASTER")
    tl = json.load(open("timeline.json", encoding="utf-8"))
    pal = [(_norm(w["w"]), w["s"], w["e"]) for e in tl["escenas"] for fr in e["frases"] for w in fr["words"]]
    pal = [p for p in pal if p[0]]
    os.makedirs("previews/_citas", exist_ok=True)
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8")
    mus, sr_m = sf.read("audio/musica.wav", always_2d=True)
    partes, malas = [], 0
    for b, frase in post().items():
        a = fin_de(frase, pal) + .15
        t = min(TRAMO, dur(f"sfx/g_{b}.mp3"))
        w = f"previews/_citas/{b}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.2f}", "-i", MASTER, "-t", f"{t:.2f}", "-vn", "-ac", "1",
                        "-ar", "16000", w], check=True)
        x, sr = sf.read(w)
        segs, _ = m.transcribe(w, vad_filter=True, language="es")
        texto = " ".join(s.text.strip() for s in segs)
        nivel = db(x)
        musica = db(mus[int(a * sr_m):int((a + t) * sr_m)])
        ok = nivel > -32 and len(texto) >= 8
        malas += not ok
        marca = "★" if b in CITADOS else " "
        print(f"{'OK' if ok else '✗ '} {marca} {b:11s} {a // 60:02.0f}:{a % 60:05.2f}  {nivel:5.1f} dB (música {musica:5.1f})  «{texto[:90]}»")
        if b in CITADOS:
            partes += [w, "silencio"]
    sil = "previews/_citas/sil.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=16000:cl=mono", "-t", "1", sil], check=True)
    lista = "previews/_citas/lista.txt"
    with open(lista, "w") as f:
        for p in partes:
            f.write(f"file '{os.path.basename(sil if p == 'silencio' else p)}'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-b:a", "128k", "previews/citas_audio.mp3"],
                   check=True)
    print("previews/citas_audio.mp3 listo ·", "TODO SE OYE" if malas == 0 else f"{malas} bloque(s) sin oírse")


if __name__ == "__main__":
    main()
