# -*- coding: utf-8 -*-
"""Montaje de la demo _atlas_tes_modelos (forma de _ref_forsaken/atlas/montaje2d.py): A (0-2,8) + B (2,6-30) fundidas bajo
el desenfoque de pantalla + capa 2D con la interfaz de Skyrim (mg_tes: aviso de ubicación, ficha del grito) y los medallones
del Kit (mg_atlas_ref) anclados a la toma + audio OFICIAL del juego (música y efectos sacados de «Skyrim - Sounds.bsa»).
  python videos/_atlas_tes_modelos/atlas/montaje2d.py [--cuadros 6 11 22 …]   → render/atlas_tes_modelos.mp4
Antes: render.py de A, B y retratos a render/_3d/ (ver ESTADO.md).
"""
import os
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(AQUI)))
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
import mg_atlas as M  # noqa: E402
import mg_atlas_ref as G  # noqa: E402
import mg_tes as T  # noqa: E402

FFMPEG = r"C:\ffmpeg\bin\ffmpeg.exe"
FPS, W, H = 30, 1920, 1080
R3 = os.path.join(AQUI, "render", "_3d")
AU = os.path.join(os.path.dirname(AQUI), "audio_juego")
A0, A1, B0, B1 = 0.0, 2.8, 2.6, 30.0
FIN = 30.0
ORO_TES = (222, 196, 140)


class Video:
    def __init__(self, ruta):
        self.cap, self.i, self.f = cv2.VideoCapture(ruta), -1, None
        self.n = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))

    def cuadro(self, k):
        k = min(max(k, 0), self.n - 1)
        if k < self.i or k > self.i + 30:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, k)
            self.i = k - 1
        while self.i < k:
            ok, g = self.cap.read()
            if not ok:
                break
            self.f, self.i = g, self.i + 1
        return self.f


def rgba(bgr):
    return Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)).convert("RGBA")


