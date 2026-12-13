# -*- coding: utf-8 -*-
"""MAPA DEL MUNDO del kit Atlas (13-dic-2026): el de los 2 continentes que usa «Azeroth Mapped Out» en la mesa (IA6dEQpchy8).

Es el mapa del mundo de Classic (Kalimdor a la izquierda, Reinos del Este a la derecha, la Vorágine en medio, el barco y los
dragones dibujados) con los MAPAS M DE CADA CONTINENTE pegados encima de su continente: por eso en la referencia cada
continente se ve con sus zonas de colores y sus fronteras, y al acercarse se pasa sin corte al mapa del continente y de zona.

Fuentes (videos/_kit_atlas3d/mapas/_fuentes.txt):
  - mundo_original.jpg   zamimg classic/maps/eses/original/-1.jpg (1024x683, rótulos en español) → reescalar.py → mundo_4k_base.jpg
  - ../reinos_este_4k.jpg  mapa M de los Reinos del Este (eses, ×4)
  - ../kalimdor_4k.jpg     mapa M de Kalimdor de Forever con rótulos en español (wow_bandas_9dic/atlas/papel/kalimdor_es.py, ×4)

Cómo: tierra = píxeles cálidos y saturados (amarillo/naranja/verde) frente al mar gris azulado; la mancha grande de cada
continente en los dos mapas → ajuste afín inicial por su caja → refinado con ECC sobre las máscaras difuminadas. Se pega la
tierra del continente con su halo de costa y borde suave; el mar, los rótulos del mar y los dibujos son los del mapa del mundo.

  python videos/_kit_atlas3d/mapas/mundo/armar_mundo.py   → azeroth_mundo_4k.jpg (+ _armar_hoja.jpg para mirarlo)
"""
import json
import os

import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "nucleo", "atlas3d"))

AQ = os.path.dirname(os.path.abspath(__file__))
BASE = os.environ.get("MUNDO_BASE") or os.path.join(AQ, "mundo_4k_base.jpg")
CONT = {"kalimdor": (os.path.join(AQ, "..", "kalimdor_4k.jpg"), (0.0, 0.5)),       # (ruta, franja x del mundo donde está)
        "reinos_este": (os.path.join(AQ, "..", "reinos_este_4k.jpg"), (0.5, 1.0))}
ROTULO = {"kalimdor": (.345, .475, .650, .545), "reinos_este": (.360, .540, .590, .660)}   # su rótulo entra entero
SAL = os.environ.get("MUNDO_SAL") or os.path.join(AQ, "azeroth_mundo_4k.jpg")
W = 1024                                                                          # resolución de trabajo del registro
LETRAS_MUNDO = [(.105, .445, .345, .505), (.655, .505, .835, .625)]   # «Kalimdor» y «Reinos del Este» del mapa del mundo:
#                se borran (inpaint de los trazos oscuros) porque cada continente trae su propio rótulo, como en la referencia


def sin_letras(img):
    H, Wd = img.shape[:2]
    out = img.copy()
    for u0, v0, u1, v1 in LETRAS_MUNDO:
        x0, y0, x1, y1 = int(u0 * Wd), int(v0 * H), int(u1 * Wd), int(v1 * H)
        sub = out[y0:y1, x0:x1]
        g = cv2.cvtColor(sub, cv2.COLOR_BGR2GRAY).astype(np.float32)
        m = ((cv2.GaussianBlur(g, (0, 0), Wd / 200) - g) > 16).astype(np.uint8) * 255
        m = cv2.dilate(m, np.ones((7, 7), np.uint8))
        k = 4
        chico = cv2.inpaint(cv2.resize(sub, None, fx=1 / k, fy=1 / k, interpolation=cv2.INTER_AREA),
                            cv2.resize(m, None, fx=1 / k, fy=1 / k, interpolation=cv2.INTER_LINEAR),
                            5, cv2.INPAINT_TELEA)
        grande = cv2.resize(chico, (sub.shape[1], sub.shape[0]), interpolation=cv2.INTER_CUBIC)
        al = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 3)[..., None]
        out[y0:y1, x0:x1] = (sub * (1 - al) + grande * al).astype(np.uint8)
    return out


