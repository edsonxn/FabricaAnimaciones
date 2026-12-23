"""Capa 2D del Kit Atlas para cod_easter_eggs (copia de cod_cambios_zombies + piezas `jugadores` y `lista`, 22-dic), con el HUD del canal (mg_cod: Bahnschrift, cristal oscuro, ámbar; R37).

    python -X utf8 videos/cod_easter_eggs/atlas/hud.py T1          render/T1_3d.mp4 (+anclas) → render/T1.mp4 (+anclas)
    python -X utf8 videos/cod_easter_eggs/atlas/hud.py T1 --cuadros _dirigir/T1/cuadros   pinta encima de los JPEG de prueba

Piezas de tomas/_plan2d.json (tiempos GLOBALES; se pasan a locales con tomas/_lista.json):
  foto      tarjeta de archivo (foto real con marco de retícula y placa) unida al ancla con línea punteada; en `encoge`
            se pliega y vuela al ancla (la foto «entra» en el lugar del mapa).
  etiqueta  mira de fijado (escuadras) sobre el ancla + guía en codo + placa de cristal con barra de color ARRIBA
            (distinta de la etiqueta con rombo de cod_villanos_zombies, §R58).
  fuente    cintilla pequeña abajo a la izquierda (dentro del margen del HUD).
  jugadores placa con N siluetas de jugador que se encienden en `enciende` y se apagan en `apaga` (la que cae parpadea
            en rojo); `texto` debajo al apagarse la última («SIN 4, NO HAY FINAL»). Arriba a la izquierda.
  lista     columna de fichas (punto de color + nombre) que entran una a una en `entra`; en `marca` cada ficha gana una
            muesca ▲ de su color («mejorados»). Izquierda, a media altura (la derecha es de las pegatinas de efectos.py).
Lo pesado (ffmpeg) va por turno.py.
"""
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
VID = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(VID, "..", "..", "nucleo"))
import mg_cod as C  # noqa: E402

W, H = 1920, 1080
COL = {"ambar": C.AMBAR, "morado": (163, 92, 255), "rojo": C.ROJO, "hueso": C.HUESO, "hielo": (191, 227, 255),
       "fuego": (255, 106, 42), "hielo2": (90, 180, 255), "rayo": (176, 102, 255), "viento": (242, 204, 64)}
FFMPEG = "C:/ffmpeg/bin/ffmpeg.exe" if os.path.exists("C:/ffmpeg/bin/ffmpeg.exe") else "ffmpeg"


def _env(t, dur, e=.3, s=.3):
    return 0.0 if t < 0 or t > dur else max(0.0, min(1.0, t / e, (dur - t) / s))


def _capa(img, a, dibuja):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dibuja(lay, ImageDraw.Draw(lay))
    if a < 1:
        lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a)))
    img.alpha_composite(lay)


def _punteada(d, p0, p1, col, a=230, paso=16, largo=9, ancho=3):
    x0, y0 = p0
    x1, y1 = p1
    L = max(1.0, ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5)
    k = 0.0
    while k < L:
        q0, q1 = k / L, min(L, k + largo) / L
        d.line([(x0 + (x1 - x0) * q0, y0 + (y1 - y0) * q0), (x0 + (x1 - x0) * q1, y0 + (y1 - y0) * q1)],
               fill=col + (a,), width=ancho)
        k += paso


_cache = {}


def _foto(ruta, recorte, ancho):
    k = (ruta, tuple(recorte), ancho)
    if k not in _cache:
        im = Image.open(os.path.join(VID, ruta)).convert("RGB")
        w, h = im.size
        x0, y0, x1, y1 = recorte
        im = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
        alto = int(ancho * im.size[1] / im.size[0])
        _cache[k] = im.resize((ancho, alto), Image.LANCZOS).convert("RGBA")
    return _cache[k]


