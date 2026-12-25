# -*- coding: utf-8 -*-
"""VENTANA DE MISIÓN DE WoW con las piezas originales del juego (marco, pergamino, botones rojos, guantelete, monedas y sonidos). [Ajolote 25-dic-2026]

    from mg_mision_juego import ventana, capa, video, sonidos
    M = dict(fuente="https://…", npc="…", titulo="…", texto="…", objetivos="…", lista=["Costilla de necrófago (7)"],
             recompensa="…", objetos=[(icono, "nombre", cantidad)], dinero=(oro, plata, cobre), retrato="cara.png")
    capa(M, "ventana.mov", dur=5.6, acepta=4.2)                          con canal alfa (ProRes 4444) para ponerla encima del plano
    video(M, "ventana.mp4", dur=9, acepta=7.4, fondo="cuadro.png")      ya montada sobre un cuadro quieto (o un .mp4 con fondo_t=segundo), oscurecido
    img = ventana(M, t, acepta=7.4)                                       un cuadro RGBA de 1920×1080

Solo `fuente`, `npc` y `titulo` son obligatorios. Los textos son del que hace el video: sin `fuente` no pinta.
letra=None busca la letra más grande con la que todo cabe (56-116 en el marco ×4; el título no pasa de 125); si ni con la menor cabe, el texto se desplaza con su barra (lee=(t0, t1)).
duda=True: el guantelete va primero hacia Rechazar, se detiene y cambia a Aceptar (pide ~2,4 s antes del clic; sin duda, `viaje` segundos, 1.3).
`aviso`: segundos de «Misión aceptada: …» en amarillo al cerrar (0 = sin aviso). Sonidos del juego: `sonidos(acepta)`."""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mg_atlas import fuente, suave, clamp
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "datos", "wow_mision") + os.sep
W, H, K = 1920, 1080, 4                                   # K: el marco (352×440 px del juego) se trabaja a ×4
TINTA, TINTA2 = (38, 18, 4, 255), (24, 14, 6, 255); ORO = (255, 209, 0, 255)
HOJA = (24, 80, 314, 406)                                 # hueco del pergamino en píxeles del juego
BOTON = {"Aceptar": (20, 412, 126, 432), "Rechazar": (244, 412, 340, 432)}
_c = {}


def _pieza(n):
    if n not in _c:
        _c[n] = Image.open(D + n + ".png").convert("RGBA")
    return _c[n]


def _marco():
    if "m4" not in _c:
        m = _pieza("marco"); g = m.resize((m.width * K, m.height * K), Image.LANCZOS)
        if os.path.exists(D + "marco4x.png"):
            f = Image.open(D + "marco4x.png").convert("RGB").resize(g.size, Image.LANCZOS); f.putalpha(g.getchannel("A")); g = f
        _c["m4"] = g
    return _c["m4"].copy()


def _parte(f, s, ancho):
    L = []
    for par in s.split("\n"):
        l = ""
        for p in par.split():
            if f.getlength((l + " " + p).strip()) > ancho and l:
                L.append(l); l = p
            else:
                l = (l + " " + p).strip()
        L.append(l)
    return L


