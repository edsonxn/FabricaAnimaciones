# -*- coding: utf-8 -*-
"""Mapa de PAPEL ORIGINAL del continente para las tomas generales del Atlas 3D (regla del usuario, 2-dic-2026):
la base es la pintura vieja del continente (pergamino amarillo del juego) y SOLO las zonas de las que habla la voz suben
en losa con su mapa de zona original (el recorte de teselas de Wowhead de ../../mapas/<rect>.jpg, en las mismas u,v).

  python atlas/papel/papel.py            → papel/_ajuste.json, papel/<rect>_papel.jpg, papel/zonas.json
1. AJUSTE: cada pintura (kalimdor_original.jpg = Forever con rótulos en ESPAÑOL 1024x683, de kalimdor_es.py;
   reinos_este_original.jpg = Forever eses 1024x683, zamimg classicplus/maps/eses/original/-3) se alinea
   con el LIENZO de Wowhead (coordenadas de _pins.json) por correlación de máscaras de tierra contra mapas/mundo_ruta.jpg.
2. PAPEL: para cada rect de mapas/_rects.json se arma la pintura en esas mismas u,v desde las versiones ×4 (Real-ESRGAN),
   con los rótulos de mar borrados (inpaint); entre continentes, fundido en mar abierto.
3. ZONAS: contorno de cada zona = relleno hasta las líneas de frontera de la pintura ORIGINAL (semilla = un pin de la zona),
   en coordenadas del lienzo → `tomas.py` lo pasa a u,v de cada rect.
"""
import json
import os
import shutil
import sys

import cv2
import numpy as np
from PIL import Image

AQ = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(os.path.dirname(AQ))
RECTS = json.load(open(os.path.join(V, "mapas", "_rects.json"), encoding="utf-8"))
PINS = {k: v for k, v in json.load(open(os.path.join(V, "_pins.json"), encoding="utf-8")).items() if not k.startswith("_")}
PINS.update({"vigias": [20287, 10028], "thaurissan": [39460, 21528], "chronalis": [20873, 24258], "somnus": [41161, 24526],
             "axtroz": [41005, 18197]})          # los mismos que añade tomas.py
PINT = {"kalimdor": ("kalimdor_original.jpg", "kalimdor_4k.jpg", (330, 40, 760, 640)),
        "reinos_este": ("reinos_este_original.jpg", "reinos_este_4k.jpg", (300, 20, 680, 420))}
# rótulos del MAR (px de la pintura original) que se borran; los de continente se quedan («Kalimdor», «Reinos del Este»)
# 3-dic (el usuario: «el mapa original, el bonito, el de texturas planas»): las pinturas ya traen los rótulos en ESPAÑOL
# («Mar de la Bruma», «Mare Magnum», «Mar Adusto»), así que NO se borra ninguno, como en la referencia. Antes (inglés):
# {"kalimdor": [(205, 125, 355, 222), (745, 345, 875, 440)], "reinos_este": [(210, 285, 352, 350), (690, 248, 830, 302)]}
# Única excepción: el «Mare Magnum» del OESTE de los Reinos del Este es el mismo mar que el «Mare Magnum» del este de Kalimdor;
# al juntar las dos pinturas (mundo_ruta) salían los dos encimados en medio del mar → se queda solo el de Kalimdor (el mapa
# del mundo del juego también lo pone una sola vez). Ese rótulo no cae en ningún otro rect.
ROTULOS = {"kalimdor": [], "reinos_este": [(210, 285, 352, 350)]}
# rótulos de CONTINENTE (sobre la tierra; de cerca son letras gigantes): se borran solo los trazos oscuros de las letras
# 2-dic (el usuario, con un cuadro de la referencia: «mira, el mapa es el del juego original»): las letras gigantes del
# continente SE QUEDAN, como en «Azeroth Mapped Out». BORRAR_LETRAS = True vuelve a quitarlas.
BORRAR_LETRAS = False
LETRAS = {"kalimdor": [(362, 329, 652, 368)], "reinos_este": [(376, 372, 590, 446)]}   # kalimdor: px de la de 1024x683
MAR_LIMPIO = {"kalimdor": (770, 90, 950, 280), "reinos_este": (790, 340, 970, 520)}   # px de la pintura original
ORLA = .35                                 # = orla de PAPEL() en tomas.py
# 8-dic (el usuario, cuadro de tue_1: «el mapa se repite abajo… como un mapa reflejado»): fuera del marco de la pintura ya NO
# se refleja el interior (salía Tuercespina/Kalimdor de cabeza debajo del continente); se pinta MAR sintético: color de mar del
# interior extendido (push-pull) + grano de un parche de mar limpio en retazos al azar (sin repetición visible). ESPEJO = True
# vuelve al comportamiento viejo.
ESPEJO = False
MR = RECTS["mundo_ruta"]["rect"]          # mundo_ruta.jpg = lienzo [[12000, 8500], [42500, 25656]] a 3812 px


