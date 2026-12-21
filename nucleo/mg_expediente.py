# -*- coding: utf-8 -*-
"""Expediente 141 · piezas GRANDES Y LEGIBLES [Ajolote 21-dic-2026]. Complementa nucleo/mg_cod.py.

    import mg_expediente as X
    X.anuncio(pruebas, 20, "CAMBIOS", gancho, remate) ANUNCIO DE LA LISTA: pruebas reales a pantalla completa, una por marca; la última
                                                es el objeto del puesto 20. En vez de C.contador sobre una partida cualquiera.
    X.comparador(antes, despues, ...)           CORTINILLA A PANTALLA COMPLETA. Marca 0 = barre; marca 1 = las dos versiones
                                                enteras lado a lado, círculos y remate. `acerca`=1.8 + marca 2 = la
                                                cámara va al primer círculo.
    X.cierre(miniatura, titulo, faltan)         CIERRE CON DESTINO: el video recomendado grande desde el primer segundo.
                                                Marca 0 = entra; marca 1 = suscriptores que faltan (arriba; el título se
                                                queda). `clip`=(ruta, s) mueve el marco: guardar ese trozo ANTES de
                                                `limpiar` el video recomendado. `sello` opcional con la marca 2.
    X.legible("objetivo", "Juega…", k=1.5)      cualquier pieza de mg_cod a mayor tamaño y sobre panel casi opaco.
Las tres primeras miden 1920×1080: van con x=.5, y=.5. Letra mínima 54 px. Cada `prueba` = (ruta, etiqueta) o
(ruta, etiqueta, segundo_inicial) y admite imagen o video. `luz` > 1 aclara las sombras de ese material.
`python nucleo/mg_expediente.py luz <video>` = clips demasiado oscuros en los primeros 90 s (antes de `video`).
Ninguna inventa cifras: `faltan` y las etiquetas salen del guion o de su fuente.
"""
import importlib.util
import math
import os

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import mg_cod as C

W, H = 1920, 1080
_VIDEO = (".mp4", ".mkv", ".webm", ".mov")
_eo = C._eo


def aclara(im, luz=1.0):
    """Levanta las sombras (gamma) sin quemar lo claro. luz=1 no toca nada."""
    if luz == 1:
        return im
    t = [int(255 * (i / 255) ** (1 / luz) + .5) for i in range(256)]
    return im.convert("RGB").point(t * 3)


class _Material:
    """Imagen (con acercamiento lento) o video (cuadro del segundo t), siempre a 1920×1080."""

    def __init__(self, ruta, ini=0.0, luz=1.0, foco=(.5, .5)):
        self.ruta, self.ini, self.luz, self.cap = ruta, ini, luz, None
        self.video = ruta.lower().endswith(_VIDEO)
        if not os.path.exists(ruta):
            raise FileNotFoundError(ruta)
        self.fija = None if self.video else aclara(C._cubre(ruta, W, H, foco).convert("RGB"), luz)

    def cuadro(self, t, zoom=1.0, centro=(.5, .5)):
        if self.video:
            if self.cap is None:
                self.cap = cv2.VideoCapture(self.ruta)
                self.fps = self.cap.get(cv2.CAP_PROP_FPS) or 30
                self.n = max(1, int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT)))
                self.k, self.ult = -1, None
            k = min(self.n - 1, max(0, int((self.ini + t) * self.fps)))
            if k != self.k:
                if not self.k < k <= self.k + 12:
                    self.cap.set(cv2.CAP_PROP_POS_FRAMES, k)
                    self.k = k - 1
                while self.k < k:
                    ok, f = self.cap.read()
                    self.k += 1
                    if ok:
                        self.ult = f
            if self.ult is None:
                raise RuntimeError(f"no se pudo leer {self.ruta} en {self.ini + t:.2f} s")
            im = Image.fromarray(cv2.cvtColor(self.ult, cv2.COLOR_BGR2RGB))
            if im.size != (W, H):
                im = im.resize((W, H), Image.BICUBIC)
            im = aclara(im, self.luz)
        else:
            im = self.fija
        if zoom > 1.0005:                                   # recorte con decimales: el acercamiento no tiembla
            w, h = W / zoom, H / zoom
            cx, cy = _centro(zoom, centro)
            x, y = min(W - w, max(0, cx * W - w / 2)), min(H - h, max(0, cy * H - h / 2))
            m = np.float32([[zoom, 0, -x * zoom], [0, zoom, -y * zoom]])      # con decimales de píxel y rápido
            im = Image.fromarray(cv2.warpAffine(np.asarray(im), m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE))
        return im


