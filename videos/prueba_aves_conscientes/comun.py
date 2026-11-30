# -*- coding: utf-8 -*-
"""Utilidades de las 5 muestras visuales de prueba_aves_conscientes (experimento sin canal, 30-nov-2026)."""
import os
import subprocess

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

D = os.path.dirname(os.path.abspath(__file__))
MED = os.path.join(D, "medios")
SAL = os.path.join(D, "salida")
PRE = os.path.join(D, "previews")
SFX = r"E:\FabricaAnimaciones\sfx_biblioteca"
W, H, FPS = 1920, 1080, 30
FUENTES = r"C:\Windows\Fonts"


def fuente(nombre, tam):
    return ImageFont.truetype(os.path.join(FUENTES, nombre), tam)


def img(nombre):
    """Imagen de medios/ como float32 RGB 0-1."""
    a = cv2.imread(os.path.join(MED, nombre), cv2.IMREAD_COLOR)
    return cv2.cvtColor(a, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0


def cubrir(a, w=W, h=H):
    """Escala para cubrir w×h y recorta al centro."""
    ih, iw = a.shape[:2]
    s = max(w / iw, h / ih)
    b = cv2.resize(a, (int(round(iw * s)), int(round(ih * s))), interpolation=cv2.INTER_CUBIC)
    y0 = (b.shape[0] - h) // 2
    x0 = (b.shape[1] - w) // 2
    return b[y0:y0 + h, x0:x0 + w]


def encuadre(a, cx, cy, zoom, w=W, h=H, ang=0.0):
    """Cámara: centro (cx, cy) en fracciones de la imagen, zoom ≥ 1 sobre la imagen ya cubierta a w×h."""
    base = cubrir(a, w, h) if a.shape[:2] != (h, w) else a
    M = cv2.getRotationMatrix2D((cx * w, cy * h), ang, zoom)
    M[0, 2] += w / 2 - cx * w
    M[1, 2] += h / 2 - cy * h
    return cv2.warpAffine(base, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def suave(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def grano(shape, fuerza, rng):
    return (rng.standard_normal(shape[:2]).astype(np.float32) * fuerza)[..., None]


def vineta(w=W, h=H, fuerza=0.5, radio=0.75):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.sqrt(((x - w / 2) / (w / 2)) ** 2 + ((y - h / 2) / (h / 2)) ** 2)
    return (1 - fuerza * suave((r - radio * 0.6) / (1.4 - radio * 0.6)))[..., None]


def texto_rgba(w, h, dibujar):
    """Capa RGBA float 0-1 dibujada con PIL: dibujar(draw)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dibujar(ImageDraw.Draw(im), im)
    return np.asarray(im).astype(np.float32) / 255.0


def sobre(fondo, capa, x=0, y=0, alfa=1.0):
    """Compone una capa RGBA (float) sobre fondo RGB en (x, y)."""
    h, w = capa.shape[:2]
    H_, W_ = fondo.shape[:2]
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W_), min(y + h, H_)
    if x1 <= x0 or y1 <= y0:
        return fondo
    c = capa[y0 - y:y1 - y, x0 - x:x1 - x]
    a = c[..., 3:4] * alfa
    fondo[y0:y1, x0:x1] = fondo[y0:y1, x0:x1] * (1 - a) + c[..., :3] * a
    return fondo


class Video:
    """Tubo a ffmpeg (sin audio); al cerrar se mezcla el audio con mezclar()."""

    def __init__(self, nombre, fps=FPS):
        self.mudo = os.path.join(SAL, nombre + "_mudo.mp4")
        self.final = os.path.join(SAL, nombre + ".mp4")
        self.p = subprocess.Popen(
            ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
             "-r", str(fps), "-i", "-", "-c:v", "h264_nvenc", "-preset", "p6", "-cq", "19", "-pix_fmt", "yuv420p",
             self.mudo], stdin=subprocess.PIPE)
        self.n = 0
        self.cuadros = {}

    def put(self, f):
        b = (np.clip(f, 0, 1) * 255 + 0.5).astype(np.uint8)
        self.p.stdin.write(b.tobytes())
        self.n += 1
        return b

    def guardar_cuadro(self, f, etiqueta):
        self.cuadros[etiqueta] = (np.clip(f, 0, 1) * 255).astype(np.uint8)

    def cerrar(self, pistas, dur):
        """pistas = [(archivo, inicio_s, volumen_db, opciones_extra)]."""
        self.p.stdin.close()
        self.p.wait()
        mezclar(self.mudo, self.final, pistas, dur)
        if self.cuadros:
            hoja(self.cuadros, os.path.join(PRE, os.path.basename(self.final).replace(".mp4", "_hoja.jpg")))


def mezclar(mudo, final, pistas, dur):
    args = ["ffmpeg", "-y", "-loglevel", "error", "-i", mudo]
    filt = []
    for i, (arch, ini, db, extra) in enumerate(pistas):
        ruta = arch if os.path.isabs(arch) else os.path.join(SFX, arch)
        args += ["-i", ruta]
        ms = int(ini * 1000)
        filt.append(f"[{i + 1}:a]aresample=48000,aformat=channel_layouts=stereo{(',' + extra) if extra else ''},"
                    f"volume={db}dB,adelay={ms}|{ms}[a{i}]")
    mix = "".join(f"[a{i}]" for i in range(len(pistas)))
    filt.append(f"{mix}amix=inputs={len(pistas)}:normalize=0,alimiter=limit=0.89,atrim=0:{dur},"
                f"afade=t=out:st={dur - 0.6}:d=0.6[aout]")
    args += ["-filter_complex", ";".join(filt), "-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac",
             "-b:a", "192k", "-shortest", final]
    subprocess.run(args, check=True)


def hoja(cuadros, ruta, ancho=640):
    ks = list(cuadros)
    h = int(ancho * H / W)
    cols = 3
    filas = (len(ks) + cols - 1) // cols
    s = Image.new("RGB", (ancho * cols, (h + 28) * filas), (20, 20, 20))
    d = ImageDraw.Draw(s)
    f = fuente("consola.ttf", 18)
    for i, k in enumerate(ks):
        x, y = (i % cols) * ancho, (i // cols) * (h + 28)
        s.paste(Image.fromarray(cuadros[k]).resize((ancho, h)), (x, y + 28))
        d.text((x + 6, y + 5), k, font=f, fill=(255, 255, 255))
    s.save(ruta, quality=82)
