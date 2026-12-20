# -*- coding: utf-8 -*-
"""CAPA 2D DE ELDEN RING sobre cada toma 3D de er_zampaheces_atrocidades (10-dic-2026; copia de er_lugares_pisaste), adaptada de videos/fo_mojave_despues/atlas/hud.py
con la estética de los menús del juego (nucleo/mg_er.py: Garamond, dorado viejo, pergamino, paneles casi negros con filete):
rótulo de región arriba a la izquierda (como la pantalla del mapa), marcadores anclados con el ÍCONO ORIGINAL del mapa
(atlas/iconos/*.png, ER_Map_Icon_*), pegatinas ancladas con marco dorado, fichas de descripción de objeto (la PRUEBA de cada
puesto), mensajes del suelo anclados y el rótulo grande de mg_er.puesto; acabado = halo cálido + viñeta (sin líneas de CRT).
Contrato en atlas/tomas.py (HUD[toma], tiempos GLOBALES).
    python videos/er_zampaheces_atrocidades/atlas/hud.py [<toma> …] [--cuadros]   → atlas/final/<toma>.mp4 (o previews/hud_<toma>.jpg)
"""
import json
import os
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
RAIZ = os.path.dirname(os.path.dirname(V))
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
import mg_er as E  # noqa: E402

FFMPEG = r"C:\ffmpeg\bin\ffmpeg.exe"
FPS, ANCHO, ALTO = 30, 1920, 1080
PEG = os.path.join(V, "pegatinas")
ICO = os.path.join(AQUI, "..", "..", "_kit_atlas3d", "mapas", "er", "iconos")
LISTA = json.load(open(os.path.join(AQUI, "tomas", "_lista.json"), encoding="utf-8"))
HUD = json.load(open(os.path.join(AQUI, "tomas", "_hud.json"), encoding="utf-8"))
NEGRO = (8, 6, 4)


def rgb(c, defecto=E.ORO):
    if c is None:
        return defecto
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


