# -*- coding: utf-8 -*-
"""Planos del regreso y la captura de la nave S43 (gancho, regreso, captura, cierre). Cada plano recibe (t, t0, t1) y sus anclas,
para poder probarlo sin timeline. PLANOS() los ata a la voz cuando existen esas escenas en guion.py."""
import json
import math
import os

import numpy as np

import comun  # noqa: F401  (pone nucleo/ en sys.path)
import linea3d_starship as S
from comun import (ESC, H, R_T, SB, W, Cam, F0, F1, L3, T0, T1, ap, chorro, circulo3d, clamp, e_inout, e_out, etiqueta3d, fmt_t, globo,
                   hud_mision, latlon_xyz, lerp, nrm, pr, real, rejilla_suelo, rnd, slerp, smooth, vent, ww)
from linea3d import DATOS, rot_eje
from planos_fijos import B, O3, SB_, X, Y, Z, camara, cruz, olas, paloma, rp, titulo

PC = np.array([11.0 / 2 + 13.5, 0.0, 0.0])               # eje de captura entre los brazos


def _mx():
    d = json.load(open(os.path.join(DATOS, "paises.json"), encoding="utf-8"))
    k = next(k for k in d if k.lower() in ("mexico", "méxico", "mex", "mx"))
    p = max(d[k], key=len)
    a = np.array(p, float)
    return latlon_xyz(a[:, 1], a[:, 0], R_T)


def p_deorbita(t, t0, t1, a):
    """La nave se pone de cola y frena con un solo motor, diez segundos."""
    k = pr(t, t0, t1)
    lz = L3(camara(O3, lerp(-28, 14, k), lerp(16, 9, k), lerp(98, 84, k), 42, (0.60, 0.44)))
    o = ap(t, t0, 0.4)
    A = np.linspace(-0.55, 0.55, 90)
    for r, op in ((1500, 0.9), (1478, 0.4), (1440, 0.22), (1390, 0.12)):
        lz.l2(np.stack([W / 2 + r * np.sin(A) * 1.35, 2310 - r * np.cos(A)], 1), o * op, 1.7)
    for i in range(70):                                              # nubes que pasan: dan la velocidad
        yy = 860 + 210 * rnd(i, 1)
        xx = (rnd(i, 2) * (W + 500) - t * (60 + 160 * rnd(i, 1))) % (W + 500) - 250
        arco = 2310 - math.sqrt(max(1.0, 1500 ** 2 - ((xx - W / 2) / 1.35) ** 2))
        if yy > arco + 14:
            L = 24 + 90 * rnd(i, 3)
            lz.l2([(xx, yy), (xx + L, yy)], o * 0.35, 1.4)
    g = math.pi * e_inout(pr(t, t0 + 0.2, a - 0.3))                  # media vuelta: de proa a cola
    eje = np.array([math.cos(g), 0, math.sin(g) * 0.75])
    eje = nrm(eje)
    c = -eje * 25
    f = vent(t, a - 0.1, t1 - 0.5, 0.25)
    if f > 0.02:
        chorro(lz, c, -eje, 40 * f, 2.4, t, n=80, op=o * f, semilla=3, abre=1.2)
    S.nave(lz, c, eje, 1.0, op=o, ref=nrm(np.cross(eje, Y)), rot=0.0, flaps=0.1, w=1.35)
    if g > 3.0:
        lz.linea(np.array([(-8, 0, -13), (12, 0, -13)], float), o * 0.9, 2.0)       # viaja hacia la derecha: el chorro va por delante
        lz.linea(np.array([(9, 0, -11), (12, 0, -13), (9, 0, -15)], float), o * 0.9, 2.0)
        x, y = lz.cam.px((-10, 0, -13))
        lz.texto("AVANZA", x, y, 26, SB_, o * 0.9, "rm", esp=0.12)
    titulo(lz, "1 MOTOR", None, o * ap(t, a - 0.3), y=200, px=84)
    lz.texto(f"{10 * pr(t, a, t1 - 0.6):.0f} SEGUNDOS", 92, 290, 56, B, o * ap(t, a - 0.1), "lm", esp=0.04)
    hud_mision(lz, o, dia=22)
    return lz


