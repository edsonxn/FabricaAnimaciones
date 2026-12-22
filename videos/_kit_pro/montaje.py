# -*- coding: utf-8 -*-
"""3D + aviso de zona + sonido de la prueba de 10 s de las capas PRO.   python videos/_kit_pro/montaje.py
Música: «Duskwood», OST oficial de World of Warcraft (© Blizzard Entertainment); efectos de nuestra biblioteca."""
import os
import subprocess
import sys

import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", ".."))
sys.path[:0] = [RAIZ, os.path.join(RAIZ, "nucleo")]
from nucleo import mg_atlas_ref as ref  # noqa: E402

W, H, FPS, DUR = 1920, 1080, 30, 10.0
CRUDO = os.path.join(AQUI, "render", "ocaso.mp4")
SALIDA = os.path.join(AQUI, "salida", "kit_pro_ocaso_10s.mp4")
SFX = "E:/FabricaAnimaciones/sfx_biblioteca/"
OST = os.path.join(RAIZ, "videos/wow_hardcore_reglas/audio/wow/l8AlVcEvLEE.wav")
T_ZONA = 7.2

# (archivo, entra en s, volumen dB, desde, dura, entrada, salida)
PISTAS = [(OST, 0, -7, 0, 10, .4, 1.3), (SFX + "wow_estofado_poniente__rafaga.mp3", .7, -6, 0, 4.2, .4, 1.4),
          (SFX + "wow_tres_noches__viento.mp3", 2.6, -9, 0, 7.4, 1.2, 1.0), (SFX + "wow_tres_noches__cuervos.mp3", 3.3, -8, 0, 4.5, .1, 1.5),
          (SFX + "wow_tres_noches__campana.mp3", 7.1, -5, 0, 2.9, 0, 1.2)]


def aviso(im, t):
    if t >= T_ZONA:
        ref.titulo_zona(im, t - T_ZONA, "Villa Oscura", "Bosque del Ocaso", dur=DUR - T_ZONA - .1, y=36)


def main():
    os.makedirs(os.path.dirname(SALIDA), exist_ok=True)
    ent = ["-i", CRUDO]
    for p in PISTAS:
        ent += ["-i", p[0]]
    f = []
    for i, (_, t0, db, de, du, fe, fs) in enumerate(PISTAS, 1):
        f.append(f"[{i}:a]atrim={de}:{de + du},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d={max(fe, .01)},"
                 f"afade=t=out:st={du - fs}:d={fs},volume={db}dB,adelay={int(t0 * 1000)}|{int(t0 * 1000)}[a{i}]")
    f.append("".join(f"[a{i}]" for i in range(1, len(PISTAS) + 1)) + f"amix=inputs={len(PISTAS)}:normalize=0:duration=longest,atrim=0:{DUR},loudnorm=I=-15:TP=-1.5[m]")
    lee = subprocess.Popen(["ffmpeg", "-v", "error", "-i", CRUDO, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    esc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + ent[2:]
                           + ["-filter_complex", ";".join(f), "-map", "0:v", "-map", "[m]", "-c:v", "libx264", "-crf", "15", "-preset", "slow",
                              "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-t", str(DUR), "-movflags", "+faststart", SALIDA], stdin=subprocess.PIPE)
    n = 0
    while True:
        b = lee.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        t = n / FPS
        if t >= T_ZONA:
            im = Image.fromarray(np.frombuffer(b, np.uint8).reshape(H, W, 3)).convert("RGBA")
            aviso(im, t)
            b = im.convert("RGB").tobytes()
        esc.stdin.write(b)
        n += 1
    esc.stdin.close()
    print("cuadros", n, "· ffmpeg", esc.wait(), "·", SALIDA)


if __name__ == "__main__":
    main()