def foto(img, t, q, Q, sitio):
    """Tarjeta de archivo. `sitio` = centro fijo de la tarjeta (se decide una vez, sin temblor)."""
    dur = q["t1"] - q["t0"]
    te = q.get("encoge", q["t1"]) - q["t0"]
    a = _env(t, dur, .35, .25)
    xy = Q(q["ancla"])
    if a <= 0 or xy is None:
        return
    base = _foto(q["imagen"], q.get("recorte", (0, 0, 1, 1)), 600)
    s0 = .86 + .14 * C._reb(min(1.0, t / .45))
    u = 0.0 if t < te else min(1.0, (t - te) / max(.2, dur - te))      # pliegue hacia el ancla
    ue = C._eo(u)
    s = s0 * (1 - .9 * ue)
    cx = sitio[0] + (xy[0] - sitio[0]) * ue
    cy = sitio[1] + (xy[1] - sitio[1]) * ue
    fw, fh = max(8, int(base.size[0] * s)), max(8, int(base.size[1] * s))
    ft = base.resize((fw, fh), Image.BILINEAR)
    f1, f2 = C.fuente("b", 40, "Bold Condensed"), C.fuente("b", 25, "SemiBold Condensed")
    pw = int(max(C._ancho(q["titulo"], f1), C._ancho(q.get("sub", ""), f2)) + 52)
    ph = 88

    def dib(lay, d):
        x0, y0 = int(cx - fw / 2), int(cy - (fh + ph * (1 - ue)) / 2)
        if ue < .95:                                               # línea punteada tarjeta → ancla + mira en el ancla
            _punteada(d, (cx, y0 + fh / 2), xy, C.AMBAR, int(230 * (1 - ue)))
            r = 16
            C._escuadras(d, xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r, 255 * (1 - ue), L=8, color=C.AMBAR, ancho=3)
        d.rectangle((x0 - 6, y0 - 6, x0 + fw + 6, y0 + fh + 6), fill=C.OSCURO + (235,))
        lay.alpha_composite(ft, (x0, y0))
        d.rectangle((x0, y0, x0 + fw, y0 + fh), outline=C.AMBAR + (255,), width=3)
        C._escuadras(d, x0 - 16, y0 - 16, x0 + fw + 16, y0 + fh + 16, 255, L=max(10, int(30 * s)), color=C.BLANCO, ancho=3)
        if ue < .25:                                               # placa de nombre (se va primero al plegar)
            pa = int(255 * (1 - ue / .25))
            px0 = int(cx - pw / 2)
            py0 = y0 + fh + 14
            d.rectangle((px0, py0, px0 + pw, py0 + ph), fill=C.OSCURO + (int(pa * .9),))
            d.rectangle((px0, py0, px0 + 8, py0 + ph), fill=C.AMBAR + (pa,))
            C._txt(d, (px0 + 26, py0 + 8), q["titulo"], f1, C.BLANCO, "la", pa, track=1)
            if q.get("sub"):
                C._txt(d, (px0 + 27, py0 + ph - 34), q["sub"], f2, C.HUESO, "la", pa)
    _capa(img, a, dib)


def etiqueta(img, t, q, Q):
    dur = q["t1"] - q["t0"]
    a = _env(t, dur, .25, .3)
    xy = Q(q["ancla"])
    if a <= 0 or xy is None:
        return
    col = COL.get(q.get("color", "ambar"), C.AMBAR)
    f1, f2 = C.fuente("b", 42, "Bold Condensed"), C.fuente("b", 33, "SemiBold Condensed")
    sub = q.get("sub", "")
    w = int(max(C._ancho(q["titulo"], f1), C._ancho(sub, f2) if sub else 0) + 48)
    h = 104 if sub else 64
    x, y = xy
    lado = q.get("lado", "arriba")
    dx = {"der": 1, "izq": -1}.get(lado, 1 if x < W / 2 else -1)
    codo = (x + dx * 70, y - 110) if lado != "abajo" else (x + dx * 70, y + 110)
    bx = codo[0] + (24 if dx > 0 else -24 - w)
    by = codo[1] - h / 2
    bx = min(max(bx, 60), W - 60 - w)                              # dentro del margen del HUD (~8 % arriba/abajo)
    by = min(max(by, 90), H - 90 - h)
    k = C._eo(min(1.0, t / .35))
    r = 22 - 8 * k                                                 # la mira se cierra al fijar

    def dib(lay, d):
        C._escuadras(d, x - r, y - r, x + r, y + r, 255, L=9, color=col, ancho=4)
        d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=col + (255,))
        ex = bx if dx > 0 else bx + w
        d.line([(x, y), codo, (ex, codo[1])], fill=col + (240,), width=3)
        hh = h * k
        d.rectangle((bx, by, bx + w, by + hh), fill=C.OSCURO + (222,))
        d.rectangle((bx, by, bx + w, by + 7), fill=col + (255,))
        if k > .7:
            C._txt(d, (bx + 22, by + 14), q["titulo"].upper(), f1, C.BLANCO, "la", 255, track=1)
            if sub:
                C._txt(d, (bx + 23, by + h - 36), sub, f2, col if col != C.AMBAR else C.HUESO, "la", 255)
    _capa(img, a, dib)


def fuente_(img, t, q):
    a = _env(t, q["t1"] - q["t0"], .4, .4)
    if a <= 0:
        return
    f = C.fuente("b", 32, "SemiBold Condensed")                    # §R72: letra clara sobre placa opaca, legible a 640×360
    s = q["texto"]
    w = int(C._ancho(s, f) * 1.06 + 40)

    def dib(lay, d):
        y0, x1 = 64, W - 60                                         # arriba a la derecha: abajo vive el cartel del puesto (y .80)
        d.rectangle((x1 - w, y0, x1, y0 + 46), fill=C.OSCURO + (245,))
        d.rectangle((x1 - 6, y0, x1, y0 + 46), fill=C.AMBAR + (255,))
        C._txt(d, (x1 - w + 18, y0 + 23), s, f, C.BLANCO, "lm", 255, track=1)
    _capa(img, a, dib)