RUTA = [(24.5, -128.0, 150.0), (27.2, -118.0, 110.0), (28.4, -111.0, 80.0), (28.3, -105.0, 62.0), (27.4, -100.5, 42.0),
        (26.3, -97.6, 20.0), (25.95, -96.75, 9.0), (25.997, -97.158, 1.0)]
_MX = None


def p_mexico(t, t0, t1, am, at):
    """La nave cruza el norte de México y el sur de Texas, bajando hacia la torre."""
    global _MX
    if _MX is None:
        _MX = _mx()
    k = e_inout(pr(t, t0, t1))
    m = nrm(latlon_xyz(lerp(24.5, 25.6, k), lerp(-110.0, -99.0, k), 1.0))
    cam = Cam(nrm(m + np.array([0, 0, -0.17])) * (R_T + lerp(2700, 1250, k)), m * R_T, Z, 40, cerca=5.0, centro=(W * 0.52, H * 0.52))
    lz = L3(cam)
    o = ap(t, t0, 0.4)
    globo(lz, (0, 0, 0), R_T, op=o, paso=5, op_costa=0.75, op_rej=0.16, tol=0.02)
    vis = np.array([(cam.pos - p) @ nrm(p) > 0 for p in _MX])
    lz.linea(_MX, np.where(vis, 1.0, 0.0) * o, 2.2)
    us = np.linspace(0, 1, 200)
    q = np.concatenate([[0], np.cumsum([math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(RUTA, RUTA[1:])])])
    q /= q[-1]
    lat, lon, h = (np.interp(us, q, [r[i] for r in RUTA]) for i in range(3))
    g = np.hanning(21); g /= g.sum()
    lat, lon, h = (np.convolve(np.pad(v, 10, mode="edge"), g, "valid") for v in (lat, lon, h))
    P = np.array([latlon_xyz(a, b, R_T + c * 1.6) for a, b, c in zip(lat, lon, h)])
    n = max(2, int(200 * lerp(0.12, 1.0, pr(t, t0 - 0.4, t1 - 0.5))))
    lz.linea(P, o * 0.4, 1.3, guion=2)
    lz.linea(P[:n], o, 3.6)
    x, y = cam.px(P[n - 1])
    lz.c2(x, y, 10, o, lleno=True)
    lz.c2(x, y, 20 + 5 * math.sin(t * 6), o * 0.7, w=1.6)
    for la, lo, tx, a, px in ((26.2, -104.0, "MÉXICO", am, 54), (30.2, -99.3, "TEXAS", at, 46)):
        xx, yy = cam.px(latlon_xyz(la, lo, R_T))
        lz.texto(tx, xx, yy + (52 if tx == "MÉXICO" else 0), px, B, o * ap(t, a - 0.2), "mm", esp=0.16, fondo=True)
    etiqueta3d(lz, SB.P, "STARBASE", dx=110, dy=90, op=o * ap(t, at), px=30)
    lz.texto("RUTA APROXIMADA", W - 90, 940, 22, SB_, o * 0.85, "rm", esp=0.12)
    hud_mision(lz, o, dia=22)
    return lz