def mascara_zona(img, apertura=17):
    """Tierra 0/1 del continente: saturación sobre el umbral de Otsu (la tierra dorada satura, el mar gris no), sin el
    marco; se separan las esquinas del pergamino con una apertura grande y se queda la mancha MAYOR."""
    f = cv2.GaussianBlur(img, (0, 0), 3)
    s = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)[..., 1]
    h, w = s.shape; bd = int(h * .07)
    t, _ = cv2.threshold(s[bd:-bd, bd:-bd], 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    m = (s > t).astype(np.uint8); m[:bd] = 0; m[-bd:] = 0; m[:, :bd] = 0; m[:, -bd:] = 0
    el = lambda k: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
    a = cv2.morphologyEx(m, cv2.MORPH_OPEN, el(apertura))
    n, lab, st, _ = cv2.connectedComponentsWithStats(a)
    g = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    z = m & cv2.dilate(g, el(25))
    return mancha(z, minimo=.001).astype(np.float32)


def mancha(m, franja=None, minimo=.002):
    """Las manchas de tierra grandes (dentro de la franja x), rellenas."""
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    H, Wd = m.shape
    out = np.zeros_like(m)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        cx = (x + w / 2) / Wd
        if a < minimo * H * Wd: continue
        if franja and not (franja[0] <= cx < franja[1]): continue
        out[lab == i] = 1
    cs, _ = cv2.findContours(out, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    out = np.zeros_like(out); cv2.drawContours(out, cs, -1, 1, -1)
    return out


def registrar(mc, mw):
    """Afín 2x3 que lleva la máscara del continente (mc) sobre la del mundo (mw), ambas a W px."""
    def caja(m):
        ys, xs = np.nonzero(m); return xs.min(), ys.min(), xs.max(), ys.max()
    a, b = caja(mc), caja(mw)
    sx, sy = (b[2] - b[0]) / (a[2] - a[0]), (b[3] - b[1]) / (a[3] - a[1])
    A = np.array([[sx, 0, b[0] - sx * a[0]], [0, sy, b[1] - sy * a[1]]], np.float32)
    f = lambda m: cv2.GaussianBlur(m.astype(np.float32), (0, 0), 6)
    src = cv2.warpAffine(f(mc), A, (mw.shape[1], mw.shape[0]))
    try:
        _, D = cv2.findTransformECC(f(mw), src, np.eye(2, 3, dtype=np.float32), cv2.MOTION_AFFINE,
                                    (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), None, 5)
        # warp(src, D) con WARP_INVERSE_MAP ≈ mw  →  composición: primero A, luego inversa(D)
        D3 = np.vstack([D, [0, 0, 1]]); A3 = np.vstack([A, [0, 0, 1]])
        A = (np.linalg.inv(D3) @ A3)[:2].astype(np.float32)
    except cv2.error as e:
        print("  ECC no convergió, queda el ajuste por caja:", e)
    w2 = cv2.warpAffine(mc.astype(np.float32), A, (mw.shape[1], mw.shape[0])) > .5
    iou = (w2 & (mw > 0)).sum() / max(1, (w2 | (mw > 0)).sum())
    return A, iou


def main():
    base0 = cv2.imread(BASE)                       # el registro se mide en el original (con sus letras)
    base = sin_letras(base0)
    HB, WB = base.shape[:2]
    kB = WB / W
    bw = cv2.resize(base0, (W, int(round(HB / kB))), interpolation=cv2.INTER_AREA)
    tw = np.zeros(bw.shape[:2], np.uint8)
    out = base.astype(np.float32)
    info = {}
    for nom, (ruta, franja) in CONT.items():
        c = cv2.imread(ruta)
        HC, WC = c.shape[:2]
        kC = WC / W
        cw = cv2.resize(c, (W, int(round(HC / kC))), interpolation=cv2.INTER_AREA)
        mc = (mascara_zona(cw) > .5).astype(np.uint8)
        x0, x1 = int(franja[0] * W), int(franja[1] * W)
        mw = np.zeros(tw.shape, np.uint8)
        mw[:, x0:x1] = (mascara_zona(bw[:, x0:x1], 41) > .5).astype(np.uint8)
        A, iou = registrar(mc, mw)
        print(f"{nom}: IoU {iou:.3f}")
        # a resolución completa: x_base = kB * (A @ [x_c / kC, y_c / kC, 1])
        S = np.diag([1 / kC, 1 / kC, 1]); T = np.diag([kB, kB, 1])
        AF = (T @ np.vstack([A, [0, 0, 1]]) @ S)[:2]
        cwarp = cv2.warpAffine(c, AF, (WB, HB), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        # alfa: la tierra del continente + su halo de costa, con borde suave
        mfull = cv2.resize(mc.astype(np.float32), (WC, HC), interpolation=cv2.INTER_LINEAR)
        mfull = cv2.dilate(mfull, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(WC * .035),) * 2))
        r0, q0, r1, q1 = ROTULO[nom]
        cv2.rectangle(mfull, (int(r0 * WC), int(q0 * HC)), (int(r1 * WC), int(q1 * HC)), 1, -1)
        al = cv2.warpAffine(mfull, AF, (WB, HB))
        al = cv2.GaussianBlur(al, (0, 0), WB * .004)[..., None]
        out = out * (1 - al) + cwarp.astype(np.float32) * al
        info[nom] = {"afin": AF.tolist(), "iou": round(float(iou), 3)}
    out = np.clip(out, 0, 255).astype(np.uint8)
    cv2.imwrite(SAL, out, [cv2.IMWRITE_JPEG_QUALITY, 93])
    json.dump(info, open(SAL[:-4] + ".json", "w"), indent=1)
    hoja = np.hstack([cv2.resize(base, (960, 640)), cv2.resize(out, (960, 640))])
    cv2.imwrite(os.path.join(AQ, "_armar_hoja.jpg"), hoja, [cv2.IMWRITE_JPEG_QUALITY, 85])
    print("->", SAL, out.shape)


if __name__ == "__main__":
    main()
