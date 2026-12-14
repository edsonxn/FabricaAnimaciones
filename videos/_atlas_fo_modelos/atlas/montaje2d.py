# -*- coding: utf-8 -*-
"""Montaje de la demo _atlas_fo_modelos (forma de _ref_forsaken/atlas/montaje2d.py): A (0-2,8) + B (2,6-30) fundidas bajo
el desenfoque de pantalla + capa 2D con la interfaz del Pip-Boy (mg_fo: aviso de ubicación, ficha) y los medallones del Kit
(mg_atlas_ref) anclados a la toma + audio OFICIAL del juego (tema principal y efectos de «Fallout - Sound.bsa»).
  python videos/_atlas_fo_modelos/atlas/montaje2d.py [--cuadros 6 11 22 …]   → render/atlas_fo_modelos.mp4
Antes: render.py de A, B y retratos a render/_3d/ (ver ESTADO.md).
Nombres de la versión en español del juego (FalloutNV.esm: «Casino Lucky 38», «el Strip»).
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
import mg_fo as F  # noqa: E402

FFMPEG = r"C:\ffmpeg\bin\ffmpeg.exe"
FPS, W, H = 30, 1920, 1080
R3 = os.path.join(AQUI, "render", "_3d")
AU = os.path.join(os.path.dirname(AQUI), "audio_juego")
A0, A1, B0, B1 = 0.0, 2.8, 2.6, 30.0
FIN = 30.0
VERDE = F.VERDE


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
RET_FICHAS = retrato(os.path.join(R3, "retratos", "a3d_retratos_01.50.jpg"), 960, 560, 560)


def P(t, i):
    return AN.P(t - B0, i, 200)


def retrato_de_B(t, ancla, lado, dy=0, xy=None):
    """medallón recortado de la PROPIA toma B (el lugar tal como sale en la escena) alrededor de un ancla."""
    xy = xy or P(t, ancla) or (W / 2, H / 2)
    x = int(min(max(xy[0], lado / 2), W - lado / 2))
    y = int(min(max(xy[1] + dy, lado / 2), H - lado / 2))
    return rgba(VB.cuadro(int(round((t - B0) * FPS)))).crop((x - lado // 2, y - lado // 2, x + lado // 2, y + lado // 2))


RET_L38 = retrato_de_B(9.0, "lucky38", 300, xy=(955, 590))       # la cabeza de la aguja (cuadro mirado a mano)


def pega_mg(img, fn, dt, dur, x, y, centro=True):
    """pega una pieza de mg_fo (fn(dt, dur, marcas) → BGRA); (x, y) = centro, o esquina si centro=False."""
    if dt < 0 or dt > dur:
        return
    a = fn(dt, dur, [])
    pieza = Image.fromarray(a[..., [2, 1, 0, 3]].copy(), "RGBA")
    if centro:
        x, y = x - pieza.width / 2, y - pieza.height / 2
    img.alpha_composite(pieza, (int(x), int(y)))


def placa_pip(img, t, xy, titulo, sub, dur, d):
    """placa del Pip-Boy (verde fósforo sobre panel oscuro) a la derecha del medallón."""
    a = M.env(t - .35, dur - .35, .35, .35)
    if a <= 0 or xy is None:
        return
    fT, fS = F.fuente("b", 48, "Bold Condensed"), F.fuente("b", 30)
    tmp = ImageDraw.Draw(Image.new("RGBA", (4, 4)))
    pw = int(max(tmp.textlength(titulo.upper(), font=fT), tmp.textlength(sub, font=fS)) + 44)
    pl = Image.new("RGBA", (pw, 104), (0, 0, 0, 0))
    dp = ImageDraw.Draw(pl)
    dp.rectangle((0, 0, pw - 1, 103), fill=F.FONDO + (226,), outline=VERDE + (255,), width=2)
    dp.line([(16, 62), (pw - 16, 62)], fill=VERDE + (190,), width=2)
    dp.text((22, 6), titulo.upper(), font=fT, fill=VERDE + (255,))
    dp.text((22, 66), sub, font=fS, fill=VERDE + (235,))
    M.pegar(img, pl, xy[0] + d * .5 + 26, xy[1] - 58, a)


AV_UBIC = F.aviso("El Strip", "Ubicación descubierta")
FICHA_LASER = F.ficha("Defensa antimisiles", filas=[("Torre", "Lucky 38"), ("Dueño", "Mr. House"), ("Fecha", "23-oct-2077")],
                      texto="Sus láseres derriban las ojivas.",
                      cab="DATOS", w=720)


def capa2d(img, t):
    pega_mg(img, AV_UBIC, t - 5.2, 3.0, 70, 90, centro=False)
    l38 = P(t, "lucky38")
    G.medallon_lugar(img, t - 6.8, l38 and (l38[0] - 330, l38[1] + 40), RET_L38, "", dur=2.6, d=150, color=VERDE)
    placa_pip(img, t - 6.8, l38 and (l38[0] - 330, l38[1] + 40), "Casino Lucky 38", "la torre de Mr. House", 2.6, 150)
    pega_mg(img, FICHA_LASER, t - 10.0, 4.6, 1500, 560)
    sm = P(t, "strip_mapa")
    G.medallon_lugar(img, t - 21.4, sm and (sm[0], sm[1] - 150), RET_FICHAS, "", dur=6.6, d=160, color=VERDE)
    placa_pip(img, t - 21.4, sm and (sm[0], sm[1] - 150), "El Strip", "los casinos de New Vegas", 6.6, 160)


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
_L = "sound/fx/qst/helios_one/"
_E = "sound/fx/fx/explosion/"
SONIDOS = [("MainTitle.mp3", 0.0, 0.0, -8),
           (_L + "sfx_heliosone_redlaser.wav", 8.2, 0.0, -6),
           (_L + "laserbeam/helios_laserbeam_01.wav", 9.4, 0.0, -2),
           ("sound/fx/fx/laser/beam/fx_laser_beam_02.wav", 10.5, 0.0, -3),
           (_L + "laserbeam/helios_laserbeam_01.wav", 11.5, 0.0, -3),
           ("sound/fx/fx/laser/beam/fx_laser_beam_02.wav", 12.5, 0.0, -3),
           (_E + "artillery/distant_explosion/fx_nellis_distant_explo_01.wav", 9.7, 0.0, -2),
           (_E + "artillery/distant_explosion/fx_nellis_distant_explo_02.wav", 10.8, 0.0, -3),
           (_E + "artillery/distant_explosion/fx_nellis_distant_explo_01.wav", 11.8, 0.0, -4),
           (_E + "nuke/small/fx_explosion_nuke_small_2d.wav", 12.8, 0.0, -6)]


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
    final = os.path.join(out, "atlas_fo_modelos.mp4")
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", mudo, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "192k", "-shortest", final], check=True)
    print(final)


if __name__ == "__main__":
    main()