def p_plasma(t, t0, t1, a_e=None, a_2=None):
    """Entrada: el aire se vuelve plasma y se abre alrededor del escudo."""
    k = pr(t, t0, t1)
    lz = L3(camara((-2, 0, 0), lerp(-24, 18, k), lerp(4, 10, k), lerp(92, 80, k), 42, (0.54, 0.52)))
    o = ap(t, t0, 0.4)
    aoa = math.radians(62)
    eje = np.array([math.cos(aoa), 0, math.sin(aoa)])
    pan = nrm(np.array([math.sin(aoa), 0, -math.cos(aoa)]))            # panza (escudo), mira hacia adelante y abajo
    v = nrm(np.array([1.0, 0, -0.35]))                                # avance
    c = -eje * 25
    for i in range(150):                                              # líneas de plasma que rodean la nave
        s = rnd(i, 1) * 62 - 6
        lat_ = (rnd(i, 2) - 0.5) * 2
        f = (rnd(i, 3) + t * (0.9 + 0.5 * rnd(i, 4))) % 1.0
        us = np.linspace(max(0, f - 0.13), f, 9)
        ab = 9.5 + 3 * rnd(i, 5)
        pts = []
        for u in us:
            x_ = lerp(26, -46, u)                                     # delante -> detrás
            cerca_ = math.exp(-((x_ - 3) / 9.0) ** 2) if x_ > 3 else 1.0
            w_ = lat_ * 4 + math.copysign(ab * 0.75, lat_) * cerca_ * (1 + 0.012 * max(0, 3 - x_))
            pts.append(c + eje * s + pan * x_ + Y * w_)
        lz.linea(np.array(pts), o * (1 - f) ** 0.7 * (0.35 + 0.65 * rnd(i, 6)), 1.5)
    for j in range(3):                                                # frente de choque: lámina que abraza la panza y se dobla en las puntas
        r_ = 8.0 + 2.2 * j + 0.5 * math.sin(t * 9 + j)
        u_ = np.linspace(-1, 1, 60)
        lz.linea(np.array([c + eje * (25 + 33 * u) + pan * (r_ - 13 * abs(u) ** 5) for u in u_]), o * (0.95 - 0.28 * j), 2.4 - 0.5 * j)
    S.nave(lz, c, eje, 1.0, op=o, ref=pan, rot=0.0, flaps=0.55, w=1.4)
    if a_2 is None:
        titulo(lz, "ENTRADA A LA ATMÓSFERA", "DE PANZA, CON EL ESCUDO POR DELANTE", o, y=200, px=56)
    else:
        titulo(lz, "CASI 19 000 LOSETAS", "EL ESCUDO TÉRMICO DE LA NAVE", o, y=200, px=64)
        titulo(lz, "FALTABAN 2", "EN LA PRIMERA REVISIÓN", o * ap(t, a_2 - 0.2), y=350, px=64)
    if a_e is not None:
        etiqueta3d(lz, c + eje * 24 + pan * 4.6, "ESCUDO TÉRMICO", dx=250, dy=300, op=o * ap(t, a_e - 0.2), px=30)
    hud_mision(lz, o, dia=22)
    return lz