def _centro(z, c):
    """Centro real del encuadre: sin salirse de la imagen."""
    m = .5 / z
    return min(1 - m, max(m, c[0])), min(1 - m, max(m, c[1]))


def _zoom(v):
    return 1.0 + .012 * max(0.0, v)


def _ancho(d, texto, f):
    return sum(f.size * 1.0 if t == "→" else d.textlength(t, font=f) for t in _trozos(texto))


def _trozos(texto):
    return [t for t in texto.replace("→", "\0→\0").split("\0") if t]


def _escribe(d, x, y, texto, f, col):
    """Texto en una línea; la flecha «→» se dibuja porque la letra del canal no la trae."""
    for t in _trozos(texto):
        if t == "→":
            s = f.size
            d.line((x + s * .12, y, x + s * .7, y), fill=col, width=max(3, int(s * .1)))
            d.polygon([(x + s * .9, y), (x + s * .6, y - s * .22), (x + s * .6, y + s * .22)], fill=col)
            x += s
        else:
            d.text((x, y), t, font=f, fill=col, anchor="lm")
            x += d.textlength(t, font=f)


def _placa(d, x, y, texto, f, color, a=255, ancla="l", fondo=(8, 11, 12), filo=None):
    """Texto sobre placa opaca. (x, y) = borde (l/r) o centro (m) y centro vertical. Devuelve la caja."""
    tw = _ancho(d, texto, f)
    px, h = f.size * .42, f.size * 1.42
    x0 = {"l": x, "r": x - tw - 2 * px, "m": x - tw / 2 - px}[ancla]
    caja = (x0, y - h / 2, x0 + tw + 2 * px, y + h / 2)
    d.rectangle(caja, fill=fondo + (int(a * .92),))
    if filo:
        d.rectangle((x0, y - h / 2, x0 + 10, y + h / 2), fill=filo + (int(a),))
    _escribe(d, x0 + px, y, texto, f, color + (int(a),))
    return caja


def _fin(im, dt, dur, entra=.12, sale=.25):
    k = min(1.0, max(0.0, dt / entra)) if entra else 1.0
    return C._bgra(im.convert("RGBA"), min(k, max(0.0, (dur - dt) / sale)))


