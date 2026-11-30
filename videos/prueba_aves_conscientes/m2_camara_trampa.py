# -*- coding: utf-8 -*-
"""Muestra 2 · «Cámara trampa»: la cámara es de los CUERVOS. Ráfaga infrarroja con flash, recuadros de rastreo sobre el
humano, y luego la ficha de campo escrita «a pico» donde los cuervos califican al sujeto."""
import cv2
import numpy as np

from comun import FPS, H, W, Video, cubrir, fuente, img, sobre, suave, texto_rgba, grano, vineta

DUR = 13.0
rng = np.random.default_rng(3)
F32 = np.float32


def ir(a):
    g = (0.3 * a[..., 0] + 0.6 * a[..., 1] + 0.1 * a[..., 2])
    g = np.clip((g - 0.04) * 1.15, 0, 1)
    return np.stack([g * 0.96, g, g * 0.94], -1).astype(F32)


A = ir(cubrir(img("p2a.jpg")))
B = ir(cubrir(img("p2b.jpg")))
VIN = vineta(fuerza=0.55, radio=0.7).astype(F32)
OCR = fuente("OCRAEXT.TTF", 34)
OCRc = fuente("OCRAEXT.TTF", 30)


def barra(t, cuadro):
    s = 14 + int(t)
    def dib(d, im):
        d.rectangle([0, 0, W, 64], fill=(0, 0, 0, 200))
        d.text((30, 14), "CAM-03 CUERVOS", font=OCR, fill=(235, 235, 235, 255))
        d.text((560, 14), f"30/11/2026  03:14:{s:02d}", font=OCR, fill=(235, 235, 235, 255))
        d.text((1180, 14), "IR  12°C  LUNA 3/4", font=OCR, fill=(235, 235, 235, 255))
        d.text((1700, 14), f"[{cuadro}/3]", font=OCR, fill=(235, 235, 235, 255))
    return texto_rgba(W, 64, dib)


def caja(x0, y0, x1, y1, etiqueta, p):
    """Recuadro de rastreo (esquinas) que se cierra sobre el objetivo."""
    def dib(d, im):
        e = 4
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        k = 1 + 0.35 * (1 - p)
        a0, b0 = cx + (x0 - cx) * k, cy + (y0 - cy) * k
        a1, b1 = cx + (x1 - cx) * k, cy + (y1 - cy) * k
        L = 38
        col = (255, 255, 255, int(255 * min(1, p * 2)))
        for (px, py, sx, sy) in ((a0, b0, 1, 1), (a1, b0, -1, 1), (a0, b1, 1, -1), (a1, b1, -1, -1)):
            d.line([(px, py), (px + sx * L, py)], fill=col, width=e)
            d.line([(px, py), (px, py + sy * L)], fill=col, width=e)
        if p > 0.6:
            d.rectangle([a0, b0 - 46, a0 + 19 * len(etiqueta) + 24, b0 - 6], fill=(0, 0, 0, 190))
            d.text((a0 + 10, b0 - 40), etiqueta, font=OCRc, fill=(255, 255, 255, 255))
    return texto_rgba(W, H, dib)


# ---------- ficha de campo ----------
def papel():
    base = np.ones((H, W, 3), F32) * np.array([0.93, 0.89, 0.80], F32)
    n = cv2.GaussianBlur(rng.standard_normal((H, W)).astype(F32), (0, 0), 1.2) * 0.03
    fib = cv2.GaussianBlur(rng.standard_normal((H, W)).astype(F32), (0, 0), 25) * 0.05
    p = base + (n + fib)[..., None]
    for yy in range(140, H, 58):  # renglones
        p[yy:yy + 2, 80:] *= np.array([0.80, 0.86, 0.95], F32)
    p[:, 150:153] *= np.array([0.95, 0.70, 0.70], F32)  # margen rojo
    return np.clip(p, 0, 1)


PAPEL = papel()
FOTO = cv2.resize(B[90:1040, 300:1750], (640, 420))
marco = np.ones((470, 690, 3), F32) * 0.97
marco[25:445, 25:665] = FOTO
M = cv2.getRotationMatrix2D((345, 235), 4, 1.0)
FOTO_R = cv2.warpAffine(np.dstack([marco, np.ones((470, 690), F32)]), M, (690, 470), flags=cv2.INTER_CUBIC)
CINTA = np.dstack([np.ones((48, 170, 3), F32) * np.array([0.92, 0.90, 0.72], F32), np.ones((48, 170), F32) * 0.75])
LINEAS = [("SUJETO 47", "segoeprb.ttf", 64, (40, 30, 30)),
          ("«el de las papas»", "segoepr.ttf", 46, (40, 30, 30)),
          ("viene: martes y jueves, 3 a.m.", "Inkfree.ttf", 46, (30, 40, 90)),
          ("tira papas.  NO tira piedras.", "Inkfree.ttf", 46, (30, 40, 90)),
          ("cara: memorizada (para siempre)", "Inkfree.ttf", 46, (30, 40, 90)),
          ("visitas: IIII IIII III", "Inkfree.ttf", 46, (30, 40, 90)),
          ("VEREDICTO: CONFIABLE", "segoeprb.ttf", 52, (150, 25, 25)),
          ("avisar a las crías", "Inkfree.ttf", 46, (30, 40, 90)),
          ("caras que NO: 12  (piedras, escoba, el del perro)", "Inkfree.ttf", 40, (110, 30, 30))]
CAPAS = []
for txt, fu, tam, col in LINEAS:
    f = fuente(fu, tam)
    w = int(f.getlength(txt)) + 20
    CAPAS.append(texto_rgba(w, tam + 30, lambda d, im, txt=txt, f=f, col=col: d.text((4, 4), txt, font=f, fill=col + (255,))))