def _silueta(d, cx, base, h, col, a):
    """soldado de pie: casco + cabeza + hombros (tronco redondeado)."""
    r = h * .17
    d.ellipse((cx - r, base - h, cx + r, base - h + 2 * r), fill=col + (a,))                       # cabeza
    d.chord((cx - r * 1.35, base - h - r * .25, cx + r * 1.35, base - h + r * 1.7), 180, 360, fill=col + (a,))   # casco
    d.rounded_rectangle((cx - h * .3, base - h + 2.25 * r, cx + h * .3, base), radius=int(h * .16), fill=col + (a,))


def jugadores(img, t, q):
    dur = q["t1"] - q["t0"]
    a = _env(t, dur, .3, .35)
    if a <= 0:
        return
    n = q.get("n", 4)
    enc, apa = q.get("enciende", []), q.get("apaga", [])
    f1 = C.fuente("b", 30, "Bold Condensed")
    paso, h = 92, 96
    w = n * paso + 40
    x0, y0 = 60, 110
    txt = q.get("texto", "")
    ultimo = max([x for x in apa if x is not None] or [1e9])

    def dib(lay, d):
        kt = min(1.0, max(0.0, (t - ultimo) / .15)) if txt else 0
        hb = h + 44 + int(62 * kt)
        d.rectangle((x0, y0, x0 + w, y0 + hb), fill=C.OSCURO + (215,))
        d.rectangle((x0, y0, x0 + w, y0 + 7), fill=C.AMBAR + (255,))
        C._txt(d, (x0 + 20, y0 + 26), q.get("titulo", "JUGADORES"), f1, C.HUESO, "lm", 255, track=2)
        for i in range(n):
            cx, base = x0 + 20 + paso * i + paso / 2, y0 + 44 + h
            te = enc[i] if i < len(enc) else 0
            ta = apa[i] if i < len(apa) and apa[i] is not None else 1e9
            on = min(1.0, max(0.0, (t - te) / .18))
            if t >= ta:                                                 # la que cae: parpadea en rojo y se queda gris
                e = t - ta
                col, al = (C.ROJO, 255) if e < .2 and int(e * 20) % 2 == 0 else ((70, 70, 74), 200)
            elif on > 0:
                col, al = C.AMBAR, int(80 + 175 * on)
            else:
                col, al = (60, 60, 64), 160
            _silueta(d, cx, base, h - 14, col, al)
        if kt > 0:
            C._txt(d, (x0 + w / 2, y0 + h + 44 + 33), txt, C.fuente("b", 44, "Bold Condensed"), (255, 108, 84), "mm", int(255 * max(0.0, (kt - .3) / .7)), track=1)
    _capa(img, a, dib)


def lista(img, t, q):
    dur = q["t1"] - q["t0"]
    a = _env(t, dur, .25, .35)
    if a <= 0:
        return
    f1 = C.fuente("b", 38, "Bold Condensed")
    items, entra, marca = q["items"], q.get("entra", []), q.get("marca")
    x0, y0, alto = 60, int(H * q.get("y", .27)), 70
    w = int(max(C._ancho(it[0], f1) for it in items) + 150)

    def dib(lay, d):
        if q.get("titulo"):
            C._txt(d, (x0 + 4, y0 - 26), q["titulo"], C.fuente("b", 26, "SemiBold Condensed"), C.HUESO, "lm", 235, track=2)
        nv = sum(1 for i in range(len(items)) if t >= (entra[i] if i < len(entra) else 0))
        if nv > 1:                                                     # fondo corrido: entre fichas no asoma el mapa
            d.rectangle((x0, y0, x0 + w, y0 + nv * (alto + 10) - 10), fill=C.OSCURO + (200,))
        for i, (nom, col) in enumerate(items):
            e = t - (entra[i] if i < len(entra) else 0)
            if e < 0:
                continue
            k = C._eo(min(1.0, e / .3))
            c = COL.get(col, C.AMBAR)
            x = x0 - int(40 * (1 - k))
            y = y0 + i * (alto + 10)
            al = int(255 * k)
            d.rectangle((x, y, x + w, y + alto), fill=C.OSCURO + (int(222 * k),))
            d.rectangle((x, y, x + 10, y + alto), fill=c + (al,))
            r = 13 + 6 * max(0.0, 1 - e / .35)
            d.ellipse((x + 38 - r, y + alto / 2 - r, x + 38 + r, y + alto / 2 + r), fill=c + (al,))
            C._txt(d, (x + 66, y + alto / 2 + 1), nom, f1, C.BLANCO, "lm", al, track=1)
            if marca is not None and t >= marca + i * .08:            # muesca de «mejorado»
                km = C._eo(min(1.0, (t - marca - i * .08) / .25))
                mx, my = x + w - 34, y + alto / 2
                s = 14 * km
                d.polygon([(mx, my - s), (mx + s, my + s * .8), (mx - s, my + s * .8)], fill=c + (int(255 * km),))
    _capa(img, a, dib)