def _contenido(M, letra):
    """todo lo que va en el pergamino, en una tira tan larga como haga falta"""
    k = ("tira", id(M), letra)
    if k in _c:
        return _c[k]
    an = (HOJA[2] - HOJA[0] - 16) * K; im = Image.new("RGBA", (an, 6000), (0, 0, 0, 0)); d = ImageDraw.Draw(im); y = 6
    fT, fX = fuente("morpheus", tT := min(125, int(letra * 1.45))), fuente("friz", letra)
    def tit(s, y):
        for l in _parte(fT, s, an):
            d.text((0, y), l, font=fT, fill=TINTA, stroke_width=1, stroke_fill=TINTA); y += int(tT * 1.12)
        return y + int(tT * .48)
    def txt(s, y):
        for l in _parte(fX, s, an):
            d.text((0, y), l, font=fX, fill=TINTA2); y += int(letra * 1.24)
        return y
    y = tit(M["titulo"], y)
    if M.get("texto"):
        y = txt(M["texto"], y) + int(letra * .7)
    if M.get("objetivos") or M.get("lista"):
        y = tit("Objetivos de la misión", y)
        if M.get("objetivos"):
            y = txt(M["objetivos"], y) + int(letra * .3)
        for l in M.get("lista") or []:
            y = txt("- " + l, y)
        y += int(letra * .7)
    if M.get("recompensa") or M.get("objetos") or M.get("dinero"):
        y = tit("Recompensas", y)
        if M.get("recompensa"):
            y = txt(M["recompensa"], y) + int(letra * .3)
        for ic, nom, n in M.get("objetos") or []:
            l = int(letra * 2.3); i = Image.open(ic).convert("RGB").resize((l, l), Image.LANCZOS); d.rounded_rectangle((0, y, l + 8, y + l + 8), 8, fill=(30, 22, 14, 255)); im.paste(i, (4, y + 4))
            d.rounded_rectangle((l + 14, y, min(an, l + 14 + int(letra * 11)), y + l + 8), 8, fill=(46, 32, 20, 225), outline=(120, 92, 52, 255), width=3)
            for q, s in enumerate(_parte(fX, nom, int(letra * 10.2))[:2]):
                d.text((l + 30, y + 8 + q * int(letra * 1.1)), s, font=fX, fill=(255, 255, 255, 255))
            if n and n > 1:
                d.text((l, y + l), str(n), font=fX, fill=(255, 255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255), anchor="rd")
            y += l + 22
        if M.get("dinero"):
            x = 0; y += 4
            for v, p in zip(M["dinero"], ("oro", "plata", "cobre")):
                if v:
                    d.text((x, y), str(v), font=fX, fill=TINTA2); x += int(fX.getlength(str(v))) + 8; m = _pieza(p).resize((letra, letra), Image.LANCZOS); im.alpha_composite(m, (x, y + 4)); x += letra + 18
            y += int(letra * 1.4)
    _c[k] = im.crop((0, 0, an, y + 10)); return _c[k]


