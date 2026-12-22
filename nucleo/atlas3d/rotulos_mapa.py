# -*- coding: utf-8 -*-
"""Vuelve a escribir NÍTIDAS las letras de un mapa M de WoW ya reescalado a 4K (22-dic-2026, pedido del usuario:
«mira cómo se ven esos textos», «BAHÍA DEL BOTÍN» manchada).

El mapa del juego mide 1024x683 y sus letras ~7 px de alto: Real-ESRGAN las llena de manchas y hasta cambia letras.
  1. FONDO SIN LETRAS: Wowhead tiene el mismo dibujo en varios idiomas, alineado píxel a píxel; donde el español tiene letra
     se toma el dibujo de los idiomas que ahí no la tienen.
  2. RÓTULOS: tinta = fondo - mapa en español. `leer` propone las cajas y los textos SE ESCRIBEN A MANO.
  3. AJUSTE: cada línea se escribe con FRIZQT (la fuente del juego) y se busca tamaño, espaciado y sitio que mejor calcan la tinta.
  4. 4K: parche limpio reescalado, halo claro y letra nueva con el color del original. Fuera de los rótulos no cambia nada.

  python nucleo/atlas3d/rotulos_mapa.py leer   <id_zona> <rotulos.json>                    cajas + hoja para escribir los textos (--rehacer)
  python nucleo/atlas3d/rotulos_mapa.py pintar <id_zona> <rotulos.json> <mapa_4k> <salida>  pinta las letras (+ hoja antes/después)
"""
import json
import os
import sys
import urllib.request
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
CACHE = os.path.join(RAIZ, "videos", "_kit_atlas3d", "mapas", "_idiomas")
URL = "https://wow.zamimg.com/images/wow/classicplus/maps/{}/original/{}.jpg"
IDIOMAS = ["eses", "enus", "dede", "frfr", "ruru", "kokr", "zhcn", "ptbr"]
FRIZ = "E:/FabricaAnimaciones/wowexport/fonts/frizqt__.ttf"
K = 4                                          # ampliación con la que se ajustan las letras


def bajar(zona):
    d = os.path.join(CACHE, str(zona)); os.makedirs(d, exist_ok=True)

    def uno(l):
        f = os.path.join(d, l + ".jpg")
        if not os.path.exists(f):
            try:
                with urllib.request.urlopen(urllib.request.Request(URL.format(l, zona), headers={"User-Agent": "Mozilla/5.0"}), timeout=40) as r:
                    b = r.read()
                open(f, "wb").write(b)
            except Exception:
                return l, None
        return l, cv2.imread(f)
    with ThreadPoolExecutor(8) as ex:
        return {l: im for l, im in ex.map(uno, IDIOMAS) if im is not None}


