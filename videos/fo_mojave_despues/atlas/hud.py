# -*- coding: utf-8 -*-
"""INTERFAZ DEL PIP-BOY sobre cada toma 3D de fo_mojave_despues (3-dic-2026), adaptada de videos/_atlas_yermo/montaje.py:
marco fijo (pestañas EST · INV · DATOS · MAPA · RADIO con MAPA en escuadra, zona y año abajo, banda oscura), marcadores del
mapa anclados a las `anclas` del render, pegatinas ancladas, sellos, avisos y contadores de mg_fo, y el acabado de fósforo
(brillo, viñeta y barrido; sin encendido/apagado de CRT: la toma va dentro del video). Contrato en atlas/tomas.py.
    python videos/fo_mojave_despues/atlas/hud.py [<toma> …] [--cuadros]   → atlas/final/<toma>.mp4 (o previews/hud_<toma>.jpg)
"""
import json
import math
import os
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
RAIZ = os.path.dirname(os.path.dirname(V))
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
import mg_fo as F  # noqa: E402

FFMPEG = r"C:\ffmpeg\bin\ffmpeg.exe"
FPS, ANCHO, ALTO = 30, 1920, 1080
PEG = os.path.join(V, "pegatinas")
LISTA = json.load(open(os.path.join(AQUI, "tomas", "_lista.json"), encoding="utf-8"))
HUD = json.load(open(os.path.join(AQUI, "tomas", "_hud.json"), encoding="utf-8"))
VERDE, FONDO, APAGADO = F.VERDE, F.FONDO, F.APAGADO