def retrato(ruta, cx, cy, lado):
    im = Image.open(ruta).convert("RGBA")
    return im.crop((cx - lado // 2, cy - lado // 2, cx + lado // 2, cy + lado // 2))


VA, VB = Video(os.path.join(R3, "A.mp4")), Video(os.path.join(R3, "B.mp4"))
AN = M.Anclas(os.path.join(R3, "B.anclas.json"))
RET_DG = retrato(os.path.join(R3, "retratos", "a3d_retratos_01.50.jpg"), 960, 560, 560)


def P(t, i):
    return AN.P(t - B0, i, 200)


def retrato_de_B(t, ancla, lado, dy=0):
    """medallón recortado de la PROPIA toma B (el lugar tal como sale en la escena) alrededor de un ancla."""
    xy = P(t, ancla) or (W / 2, H / 2)
    x = int(min(max(xy[0], lado / 2), W - lado / 2))
    y = int(min(max(xy[1] + dy, lado / 2), H - lado / 2))
    return rgba(VB.cuadro(int(round((t - B0) * FPS)))).crop((x - lado // 2, y - lado // 2, x + lado // 2, y + lado // 2))


RET_DR = retrato_de_B(6.6, "dragonsreach", 360, 430)
RET_CB = retrato_de_B(6.0, "ciudad", 600, 150)


def pega_mg(img, fn, dt, dur, cx, cy):
    """pega una pieza de mg_tes (fn(dt, dur, marcas) → BGRA) centrada en (cx, cy)."""
    if dt < 0 or dt > dur:
        return
    a = fn(dt, dur, [])
    pieza = Image.fromarray(a[..., [2, 1, 0, 3]].copy(), "RGBA")
    img.alpha_composite(pieza, (int(cx - pieza.width / 2), int(cy - pieza.height / 2)))


def placa_tes(img, t, xy, titulo, sub, dur, d):
    """placa a la derecha del medallón con la letra condensada de Skyrim (no la de WoW)."""
    a = M.env(t - .35, dur - .35, .35, .35)
    if a <= 0 or xy is None:
        return
    fT, fS = T.fuente("SemiBold Condensed", 46), T.fuente("Condensed", 28)
    tmp = ImageDraw.Draw(Image.new("RGBA", (4, 4)))
    pw = int(max(tmp.textlength(titulo.upper(), font=fT), tmp.textlength(sub, font=fS)) + 44)
    pl = Image.new("RGBA", (pw, 100), (0, 0, 0, 0))
    dp = ImageDraw.Draw(pl)
    dp.rounded_rectangle((0, 0, pw - 1, 99), radius=6, fill=(10, 9, 8, 222))
    dp.line([(18, 60), (pw - 18, 60)], fill=ORO_TES + (200,), width=2)
    dp.text((22, 6), titulo.upper(), font=fT, fill=(246, 240, 226, 255))
    dp.text((22, 64), sub, font=fS, fill=(226, 218, 200, 255))
    M.pegar(img, pl, xy[0] + d * .5 + 26, xy[1] - 56, a)


AV_UBIC = T.mision("Ubicación descubierta", "Carrera Blanca")
FICHA_GRITO = T.objeto("Aliento de fuego", "*Yol* · *Toor* · *Shul*  —  Fuego, infierno, sol", origen="Grito de dragón")


def capa2d(img, t):
    pega_mg(img, AV_UBIC, t - 5.2, 3.0, W / 2, 170)
    dr = P(t, "dragonsreach")
    dr = dr and (dr[0] + 330, dr[1] + 380)          # el ancla está muy arriba de la torre: el medallón va a su derecha
    G.medallon_lugar(img, t - 6.5, dr, RET_DR, "", dur=2.9, d=150, color=ORO_TES)
    placa_tes(img, t - 6.5, dr, "Dragonsreach", "el palacio del jarl de Carrera Blanca", 2.9, 150)
    pega_mg(img, FICHA_GRITO, t - 10.4, 3.4, 1500, 870)
    G.medallon_lugar(img, t - 10.2, (1010, 880), RET_DG, "", dur=3.6, d=130, color=(255, 140, 50))
    cm = P(t, "ciudad_mapa")
    G.medallon_lugar(img, t - 21.4, cm and (cm[0], cm[1] - 150), RET_CB, "", dur=6.6, d=160, color=ORO_TES)
    placa_tes(img, t - 21.4, cm and (cm[0], cm[1] - 150), "Carrera Blanca", "la ciudad en el corazón de Skyrim", 6.6, 160)


def cuadro(t):
    if t < B0:
        f = VA.cuadro(int(round(t * FPS)))
    elif t > A1:
        f = VB.cuadro(int(round((t - B0) * FPS)))
    else:
        k = (t - B0) / (A1 - B0)
        f = cv2.addWeighted(VA.cuadro(int(round(t * FPS))), 1 - k, VB.cuadro(int(round((t - B0) * FPS))), k, 0)
    sg = float(np.interp(t, [1.25, 1.6, 2.0, 2.6, 2.85, 3.05], [0, 5, 9, 12, 6, 0]))
    if sg > .3:
        f = cv2.GaussianBlur(f, (0, 0), sg * f.shape[1] / 1920)
    img = rgba(f)
    capa2d(img, t)
    return cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2BGR)


# audio: (archivo, inicio en el video, desde dentro del archivo, volumen dB)
SONIDOS = [("music/reveal/mus_reveal_02.xwm", 0.0, 0.0, -9),
           ("music/combat/mus_combat_boss.xwm", 7.2, 0.0, -11),
           ("sound/fx/npc/dragon/flightroar/distant/npc_dragon_flightroar_distant_01.wav", 6.6, 0.0, -4),
           ("sound/fx/npc/dragon/flightroar/npc_dragon_flightroar_01.wav", 8.9, 0.0, -2),
           ("sound/fx/voc/shout/dragontest/firebreath/voc_dragon_yola.wav", 9.8, 0.0, 0),
           ("sound/fx/voc/shout/fx/firebreath/voc_shout_fx_firebreath_a_01.wav", 10.2, 0.0, -1),
           ("sound/fx/npc/dragon/flightroar/npc_dragon_flightroar_03.wav", 14.0, 0.0, -3)]


def audio(salida):
    ent, fil = [], []
    for i, (a, t0, ss, db) in enumerate(SONIDOS):
        ent += ["-ss", str(ss), "-i", os.path.join(AU, a)]
        fil.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={db}dB,"
                   f"adelay={int(t0 * 1000)}|{int(t0 * 1000)}[a{i}]")
    n = len(SONIDOS)
    fil.append("".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0,atrim=0:{FIN},"
               f"afade=t=in:d=0.6,afade=t=out:st={FIN - 2.5}:d=2.5,alimiter=limit=.9[m]")
    subprocess.run([FFMPEG, "-v", "error", "-y", *ent, "-filter_complex", ";".join(fil), "-map", "[m]", "-c:a", "pcm_s16le",
                    salida], check=True)


def main():
    out = os.path.join(AQUI, "render")
    if "--cuadros" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--cuadros") + 1:]]
        os.makedirs(os.path.join(out, "_cuadros2d"), exist_ok=True)
        for t in ts:
            cv2.imwrite(os.path.join(out, "_cuadros2d", f"m_{t:05.2f}.jpg"), cuadro(t))
        return
    mudo, wav = os.path.join(out, "_mudo.mp4"), os.path.join(out, "_audio.wav")
    audio(wav)
    p = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-framerate",
                          str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", mudo],
                         stdin=subprocess.PIPE)
    for i in range(int(FIN * FPS)):
        p.stdin.write(cuadro(i / FPS).tobytes())
    p.stdin.close()
    p.wait()
    final = os.path.join(out, "atlas_tes_modelos.mp4")
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", mudo, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "192k", "-shortest", final], check=True)
    print(final)


if __name__ == "__main__":
    main()