def pintor(n):
    g0 = json.load(open(os.path.join(AQUI, "tomas", "_lista.json"), encoding="utf-8"))[n][0]
    plan = json.load(open(os.path.join(AQUI, "tomas", "_plan2d.json"), encoding="utf-8")).get(n, [])
    def _l(q):
        r = dict(q, t0=q["t0"] - g0, t1=q["t1"] - g0)
        if "encoge" in q:
            r["encoge"] = q["encoge"] - g0
        if q.get("marca") is not None:                               # tiempos de la pieza: desde SU t0
            r["marca"] = q["marca"] - q["t0"]
        for k in ("enciende", "apaga", "entra"):
            if k in q:
                r[k] = [None if x is None else x - q["t0"] for x in q[k]]
        return r
    piezas = [_l(q) for q in plan]
    sitios = {}

    def pinta(img, t, an):
        def Q(i):
            v = an.get(i)
            return (v[0], v[1]) if v and v[2] and -200 <= v[0] < W + 200 and -200 <= v[1] < H + 200 else None
        for j, q in enumerate(piezas):
            tt = t - q["t0"]
            if q["tipo"] == "foto":
                if j not in sitios and Q(q["ancla"]) is not None and tt >= 0:
                    ax, ay = Q(q["ancla"])
                    sitios[j] = (W * .27 if ax > W / 2 else W * .73, H * .45)  # al lado contrario del ancla
                if j in sitios:
                    foto(img, tt, q, Q, sitios[j])
            elif q["tipo"] == "etiqueta":
                etiqueta(img, tt, q, Q)
            elif q["tipo"] == "fuente":
                fuente_(img, tt, q)
            elif q["tipo"] == "jugadores":
                jugadores(img, tt, q)
            elif q["tipo"] == "lista":
                lista(img, tt, q)
    return pinta


def video(n):
    rd = os.path.join(AQUI, "render")
    ent, sal = os.path.join(rd, n + "_3d.mp4"), os.path.join(rd, n + ".mp4")
    A = json.load(open(os.path.join(rd, n + "_3d.anclas.json"), encoding="utf-8"))
    fps, an = A["fps"], A["anclas"]
    pinta = pintor(n)
    lee = subprocess.Popen([FFMPEG, "-v", "error", "-i", ent, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    esc = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps),
                            "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", sal],
                           stdin=subprocess.PIPE)
    k = 0
    while True:
        b = lee.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        img = Image.frombuffer("RGB", (W, H), b).convert("RGBA")
        pinta(img, k / fps, an[min(k, len(an) - 1)])
        esc.stdin.write(img.convert("RGB").tobytes())
        k += 1
    esc.stdin.close()
    esc.wait()
    lee.wait()
    json.dump(A, open(os.path.join(rd, n + ".anclas.json"), "w"))
    print(f"{sal}: {k} cuadros = {k / fps:.2f} s")


def cuadros(n, carpeta):
    """Sobre los JPEG de `render.py --cuadros` (nombres con el segundo local) y su anclas, para la hoja de revisión."""
    import glob
    import re
    carpeta = carpeta if os.path.isabs(carpeta) else os.path.join(AQUI, carpeta)
    pinta = pintor(n)
    ra = os.path.join(carpeta, "cuadros.anclas.json")
    A = json.load(open(ra, encoding="utf-8")) if os.path.exists(ra) else {}
    fotos = sorted(f for f in glob.glob(os.path.join(carpeta, "*.jpg")) if "_hud" not in f)
    for f in fotos:
        m = re.search(r"_(\d+\.\d+)\.jpg$", os.path.basename(f))
        t = float(m.group(1)) if m else 0.0
        an = A.get(f"{t:05.2f}", {})
        img = Image.open(f).convert("RGBA").resize((W, H))
        pinta(img, t, an)
        img.convert("RGB").save(f[:-4] + "_hud.jpg", quality=90)
    print(f"{len(fotos)} cuadros con HUD en {carpeta}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--cuadros" in a:
        cuadros(a[0], a[a.index("--cuadros") + 1])
    else:
        video(a[0])