def pega(img, arr, x, y, anc="lt"):
    """arr BGRA (como lo devuelven las piezas de mg_er) sobre img RGBA."""
    if arr is None or arr.shape[0] < 3:
        return
    im = Image.fromarray(arr[..., [2, 1, 0, 3]])
    ox = {"l": 0, "c": im.width // 2, "r": im.width}[anc[0]]
    oy = {"t": 0, "m": im.height // 2, "b": im.height}[anc[1]]
    img.alpha_composite(im, (int(x - ox), int(y - oy)))


_IC = {}


def icono(nombre, alto):
    k = (nombre, alto)
    if k not in _IC:
        p = os.path.join(ICO, nombre + ".png")
        im = Image.open(p).convert("RGBA") if os.path.exists(p) else None
        if im is not None:
            im = im.resize((max(1, int(im.width * alto / im.height)), alto), Image.LANCZOS)
        _IC[k] = im
    return _IC[k]


# ------------------------------------------------------------------ piezas
def _txt(d, xy, s, f, color, ancla="la", alfa=255):
    """texto claro con contorno negro grueso (§R72, 13-dic: se lee sobre cualquier fondo)."""
    a = int(max(0, min(255, alfa)))
    if a > 0:
        d.text(xy, s, font=f, fill=tuple(color) + (a,), anchor=ancla, stroke_width=3, stroke_fill=(0, 0, 0, a))


def marcador(img, g, h, p):
    """ícono ORIGINAL del mapa (o rombo dorado) en el punto + hilo dorado + nombre en Garamond sobre banda oscura."""
    t0, t1 = h["t0"], h["t1"]
    if p is None or not (t0 <= g < t1):
        return
    color = rgb(h.get("color"))
    t, a = g - t0, env(g - t0, t1 - t0, .25, .3)
    x, y = p
    d = ImageDraw.Draw(img)
    ic = icono(h["icono"], int(h.get("icono_alto", 78))) if h.get("icono") else None
    if ic is not None:
        k = .55 + .45 * suave(t / .3)
        icm = ic.resize((max(1, int(ic.width * k)), max(1, int(ic.height * k))), Image.LANCZOS)
        arr = np.array(icm); arr[..., 3] = (arr[..., 3] * a).astype(np.uint8)
        halo = Image.fromarray(arr).filter(ImageFilter.GaussianBlur(9))
        ha = np.array(halo); ha[..., :3] = color; ha[..., 3] = (ha[..., 3] * .8).astype(np.uint8)
        img.alpha_composite(Image.fromarray(ha), (int(x - icm.width / 2), int(y - icm.height / 2)))
        img.alpha_composite(Image.fromarray(arr), (int(x - icm.width / 2), int(y - icm.height / 2)))
        r0 = icm.height / 2 + 4
    else:
        r = 8
        d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=color + (int(255 * a),), outline=NEGRO + (int(200 * a),))
        r0 = 14
    k = suave((t - .12) / .3)
    dy = -1 if h.get("_lado", h.get("lado", "arriba")) == "arriba" else 1
    y2 = y + dy * (r0 + h.get("largo", 80) * k)
    d.line([(x, y + dy * r0), (x, y2)], fill=color + (int(210 * a),), width=2)
    if k > .3:
        f = E.fuente("r", 46)
        titulo, sub = h.get("titulo", ""), h.get("sub")
        tw = d.textlength(titulo, font=f)
        xt = min(max(x, tw / 2 + 50), ANCHO - tw / 2 - 50)
        yt = y2 - 30 if dy < 0 else y2 + 28
        if sub and dy < 0:
            yt -= 36
        vis = titulo[:int(max(0, (t - .2) * 70))]
        banda = Image.new("RGBA", (int(tw + 120), 120), (0, 0, 0, 0))
        m = Image.new("L", banda.size, 0)
        ImageDraw.Draw(m).rectangle((30, 34, banda.width - 30, banda.height - 34), fill=int(185 * a))
        bb = Image.new("RGBA", banda.size, NEGRO + (255,)); bb.putalpha(m.filter(ImageFilter.GaussianBlur(16)))
        img.alpha_composite(bb, (int(xt - banda.width / 2), int(yt - 60)))
        E._filete(d, xt, yt + 30, tw / 2 + 20, color, int(255 * a))
        _txt(d, (xt - tw / 2, yt), vis, f, E.PERGAMINO, "lm", 255 * a)   # §R72: letra clara + contorno negro (el color va en el rombo y la línea)
        if sub and t > .5:
            _txt(d, (xt, yt + 62), sub, E.fuente("i", 42), (225, 214, 190), "mm", 255 * env(t - .5, t1 - t0 - .5, .25, .3) * a)


_FN = {}


def _pegatina(ruta, titulo, tam, giro):
    """foto/arte recortado con marco dorado fino y sombra, que entra creciendo; título en Garamond debajo."""
    src = Image.open(ruta).convert("RGBA")
    src.thumbnail((tam, tam), Image.LANCZOS)
    M = 30
    hb = 54 if titulo else 0
    tw0 = ImageDraw.Draw(src).textlength(titulo, font=E.fuente("r", 30)) if titulo else 0
    ancho = int(max(src.width + 2 * M, tw0 + 40))   # título largo: el lienzo crece para que la placa no se corte
    base = Image.new("RGBA", (ancho, src.height + 2 * M + hb), (0, 0, 0, 0))
    M_x = (ancho - src.width) // 2
    sh = Image.new("L", base.size, 0)
    ImageDraw.Draw(sh).rectangle((M_x - 4, M - 4, M_x + src.width + 4, M + src.height + 4), fill=210)
    s = Image.new("RGBA", base.size, (0, 0, 0, 255)); s.putalpha(sh.filter(ImageFilter.GaussianBlur(14)))
    base.alpha_composite(s)
    base.alpha_composite(src, (M_x, M))
    d = ImageDraw.Draw(base)
    d.rectangle((M_x - 3, M - 3, M_x + src.width + 2, M + src.height + 2), outline=E.ORO_OSC + (255,), width=3)
    d.rectangle((M_x + 4, M + 4, M_x + src.width - 5, M + src.height - 5), outline=E.ORO + (90,), width=1)
    if titulo:
        f = E.fuente("r", 38)
        while d.textlength(titulo, font=f) > base.width - 36 and f.size > 22:   # la placa suma 14 px por lado
            f = E.fuente("r", f.size - 2)
        tw = d.textlength(titulo, font=f)
        d.rounded_rectangle((base.width / 2 - tw / 2 - 14, M + src.height + 12, base.width / 2 + tw / 2 + 14, M + src.height + 54),
                            6, fill=(12, 9, 7, 235), outline=E.ORO_OSC + (255,), width=2)   # §R72: placa opaca bajo el título
        _txt(d, (base.width / 2, M + src.height + 33), titulo, f, E.PERGAMINO, "mm")
    base = base.rotate(giro, resample=Image.BICUBIC, expand=True)

    def fn(dt, dur, marcas):
        u = E._eo(dt / .35)
        k = .86 + .14 * u
        im = base.resize((max(1, int(base.width * k)), max(1, int(base.height * k))), Image.BILINEAR)
        return E._bgra(im, min(u, (dur - dt) / .3))
    return fn


def _escalar(fn, esc):
    if esc == 1:
        return fn

    def f2(dt, dur, marcas):
        a = fn(dt, dur, marcas)
        return cv2.resize(a, (max(1, int(a.shape[1] * esc)), max(1, int(a.shape[0] * esc))), interpolation=cv2.INTER_AREA)
    return f2


def pieza(img, g, h, p):
    """pegatina / descripcion / mensaje / aviso, con su fn(dt, dur, marcas) → BGRA."""
    t0, t1 = h["t0"], h["t1"]
    if not (t0 <= g < t1):
        return
    k = id(h)
    tp = h["tipo"]
    if k not in _FN:
        if tp == "pegatina":
            fn = _pegatina(os.path.join(V, h["ruta"]) if h.get("ruta") else os.path.join(PEG, h["slug"] + ".png"), h.get("titulo"), h.get("tam", 260), h.get("giro", -3.0))
        elif tp == "descripcion":
            ic = h.get("icono")
            if ic and not os.path.isabs(ic):
                ic = os.path.join(PEG, ic + ".png")
            fn = E.descripcion(h["nombre"], h["texto"], tipo=h.get("tipo_obj"), icono=ic, ancho=h.get("ancho", 900))
        elif tp == "mensaje":
            fn = E.mensaje(h["lineas"], ancho=h.get("ancho", 1500))
        else:   # aviso = rótulo grande de puesto («ENEMIGO ABATIDO»)
            fn = E.puesto(h.get("sub") or "", h["texto"])
        _FN[k] = _escalar(fn, h.get("escala", .62 if tp == "mensaje" else 1))
    marcas = [m - t0 for m in h.get("marcas", [])]
    arr = _FN[k](g - t0, t1 - t0, marcas)
    if p is not None and "xy" not in h:
        pega(img, arr, p[0], p[1] - (30 if tp == "pegatina" else 0), "cb" if tp == "pegatina" else "cm")
    else:
        x, y = h.get("xy", (ANCHO / 2, ALTO * .2))
        pega(img, arr, x, y, h.get("anc", "cm"))


_BANDA = None


def marco(img, g, zona, t_zona):
    """rótulo de la región arriba a la izquierda (como la pantalla del mapa) y bandas oscuras suaves arriba y abajo."""
    global _BANDA
    if _BANDA is None:
        y = np.arange(ALTO)
        al = np.maximum(np.clip(1 - y / 150, 0, 1), np.clip(1 - (ALTO - y) / 120, 0, 1)) ** 1.4 * 150
        im = np.zeros((ALTO, ANCHO, 4), np.uint8); im[..., :3] = NEGRO; im[..., 3] = al[:, None].astype(np.uint8)
        _BANDA = Image.fromarray(im)
    img.alpha_composite(_BANDA)
    if not zona:
        return
    d = ImageDraw.Draw(img)
    a = suave((g - t_zona) / .5)
    E._texto(d, (88, 70), zona.upper(), E.fuente("r", 40), E.PERGAMINO, "lm", 235 * a, track=5)
    w = E._ancho(d, zona.upper(), E.fuente("r", 40), 5)
    d.line([(88, 98), (88 + w * a, 98)], fill=E.ORO + (int(200 * a),), width=2)


_yy, _xx = np.mgrid[0:ALTO, 0:ANCHO]
VIN = (1 - .36 * np.clip(((_xx - ANCHO / 2) / (ANCHO * .62)) ** 2 + ((_yy - ALTO / 2) / (ALTO * .66)) ** 2, 0, 1) ** 1.5).astype(np.float32)[..., None]
del _yy, _xx


def acabado_3d(fr):
    """halo cálido de lo claro (el oro del Árbol y la luz del mapa brillan un poco)."""
    p = cv2.resize(fr, (ANCHO // 4, ALTO // 4), interpolation=cv2.INTER_AREA).astype(np.float32)
    br = cv2.GaussianBlur(np.clip(p - 165, 0, 255), (0, 0), 7) * np.array([.75, .92, 1.0], np.float32)
    br = cv2.resize(br, (ANCHO, ALTO), interpolation=cv2.INTER_LINEAR)
    return np.clip(fr.astype(np.float32) + br * .45, 0, 255).astype(np.uint8)


def cuadro(fr, an, g, hud):
    fr = acabado_3d(fr)
    img = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).convert("RGBA")
    zona, tz = "", -1e9
    for h in hud:
        if h["tipo"] == "zona" and g >= h["t"]:
            zona, tz = h["texto"], h["t"]
    marco(img, g, zona, tz)

    def A(i):
        v = an.get(i) if i else None
        return (v[0], v[1]) if v and v[2] else None
    for h in hud:
        tp = h["tipo"]
        if tp == "marcador":
            marcador(img, g, h, A(h.get("ancla")))
        elif tp in ("pegatina", "descripcion", "mensaje", "aviso"):
            pieza(img, g, h, A(h.get("ancla")))
    out = cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2BGR).astype(np.float32)
    return np.clip(out * VIN, 0, 255).astype(np.uint8)


ARRIBA_MIN, ABAJO_MAX = 120, 1000


def lado_seguro(hud, an, g0):
    """un marcador cuyo rótulo se saldría por arriba (o por abajo) en ALGÚN cuadro de su tramo se dibuja del otro lado durante
    todo el tramo (no salta a mitad)."""
    for h in hud:
        if h["tipo"] != "marcador" or not h.get("ancla"):
            continue
        ys = [an[k][h["ancla"]][1] for k in range(max(0, int((h["t0"] - g0) * FPS)), min(len(an), int((h["t1"] - g0) * FPS) + 1))
              if an[k].get(h["ancla"]) and an[k][h["ancla"]][2]]
        if not ys:
            continue
        r0 = h.get("icono_alto", 78) / 2 + 4 if h.get("icono") else 14
        L_, sub = h.get("largo", 80), 1 if h.get("sub") else 0
        cabe_arriba = min(ys) - r0 - L_ - 60 - 36 * sub >= ARRIBA_MIN
        cabe_abajo = max(ys) + r0 + L_ + 58 + 60 * sub <= ABAJO_MAX
        quiere = h.get("lado", "arriba")
        if quiere == "arriba" and not cabe_arriba and cabe_abajo:
            h["_lado"] = "abajo"
        elif quiere == "abajo" and not cabe_abajo and cabe_arriba:
            h["_lado"] = "arriba"
        if "_lado" in h:
            print(f"  marcador «{h.get('titulo')}»: {quiere} -> {h['_lado']} (no cabía)")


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
    tmp = dst[:-4] + ".tmp.mp4"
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