def anuncio(pruebas, n, sustantivo, gancho=None, remate=None, luz=1.0):
    """`gancho` = lo que hace especial la lista («Que nadie anunció»); `remate` lo releva en la última prueba (sin repetir el número)."""
    mat = [_Material(p[0], p[2] if len(p) > 2 else 0.0, luz) for p in pruebas]
    fE, fR = C.fuente("b", 70, "Bold Condensed"), C.fuente("b", 74, "Bold Condensed")
    fN = C.fuente("b", 330, "Bold Condensed")
    fS = C.ajustar(sustantivo.upper(), "b", 170, 900, peso="Bold Condensed")
    velo = np.zeros((H, W, 4), np.uint8)                     # sombra solo abajo, donde va el número
    velo[..., 3] = (np.clip((np.arange(H) - 560) / 420, 0, 1) ** 1.2 * 215).astype(np.uint8)[:, None]
    velo = Image.fromarray(velo, "RGBA")

    def fn(dt, dur, marcas):
        mk = [0.0] + C._llena(marcas, len(mat), t0=0.0, paso=1.2)[1:]
        i = max(k for k in range(len(mat)) if dt >= mk[k])
        v = dt - mk[i]
        im = mat[i].cuadro(v, 1 + (.03 if i == len(mat) - 1 else .012) * v).copy()
        if i and v < .16:                                    # latigazo: la nueva empuja a la anterior
            u = int(W * _eo(v / .16))
            ant = mat[i - 1].cuadro(dt - mk[i - 1], _zoom(dt - mk[i - 1]))
            j = Image.new("RGB", (W, H))
            j.paste(ant, (-u, 0))
            j.paste(im, (W - u, 0))
            im = j
        im = im.convert("RGBA")
        im.alpha_composite(velo)
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        if pruebas[i][1]:
            _placa(d, 90, 120, pruebas[i][1].upper(), fE, C.BLANCO, 255 * _eo(v / .15), filo=C.AMBAR)
        s = str(n)
        d.text((84, 846), s, font=fN, fill=C.BLANCO + (255,), anchor="lm", stroke_width=8, stroke_fill=(0, 0, 0, 255))
        x = 84 + d.textlength(s, font=fN) + 44
        ultima = i == len(mat) - 1 and remate
        linea = remate if ultima else gancho
        d.text((x, 790 if linea else 850), sustantivo.upper(), font=fS, fill=C.AMBAR + (255,), anchor="lm",
               stroke_width=6, stroke_fill=(0, 0, 0, 255))
        if linea:
            _placa(d, x + 4, 934, linea.upper(), fR, (12, 12, 12) if ultima else C.BLANCO,
                   255 * (_eo((v - .1) / .2) if ultima or not i else 1), fondo=C.AMBAR if ultima else (8, 11, 12))
        im.alpha_composite(capa)
        return _fin(im, dt, dur)
    return fn