def p_voltea(t, t0, t1, a_pie, a_mot, a_cierra, a_uno=None):
    """De panza a de pie: la nave deja su propio rastro (estroboscopio) y entra a los brazos con 3, 2 y 1 motores."""
    k = pr(t, t0, t1)
    a_uno = a_uno or lerp(a_mot, a_cierra, 0.47)
    u = float(np.interp(t, [t0, a_pie, a_mot, a_uno, a_cierra], [0.0, 0.40, 0.62, 0.80, 1.0]))
    s_ = smooth(pr(u, 0.05, 0.9))
    lz = L3(camara((lerp(82, 26, s_), 0, lerp(196, 112, s_)), lerp(-20, 24, k), lerp(4, 8, k), lerp(400, 205, s_), 42, (0.58, 0.55)))
    o = ap(t, t0, 0.4)
    rejilla_suelo(lz, PC, X, Y, 340.0, 20.0, op=0.13 * o)

    def pose(u):
        """u 0..1: posición (base) e inclinación de la nave."""
        ang = math.radians(lerp(0, 90, smooth(pr(u, 0.18, 0.46))))
        eje = np.array([-math.cos(ang), 0, math.sin(ang)])
        z = float(np.interp(u, [0, 0.2, 0.46, 0.8, 1.0], [330, 262, 178, 88, 100 - S.Z_PERNOS_NAVE + 0.0]))
        x = float(np.interp(u, [0, 0.2, 0.5, 0.8, 1.0], [150, 118, 56, 22, PC[0]]))
        cen = np.array([x, 0, z + 26.0])
        return cen - eje * 26.0, eje
    ab = lerp(0.85, 0.0, smooth(pr(t, a_cierra - 0.7, a_cierra + 0.1)))
    tc = dict(alto=146.0, z_brazos=100.0, apertura=ab, op=0.85 * o, w=1.1)
    S.torre_captura(lz, O3, Z, X, 1.0, brazos="lejano", **tc)
    qs = np.linspace(0, 1, 61)                                        # camino que le falta, a rayas
    cam_ = np.array([pose(q)[0] + pose(q)[1] * 26.0 for q in qs])
    for i in range(0, 60, 2):
        if qs[i] > u + 0.06:
            lz.linea(cam_[i:i + 2], o * 0.75 * (1 - smooth(pr(u, 0.75, 0.95))), 1.8)
    vis = o * ap(t, t0 + 0.3, 0.4) * (1 - smooth(pr(u, 0.12, 0.19)))
    if vis > 0.01:
        titulo(lz, "ASÍ BAJÓ", "RECONSTRUCCIÓN ESQUEMÁTICA", vis, y=400, px=84)
    for q in (0.0, 0.14, 0.28, 0.42, 0.58, 0.76):                     # rastro
        if q < u - 0.05:
            b, e = pose(q)
            S.nave(lz, b, e, 1.0, op=o * 0.26, ref=Y, rot=math.pi / 2, flaps=0.5, w=0.8, escudo=False, motores=False)
    b, e = pose(u)
    n = 0
    if u > 0.20 and t < a_cierra:
        n = 3 if u < 0.62 else (2 if u < 0.80 else 1)
        chorro(lz, b, -e, 14 + 9 * n, 1.6 + 0.9 * n, t, n=26 * n, op=o, semilla=4)
    S.nave(lz, b, e, 1.0, op=o, ref=Y, rot=math.pi / 2, flaps=lerp(0.6, 0.1, smooth(pr(u, 0.4, 0.8))), w=1.4)
    S.torre_captura(lz, O3, Z, X, 1.0, torre=False, brazos="cercano", **tc)
    lz.texto(str(n) if n else "", 90, 390, 170, B, o, "lm")
    lz.texto("MOTORES" if n > 1 else ("MOTOR" if n else ""), 96, 505, 36, SB_, o, "lm", esp=0.12)
    titulo(lz, "ATRAPADA", "MISMA TORRE, MISMOS BRAZOS", o * ap(t, a_cierra), y=400, px=84)
    hud_mision(lz, o, dia=22)
    return lz


def p_completo(t, t0, t1, a1, a2, a3, a4=None):
    """El cohete completo, de vuelta: lunes el propulsor, martes la nave; las dos mitades se juntan otra vez."""
    k = pr(t, t0, t1)
    kj = e_inout(pr(t, a3 - 0.4, a3 + 1.0))
    lz = L3(camara((24, 0, 84), lerp(26, -18, k), lerp(5, 10, k), lerp(330, 285, k), 42, (0.60, 0.54)))
    o = ap(t, t0, 0.4)
    rejilla_suelo(lz, PC, X, Y, 340.0, 20.0, op=0.14 * o)
    o1, o2 = o * ap(t, a1 - 0.3, 0.5), o * ap(t, a2 - 0.3, 0.5)
    zn = 20.0 + S.Z_NAVE + lerp(26.0, 0.0, kj)
    tc = dict(alto=170.0, z_brazos=zn + S.Z_PERNOS_NAVE, apertura=lerp(0.8, 0.0, ap(t, a2 - 0.3, 0.6)), op=0.6 * o, w=1.0)
    S.mesa_lanzamiento(lz, PC, Z, 1.0, alto=20.0, op=0.7 * o, ref=Y)
    S.torre_captura(lz, O3, Z, X, 1.0, brazos="lejano", **tc)
    S.super_heavy(lz, PC + Z * (20 + 60 * (1 - e_out(pr(t, a1 - 0.3, a1 + 0.8)))), Z, 1.0, op=o1, ref=X, w=1.4)
    S.nave(lz, PC + Z * (zn + 70 * (1 - e_out(pr(t, a2 - 0.3, a2 + 0.8)))), Z, 1.0, op=o2, ref=X, rot=math.pi / 2, flaps=0.0, w=1.4, motores=kj < 0.95)
    S.torre_captura(lz, O3, Z, X, 1.0, torre=False, brazos="cercano", **tc)
    for tx, sb, y, oo in (("NAVE", "MARTES 22", 330, o2), ("PROPULSOR", "LUNES 21", 640, o1)):
        lz.texto(tx, 90, y, 76, B, oo, "lm", esp=0.05)
        lz.texto(sb, 94, y + 62, 30, SB_, oo, "lm", esp=0.12)
        paloma(lz, 620, y + 4, oo, 26, 4.0)
    if a4 is not None:
        lz.texto("LO QUE FALTA: VOLVER A LANZARLO", 90, 860, 40, B, o * ap(t, a4 - 0.2), "lm", esp=0.06, fondo=True)
    hud_mision(lz, o, dia=22)
    return lz