def ficha(t):
    """t = segundos desde que empieza la ficha."""
    f = PAPEL.copy()
    f = sobre(f, FOTO_R, 1130, 300)
    f = sobre(f, np.ascontiguousarray(np.rot90(CINTA, 0)), 1360, 285)
    # círculo a mano sobre el humano de la foto
    pc = suave((t - 3.6) / 0.8)
    if pc > 0:
        cap = np.zeros((H, W), F32)
        ang = np.linspace(0, 2 * np.pi * 1.08 * pc, 80)
        pts = np.stack([1530 + 150 * np.cos(ang) + 6 * np.sin(ang * 3), 560 + 110 * np.sin(ang)], 1).astype(np.int32)
        cv2.polylines(cap, [pts], False, 1.0, 6, cv2.LINE_AA)
        f = f * (1 - cap[..., None] * 0.85) + cap[..., None] * 0.85 * np.array([0.6, 0.1, 0.1], F32)
    y = 120
    for k, c in enumerate(CAPAS):
        ini = 0.25 + k * 0.62
        pr = np.clip((t - ini) / 0.7, 0, 1)
        if pr > 0:
            cw = int(c.shape[1] * pr)
            cc = c.copy()
            cc[:, cw:, 3] = 0
            f = sobre(f, cc, 200, y)
        y += 110 if k == 0 else (96 if LINEAS[k][2] >= 52 or LINEAS[k + 1 if k + 1 < len(LINEAS) else k][2] >= 52 else 78)
    # tachones de «caras que odiamos»
    return f


v = Video("m2_camara_trampa")
N = int(DUR * FPS)
rafaga = [(0.35, A, 1), (1.85, B, 2), (3.35, A, 3)]
for i in range(N):
    t = i / FPS
    if t < 5.6:
        f = np.zeros((H, W, 3), F32)
        for t0, src, n in rafaga:
            if t >= t0:
                cur, num, t_ini = src, n, t0
        if t >= 0.35:
            u = t - t_ini
            if num == 3:  # acercamiento digital al cuervo del respaldo (pixelado)
                z = 1 + 1.6 * suave((u - 0.4) / 0.6)
                pz = suave((u - 0.4) / 0.6)
                Mz = cv2.getRotationMatrix2D((1520, 450), 0, z)
                Mz[0, 2] += (W / 2 - 1520) * pz
                Mz[1, 2] += (H / 2 - 450) * pz
                f = cv2.warpAffine(cur, Mz, (W, H))
                if z > 1.05:
                    pq = cv2.resize(f, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
                    f = cv2.resize(pq, (W, H), interpolation=cv2.INTER_NEAREST)
            else:
                f = cur.copy()
            f = f * VIN + np.clip(1 - u / 0.25, 0, 1) * 0.9  # flash
            f = f + grano(f.shape, 0.06, rng)
            if num == 1:
                f = sobre(f, caja(1000, 320, 1440, 860, "HUMANO - SUJETO 47", suave((u - 0.3) / 0.5)), 0, 0)
            if num == 2:
                f = sobre(f, caja(960, 360, 1380, 900, "HUMANO - SUJETO 47", 1.0), 0, 0)
                f = sobre(f, caja(1400, 350, 1600, 570, "VIGIA", suave((u - 0.2) / 0.4)), 0, 0)
            if num == 3 and u > 1.1:
                f = sobre(f, caja(780, 380, 1140, 700, "VIGIA - LO RECONOCE", suave((u - 1.1) / 0.4)), 0, 0)
            f = sobre(f, barra(t, num), 0, H - 64)
        if 5.2 < t:
            f = f * (1 - suave((t - 5.2) / 0.4))
    else:
        u = t - 5.6
        f = ficha(u)
        z = 1.08 - 0.06 * suave(u / 7)
        f = cv2.warpAffine(f, cv2.getRotationMatrix2D((W * 0.45, H * 0.45), 0.6 * np.sin(u * 0.5), z), (W, H),
                           borderMode=cv2.BORDER_REFLECT)
        f = f * vineta(fuerza=0.25) if i % 1000 == -1 else f * (0.88 + 0.12 * VIN)
        f = f * suave(u / 0.4)
        if t > 12.4:
            f = f * (1 - suave((t - 12.4) / 0.6))
    v.put(f)
    for et, tt in (("flash 1 + rastreo", 1.2), ("ráfaga 2", 2.6), ("acercamiento al vigía", 5.0),
                   ("ficha de campo", 9.0), ("ficha completa", 12.0)):
        if i == int(tt * FPS):
            v.guardar_cuadro(f, et)

v.cerrar([("wow_tres_noches__cuervos.mp3", 0, -3, ""),
          ("despertar_3am__pueblo_viejo.mp3", 0, -10, ""),
          ("robotaller_n64__flash.mp3", 0.3, -6, ""), ("robotaller_n64__flash.mp3", 1.8, -6, ""),
          ("robotaller_n64__flash.mp3", 3.3, -6, ""), ("robotaller_4apps__lupa.mp3", 3.7, -10, ""),
          ("robotaller_mes1__desliza2.mp3", 5.6, -6, ""), ("despertar_3am__lapiz.mp3", 5.9, -6, ""),
          ("agotado_cortisol__lapiz.mp3", 8.9, -7, ""), ("duo30_lienzo__rayon.mp3", 10.2, -8, ""),
          ("er_malenia_atrocidades__sello.mp3", 10.4, -9, "")], DUR)
print("ok", v.final)