def fondo_limpio(ims):
    """(mapa en español, el mismo dibujo sin letras, tinta 0-1 de las letras en español).

    Ruso, coreano y chino nunca escriben lo mismo que el español: si uno de ellos coincide con OTRO idioma cualquiera en un
    píxel, ahí hay dibujo y no letra. Donde nadie coincide se rellena con lo de alrededor."""
    es = ims["eses"]; ls = [l for l in ims if ims[l].shape == es.shape]
    A = {l: ims[l].astype(np.float32) for l in ls}; D = lambda a, b: cv2.GaussianBlur(np.abs(a - b).max(2), (0, 0), .9)
    mejor, lim = np.zeros(es.shape[:2], np.float32), es.astype(np.float32)
    for n in ("ruru", "kokr", "zhcn"):
        if n not in A: continue
        w = np.stack([(D(A[n], A[m]) < 9).astype(np.float32) for m in ls if m != n]); s = w.sum(0)
        s_ = cv2.GaussianBlur(s, (0, 0), .8); pr = (np.stack([A[m] for m in ls if m != n]) * w[..., None]).sum(0) + A[n]
        u = (s >= 1) & (s_ > mejor); lim[u] = (pr / (s + 1)[..., None])[u]; mejor[u] = s_[u]
    hueco = cv2.morphologyEx((mejor <= 0).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    lim = cv2.inpaint(lim.clip(0, 255).astype(np.uint8), hueco, 3, cv2.INPAINT_TELEA)
    # borrones: si varios idiomas ven ahí papel claro y lo elegido es oscuro, era letra de dos idiomas que coincidieron
    P = np.stack([A[l] for l in ls]); lu = cv2.merge([cv2.GaussianBlur(q.mean(2), (0, 0), .7) for q in P]) if len(ls) <= 4 else np.stack([cv2.GaussianBlur(q.mean(2), (0, 0), .7) for q in P], 2)
    o = np.argsort(lu, 2)[..., len(ls) // 2 - 1:len(ls) // 2 + 2]; cand = np.stack([np.take_along_axis(P[..., c].transpose(1, 2, 0), o, 2).mean(2) for c in range(3)], 2)
    mal = cv2.GaussianBlur(cv2.dilate((cand.mean(2) - lim.astype(np.float32).mean(2) > 62).astype(np.uint8), np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), .7)[..., None]
    lim = (lim * (1 - mal) + cand * mal).clip(0, 255).astype(np.uint8)
    tinta = np.clip((lim.astype(np.float32).mean(2) - es.astype(np.float32).mean(2) - 4) / 45, 0, 1)
    return es, lim, tinta.astype(np.float32)


def linea(txt, px, sep, prim, grosor=0):
    """Máscara de una línea; `prim` = cuánto más grande la 1.ª letra de cada palabra (versalitas del juego)."""
    g, c = ImageFont.truetype(FRIZ, max(6, round(px * prim))), ImageFont.truetype(FRIZ, max(6, round(px)))
    xs, x = [], 20.
    ini = True
    for ch in txt:
        may = ini and prim > 1 and ch.isupper(); f = g if may else c
        if ch == " ":
            x += c.getlength(" ") + sep * px; ini = True; continue
        xs.append((x, ch.upper(), f)); x += f.getlength(ch.upper()) + sep * px; ini = False
    im = Image.new("L", (int(x + 40), int(px * 2.6))); d = ImageDraw.Draw(im)
    for x, ch, f in xs:
        d.text((x, px * 1.9), ch, font=f, fill=255, anchor="ls", stroke_width=grosor)
    return np.asarray(im.crop(im.getbbox()), np.float32) / 255


def ajustar(a):
    """Tamaño y espaciado (los mismos para todos los renglones del rótulo) y sitio de cada renglón que mejor calcan la tinta.
    → [(texto, parecido, px, sep, prim, x, y)] en px del mapa ×K."""
    txt, (x0, y0, x1, y1), tinta, minimo = a      # minimo = "alto_min" del json: para los que salen encogidos
    T = [t.strip() for t in txt.split("|")]; n = len(T)
    m = 5; H, W = tinta.shape; X0, Y0, X1, Y1 = max(0, x0 - m), max(0, y0 - m), min(W, x1 + m), min(H, y1 + m)
    o = cv2.resize(tinta[Y0:Y1, X0:X1], None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC).astype(np.float32)
    mezcla = any(t != t.upper() for t in T); mejor = (-9., None); banda = o.shape[0] / n

    def prueba(px, sep, prim):
        nonlocal mejor
        R = []
        for i, t in enumerate(T):
            c = linea(t, px, sep, prim)
            ya, yb = (0, o.shape[0]) if n == 1 else (max(0, int((i - .35) * banda)), min(o.shape[0], int((i + 1.35) * banda)))
            if c.shape[0] > yb - ya or c.shape[1] > o.shape[1]: return
            c = cv2.GaussianBlur(c, (0, 0), K * .5); r = cv2.matchTemplate(o[ya:yb], c, cv2.TM_CCOEFF_NORMED); _, v, _, p = cv2.minMaxLoc(r)
            R.append((t, float(v), float(px), float(sep), float(prim), X0 * K + p[0], Y0 * K + ya + p[1], c.shape[1]))
        for u, w in zip(R, R[1:]):                                     # los renglones no se enciman
            if not px * (.55 if set(w[0]) & set("ÁÉÍÓÚÑ") else .88) <= w[6] - u[6] <= px * 1.62: return      # con tilde, el renglón empieza más arriba
            if abs((u[5] + u[7] / 2) - (w[5] + w[7] / 2)) > px * (.85 if minimo else .45): return      # y van centrados
        v = float(np.average([r[1] for r in R], weights=[len(r[0]) for r in R]))
        if v > mejor[0]: mejor = (v, R)
    alto = (y1 - y0) * K / (n + .35 * (n - 1))
    for px in np.arange(max(6 * K, alto * .7, minimo * K), min(45 * K, alto * 1.9), max(3, alto * .07)):
        for prim in ((1.25,) if mezcla else (1.,)):
            for sep in np.arange(-.04, .62, .04): prueba(px, sep, prim)
    if mejor[1]:
        px, sep, prim = mejor[1][0][2:5]
        for p in px * np.linspace(.955, 1.045, 7):
            for r in ((prim - .05, prim, prim + .05) if mezcla else (1.,)):
                for s in sep + np.linspace(-.03, .03, 5): prueba(p, s, r)
    return mejor[1] or [(t, 0.) for t in T]


def leer(zona, sal, rehacer=False):
    """Propone una caja por rótulo (con todos sus renglones). El texto se escribe a mano: con letras de 7 px el OCR se lo inventa."""
    es, lim, tinta = fondo_limpio(bajar(zona))
    b = (tinta > .25).astype(np.uint8); b[:18] = b[-18:] = 0; b[:, :14] = b[:, -14:] = 0
    n, lab, st, _ = cv2.connectedComponentsWithStats(b)
    b = (np.where(np.arange(n) > 0, st[:, 4] >= 5, False)[lab]).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(b, np.ones((9, 17), np.uint8))); C = []
    for i in range(1, n):
        q = np.argwhere((lab == i) & (b > 0)); (ya, xa), (yb, xb) = q.min(0), q.max(0) + 1
        if xb - xa >= 14 and yb - ya >= 5 and len(q) >= 25: C.append([int(xa), int(ya), int(xb), int(yb)])
    C.sort(key=lambda c: (c[1], c[0]))
    if rehacer or not os.path.exists(sal):
        json.dump(dict(zona=zona, lineas=[dict(txt="", caja=c) for c in C]), open(sal, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    v = cv2.resize(es, (1280, 854), interpolation=cv2.INTER_AREA); L = []; k = 1.25
    for i, (x0, y0, x1, y1) in enumerate(C):
        cv2.rectangle(v, (int(x0 * k) - 2, int(y0 * k) - 2), (int(x1 * k) + 2, int(y1 * k) + 2), (0, 0, 255), 1)
        cv2.putText(v, str(i), (int(x0 * k) - 4, int(y0 * k) - 4), 0, .5, (0, 0, 255), 2)
        c = es[max(0, y0 - 4):y1 + 4, max(0, x0 - 4):x1 + 4]; f = min(2.6, 250 / c.shape[1]); c = cv2.resize(c, None, fx=f, fy=f, interpolation=cv2.INTER_CUBIC)
        c = cv2.copyMakeBorder(c, 14, 3, 0, max(0, 260 - c.shape[1]), cv2.BORDER_CONSTANT)[:, :260]; cv2.putText(c, str(i), (2, 11), 0, .42, (0, 255, 255), 1); L.append(c)
    cols, y = [[], []], [0, 0]
    for c in L: j = int(y[1] < y[0]); cols[j].append(c); y[j] += c.shape[0]
    H = max(854, *y); T = [cv2.copyMakeBorder(np.vstack(q), 0, H - h, 0, 0, cv2.BORDER_CONSTANT) if q else np.zeros((H, 260, 3), np.uint8) for q, h in zip(cols, y)]
    cv2.imwrite(os.path.splitext(sal)[0] + "_leer.jpg", np.hstack([cv2.copyMakeBorder(v, 0, H - 854, 0, 0, cv2.BORDER_CONSTANT)] + T), [cv2.IMWRITE_JPEG_QUALITY, 90])
    print(os.path.basename(sal), len(C), "rótulos", flush=True)


def pintar(zona, rot, mapa, sal):
    import torch
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import reescalar as R
    torch.set_num_threads(4)
    es, lim, tinta = fondo_limpio(bajar(zona)); H, W = tinta.shape
    L = [r for r in json.load(open(rot, encoding="utf-8"))["lineas"] if r["txt"]]
    with ProcessPoolExecutor(5) as ex: aj = list(ex.map(ajustar, [(r["txt"], r["caja"], tinta, r.get("alto_min", 0)) for r in L]))
    for r, a in zip(L, aj):
        if len(a[0]) < 7: print("  SIN AJUSTE, se deja como estaba (pon \"alto_min\" en el json):", r["txt"])
    aj, L = [a for a in aj if len(a[0]) > 6], [r for r, a in zip(L, aj) if len(a[0]) > 6]
    big = cv2.imread(mapa).astype(np.float32); e = big.shape[1] / W; HH, WW = big.shape[:2]
    red = R.RRDBNet(); sd = torch.load(R.PESOS, map_location="cpu", weights_only=True); red.load_state_dict(sd.get("params_ema", sd.get("params", sd))); red.eval()
    # 1) quitar las letras viejas: parche del dibujo limpio, reescalado igual que el mapa, con borde suave
    zona_t = np.zeros((H, W), np.uint8)
    for r in L:
        x0, y0, x1, y1 = r["caja"]; zona_t[max(0, y0 - 4):y1 + 4, max(0, x0 - 5):x1 + 5] = 1
    n, _, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(zona_t, np.ones((5, 5), np.uint8)))
    for i in range(1, n):
        x, y, w, h = st[i, :4]; M = 10; xa, ya, xb, yb = max(0, x - M), max(0, y - M), min(W, x + w + M), min(H, y + h + M)
        sub = lim[ya:yb, xa:xb]
        with torch.no_grad():
            g = red(torch.from_numpy(sub[..., ::-1].copy()).permute(2, 0, 1).float().div(255)[None])[0].clamp(0, 1).mul(255).permute(1, 2, 0).numpy()[..., ::-1]
        X0, Y0, X1, Y1 = round(xa * e), round(ya * e), round(xb * e), round(yb * e)
        g = cv2.resize(g, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA) * .8 + cv2.resize(sub, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_LANCZOS4).astype(np.float32) * .2
        al = cv2.GaussianBlur(cv2.resize(cv2.dilate(zona_t, np.ones((3, 3), np.uint8))[ya:yb, xa:xb].astype(np.float32), (X1 - X0, Y1 - Y0)), (0, 0), e * 1.2)[..., None]
        big[Y0:Y1, X0:X1] = big[Y0:Y1, X0:X1] * (1 - al) + g * al
    # 2) escribir: halo claro + tinta con el color del original (y un poco del grano del papel)
    for r, a in [(r, a) for r, aa in zip(L, aj) for a in aa]:
        txt, v, px, sep, prim, x, y = a[:7]; q = e / K; S = 3
        t = linea(txt, px * q * S, sep, prim, 1); t = cv2.resize(t, (max(1, t.shape[1] // S), max(1, t.shape[0] // S)), interpolation=cv2.INTER_AREA)
        X, Y, P = round(x * q), round(y * q), round(e * 4); c = np.zeros((t.shape[0] + 2 * P, t.shape[1] + 2 * P), np.float32); c[P:-P, P:-P] = t
        xa, ya = X - P, Y - P; u0, v0 = max(0, -xa), max(0, -ya); u1, v1 = min(c.shape[1], WW - xa), min(c.shape[0], HH - ya); c = c[v0:v1, u0:u1]; xa += u0; ya += v0
        x0, y0, x1, y1 = r["caja"]; k = tinta[y0:y1, x0:x1]; o = es[y0:y1, x0:x1].astype(np.float32)
        col = o[k >= np.percentile(k, 93)].mean(0) * .62                        # la tinta llena, sin el promedio con el papel
        chica = np.clip((17 - px / K) / 6, 0, 1); col = col * (1 - .6 * chica) + np.array([14, 32, 48]) * .6 * chica   # las letras chicas, más tinta
        cerca = (cv2.dilate((k > .3).astype(np.uint8), np.ones((3, 3))) > 0) & (k < .08); base = lim[y0:y1, x0:x1].astype(np.float32)
        hal = np.clip((o[cerca] - base[cerca]).mean(0), 0, 60) if cerca.sum() > 8 else np.zeros(3)
        w = big[ya:ya + c.shape[0], xa:xa + c.shape[1]]
        falta = np.clip(118 - cv2.GaussianBlur(w.mean(2), (0, 0), e * 3), 0, 62)[..., None] * chica * np.array([.8, 1., 1.1])   # papel oscuro: más halo
        g = np.clip(cv2.GaussianBlur(cv2.dilate(c, np.ones((7, 7))), (0, 0), e * 1.1) * 1.6, 0, 1)[..., None]
        w[:] = w + (hal + 14 + np.array([4, 16, 18]) * chica + falta) * g; grano = w - cv2.GaussianBlur(w, (0, 0), 6); al = (c * .94)[..., None]
        w[:] = w * (1 - al) + (col + grano * .35) * al
        print(f"  {v:.2f}  {txt}  (alto {px / K:.1f}, espacio {sep:.2f})")
    out = big.clip(0, 255).astype(np.uint8); cv2.imwrite(sal, out, [cv2.IMWRITE_JPEG_QUALITY, 96])
    # hoja antes/después de cada rótulo
    v0, F = cv2.imread(mapa), []
    for r in L:
        x0, y0, x1, y1 = [round(c * e) for c in r["caja"]]; m = 40; ya, yb, xa, xb = max(0, y0 - m), min(HH, y1 + m), max(0, x0 - m), min(WW, x1 + m)
        p = np.hstack([v0[ya:yb, xa:xb], out[ya:yb, xa:xb]]); s = min(900 / p.shape[1], 150 / p.shape[0]); p = cv2.resize(p, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        F.append(cv2.copyMakeBorder(p, 0, 154 - p.shape[0], 0, 906 - p.shape[1], cv2.BORDER_CONSTANT))
    if len(F) % 2: F.append(F[0] * 0)
    cv2.imwrite(os.path.splitext(rot)[0] + "_antes_despues.jpg", np.vstack([np.hstack(F[i:i + 2]) for i in range(0, len(F), 2)]))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "leer": leer(int(a[1]), a[2], "--rehacer" in a)
    else: pintar(int(a[1]), *a[2:5])