def p_pregunta(t, t0, t1, a1, a2, asus=None):
    """Cierre: las dos capturas frente a frente y la campana."""
    k = pr(t, t0, t1)
    lz = L3(camara((0, 0, 66), lerp(-10, 10, k), 5, lerp(345, 325, k), 42, (0.5, 0.53)))
    o = ap(t, t0, 0.4)
    rejilla_suelo(lz, O3, X, Y, 360.0, 20.0, op=0.13 * o)
    for x, a, quien in ((-96.0, a1, 0), (66.0, a2, 1)):
        oo = o * (0.45 + 0.55 * ap(t, a - 0.2))
        T = np.array([x, 0, 0])
        zb = 86.0 if not quien else 100.0
        tc = dict(alto=146.0, z_brazos=zb, apertura=0.0, op=0.75 * oo, w=1.0)
        S.torre_captura(lz, T, Z, X, 1.0, brazos="lejano", **tc)
        sw = 0.4 * math.sin(t * 1.6 + quien)
        if quien:
            S.nave(lz, T + PC + Z * (zb - S.Z_PERNOS_NAVE) + X * sw, Z, 1.0, op=oo, ref=X, rot=math.pi / 2, flaps=0.1, w=1.3)
        else:
            S.super_heavy(lz, T + PC + Z * (zb - S.Z_PERNOS_SH) + X * sw, Z, 1.0, op=oo, ref=X, w=1.3)
        S.torre_captura(lz, T, Z, X, 1.0, torre=False, brazos="cercano", **tc)
        px, py = lz.cam.px(T + X * 14)
        lz.texto(("PROPULSOR", "NAVE")[quien], px, py + 52, 48, B, oo, "mm", esp=0.06, fondo=True)
        lz.texto(("CON UN MOTOR MENOS", "DESDE EL ESPACIO")[quien], px, py + 98, 24, SB_, oo, "mm", esp=0.12, fondo=True)
    if asus is not None:
        os_ = o * ap(t, asus - 0.2)
        x, y = W / 2 - 200, 190
        lz.l2([(x, y - 38), (x + 330, y - 38), (x + 330, y + 38), (x, y + 38)], os_, 2.4, cerrada=True)
        lz.texto("SUSCRÍBETE", x + 165, y, 44, B, os_, "mm", esp=0.08)
        cx, cy = x + 390, y
        sw = 1 + 0.15 * math.sin((t - asus) * 9) * math.exp(-max(0.0, t - asus))
        lz.l2([(cx - 16 * sw, cy + 16), (cx - 13, cy - 7), (cx - 7, cy - 18), (cx + 7, cy - 18), (cx + 13, cy - 7), (cx + 16 * sw, cy + 16),
               (cx - 16 * sw, cy + 16)], os_, 2.2)
        lz.c2(cx, cy + 23, 4.5, os_, w=1.6, lleno=True)
    hud_mision(lz, o, dia=22)
    return lz


