# -*- coding: utf-8 -*-
"""Montaje del estudio _ref_forsaken: A (0-2,8) + B (2,6-25,0) fundidos bajo el desenfoque, + capa 2D (mg_atlas_ref) a los
tiempos MEDIDOS de la referencia, + el audio de la referencia (solo estudio interno).
  python videos/_ref_forsaken/atlas/montaje2d.py [--cuadros 3.3 7 12.5 …]     → render/ref_forsaken.mp4 + render/lado_a_lado.mp4
"""
import os
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(AQUI)))
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
import mg_atlas as M  # noqa: E402
import mg_atlas_ref as G  # noqa: E402

FFMPEG = r"C:\ffmpeg\bin\ffmpeg.exe"
FPS, W, H = 30, 1920, 1080
REF = os.path.join(RAIZ, "canales", "arte", "cronicas_warcraft", "ref_IA6dEQpchy8")
R3 = os.path.join(AQUI, "render", "_3d")
A0, A1, B0, B1 = 0.0, 2.8, 2.6, 25.0
FIN = 25.0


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


VA, VB = Video(os.path.join(R3, "A.mp4")), Video(os.path.join(R3, "B.mp4"))
AN = M.Anclas(os.path.join(R3, "B.anclas.json"))
CL_NAXX = Video(os.path.join(REF, "clips", "naxx_rayo.mp4"))
CL_SYLV = Video(os.path.join(REF, "clips", "sylvanas.mp4"))
CARAS = [Image.open(os.path.join(AQUI, "caras", f"{r}.png")).convert("RGBA") for r in ("ren1", "ren2", "ren3", "renf")]
UC_IMG = Image.open(os.path.join(AQUI, "caras", "undercity.png")).convert("RGBA")


def P(t, i):
    return AN.P(t - B0, i, 200)


def capa2d(img, t):
    G.titulo_zona(img, t - 3.1, "Claros de Tirisfal", "Ruinas de Lordaeron", dur=2.0)
    # P7 tarjeta-clip de la necrópolis con su punteada al modelo
    if 6.2 <= t <= 10.6:
        G.tarjeta_clip(img, t - 6.2, rgba(CL_NAXX.cuadro(int((t - 6.2 + 9.6) * FPS))), "Naxxramas", "Reino Renegado · Acto III",
                       dur=4.4, x=46, y=118, ancho=640, ancla=P(t, "naxx"))
    # P9-P12 medallón de Entrañas sobre su letrero; placa en 12,2; se encoge y se va con Sylvanas
    uc = P(t, "letrero_uc")
    if uc:
        uc = (uc[0], uc[1] + 6)            # ref.: el medallón va justo DEBAJO de la necrópolis mini, sobre el letrero
    G.medallon_lugar(img, t - 10.5, uc, UC_IMG, "Entrañas" if t < 20.0 else "", "construida por los muertos, para los muertos",
                     dur=10.3, d=170, placa_t=1.7, salida=(9.6, 10.2))
    # P11 fila de renegados + hueco tachado
    G.fila_retratos(img, t - 17.0, (880, 800), CARAS, "NO HAY RENEGADOS NUEVOS", dur=3.3, d=110, paso=130, cada=.3, t_hueco=1.4,
                    t_tacha=1.65, t_leyenda=1.75)
    # P12 tarjeta de Sylvanas con punteada al letrero de Entrañas + cita
    if 20.0 <= t <= 24.6:
        G.tarjeta_clip(img, t - 20.0, rgba(CL_SYLV.cuadro(int((t - 20.0) * FPS))), "Sylvanas Brisaveloz",
                       "Reino Renegado · Acto III", dur=4.6, x=1150, y=76, ancho=700, ancla=uc)
    G.cita_placa(img, t - 21.0, "Sylvanas Brisaveloz", "Líder de los Renegados",
                 "El destino de los Renegados está en tus manos.", dur=3.5, y=800)


def cuadro(t):
    if t < B0:
        f = VA.cuadro(int(round(t * FPS)))
    elif t > A1:
        f = VB.cuadro(int(round((t - B0) * FPS)))
    else:
        k = (t - B0) / (A1 - B0)
        f = cv2.addWeighted(VA.cuadro(int(round(t * FPS))), 1 - k, VB.cuadro(int(round((t - B0) * FPS))), k, 0)
    # P2: el zoom de la mesa al continente va con un desenfoque de PANTALLA COMPLETA (no de profundidad), como la ref.
    sg = float(np.interp(t, [1.25, 1.6, 2.0, 2.6, 2.85, 3.05], [0, 5, 9, 12, 6, 0]))
    if sg > .3:
        f = cv2.GaussianBlur(f, (0, 0), sg * f.shape[1] / 1920)
    img = rgba(f)
    capa2d(img, t)
    return cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2BGR)


def main():
    out = os.path.join(AQUI, "render")
    if "--cuadros" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--cuadros") + 1:]]
        os.makedirs(os.path.join(out, "_cuadros2d"), exist_ok=True)
        for t in ts:
            cv2.imwrite(os.path.join(out, "_cuadros2d", f"m_{t:05.2f}.jpg"), cuadro(t))
        return
    mudo = os.path.join(out, "_mudo.mp4")
    p = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-framerate",
                          str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", mudo],
                         stdin=subprocess.PIPE)
    for i in range(int(FIN * FPS)):
        p.stdin.write(cuadro(i / FPS).tobytes())
    p.stdin.close()
    p.wait()
    ref = os.path.join(REF, "dl", "ref_0-30.mp4")
    nuestro = os.path.join(out, "ref_forsaken.mp4")
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", mudo, "-i", ref, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
                    "-shortest", nuestro], check=True)
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", ref, "-i", mudo, "-filter_complex",
                    "[0:v]trim=0:25,setpts=PTS-STARTPTS,scale=960:540,drawtext=text='REFERENCIA':x=16:y=12:fontsize=26:"
                    "fontcolor=white:box=1:boxcolor=black@0.6[a];[1:v]scale=960:540,drawtext=text='KIT ATLAS':x=16:y=12:"
                    "fontsize=26:fontcolor=yellow:box=1:boxcolor=black@0.6[b];[a][b]hstack[v]",
                    "-map", "[v]", "-map", "0:a", "-t", "25", "-c:v", "libx264", "-crf", "19", "-c:a", "aac",
                    os.path.join(out, "lado_a_lado.mp4")], check=True)
    print(nuestro)


if __name__ == "__main__":
    main()
