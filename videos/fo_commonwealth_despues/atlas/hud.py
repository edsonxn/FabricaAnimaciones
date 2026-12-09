# -*- coding: utf-8 -*-
"""INTERFAZ DEL PIP-BOY sobre cada toma 3D de fo_commonwealth_despues (9-dic-2026), partida de videos/fo_mojave_despues/atlas/hud.py
pero con la cara del Pip-Boy de FALLOUT 4 (para no reciclar la del Mojave, U19/§R58): marco fijo (pestañas EST · INV · DATOS ·
MAPA · RADIO; la elegida con su escuadra, y la pestaña CAMBIA cuando la voz habla de otra cosa: `pestana`), abajo la barra del
Pip-Boy de FO4 (zona a la izquierda, fecha a la derecha), y un MARCADOR distinto al del Mojave: el cuadro de selección del
mapa de FO4 (cuatro esquinas que se cierran sobre el ícono) con el rótulo AL LADO en una caja con filete y una línea guía.
Piezas nuevas: `foto` (tarjeta-foto con marco de fósforo y línea punteada a su punto, U17), `encendido` (la pantalla del
Pip-Boy se prende: solo el arranque del video). Sellos, avisos, contadores y pegatinas de mg_fo siguen disponibles.
Contrato en atlas/tomas.py.
    python videos/fo_commonwealth_despues/atlas/hud.py [<toma> …] [--cuadros]   → atlas/final/<toma>.mp4 (o previews/hud_<toma>.jpg)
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
    # cuadro de selección del mapa de FO4: 4 esquinas que llegan desde lejos y se cierran sobre el ícono
    s = 26 + 70 * (1 - suave(t / .32))
    L_ = 11
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = x + sx * s, y + sy * s
            d.line([(cx - sx * L_, cy), (cx, cy), (cx, cy - sy * L_)], fill=color + (int(255 * a),), width=4)
    # rótulo AL LADO (izq/der) con línea guía horizontal y caja con filete a la izquierda
    lado = h.get("_lado", h.get("lado", "der"))
    lado = {"arriba": "der", "abajo": "izq"}.get(lado, lado)
    sg = 1 if lado == "der" else -1
    k = suave((t - .18) / .3)
    largo = h.get("largo", 70)
    x2 = x + sg * (s + 8 + largo * k)
    d.line([(x + sg * (s + 6), y), (x2, y)], fill=color + (int(220 * a),), width=2)
    if k > .4:
        f = fb(38)
        titulo, sub = h.get("titulo", ""), h.get("sub")
        tw = d.textlength(titulo, font=f)
        sw = d.textlength(sub, font=fb(28, "SemiBold Condensed")) if sub else 0
        bw = max(tw, sw) + 34
        bx0 = x2 if sg > 0 else x2 - bw
        bx0 = min(max(bx0, 40), ANCHO - 40 - bw)
        bh = 92 if sub else 54
        by0 = min(max(y - bh / 2, ARRIBA_MIN), ABAJO_MAX - bh)
        d.rectangle((bx0, by0, bx0 + bw, by0 + bh), fill=FONDO + (int(185 * a),))
        d.rectangle((bx0, by0, bx0 + 5, by0 + bh), fill=color + (int(255 * a),))
        vis = titulo[:int(max(0, (t - .25) * 60))]
        texto(d, (bx0 + 20, by0 + 28), vis, f, color, a, "lm")
        if sub and t > .55:
            texto(d, (bx0 + 20, by0 + 68), sub, fb(28, "SemiBold Condensed"), color,
                  env(t - .55, t1 - t0 - .55, .25, .3) * a, "lm")


_FOTO = {}


def foto(img, g, h, p):
    """tarjeta-foto (U17): la imagen con marco de fósforo, un pie y una línea punteada hasta su punto del mapa.
    Entra deslizando desde su lado con un rebote corto; la línea se dibuja después."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1):
        return
    t, a = g - t0, env(g - t0, t1 - t0, .2, .3)
    k = id(h)
    if k not in _FOTO:
        im = Image.open(os.path.join(PEG, h["slug"] + ".png")).convert("RGBA")
        w = h.get("tam", 380)
        im = im.resize((w, int(w * im.height / im.width)), Image.LANCZOS)
        marco_ = Image.new("RGBA", (im.width + 16, im.height + 16 + 46), FONDO + (235,))
        marco_.alpha_composite(im, (8, 8))
        dm = ImageDraw.Draw(marco_)
        dm.rectangle((0, 0, marco_.width - 1, marco_.height - 1), outline=VERDE + (255,), width=3)
        texto(dm, (14, im.height + 16 + 22), h.get("titulo", ""), fb(30), VERDE, 1, "lm")
        _FOTO[k] = marco_.rotate(h.get("giro", -3), resample=Image.BICUBIC, expand=True)
    fi = _FOTO[k]
    x, y = h["xy"]
    ent = 1 - suave(t / .35)
    sg = 1 if x > ANCHO / 2 else -1
    xx = x + sg * 260 * ent
    arr = np.array(fi); arr[..., 3] = (arr[..., 3] * a).astype(np.uint8)
    if p is not None and t > .3:
        d = ImageDraw.Draw(img)
        kk = suave((t - .3) / .35)
        ax, ay = xx - sg * fi.width / 2 * .9, y
        bx, by = ax + (p[0] - ax) * kk, ay + (p[1] - ay) * kk
        n = int(math.hypot(bx - ax, by - ay) / 14)
        for i in range(n):
            u0, u1 = i / max(n, 1), (i + .55) / max(n, 1)
            d.line([(ax + (bx - ax) * u0, ay + (by - ay) * u0), (ax + (bx - ax) * u1, ay + (by - ay) * u1)],
                   fill=VERDE + (int(230 * a),), width=3)
        if kk >= 1:
            d.ellipse((p[0] - 6, p[1] - 6, p[0] + 6, p[1] + 6), outline=VERDE + (int(255 * a),), width=3)
    img.alpha_composite(Image.fromarray(arr), (int(xx - fi.width / 2), int(y - fi.height / 2)))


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