def p_dos(t, t0, a_h):
    """Gancho: las dos capturas REALES lado a lado, separadas por una línea."""
    from comun import frame_clip, _Img
    import cv2
    out = np.zeros((H, W, 3), np.float32)
    k = e_out(pr(t, t0, t0 + 0.6))
    for i, (clip, s0, zoom, cx, cy) in enumerate((("cap", 97.0, 1.55, 0.50, 0.42), ("col", 3.0, 1.75, 0.50, 0.50))):
        im = frame_clip(clip, s0 + (t - t0))
        ch, cw = 1080 / zoom, 960 / zoom
        x0 = clamp(cx * 1920 - cw / 2, 0, 1920 - cw)
        y0 = clamp(cy * 1080 - ch / 2, 0, 1080 - ch)
        sub = cv2.resize(im[int(y0):int(y0 + ch), int(x0):int(x0 + cw)], (W // 2, H), interpolation=cv2.INTER_CUBIC)
        g = sub.mean(-1, keepdims=True)
        sub = (g + (sub - g) * 0.8) * 0.92
        d = int((1 - k) * 140)                                      # entran una desde arriba y otra desde abajo
        sub = np.roll(sub, -d if i == 0 else d, axis=0)
        out[:, i * W // 2:(i + 1) * W // 2] = sub
    out *= (0.25 + 0.75 * np.clip((np.arange(H, dtype=np.float32) - 60) / 90.0, 0, 1))[:, None, None]
    lz = L3(Cam((0, -10, 0), (0, 0, 0)))
    lz.l2([(W / 2, 0), (W / 2, H * k)], 1.0, 3.0)
    for i, (a, b) in enumerate((("LUNES 21", "EL PROPULSOR"), ("MARTES 22", "LA NAVE"))):
        x = 60 + i * W / 2
        lz.texto(a, x, 880, 64, B, k, "lm", esp=0.05, fondo=True)
        lz.texto(b, x + 2, 936, 30, SB_, k, "lm", esp=0.14, fondo=True)
    lz.texto("PRIMER COHETE ORBITAL RECUPERADO COMPLETO", W / 2, 1020, 34, B, ap(t, a_h), "mm", esp=0.1, fondo=True)
    lz.texto("VIDEO: SPACEX", W - 70, 40, 18, SB_, 0.8, "rm", esp=0.2)
    ov = lz.final(t, brillo=0.6, grano=0.0)
    a = cv2.GaussianBlur(ov.mean(-1), (0, 0), 6)[..., None]
    return _Img(np.clip(out * (1 - 0.8 * np.clip(a * 2.4, 0, 1)) + ov, 0, 1))


def p_marcador(t, t0, t1, a_p, a_2):
    """Marcador: vuelo 15 (nave sí, propulsor no) contra vuelo 16 (los dos)."""
    k = pr(t, t0, t1)
    lz = L3(camara((8, 0, 86), lerp(-8, 8, k), 3, lerp(300, 285, k), 42, (0.5, 0.50)))
    o = ap(t, t0, 0.4)
    rejilla_suelo(lz, O3, X, Y, 360.0, 20.0, op=0.12 * o)
    for x, q in ((-80.0, 0), (80.0, 1)):
        c = np.array([x, 0.0, 0.0])
        oq = o * (1.0 if q == 0 else ap(t, a_2 - 0.3))
        if oq < 0.01:
            continue
        cae = smooth(pr(t, a_p - 0.2, a_p + 0.9)) if q == 0 else 0.0
        dz = 8 * math.sin(t * 1.3 + q) * 0.15
        S.nave(lz, c + Z * (84 + dz), Z, 1.0, op=oq, ref=X, rot=math.pi / 2, flaps=0.1, w=1.3)
        if cae < 0.98:
            e = nrm(np.array([math.sin(0.5 * cae), 0, math.cos(0.5 * cae)]))
            S.super_heavy(lz, c + Z * (6 - 60 * cae), e, 1.0, op=oq * (1 - cae), ref=X, w=1.3)
        px, _ = lz.cam.px(c)
        _, yn = lz.cam.px(c + Z * 110)
        _, yp = lz.cam.px(c + Z * 40)
        for y_, ok, tx in ((yn, True, "NAVE"), (yp, q == 1, "PROPULSOR")):
            ov = oq * (1.0 if ok else ap(t, a_p))
            lz.texto(tx, px + 112, y_ - 40, 26, SB_, oq, "lm", esp=0.12)
            (paloma if ok else cruz)(lz, px + 140, y_ + 14, ov, 26, 4.0)
        lz.texto(("VUELO 15", "VUELO 16")[q], px, 190, 64, B, oq, "mm", esp=0.05)
        lz.texto(("NOVIEMBRE", "DICIEMBRE")[q], px, 244, 26, SB_, oq, "mm", esp=0.16)
    hud_mision(lz, o, dia=22)
    return lz


def v_giro(t0, s0):
    """Clip real del giro: la nave va muy chica en el cielo; el encuadre la sigue de cerca."""
    from comun import real

    def f(t):
        s = s0 + (t - t0)
        cx = float(np.interp(s, [0, 5, 7, 9, 11, 13], [0.515, 0.515, 0.485, 0.47, 0.445, 0.45]))
        cy = float(np.interp(s, [0, 5, 7, 9, 11, 13], [0.42, 0.42, 0.42, 0.42, 0.43, 0.43]))
        return real(t, "nav", s, zoom=float(np.interp(s, [0, 6, 13], [2.7, 2.5, 1.9])), cx=cx, cy=cy, sat=0.85, rotulo="DE ACOSTADA A PARADA",
                    sub="A UN KILÓMETRO DEL SUELO", tmision=81061.0 + s)
    return f


def PLANOS():
    if "gancho" not in ESC or "cierre" not in ESC:
        return []
    g0, g1, g2 = T0("gancho"), F0("gancho", 1) - 0.3, F0("gancho", 2) - 0.3
    gd, gm = ww("gancho", 1, "al dia") - 0.2, ww("gancho", 2, "y eso") - 0.2
    p = [(g0, rp("nav", 13.7, g0, "MARTES 22 DE DICIEMBRE", "STARBASE, TEXAS", zoom=1.3, cy=0.445, cx=0.5)),
         (g1, rp("rr", 69.0, g1, "PRIMERO, EL PROPULSOR", "LUNES 21 DE DICIEMBRE", zoom=1.3, cx=0.58)),
         (gd, rp("col", 0.5, gd, "AL DÍA SIGUIENTE, LA NAVE", None, zoom=1.35, cy=0.55)),
         (g2, lambda t: p_dos(t, g2, ww("gancho", 2, "completo"))),
         (gm, rp("cap", 19.0, gm, "LUNES 21", "UN MOTOR QUE NO ENCENDIÓ", dt=349.0, zoom=1.24))]
    r0, r1, r2, r3, r4 = T0("regreso"), *(F0("regreso", i) - 0.3 for i in (1, 2, 3, 4))
    rc = ww("regreso", 4, "siete") - 0.3
    p += [(r0, lambda t: p_deorbita(t, r0, r1, ww("regreso", 0, "encendio"))),
          (r1, rp("pla", 6.0, r1, "26 000 KM/H", "EL AIRE SE VUELVE PLASMA", dt=79796.0, zoom=1.22)),
          (r2, lambda t: p_plasma(t, r2, r3, ww("regreso", 2, "losetas"), ww("regreso", 2, "dos"))),
          (r3, lambda t: p_mexico(t, r3, r4, ww("regreso", 3, "mexico"), ww("regreso", 3, "texas"))),
          (r4, rp("baj", 13.0, r4, "BAJA CALIFORNIA", "VISTA DESDE LA NAVE", dt=80370.0, zoom=1.22, vel=1.0)),
          (rc, rp("cos", 17.0, rc, "COSTA DEL GOLFO DE MÉXICO", "SIETE MINUTOS DESPUÉS", dt=80812.0, zoom=1.22))]
    c0, c1, c2, c3, c4 = T0("captura"), *(F0("captura", i) - 0.3 for i in (1, 2, 3, 4))
    s0 = max(0.0, 3.6 - (ww("captura", 0, "encendio") - c0))
    ce = ww("captura", 4, "perdieron") - 0.9
    uno = ww("captura", 3, "uno", 1)                               # el 0 es «unos segundos»
    c4 = F0("captura", 4) + 0.6                                      # deja ver «ATRAPADA» antes del vuelo 15
    p += [(c0, v_giro(c0, s0)),
          (c1, rp("nav", 14.1, c1, "DOS MOTORES", "ENTRE LOS BRAZOS", dt=81061.0, zoom=1.3, cy=0.445)),
          (c2, rp("nav", 28.6, c2, "ATRAPADA", "22 HORAS Y MEDIA DESPUÉS DE DESPEGAR", zoom=1.3, cy=0.52)),
          (c3, lambda t: p_voltea(t, c3, c4, ww("captura", 3, "parada"), ww("captura", 3, "dos"), uno + 0.75, uno)),
          (c4, rp("s42", 51.2, c4, "VUELO 15 · NOVIEMBRE", "PRIMERA NAVE ATRAPADA", zoom=1.3, cx=0.62)),
          (ce, lambda t: p_marcador(t, ce, T1("captura"), ww("captura", 4, "perdieron"), ww("captura", 4, "las dos")))]
    f0, f2 = T0("cierre"), F0("cierre", 2) - 0.3
    p += [(f0, lambda t: p_completo(t, f0, f2, ww("cierre", 0, "propulsor"), ww("cierre", 0, "nave"), ww("cierre", 0, "completo"),
                                   F0("cierre", 1))),
          (f2, lambda t: p_pregunta(t, f2, T1("cierre"), ww("cierre", 2, "propulsor"), ww("cierre", 2, "nave"), ww("cierre", 3, "suscribete")))]
    return p


def sfx():
    if "gancho" not in ESC or "cierre" not in ESC:
        return []
    E = [("gancho", 0, "atrapo", 0, "brazos", -6), ("gancho", 0, "mitades", 0, "toque", -8), ("gancho", 1, "al dia", 0, "whoosh", -10),
         ("gancho", 2, "nunca", 0, "pulso", -6), ("gancho", 2, "no", 0, "hud", -6),
         ("regreso", 0, "encendio", 0, "hud", -6), ("regreso", 1, "toco", 0, "whoosh", -8), ("regreso", 2, "losetas", 0, "tic", -6),
         ("regreso", 2, "dos", 0, "hud", -6), ("regreso", 4, "siete", 0, "whoosh", -10),
         ("captura", 0, "encendio", 0, "pulso", -8), ("captura", 1, "apago", 0, "hud", -6), ("captura", 1, "sostuvieron", 0, "toque", -5),
         ("captura", 3, "tres", 0, "tic", -6), ("captura", 3, "dos", 0, "tic", -6), ("captura", 3, "uno", 1, "brazos", -8),
         ("captura", 4, "perdieron", 0, "hud", -6), ("captura", 4, "las dos", 0, "pulso", -6),
         ("cierre", 0, "propulsor", 0, "tic", -6), ("cierre", 0, "nave", 0, "tic", -6), ("cierre", 0, "completo", 0, "toque", -8),
         ("cierre", 3, "suscribete", 0, "hud", -6)]
    v = []
    for e, f, w_, n, nom, db in E:
        try:
            v.append((ww(e, f, w_, n=n), nom, db, 0.0, None))
        except (KeyError, IndexError):
            print("sfx sin ancla:", e, f, w_)
    return v