def comparador(antes, despues, etq_antes, etq_despues, titulo=None, cambio="CAMBIÓ", circulos=(), circulos_d=None, foco_a=(.5, .5),
               foco_d=(.5, .5), luz=1.0, acerca=1.0):
    ma, md = _Material(antes, 0.0, luz, foco_a), _Material(despues, 0.0, luz, foco_d)
    fE, fP = C.fuente("b", 72, "Bold Condensed"), C.fuente("b", 96, "Bold Condensed")
    fT = C.fuente("b", 54, "Bold Condensed")

    def fn(dt, dur, marcas):
        mk = C._llena(marcas, 2, t0=.8, paso=2.4)
        # solo «antes» → barre a «después» y se queda → en el remate, las dos ENTERAS lado a lado
        p = 1 - _eo((dt - mk[0]) / min(1.1, max(.4, (mk[1] - mk[0]) * .6)))
        v = dt - mk[1]
        z, ce = _zoom(dt), (.5, .5)
        if acerca > 1 and circulos:                          # la cámara se acerca a lo que cambió (marca 2)
            t2 = marcas[2] if marcas and len(marcas) > 2 else max(0.0, mk[0] - 1.6)
            u = min(1.0, max(0.0, (dt - t2) / 1.1))
            u = u * u * (3 - 2 * u)
            z *= 1 + (acerca - 1) * u
            ce = (.5 + (circulos[0][0] - .5) * u, .5 + (circulos[0][1] - .5) * u)
        c0 = _centro(z, ce)
        fd = md.cuadro(dt, z, ce)
        if v < 0:
            im = fd.copy()
            cx = int(W * p)
            if cx > 0:
                im.paste(ma.cuadro(dt, z, ce).crop((0, 0, cx, H)), (0, 0))
            xa = xd = 0
        else:
            u = _eo(v / .4)
            cx, p = int(W * (p + (.5 - p) * u)), .5
            fx = circulos[0][0] if circulos else .5
            xa = xd = int(min(W / 2, max(0, (.5 + (fx - c0[0]) * z) * W - W / 4)))   # recorte que centra lo que cambió
            im = Image.new("RGB", (W, H))
            im.paste(ma.cuadro(dt, z, ce).crop((xa, 0, xa + W // 2, H)), (cx - W // 2, 0))
            im.paste(fd.crop((xd, 0, xd + W // 2, H)), (cx, 0))
            if cx > W // 2:
                im.paste(ma.cuadro(dt, z, ce).crop((0, 0, cx - W // 2, H)), (0, 0))
            elif cx < W // 2:
                im.paste(fd.crop((W // 2 + cx, 0, W, H)), (W // 2 + cx, 0))
        im = im.convert("RGBA")
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        if 2 < cx < W - 2:
            d.rectangle((cx - 5, 0, cx + 5, H), fill=C.BLANCO + (255,))
        aa, ad = min(1.0, p * 4), min(1.0, (1 - p) * 4)
        if aa > .03:
            _placa(d, 80, 930, etq_antes.upper(), fE, C.AMBAR, 255 * aa)
        if ad > .03:
            _placa(d, W - 80, 930, etq_despues.upper(), fE, C.VERDE, 255 * ad, "r")
        if titulo and v < 0:
            _placa(d, 80, 110, titulo.upper(), fT, C.BLANCO, 255 * _eo(dt / .2), filo=C.AMBAR)
        if v >= 0:
            lados = [(q, 0, k) for k, q in enumerate(circulos)] + [(q, cx, k) for k, q in enumerate(circulos_d or circulos)]
            for (fx, fy, fr), lado, k in lados:              # circulos_d = si en la versión nueva está en otro sitio
                u = _eo((v - .25 * k) / .5)
                if u <= 0:
                    continue
                X, Y, R = W / 2 + (fx - c0[0]) * W * z - xa, H / 2 + (fy - c0[1]) * H * z, min(fr * W * z, W * .21)
                X += lado
                pts = [(X + R * 1.1 * math.cos(t), Y + R * .62 * math.sin(t))
                       for t in np.linspace(-.6, -.6 + 2.15 * math.pi * u, 60)]
                d.line(pts, fill=(0, 0, 0, 170), width=20)
                d.line(pts, fill=C.ROJO + (255,), width=12)
            if cambio:
                _placa(d, W / 2, 930, cambio.upper(), fP, C.BLANCO, 255 * _eo((v - .3) / .25), "m", fondo=(176, 32, 26))
        im.alpha_composite(capa)
        return _fin(im, dt, dur)
    return fn


def cierre(miniatura, titulo, faltan=None, cabecera="EL SIGUIENTE EXPEDIENTE", meta="PARA LLEGAR A 1000", sello=None, clip=None):
    # clip = (ruta, segundo): un trozo del video recomendado se mueve dentro del marco entre la miniatura y la marca 1
    mw, mh = 1180, 664
    x0, y0 = (W - mw) // 2, 176
    mini = C._cubre(miniatura, mw, mh).convert("RGB")
    mv = _Material(clip[0], clip[1]) if clip else None
    fondo = Image.blend(mini.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(40)),
                        Image.new("RGB", (W, H), C.OSCURO), .72)
    fC = C.fuente("b", 72, "Bold Condensed")
    fT = C.ajustar(titulo.upper(), "b", 84, 1500, peso="Bold Condensed")
    fF = C.fuente("b", 66, "Bold Condensed")

    def fn(dt, dur, marcas):
        mk = C._llena(marcas, 3, t0=.2, paso=2.5)
        im = fondo.convert("RGBA")
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        v = max(0.0, dt - mk[0])
        a = 255 * _eo(v / .25)
        w = dt - mk[1]
        if faltan is None or w < 0:
            d.text((W / 2, 92), cabecera.upper(), font=fC, fill=C.AMBAR + (int(a),), anchor="mm")
        else:
            _placa(d, W / 2, 86, f"SUSCRÍBETE · FALTAN {faltan} {meta}", fF, C.BLANCO, 255 * _eo(w / .2), "m", fondo=(176, 32, 26))
        im.alpha_composite(capa)
        u = _eo(v / .35)
        if u > .02:
            k = .86 + .14 * u + .05 * min(1.0, v / 13)       # el marco entero crece despacio: no se congela ni se recorta
            foto, q = mini, v - 2.2
            if mv and q > 0 and dt < mk[1]:                  # 2,2 s de miniatura, luego se mueve; vuelve con la marca 1
                foto = Image.blend(mini, mv.cuadro(q).resize((mw, mh), Image.BICUBIC), min(1.0, q / .25, (mk[1] - dt) / .25))
            m = C._alfa(foto.resize((int(mw * k), int(mh * k)), Image.BICUBIC).convert("RGBA"), u)
            X, Y = (W - m.width) // 2, y0 + (mh - m.height) // 2
            im.alpha_composite(m, (X, Y))
            ImageDraw.Draw(im).rectangle((X, Y, X + m.width, Y + m.height), outline=C.AMBAR + (int(255 * u),), width=8)
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        d.text((W / 2, 946), titulo.upper(), font=fT, fill=C.BLANCO + (int(a),), anchor="mm")      # nunca se va
        im.alpha_composite(capa)
        if sello:                                            # en la esquina: no tapa la miniatura que hay que pulsar
            C._estampa(im, sello, x0 + mw + 50, y0 + mh - 110, dt - mk[2], tam=110, giro=-9)
        return _fin(im, dt, dur, sale=.01)
    return fn


_claro = None


def _base():
    """Copia privada de mg_cod con el panel casi opaco: la original sigue igual para todos los videos."""
    global _claro
    if _claro is None:
        s = importlib.util.spec_from_file_location("_mg_cod_claro", C.__file__)
        m = importlib.util.module_from_spec(s)
        s.loader.exec_module(m)
        viejo = m._cristal
        m._cristal = lambda w, h, M=40, alfa=.62: viejo(w, h, M, max(alfa, .9))
        _claro = m
    return _claro


def legible(pieza, *args, k=1.5, **kw):
    fn0 = getattr(_base(), pieza)(*args, **kw)

    def fn(dt, dur, marcas):
        a = fn0(dt, dur, marcas)
        h, w = a.shape[:2]
        kk = min(k, 1800 / w, 1000 / h)
        g = cv2.resize(a, (int(w * kk), int(h * kk)), interpolation=cv2.INTER_CUBIC)
        return g
    return fn


def luz(video, hasta=90, tope=.35, minima=.17):
    """Clips del primer minuto y medio con más de `tope` de píxeles casi negros o luz media bajo `minima`: cambiar el tramo del clip antes de `video`."""
    import json
    raiz = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "videos", video)
    malos = 0
    for b in json.load(open(os.path.join(raiz, "beats.json"), encoding="utf-8")):
        ruta = os.path.join(raiz, "medios", b["id"] + ".mp4")
        if b["t0"] >= hasta or not os.path.exists(ruta):
            continue
        cap = cv2.VideoCapture(ruta)
        dur, v, q = b["t1"] - b["t0"], [], []
        for k in range(4):
            cap.set(cv2.CAP_PROP_POS_MSEC, 1000 * dur * (k + .5) / 4)
            ok, f = cap.read()
            if ok:
                g = cv2.cvtColor(cv2.resize(f, (320, 180)), cv2.COLOR_BGR2GRAY)
                v.append(float((g < 26).mean()))
                q.append(float(g.mean()) / 255)
        if v:
            m, n = sum(v) / len(v), sum(q) / len(q)
            mal = m > tope or n < minima
            malos += mal
            print(f"{'OSCURO' if mal else 'ok    '} {b['id']} {b['t0']:6.1f}-{b['t1']:.1f} s · {m:.0%} casi negro · luz {n:.2f}")
    print(f"{malos} clips oscuros en los primeros {hasta} s")
    return malos


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) == 3 and sys.argv[1] == "luz":
        luz(sys.argv[2])
    else:
        print(__doc__)
