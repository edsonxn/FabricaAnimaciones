# -*- coding: utf-8 -*-
"""Letra e interfaz del juego (medidas de Classic: 768 de alto) para los letreros de todas las escenas."""
import json, math, numpy as np
from PIL import Image, ImageDraw
import sys; sys.path[:0] = ["../../nucleo", "../../nucleo/atlas3d"]; from mg_atlas import fuente, suave
W, H = 1920, 1080; ORO = (255, 209, 0); BL = (255, 255, 255); AM = (255, 209, 0); VERDE = (0, 255, 0); AZUL = (170, 170, 255)
def letra(x, tam, c, _c={}):
    k = (x, tam, c)
    if k not in _c: f = fuente("friz", tam); b = max(3, tam // 13); a = f.getbbox(x, stroke_width=b); im = Image.new("RGBA", (a[2] - a[0] + 16, a[3] - a[1] + 16)); d = ImageDraw.Draw(im); d.text((10 - a[0], 11 - a[1]), x, font=f, fill=(0, 0, 0, 150), stroke_width=b, stroke_fill=(0, 0, 0, 150)); d.text((6 - a[0], 6 - a[1]), x, font=f, fill=c + (255,), stroke_width=b, stroke_fill=(0, 0, 0, 255)); _c[k] = im
    return _c[k]
U = lambda n: Image.open(f"exp/ui/{n}.png").convert("RGBA")
def recorta(im): return im.crop(im.split()[3].point(lambda v: 255 * (v > 40)).getbbox())
def ancho(im, w, h=None): return im.resize((int(w), int(h or im.height * w / im.width)), Image.LANCZOS)
def rot(im, x, y, s, tam, c): e = letra(s, tam, c); im.alpha_composite(e, (max(0, int(x - e.width / 2)), max(0, int(y - e.height / 2))))
K = H / 768; TX = json.load(open("exp/ui/textos.json", encoding="utf-8"))   # la interfaz del juego mide 768 de alto: todo lo de abajo va en SUS medidas (CharacterCreate.xml de Classic 1.13.2)
def pon(o, im, x, y, w, h, k=K): o.alpha_composite(im.resize((max(1, round(w * k)), max(1, round(h * k))), Image.LANCZOS), (round(x * k), round(y * k)))
def orilla(o, n, x, y, w, h, e, dentro, fondo, k=K):
    "un marco del juego: ocho pedazos (izq, der, arriba, abajo y las cuatro esquinas) alrededor de un fondo"
    B = U(n); q = B.height; P = [B.crop((i * q, 0, i * q + q, q)) for i in range(8)]; l, r, t, b = dentro; c = Image.new("RGBA", o.size); ImageDraw.Draw(c).rectangle([round(v * k) for v in (x + l, y + t, x + w - r, y + h - b)], fill=fondo); o.alpha_composite(c); lado = lambda im, X, Y, W_, H_: pon(o, im, X, Y, W_, H_, k)
    for im, v, L_, f in ((P[0], x, h, 0), (P[1], x + w - e, h, 0), (P[2].rotate(-90), y, w, 1), (P[3].rotate(-90), y + h - e, w, 1)):
        n = max(1, round(q * (L_ - 2 * e) / e)); m = Image.new("RGBA", (n, q) if f else (q, n)); [m.paste(im, (j, 0) if f else (0, j)) for j in range(0, n, q)]; lado(m, x + e if f else v, v if f else y + e, L_ - 2 * e if f else e, e if f else L_ - 2 * e)
    for im, (X, Y) in zip(P[4:], ((x, y), (x + w - e, y), (x, y + h - e), (x + w - e, y + h - e))): lado(im, X, Y, e, e)
def tinta(o, x, X, Y, tam, c, k=K, centro=True):
    "letra del juego con su sombrita"
    f = fuente("friz", round(tam * k)); a = f.getbbox(x); d = ImageDraw.Draw(o); px = X * k - ((a[2] + a[0]) / 2 if centro else 0); py = Y * k - ((a[3] + a[1]) / 2 if centro else 0)
    [d.text((px + i, py + j), x, font=f, fill=(0, 0, 0, 255)) for i, j in ((1, 1), (2, 2), (-1, 0), (0, -1))]; d.text((px, py), x, font=f, fill=c + (255,))
def parrafo(o, x, X, Y, w, tam, c, tope, sangria=0):
    f = fuente("friz", round(tam * K)); L = [""]; s = sangria * K
    for p in x.split():
        if f.getlength((L[-1] + " " + p).strip()) + (s if len(L) == 1 else 0) > w * K: L.append(p)
        else: L[-1] = (L[-1] + " " + p).strip()
    for i, l in enumerate(L):
        if Y + tam * 1.18 > tope: return Y
        tinta(o, l, X + (sangria if i == 0 else 0), Y, tam, c, centro=False); Y += tam * 1.18
    return Y
ROJO = [U(f"glue-panel-button-{q}").crop((0, 0, 148, 48)) for q in ("up", "down")]
BY = .47
def boton(o, x, X, Y, w, h, tam, ap=0, k=K): pon(o, ROJO[ap], X, Y, w, h, k); tinta(o, x, X + w * .5 + ap, Y + h * BY + ap, tam, ORO, k)

def icono(n, w): return U(n).resize((w, w), Image.LANCZOS)
def mision(titulo, cuerpo, ap=0, k=2.05, objetivo="Objetivos de la misión", obj=(), cara="kaltunk", quien="Kaltunk", _c={}):
    "la ventana de misión de Classic (QuestFrame 384×512) con Aceptar y Rechazar"
    kk = (titulo, ap, k)
    if kk in _c: return _c[kk]
    o = Image.new("RGBA", (round(384 * k), round(512 * k))); cara and pon(o, Image.open(f"exp/ui/_cara_{cara}.png").convert("RGBA"), 8, 6, 60, 60, k); [pon(o, U(f"ui-quest{n}"), x, y, w, 256, k) for n, x, y, w in (("greeting-topleft", 0, 0, 256), ("greeting-topright", 256, 0, 128), ("greeting-botleft", 0, 256, 256), ("greeting-botright", 256, 256, 128))]
    tinta(o, quien, 198, 27, 13, ORO, k); f = lambda t, tam: fuente("friz", round(tam * k)); d = ImageDraw.Draw(o); d.text((28 * k, 84 * k), titulo, font=f(titulo, 18), fill=(48, 12, 2, 255)); y = 112
    def cuerpo_(tx, y, tam=12.5):
        L = [""]
        for p in tx.split():
            if f(p, tam).getlength((L[-1] + " " + p).strip()) > 278 * k: L.append(p)
            else: L[-1] = (L[-1] + " " + p).strip()
        for l in L:
            d.text((28 * k, y * k), l, font=f(l, tam), fill=(24, 10, 2, 255)); y += tam * 1.25
        return y + 6
    for tx in cuerpo: y = cuerpo_(tx, y)
    if obj: d.text((28 * k, (y + 4) * k), objetivo, font=f(objetivo, 16), fill=(48, 12, 2, 255)); y += 28; [y := cuerpo_(tx, y) for tx in obj]
    boton(o, "Aceptar", 21, 418, 78, 22, 12, ap, k); boton(o, "Rechazar", 266, 418, 78, 22, 12, 0, k); _c[kk] = o; return o