def _marco_lleno(M, t, acepta, letra, lee):
    m = _marco(); d = ImageDraw.Draw(m); x0, y0, x1, y1 = (v * K for v in HOJA); T = _contenido(M, letra); alto = y1 - y0 - 24; so = max(0, T.height - alto)
    a, b = lee if lee else (1.6, max(1.7, acepta - 1.7)); av = suave((t - a) / max(.1, b - a)) if so else 0; oy = int(so * av)
    v = T.crop((0, oy, T.width, oy + min(alto, T.height)))
    if so:                                                # el texto se desvanece en la orilla, no se corta a cuchillo
        al = np.asarray(v.getchannel("A")).astype(np.float32); n = 34; r = np.ones(al.shape[0], np.float32); r[-n:] = np.linspace(1, 0, n); r[:n] = np.minimum(r[:n], np.linspace(0 if oy > 2 else 1, 1, n)); v.putalpha(Image.fromarray((al * r[:, None]).astype(np.uint8)))
    m.alpha_composite(v, (x0 + 34, y0 + 14))
    if so:                                                # barra del juego
        bx = 332 * K
        for p, yy in (("sube", 85), ("baja", 400), ("perilla", 104 + (382 - 104) * av)):
            i = _pieza(p); i = i.crop(i.getbbox()).resize((19 * K, 18 * K), Image.LANCZOS); m.alpha_composite(i, (bx - i.width // 2, int(yy * K - i.height / 2)))
    d.text((204 * K, 24 * K), M.get("npc", ""), font=fuente("friz", 60), fill=(255, 255, 255, 255), anchor="mm")
    if M.get("retrato"):
        r = 29 * K; q = Image.open(M["retrato"]).convert("RGB"); l = min(q.size); q = q.crop(((q.width - l) // 2, (q.height - l) // 2, (q.width + l) // 2, (q.height + l) // 2)).resize((2 * r, 2 * r), Image.LANCZOS)
        ma = Image.new("L", q.size, 0); ImageDraw.Draw(ma).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255); f = Image.new("RGBA", m.size, (0, 0, 0, 0)); f.paste(q, (38 * K - r, 36 * K - r), ma); f.alpha_composite(m); m = f; d = ImageDraw.Draw(m)
    R = _pieza("botones")
    for n, (a0, b0, a1, b1) in BOTON.items():
        hun = n == "Aceptar" and acepta <= t < acepta + .2; w_, h_ = (a1 - a0) * K, (b1 - b0) * K; i = R.crop((0, 265, 512, 385) if hun else (0, 5, 512, 125)).crop((0, 8, 512, 112)).resize((w_, h_), Image.LANCZOS)
        enc = n == "Aceptar" and t > acepta - .5
        if enc and not hun:
            i = Image.eval(i, lambda v: min(255, int(v * 1.28)))
        i.putalpha(255); m.paste(i, (a0 * K, b0 * K)); o = 4 if hun else 0
        d.text(((a0 + a1) / 2 * K + o, (b0 + b1) / 2 * K + o), n, font=fuente("friz", 62), fill=(255, 255, 255, 255) if enc else ORO, anchor="mm", stroke_width=3, stroke_fill=(20, 4, 0, 255))
    return m


def _letra(M, letra):
    if letra:
        return letra
    k = ("cabe", id(M))
    if k not in _c:
        alto = (HOJA[3] - HOJA[1]) * K - 24; _c[k] = next((l for l in range(116, 55, -3) if _contenido(M, l).height <= alto), 58)
    return _c[k]


def _mano(t, acepta, A, R, duda, viaje):
    """dónde va la punta del guantelete: sale de abajo a la derecha, acelera, frena, se pasa un poco y corrige; nunca en línea recta"""
    ida = lambda p, q, a, b, arco, pasa: (lambda e: (p[0] + (q[0] - p[0]) * (e + pasa * np.sin(np.pi * min(1, max(0, (x - .55) / .45))) * (x < 1)) + arco[0] * np.sin(np.pi * e), p[1] + (q[1] - p[1]) * e + arco[1] * np.sin(np.pi * e)))(
        1 - (1 - x) ** 3 * (1 + 2.2 * x)) if (x := clamp((t - a) / (b - a))) < 1 else q
    ini = (min(W - 150, R[0] + 420), H + 60)
    if not duda:
        p = ida(ini, A, acepta - viaje, acepta - .38, (30, -120), .035)
    elif t < acepta - 1.25:
        p = ida(ini, (R[0] + 6, R[1] + 4), acepta - 2.4, acepta - 1.6, (20, -70), .03)
    else:
        p = ida((R[0] + 6, R[1] + 4), A, acepta - 1.25, acepta - .36, (0, -46), .04)
    return p[0] + 1.6 * np.sin(t * 5.1), p[1] + 1.2 * np.sin(t * 6.7 + 1)


def ventana(M, t, acepta, alto=1010, letra=None, cx=960, cy=540, lee=None, aviso=2.2, duda=False, viaje=1.3):
    """cuadro RGBA 1920×1080 en el segundo t"""
    assert M.get("fuente"), "la ventana de misión necesita la fuente del texto (M['fuente'])"
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ab = suave(t / .3) if t < acepta + .3 else 1 - suave((t - acepta - .3) / .22)
    if ab > .01:
        m = _marco_lleno(M, t, acepta, _letra(M, letra), lee); e = alto / m.height * (.94 + .06 * ab); m = m.resize((round(m.width * e), round(m.height * e)), Image.LANCZOS)
        x, y = round(cx - m.width / 2), round(cy - m.height / 2); s = Image.new("L", (W, H), 0); s.paste(m.getchannel("A"), (x + 10, y + 14)); s = s.resize((W // 6, H // 6)).filter(ImageFilter.GaussianBlur(4)).resize((W, H)); im.paste((0, 0, 0, 255), (0, 0), s.point(lambda v: int(v * .6)))
        f = Image.new("RGBA", (W, H), (0, 0, 0, 0)); f.paste(m, (x, y)); im.alpha_composite(f)
        cen = lambda n: (x + (BOTON[n][0] + BOTON[n][2]) / 2 * K * e, y + (BOTON[n][1] + BOTON[n][3]) / 2 * K * e)
        if t > acepta - (2.4 if duda else viaje):           # la punta del dedo es la esquina de arriba a la izquierda del guantelete
            g = _pieza("cursor4x" if os.path.exists(D + "cursor4x.png") else "cursor").resize((104, 104), Image.LANCZOS); px, py = _mano(t, acepta, cen("Aceptar"), cen("Rechazar"), duda, viaje); ap = 5 if acepta <= t < acepta + .2 else 0
            gx, gy = int(px + 14 + ap), int(py + 4 + ap)
            if gy < H and gx < W:
                im.alpha_composite(g.crop((0, 0, min(104, W - gx), min(104, H - gy))), (gx, gy))
        if ab < 1:
            im.putalpha(im.getchannel("A").point(lambda v: int(v * ab)))
    z = t - acepta - .35
    if 0 < z < aviso:
        a = suave(z / .15) * (1 - suave((z - aviso + .5) / .5)); f = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(f).text((W / 2, 230), "Misión aceptada: " + M["titulo"], font=fuente("friz", 58), fill=(255, 255, 0, 255), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0, 255)); f.putalpha(f.getchannel("A").point(lambda v: int(v * a))); im.alpha_composite(f)
    return im


def sonidos(acepta):
    return [(0.0, D + "abre.ogg"), (acepta, D + "acepta.ogg"), (acepta + .3, D + "cierra.ogg")]


def capa(M, salida, dur, acepta, fps=30, **k):
    """.mov con canal alfa (ProRes 4444): la ventana sola, para montarla encima del plano. Oscurecer el fondo queda a cargo de quien monta (×.6 va bien)"""
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", salida], stdin=subprocess.PIPE)
    for i in range(round(dur * fps)):
        p.stdin.write(ventana(M, i / fps, acepta, **k).tobytes())
    p.stdin.close(); assert p.wait() == 0


def video(M, salida, dur, acepta, fondo=None, fondo_t=None, fps=30, oscuro=.45, **k):
    """mp4 1080p sin sonido: la ventana sobre un cuadro quieto (imagen, o el segundo fondo_t de un video) que se oscurece y se desenfoca un poco mientras está abierta"""
    if fondo and fondo_t is not None:
        r = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", str(fondo_t), "-i", fondo, "-frames:v", "1", "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout; b = Image.frombytes("RGB", (W, H), r)
    else:
        b = Image.open(fondo).convert("RGB").resize((W, H), Image.LANCZOS) if fondo else Image.new("RGB", (W, H))
    B, Z = np.asarray(b).astype(np.float32), np.asarray(b.filter(ImageFilter.GaussianBlur(5))).astype(np.float32)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", salida], stdin=subprocess.PIPE)
    for i in range(round(dur * fps)):
        t = i / fps; o = suave(t / .3) * (1 - suave((t - acepta - .3) / .3)); f = Image.fromarray(((B + (Z - B) * o) * (1 - oscuro * o)).astype(np.uint8)); v = ventana(M, t, acepta, **k); f.paste(v, (0, 0), v); p.stdin.write(f.tobytes())
    p.stdin.close(); assert p.wait() == 0