def rgb(c):
    if c is None:
        return VERDE
    if isinstance(c, (list, tuple)):
        return tuple(c)
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def suave(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def env(t, dur, ent=.25, sal=.3):
    if t < 0 or t > dur:
        return 0.0
    return min(1.0, t / ent if ent else 1, (dur - t) / sal if sal else 1)


def fb(t, peso="Bold Condensed"):
    return F.fuente("b", t, peso)


def texto(d, xy, s, f, color, a, anc="la"):
    F._txt(d, xy, s, f, color, anc, int(255 * a))


def pega(img, arr, x, y, anc="lt", fondo=False):
    if arr is None or arr.shape[0] < 3:
        return
    if fondo:
        al = cv2.dilate(arr[..., 3], np.ones((31, 31), np.uint8))
        al = cv2.GaussianBlur(al, (0, 0), 14).astype(np.float32) * .78
        som = np.zeros_like(arr); som[..., :3] = FONDO[::-1]; som[..., 3] = al.astype(np.uint8)
        pega(img, som, x, y, anc)
    im = Image.fromarray(arr[..., [2, 1, 0, 3]])
    ox = {"l": 0, "c": im.width // 2, "r": im.width}[anc[0]]
    oy = {"t": 0, "m": im.height // 2, "b": im.height}[anc[1]]
    img.alpha_composite(im, (int(x - ox), int(y - oy)))


# ------------------------------------------------------------------ piezas
def marcador(img, g, h, p):
    t0, t1 = h["t0"], h["t1"]
    if p is None or not (t0 <= g < t1):
        return
    color = rgb(h.get("color"))
    t, a = g - t0, env(g - t0, t1 - t0, .25, .3)
    x, y = p
    d = ImageDraw.Draw(img)
    s = 46 - 26 * suave(t / .35)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = x + sx * s, y + sy * s
            d.line([(cx, cy - sy * 12), (cx, cy), (cx - sx * 12, cy)], fill=color + (int(255 * a),), width=3)
    r = 7
    d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=color + (int(255 * a),))
    k = suave((t - .12) / .3)
    dy = -1 if h.get("_lado", h.get("lado", "arriba")) == "arriba" else 1
    y2 = y + dy * (26 + h.get("largo", 90) * k)
    d.line([(x, y + dy * 24), (x, y2)], fill=color + (int(220 * a),), width=2)
    if k > .3:
        f = fb(40)
        titulo, sub = h.get("titulo", ""), h.get("sub")
        tw = d.textlength(titulo, font=f)
        xt = min(max(x, tw / 2 + 40), ANCHO - tw / 2 - 40)
        yt = y2 - 26 if dy < 0 else y2 + 24
        if sub and dy < 0:
            yt -= 34
        vis = titulo[:int(max(0, (t - .2) * 70))]
        caja = (xt - tw / 2 - 14, yt - 26, xt + tw / 2 + 14, yt + 24)
        d.rectangle(caja, fill=FONDO + (int(170 * a),))
        d.line([(caja[0], caja[3]), (caja[2], caja[3])], fill=color + (int(255 * a),), width=2)
        texto(d, (xt - tw / 2, yt), vis, f, color, a, "lm")
        if sub and t > .5:
            texto(d, (xt, yt + 46), sub, fb(30, "SemiBold Condensed"), color, env(t - .5, t1 - t0 - .5, .25, .3) * a, "mm")


def reticula(img, g, h):
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1):
        return
    t, a = g - t0, env(g - t0, t1 - t0, .3, .4)
    d = ImageDraw.Draw(img)
    cx, cy = ANCHO // 2, ALTO // 2
    R = 380 - 60 * suave(t / .6)
    for sx in (-1, 1):
        for sy in (-1, 1):
            pts = [(cx + sx * R * 1.5, cy + sy * (R - 70)), (cx + sx * R * 1.5, cy + sy * R), (cx + sx * (R * 1.5 - 70), cy + sy * R)]
            d.line([(x + 3, y + 3) for x, y in pts], fill=(0, 10, 0, int(150 * a)), width=7)
            d.line(pts, fill=VERDE + (int(255 * a),), width=7)
    for k in range(-6, 7):
        Lk = 22 if k % 3 == 0 else 10
        d.line([(cx + k * 40, cy - Lk), (cx + k * 40, cy + Lk)], fill=VERDE + (int(120 * a),), width=2)
    texto(d, (cx, cy - R - 30), h.get("texto", "VISTA CENITAL"), fb(42), VERDE, a, "mm")


def sello(img, g, h):
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1):
        return
    color = rgb(h.get("color", "#ffc04a"))
    l1, l2 = h["l1"], h.get("l2") or ""
    t, a = g - t0, env(g - t0, t1 - t0, .05, .3)
    f1, f2 = fb(92), fb(38, "SemiBold Condensed")
    d0 = ImageDraw.Draw(img)
    tw = max(d0.textlength(l1, font=f1), d0.textlength(l2, font=f2) if l2 else 0) + 80
    alto = 220 if l2 else 150
    lien = Image.new("RGBA", (int(tw) + 40, alto), (0, 0, 0, 0))
    d = ImageDraw.Draw(lien)
    W_, H_ = lien.size
    d.rectangle((10, 10, W_ - 10, H_ - 10), outline=color + (255,), width=8)
    d.rectangle((24, 24, W_ - 24, H_ - 24), outline=color + (200,), width=3)
    d.text((W_ / 2, 92 if l2 else H_ / 2), l1, font=f1, fill=color + (255,), anchor="mm")
    if l2:
        d.text((W_ / 2, 166), l2, font=f2, fill=color + (255,), anchor="mm")
    k = 1.5 - .5 * suave(t / .14)
    lien = lien.rotate(h.get("giro", -8), resample=Image.BICUBIC, expand=True)
    sc = h.get("escala", 1.0)
    lien = lien.resize((max(1, int(lien.width * k * sc)), max(1, int(lien.height * k * sc))), Image.BILINEAR)
    arr = np.array(lien); arr[..., 3] = (arr[..., 3] * a * min(1, t / .06 + .2)).astype(np.uint8)
    x, y = h["xy"]
    img.alpha_composite(Image.fromarray(arr), (int(x - lien.width / 2), int(y - lien.height / 2)))


_FN = {}