def marco(img, g, zona, anio, pest="MAPA", t_pest=-9):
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
    parp = .45 if 0 <= g - t_pest < .12 else 1.0           # la pestaña nueva parpadea al elegirse, como en el Pip-Boy
    for k, p in enumerate(PEST):
        on = p == pest
        texto(d, (xs[k], y), p, f, VERDE if on else APAGADO, a * (parp if on else 1), "mm")
        if on:
            tw = d.textlength(p, font=f) / 2 + 12
            d.line([(xs[k] - tw, y + 22), (xs[k] - tw, y - 18), (xs[k] - tw + 9, y - 18)], fill=VERDE + (int(255 * a),), width=2)
            d.line([(xs[k] + tw, y + 22), (xs[k] + tw, y - 18), (xs[k] + tw - 9, y - 18)], fill=VERDE + (int(255 * a),), width=2)
    i_on = PEST.index(pest) if pest in PEST else 3
    d.line([(x0, y + 22), (xs[i_on] - 60, y + 22)], fill=VERDE + (int(200 * a),), width=2)
    d.line([(xs[i_on] + 60, y + 22), (x1, y + 22)], fill=VERDE + (int(200 * a),), width=2)
    # barra de abajo del Pip-Boy de FO4: tres celdas (zona · fecha), sin línea corrida como la del Mojave
    yb = ALTO - 50
    for xa, xb in ((x0, x0 + 760), (x1 - 420, x1)):
        d.rectangle((xa, yb - 24, xb, yb + 24), fill=FONDO + (int(150 * a),))
    texto(d, (x0 + 16, yb), zona, fb(30), VERDE, a, "lm")
    texto(d, (x1 - 16, yb), str(anio), F.fuente("mb", 30), VERDE, a, "rm")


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
    zona, anio, pest, t_pest = "COMMONWEALTH", "07.2296", "MAPA", -9
    for h in hud:
        if h["tipo"] == "zona" and g >= h["t"]:
            zona = h["texto"]
        elif h["tipo"] == "anio" and g >= h["t"]:
            anio = h["valor"]
        elif h["tipo"] == "pestana" and g >= h["t"]:
            pest, t_pest = h["texto"], h["t"]
    marco(img, g, zona, anio, pest, t_pest)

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
        elif tp == "foto":
            foto(img, g, h, A(h.get("ancla")))
    out = cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2BGR).astype(np.float32)
    out = np.clip(out * VIN * LINEAS * (1 + .012 * math.sin(g * 47)), 0, 255).astype(np.uint8)
    for h in hud:                       # encendido del Pip-Boy: franja que se abre en vertical + parpadeo (solo el arranque)
        if h["tipo"] == "encendido" and h["t0"] <= g < h["t0"] + h.get("dur", .45):
            u = 1 - (1 - (g - h["t0"]) / h.get("dur", .45)) ** 3
            hh = max(2, int(ALTO * (.03 + .97 * u)))
            p = cv2.resize(out, (ANCHO, hh), interpolation=cv2.INTER_LINEAR)
            o2 = np.zeros_like(out); o2[(ALTO - hh) // 2:(ALTO - hh) // 2 + hh] = p
            k = min(1.0, (g - h["t0"]) / .1) * (.6 if .14 < g - h["t0"] < .19 else 1)
            out = (o2.astype(np.float32) * k + np.array(FONDO[::-1], np.float32) * (1 - k) * .3).astype(np.uint8)
    return out


ARRIBA_MIN, ABAJO_MAX = 92, 988      # zona libre entre las pestañas (y ≈ 52) y la línea de abajo del marco (y ≈ 1004)


def lado_seguro(hud, an, g0):
    """un marcador cuyo rótulo se saldría por arriba (o por abajo) del marco en ALGÚN cuadro de su tramo se dibuja del otro
    lado durante todo el tramo (no salta a mitad); si no cabe de ningún lado, se queda como lo pidió la dirección."""
    for h in hud:
        if h["tipo"] != "marcador" or not h.get("ancla"):
            continue
        xs = [an[k][h["ancla"]][0] for k in range(max(0, int((h["t0"] - g0) * FPS)), min(len(an), int((h["t1"] - g0) * FPS) + 1))
              if an[k].get(h["ancla"]) and an[k][h["ancla"]][2]]
        if not xs:
            continue
        ancho_caja = 40 + 22 * max(len(h.get("titulo", "")), len(h.get("sub") or "") * .75) + h.get("largo", 70) + 40
        cabe_der = max(xs) + ancho_caja <= ANCHO - 40
        cabe_izq = min(xs) - ancho_caja >= 40
        quiere = {"arriba": "der", "abajo": "izq"}.get(h.get("lado", "der"), h.get("lado", "der"))
        if quiere == "der" and not cabe_der and cabe_izq:
            h["_lado"] = "izq"
        elif quiere == "izq" and not cabe_izq and cabe_der:
            h["_lado"] = "der"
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