def mascara_lienzo(F):
    m = np.asarray(Image.open(os.path.join(V, "mapas", "mundo_ruta.jpg")).convert("RGB"))
    m = cv2.resize(m, (m.shape[1] // F, m.shape[0] // F), interpolation=cv2.INTER_AREA).astype(int)
    R, G, B = m[..., 0], m[..., 1], m[..., 2]
    return (~((B > R + 15) & (B >= G - 5))).astype(np.float32) * 2 - 1


def mascara_pintura(f):
    a = np.asarray(Image.open(os.path.join(AQ, f)).convert("RGB")).astype(int)
    return ((np.maximum(a[..., 0], a[..., 1]) - a[..., 2]) > 75).astype(np.float32) * 2 - 1


def ajustar():
    """lienzo X = ax·px + bx, Y = ax·py + by (px de la pintura original)."""
    out = {}
    esc_lz = (MR[1][0] - MR[0][0]) / 3812
    for F, pasos in ((4, np.arange(.6, 1.8, .02)), (2, None)):
        L = mascara_lienzo(F); PAD = 1200 // F
        Lp = cv2.copyMakeBorder(L, PAD, PAD, PAD, PAD, cv2.BORDER_CONSTANT, value=-1)
        for n, (orig, _, caja) in PINT.items():
            x0, y0, x1, y1 = caja
            T = mascara_pintura(orig)[y0:y1, x0:x1]
            ss = pasos if pasos is not None else np.arange(out[n]["s4"] * 2 - .04, out[n]["s4"] * 2 + .041, .005)
            best = None
            for s in ss:
                t = cv2.resize(T, (int(round(T.shape[1] * s)), int(round(T.shape[0] * s))), interpolation=cv2.INTER_AREA)
                if t.shape[0] >= Lp.shape[0] or t.shape[1] >= Lp.shape[1]:
                    continue
                r = cv2.matchTemplate(Lp, t, cv2.TM_CCOEFF_NORMED)
                _, v, _, loc = cv2.minMaxLoc(r)
                if best is None or v > best[0]:
                    best = (v, s, loc, t.shape)
            v, s, (lx, ly), sh = best
            sx, sy = sh[1] / T.shape[1], sh[0] / T.shape[0]          # escala real tras el redondeo
            k = esc_lz * F
            d = out.setdefault(n, {})
            d.update(score=round(float(v), 4), ax=k * sx, ay=k * sy, bx=MR[0][0] + k * (lx - PAD - sx * x0),
                     by=MR[0][1] + k * (ly - PAD - sy * y0))
            if F == 4:
                d["s4"] = float(s)
            print(f"ajuste F={F} {n}: score {v:.3f} escala {s:.3f}")
    json.dump(out, open(os.path.join(AQ, "_ajuste.json"), "w"), indent=1)
    return out


def limpias(aj):
    """pinturas ×4 con los rótulos del mar borrados."""
    out = {}
    for n, (orig, k4, _) in PINT.items():
        im = cv2.imread(os.path.join(AQ, k4))
        h0, w0 = cv2.imread(os.path.join(AQ, orig)).shape[:2]
        fx, fy = im.shape[1] / w0, im.shape[0] / h0
        m = np.zeros(im.shape[:2], np.uint8)
        for x0, y0, x1, y1 in ROTULOS[n]:
            m[int(y0 * fy):int(y1 * fy), int(x0 * fx):int(x1 * fx)] = 255
        peq0 = cv2.resize(im, (w0, h0), interpolation=cv2.INTER_AREA)
        Lq = cv2.cvtColor(peq0, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32) / 255
        oscuro = (Lq < cv2.GaussianBlur(Lq, (0, 0), 5) - .025).astype(np.uint8)
        mq = np.zeros((h0, w0), np.uint8)
        for x0, y0, x1, y1 in (LETRAS[n] if BORRAR_LETRAS else []):
            mq[y0:y1, x0:x1] = oscuro[y0:y1, x0:x1]
        mq = cv2.dilate(mq, np.ones((3, 3), np.uint8), iterations=3) * 255
        m = np.maximum(m, cv2.resize(mq, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_NEAREST))
        # el inpaint de áreas grandes deja manchas lisas: se hace a 1/4 y se suma el grano del pergamino de alrededor
        peq = cv2.resize(im, (w0, h0), interpolation=cv2.INTER_AREA)
        mp = cv2.resize(m, (w0, h0), interpolation=cv2.INTER_NEAREST)
        rel = cv2.inpaint(peq, mp, 9, cv2.INPAINT_TELEA)
        grande = cv2.resize(rel, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_CUBIC)
        # grano del pergamino: un parche de mar LIMPIO (sin rótulos) repetido en espejo (antes un np.roll de la imagen
        # entera: copiaba «THE VEILED SEA» encima de «KALIMDOR»)
        x0, y0, x1, y1 = [int(round(q * f)) for q, f in zip(MAR_LIMPIO[n], (fx, fy, fx, fy))]
        par = im[y0:y1, x0:x1].astype(np.float32)
        par = par - cv2.GaussianBlur(par, (0, 0), 6)
        par = np.concatenate([par, par[:, ::-1]], 1); par = np.concatenate([par, par[::-1]], 0)
        ruido = np.tile(par, (im.shape[0] // par.shape[0] + 1, im.shape[1] // par.shape[1] + 1, 1))[:im.shape[0], :im.shape[1]]
        grande = np.clip(grande.astype(np.float32) + ruido * .8, 0, 255).astype(np.uint8)
        mb = cv2.GaussianBlur(m, (0, 0), 6 * fx).astype(np.float32)[..., None] / 255
        out[n] = (im * (1 - mb) + grande * mb).astype(np.uint8), fx, fy, (w0, h0)
    return out


def _refleja(p, lo, hi):
    """lleva p a [lo, hi] reflejando en los bordes (como un espejo del interior): fuera del marco de la pintura."""
    L = hi - lo
    t = np.mod(p - lo, 2 * L)
    return lo + np.where(t < L, t, 2 * L - t)


def _rellenar(img, w):
    """push-pull: extiende el color de los píxeles con peso w a todo el lienzo (suave lejos de la fuente)."""
    niv = [(img * w[..., None], w)]
    while min(niv[-1][1].shape) > 6:
        L, W = niv[-1]
        niv.append((cv2.pyrDown(L), cv2.pyrDown(W)))
    L, W = niv[-1]
    val = np.full(L.shape, (L.reshape(-1, 3).sum(0) / max(W.sum(), 1e-6)), np.float32)
    for L, W in reversed(niv):
        up = cv2.resize(val, (W.shape[1], W.shape[0]), interpolation=cv2.INTER_LINEAR)
        a = np.clip(W * 3, 0, 1)[..., None]
        val = L / np.maximum(W, 1e-6)[..., None] * a + up * (1 - a)
    return val


def _retazos_mar(n, im4, fx, fy, k, lado=80, cuantos=14):
    """retazos de MAR ABIERTO de la pintura (px originales): ventanas de agua pura, dentro del 8-92 % del marco y con la menor
    densidad de trazos (sin rótulos, rosa de los vientos, barcos ni dragones); se devuelven ×4 y a la escala de la salida, sin su
    media (color + manchas + grano)."""
    orig = cv2.imread(os.path.join(AQ, PINT[n][0]))
    h, w = orig.shape[:2]
    a = orig.astype(int)
    agua = ((np.maximum(a[..., 1], a[..., 2]) - a[..., 0]) < 55).astype(np.float32)
    g = cv2.cvtColor(orig, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    trazo = g < cv2.GaussianBlur(g, (0, 0), 6) - .11            # trazos oscuros: letras, brújulas, barcos (no el grano)
    bordes = cv2.dilate(trazo.astype(np.uint8), np.ones((15, 15), np.uint8)).astype(np.float32)
    cand = []
    for y in range(int(.08 * h), int(.92 * h) - lado, 12):
        for x in range(int(.08 * w), int(.92 * w) - lado, 12):
            if agua[y:y + lado, x:x + lado].mean() > .97 and bordes[y:y + lado, x:x + lado].mean() < .05:
                cand.append((bordes[y:y + lado, x:x + lado].mean(), x, y))
    cand.sort()
    out, usados = [], []
    for e, x, y in cand:                       # los más limpios, sin encimarse
        if any(abs(x - u) < lado * .7 and abs(y - v) < lado * .7 for u, v in usados):
            continue
        usados.append((x, y))
        p = im4[int(y * fy):int((y + lado) * fy), int(x * fx):int((x + lado) * fx)]
        p = cv2.resize(p, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC).astype(np.float32)
        out.append(p - p.reshape(-1, 3).mean(0))
        if len(out) >= cuantos:
            break
    print(f"  mar {n}: {len(out)} retazos de {len(cand)} ventanas de agua")
    return out


def _con_mar(col, cubre, fuente, granos, semilla=0):
    """fuera de la pintura (cubre < 1): mar = color de mar del interior extendido + grano en retazos al azar (ventana de Hann,
    suma normalizada por la raíz de Σw² para que el grano no pierda contraste donde se enciman). Ni espejo ni mosaico."""
    if cubre.min() > .999:
        return col
    H, W_ = cubre.shape
    rng = np.random.default_rng(semilla)
    F = 8
    peq = cv2.resize(col, (W_ // F, H // F), interpolation=cv2.INTER_AREA)
    wq = cv2.resize(fuente, (W_ // F, H // F), interpolation=cv2.INTER_AREA)
    bajo = cv2.GaussianBlur(_rellenar(peq, wq), (0, 0), 6)
    bajo = cv2.resize(bajo, (W_, H), interpolation=cv2.INTER_CUBIC)
    P = int(min(min(g.shape[:2]) for g in granos) * .9); P = max(64, min(P, 700)); paso = P // 2
    win = np.outer(np.hanning(P), np.hanning(P)).astype(np.float32) + 1e-3
    tex = np.zeros((H + 2 * P, W_ + 2 * P, 3), np.float32); w2 = np.zeros((H + 2 * P, W_ + 2 * P), np.float32)
    for y in range(-paso, H, paso):
        for x in range(-paso, W_, paso):
            g = granos[rng.integers(len(granos))]
            sy = rng.integers(0, g.shape[0] - P + 1); sx = rng.integers(0, g.shape[1] - P + 1)
            p = g[sy:sy + P, sx:sx + P]
            if rng.random() < .5: p = p[:, ::-1]
            if rng.random() < .5: p = p[::-1]
            yy, xx = y + paso, x + paso
            tex[yy:yy + P, xx:xx + P] += p * win[..., None]; w2[yy:yy + P, xx:xx + P] += win ** 2
    tex = (tex / np.sqrt(np.maximum(w2, 1e-6))[..., None])[paso:paso + H, paso:paso + W_]
    mar = bajo + tex
    c = cubre[..., None]
    return col * c + mar * (1 - c)


def papel(nombre, ancho, aj, pin, orla=0.0):
    """pintura del continente en las u,v del rect. orla > 0 (3-dic): el rect AMPLIADO esa fracción por lado →
    <rect>_base_orla.jpg para PAPEL(orlaReal=True): fuera del borde de la toma sigue el mapa M de verdad, no el espejo."""
    (X0, Y0), (X1, Y1) = RECTS[nombre]["rect"]
    W_, H_ = X1 - X0, Y1 - Y0
    X0, X1, Y0, Y1 = X0 - orla * W_, X1 + orla * W_, Y0 - orla * H_, Y1 + orla * H_
    ancho = round(ancho * (1 + 2 * orla))
    H = round(ancho * (Y1 - Y0) / (X1 - X0))
    xs = X0 + (np.arange(ancho) + .5) / ancho * (X1 - X0)
    ys = Y0 + (np.arange(H) + .5) / H * (Y1 - Y0)
    XX, YY = np.meshgrid(xs.astype(np.float32), ys.astype(np.float32))
    acum = np.zeros((H, ancho, 3), np.float32); peso = np.zeros((H, ancho), np.float32)
    cubre = np.zeros((H, ancho), np.float32); fuente_mar = np.zeros((H, ancho), np.float32); granos = []
    # costura entre continentes: a mitad del mar entre el borde este de Kalimdor y el oeste de los Reinos del Este
    costura = 32000            # 3-dic: antes 30200; corrida al este para que el «Mare Magnum» de Kalimdor quede entero
    for n, (im, fx, fy, (w0, h0)) in pin.items():
        a = aj[n]
        px = (XX - a["bx"]) / a["ax"]; py = (YY - a["by"]) / a["ay"]
        if orla and ESPEJO:   # (viejo) fuera del marco: espejo del INTERIOR de la pintura
            px = _refleja(px, .04 * w0, .96 * w0); py = _refleja(py, .05 * h0, .95 * h0)
        mx = cv2.remap(im, (px * fx).astype(np.float32), (py * fy).astype(np.float32), cv2.INTER_LINEAR,
                       borderMode=cv2.BORDER_REFLECT)
        # dentro del marco de la pintura (sin el borde dorado roto: 4 % por lado)
        dentro = np.clip(np.minimum.reduce([px / w0 - .04, .96 - px / w0, py / h0 - .05, .95 - py / h0]) / .02, 0, 1)
        if orla and ESPEJO:
            dentro = np.ones_like(dentro)
        if not ESPEJO:     # fundido ANCHO hacia el mar (el borde quemado de la pintura no se ve como una raya)
            dentro = np.clip(np.minimum.reduce([px / w0 - .05, .95 - px / w0, py / h0 - .06, .94 - py / h0]) / .07, 0, 1)
            dentro = dentro * dentro * (3 - 2 * dentro)
        lado = np.clip((costura - XX) / 2600 + .5, 0, 1) if n == "kalimdor" else np.clip((XX - costura) / 2600 + .5, 0, 1)
        if ESPEJO:
            w = dentro * lado + 1e-4
        else:
            w = dentro * (lado + 1e-3) + 1e-7
            cubre = np.maximum(cubre, dentro)
            # de dónde sale el COLOR del mar: interior hondo de la pintura (lejos del borde quemado) y solo agua
            hondo = np.clip(np.minimum.reduce([px / w0 - .10, .90 - px / w0, py / h0 - .10, .90 - py / h0]) / .03, 0, 1)
            agua = ((np.maximum(mx[..., 1], mx[..., 2]).astype(np.int16) - mx[..., 0]) < 55).astype(np.float32)
            fuente_mar = np.maximum(fuente_mar, hondo * agua * (lado > .5))
            k = ancho * a["ax"] / ((X1 - X0) * fx)          # px de salida por px de la pintura ×4
            granos += _retazos_mar(n, im, fx, fy, k)
        acum += mx.astype(np.float32) * w[..., None]; peso += w
    out = acum / peso[..., None]
    if not ESPEJO:
        out = _con_mar(out, cubre, fuente_mar, granos, semilla=sum(map(ord, nombre)) + int(orla * 100))
    out = out.clip(0, 255).astype(np.uint8)
    f = f"{nombre}_base_orla.jpg" if orla else f"{nombre}_papel.jpg"
    cv2.imwrite(os.path.join(AQ, f), out, [cv2.IMWRITE_JPEG_QUALITY, 92])
    print(f"{f} {ancho}x{H}" + (f" (rect ampliado {orla:.2f} por lado)" if orla else ""))


def base(nombre):
    """textura BASE de la toma = el MAPA M DEL CONTINENTE tal cual (pergamino plano del juego con sus letras), sin mezclarle el
    relieve de las teselas de Wowhead. 3-dic, el usuario sobre un cuadro de K1: «esos mapas del fondo no los uses, son malos,
    no es el original; quiero el original del juego cuando aprietas M… el de texturas más planas y no esas feas». Antes
    (2-dic) era el papel difuminado × el detalle de las teselas + sepia: se veía como terreno con textura, no como el mapa M.
    El enfoque lo pone la LOSA de la zona (su mapa M de zona, losas.py) y el desenfoque de la cámara, como en la referencia."""
    shutil.copy2(os.path.join(AQ, f"{nombre}_papel.jpg"), os.path.join(AQ, f"{nombre}_base.jpg"))
    print(f"{nombre}_base.jpg = {nombre}_papel.jpg (mapa M del continente, sin relieve)")


# zonas: semilla = pin (o [X, Y] del lienzo) dentro de la zona; la pintura donde se busca
ZONAS = {
    "kalimdor": {"hyjal": "entrada_bandas_hyjal", "cuna_invierno": "vigias", "azshara": "bastion_faucenegra",
                 "durotar": "eitrigg_thrall", "desolace": ("rexxar", 0, 32), "marjal": "brasaliza", "tanaris": "chronalis"},
    "reinos_este": {"elwynn": "bolvar", "crestagrana": "villa_lago", "estepas": "vigilia_morgan", "peste_oeste": "myranda",
                    "pantano_penas": "somnus", "humedales": "axtroz", "inhospitas": "kargath", "garganta": "prof_roca_negra"},
}


def zonas(aj):
    out = {}
    for n, tabla in ZONAS.items():
        orig = PINT[n][0]
        im = cv2.imread(os.path.join(AQ, orig))
        h, w = im.shape[:2]
        L = cv2.cvtColor(im, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32) / 255
        local = cv2.GaussianBlur(L, (0, 0), 4)
        borde = ((L < local - .05) | (L < .25)).astype(np.uint8)
        borde = cv2.dilate(borde, np.ones((3, 3), np.uint8), iterations=1)       # cierra los huecos de la línea de frontera
        for x0, y0, x1, y1 in LETRAS[n]:          # las letras del continente tapan la frontera: se cierra por su eje
            borde[(y0 + y1) // 2 - 1:(y0 + y1) // 2 + 1, x0:x1] = 1
        a = aj[n]
        for z, sem in tabla.items():
            dpx, dpy = 0, 0
            if isinstance(sem, tuple):            # (pin, dx, dy en px de la pintura)
                sem, dpx, dpy = sem
            X, Y = PINS[sem][:2]
            sx, sy = (X - a["bx"]) / a["ax"] + dpx, (Y - a["by"]) / a["ay"] + dpy
            libre = (1 - borde).astype(np.uint8) * 255
            # la semilla puede caer en un icono o rótulo oscuro: se busca el píxel libre más cercano
            ys, xs = np.nonzero(libre[max(0, int(sy) - 12):int(sy) + 13, max(0, int(sx) - 12):int(sx) + 13])
            if not len(xs):
                print("  sin semilla libre:", z); continue
            j = np.argmin((xs - 12) ** 2 + (ys - 12) ** 2)
            p = (int(max(0, int(sx) - 12) + xs[j]), int(max(0, int(sy) - 12) + ys[j]))
            m = np.zeros((h + 2, w + 2), np.uint8)
            cv2.floodFill(libre, m, p, 128)
            zm = (libre == 128).astype(np.uint8)
            zm = cv2.dilate(zm, np.ones((3, 3), np.uint8), iterations=2)
            zm = cv2.morphologyEx(zm, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
            # contorno SUAVE: la máscara de la pintura (1022 px) da escalones de un píxel que en la losa se ven como
            # dientes de sierra → se sube ×4, se difumina y se umbraliza antes de sacar el contorno
            K = 4
            zg = cv2.GaussianBlur(cv2.resize(zm.astype(np.float32), (w * K, h * K), interpolation=cv2.INTER_LINEAR), (0, 0), 1.6 * K)
            cs, _ = cv2.findContours((zg > .5).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            c = max(cs, key=cv2.contourArea)
            area = cv2.contourArea(c) / (w * h * K * K)
            c = cv2.approxPolyDP(c, .9 * K, True)[:, 0, :].astype(np.float32) / K
            out[z] = dict(pintura=n, area=round(area, 5),
                          lienzo=[[round(float(a["ax"] * x + a["bx"]), 1), round(float(a["ay"] * y + a["by"]), 1)] for x, y in c])
            print(f"  zona {z:14s} {n}: {len(c)} puntos, área {area * 100:.2f} % de la pintura")
    json.dump(out, open(os.path.join(AQ, "zonas.json"), "w", encoding="utf-8"), indent=0)
    return out


if __name__ == "__main__":
    hay = os.path.exists(os.path.join(AQ, "_ajuste.json"))
    aj = json.load(open(os.path.join(AQ, "_ajuste.json"))) if hay and "--ajustar" not in sys.argv else ajustar()
    pin = limpias(aj)
    for nombre, ancho in (("norte_kalimdor", 4096), ("reinos_sur", 4096), ("mundo_ruta", 4096)):
        papel(nombre, ancho, aj, pin)
        base(nombre)
        papel(nombre, ancho, aj, pin, orla=ORLA)          # textura de PAPEL() en tomas.py (orlaReal)
    zonas(aj)