def pieza(img, g, h, p):
    """pegatina / aviso / contador de mg_fo, con su fn(dt, dur, marcas) → BGRA."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1):
        return
    k = id(h)
    if k not in _FN:
        if h["tipo"] == "pegatina":
            _FN[k] = F.pegatina(os.path.join(PEG, h["slug"] + ".png"), h.get("titulo"), tam=h.get("tam", 260), giro=h.get("giro", -4.0))
        elif h["tipo"] == "aviso":
            _FN[k] = F.aviso(h["texto"], h.get("sub"))
        elif h["tipo"] == "contador":
            _FN[k] = F.contador(h["a"], h.get("unidad", ""), h["etiqueta"], desde=h.get("de", 0))
    marcas = [m - t0 for m in h.get("marcas", [])]
    arr = _FN[k](g - t0, t1 - t0, marcas)
    if h["tipo"] == "pegatina" and p is not None and "xy" not in h:
        pega(img, arr, p[0], p[1] - 30, "cb")
    else:
        x, y = h.get("xy", (ANCHO / 2, ALTO * .2))
        pega(img, arr, x, y, h.get("anc", "cm"), fondo=h["tipo"] == "aviso")


PEST = ["EST", "INV", "DATOS", "MAPA", "RADIO"]
_BANDA = None


def marco(img, g, zona, anio):
    global _BANDA
    if _BANDA is None:
        y = np.arange(ALTO)
        al = np.maximum(np.clip(1 - y / 120, 0, 1), np.clip(1 - (ALTO - y) / 110, 0, 1)) ** 1.3 * 205 * .85
        im = np.zeros((ALTO, ANCHO, 4), np.uint8); im[..., :3] = FONDO; im[..., 3] = al[:, None].astype(np.uint8)
        _BANDA = Image.fromarray(im)
    a = .85
    img.alpha_composite(_BANDA)
    d = ImageDraw.Draw(img)
    f = fb(32)
    x0, x1, y = 70, ANCHO - 70, 52
    xs = [ANCHO / 2 + (k - 2) * 170 for k in range(5)]
    for k, p in enumerate(PEST):
        on = p == "MAPA"
        texto(d, (xs[k], y), p, f, VERDE if on else APAGADO, a, "mm")
        if on:
            tw = d.textlength(p, font=f) / 2 + 12
            d.line([(xs[k] - tw, y + 22), (xs[k] - tw, y - 18), (xs[k] - tw + 9, y - 18)], fill=VERDE + (int(255 * a),), width=2)
            d.line([(xs[k] + tw, y + 22), (xs[k] + tw, y - 18), (xs[k] + tw - 9, y - 18)], fill=VERDE + (int(255 * a),), width=2)
    d.line([(x0, y + 22), (xs[0] - 60, y + 22)], fill=VERDE + (int(200 * a),), width=2)
    d.line([(xs[-1] + 60, y + 22), (x1, y + 22)], fill=VERDE + (int(200 * a),), width=2)
    yb = ALTO - 50
    d.line([(x0, yb - 26), (x1, yb - 26)], fill=VERDE + (int(160 * a),), width=2)
    texto(d, (x0 + 10, yb), zona, fb(30), VERDE, a, "lm")
    texto(d, (x1 - 10, yb), f"AÑO {anio}", F.fuente("mb", 32), VERDE, a, "rm")


_Y = np.arange(ALTO)
LINEAS = np.where(_Y % 3 == 0, .9, 1.0).astype(np.float32)[:, None, None]
_yy, _xx = np.mgrid[0:ALTO, 0:ANCHO]
VIN = (1 - .42 * np.clip(((_xx - ANCHO / 2) / (ANCHO * .62)) ** 2 + ((_yy - ALTO / 2) / (ALTO * .66)) ** 2, 0, 1) ** 1.4).astype(np.float32)[..., None]
del _yy, _xx


def acabado_3d(fr):
    p = cv2.resize(fr, (ANCHO // 4, ALTO // 4), interpolation=cv2.INTER_AREA).astype(np.float32)
    br = cv2.GaussianBlur(np.clip(p - 150, 0, 255), (0, 0), 6)
    br = cv2.resize(br, (ANCHO, ALTO), interpolation=cv2.INTER_LINEAR)
    return np.clip(fr.astype(np.float32) + br * .55, 0, 255).astype(np.uint8)


def cuadro(fr, an, g, hud):
    fr = acabado_3d(fr)
    img = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).convert("RGBA")
    zona, anio = "MOJAVE", 2296
    for h in hud:
        if h["tipo"] == "zona" and g >= h["t"]:
            zona = h["texto"]
        elif h["tipo"] == "anio" and g >= h["t"]:
            anio = h["valor"]
    marco(img, g, zona, anio)

    def A(i):
        v = an.get(i) if i else None
        return (v[0], v[1]) if v and v[2] else None
    for h in hud:
        tp = h["tipo"]
        if tp == "marcador":
            marcador(img, g, h, A(h.get("ancla")))
        elif tp == "reticula":
            reticula(img, g, h)
        elif tp == "sello":
            sello(img, g, h)
        elif tp in ("pegatina", "aviso", "contador"):
            pieza(img, g, h, A(h.get("ancla")))
    out = cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2BGR).astype(np.float32)
    return np.clip(out * VIN * LINEAS * (1 + .012 * math.sin(g * 47)), 0, 255).astype(np.uint8)


ARRIBA_MIN, ABAJO_MAX = 92, 988      # zona libre entre las pestañas (y ≈ 52) y la línea de abajo del marco (y ≈ 1004)


def lado_seguro(hud, an, g0):
    """un marcador cuyo rótulo se saldría por arriba (o por abajo) del marco en ALGÚN cuadro de su tramo se dibuja del otro
    lado durante todo el tramo (no salta a mitad); si no cabe de ningún lado, se queda como lo pidió la dirección."""
    for h in hud:
        if h["tipo"] != "marcador" or not h.get("ancla"):
            continue
        ys = [an[k][h["ancla"]][1] for k in range(max(0, int((h["t0"] - g0) * FPS)), min(len(an), int((h["t1"] - g0) * FPS) + 1))
              if an[k].get(h["ancla"]) and an[k][h["ancla"]][2]]
        if not ys:
            continue
        L_, sub = h.get("largo", 90), 1 if h.get("sub") else 0
        cabe_arriba = min(ys) - 26 - L_ - 52 - 34 * sub >= ARRIBA_MIN
        cabe_abajo = max(ys) + 26 + L_ + 48 + 62 * sub <= ABAJO_MAX
        quiere = h.get("lado", "arriba")
        if quiere == "arriba" and not cabe_arriba and cabe_abajo:
            h["_lado"] = "abajo"
        elif quiere == "abajo" and not cabe_abajo and cabe_arriba:
            h["_lado"] = "arriba"
        if "_lado" in h:
            print(f"  marcador «{h.get('titulo')}»: {quiere} -> {h['_lado']} (no cabía en el marco)")


def hacer(n, solo_cuadros=False):
    g0, g1 = LISTA[n]
    base = os.path.join(AQUI, "render", n)
    an = json.load(open(base + ".anclas.json"))["anclas"]
    cap = cv2.VideoCapture(base + ".mp4")
    hud = HUD.get(n, [])
    lado_seguro(hud, an, g0)
    if solo_cuadros:
        os.makedirs(os.path.join(V, "previews"), exist_ok=True)
        tot = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        hoja = []
        for k in np.linspace(0, tot - 1, 8).astype(int):
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(k)); ok, fr = cap.read()
            if ok:
                hoja.append(cv2.resize(cuadro(fr, an[min(k, len(an) - 1)], g0 + k / FPS, hud), (480, 270)))
        filas = [np.hstack(hoja[i:i + 4]) for i in range(0, len(hoja), 4)]
        cv2.imwrite(os.path.join(V, "previews", f"hud_{n}.jpg"), np.vstack(filas), [cv2.IMWRITE_JPEG_QUALITY, 80])
        return
    os.makedirs(os.path.join(AQUI, "final"), exist_ok=True)
    dst = os.path.join(AQUI, "final", n + ".mp4")
    tmp = dst[:-4] + ".tmp.mp4"         # se escribe aparte y se cambia al final: quien lea la toma nunca ve una a medias
    pr = subprocess.Popen([FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{ANCHO}x{ALTO}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", tmp],
                          stdin=subprocess.PIPE)
    k = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        pr.stdin.write(cuadro(fr, an[min(k, len(an) - 1)], g0 + k / FPS, hud).tobytes())
        k += 1
    pr.stdin.close(); pr.wait()
    if pr.returncode == 0:
        os.replace(tmp, dst)
    print(f"{n}: {k} cuadros → {dst}" if pr.returncode == 0 else f"{n}: ffmpeg falló ({pr.returncode}); {dst} sin tocar")


if __name__ == "__main__":
    nombres = [a for a in sys.argv[1:] if not a.startswith("--")] or list(LISTA)
    for n in nombres:
        if os.path.exists(os.path.join(AQUI, "render", n + ".mp4")):
            hacer(n, "--cuadros" in sys.argv)
        else:
            print("falta el render de", n)
