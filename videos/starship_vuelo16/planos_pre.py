# -*- coding: utf-8 -*-
"""Planos de las escenas PRE-vuelo (no dependen del resultado): presenta, plan, historial, importa, futuro.
Mundo en KM con la Tierra en el origen (marco ENU de Starbase) para el 3D del sitio; mundo LOCAL en metros para `nuevas.py`."""
import math

import numpy as np

import nuevas as NV
from comun import (H, M, SB, W, L3, Cam, R_T, S, ap, rnd, bloque, chorro, clamp, e_inout, e_out, etiqueta3d, F0, F1, foto, globo,
                   hud, latlon_xyz, lerp, mapa_sb, nrm, pr, real, rejilla_suelo, slerp, smooth, T0, T1, vacio, vent, ww,
                   circulo3d, cuerpo_revolucion)

E, N, U = SB.E, SB.N, SB.U
TORRE_F = -E
P_TORRE = SB.P + E * (-22 * M)
P_MESA = SB.P + E * (14 * M)



def _hud0(lz, t):
    hud(lz, t, sh=0.0, nave=0.0)


def rp(clip, s0, ta, rotulo=None, sub=None, vel=1.0, tfin=None, zoom=1.25, cy=0.45, cx=0.5, credito=True, sat=0.75):
    """Plano de video real: el clip arranca en `s0` cuando el video global vale `ta`."""
    def f(t):
        s = s0 + (t - ta) * vel
        if tfin is not None:
            s = min(s, tfin)
        return real(t, clip, max(s, 0.0), zoom=zoom, cy=cy, cx=cx, rotulo=rotulo, sub=sub, credito=credito, sat=sat)
    return f


def con_foto(plano, **kw):
    def f(t):
        return foto(plano(t), t, **kw)
    return f


# ================================================================== PRESENTA
def p_mapa(t):
    """Del globo de noche al pie de la torre: el día y la hora sobre el mapa."""
    t0 = T0("presenta")
    u = e_inout(pr(t, t0, F1("presenta", 0) + 0.2))
    pos0 = latlon_xyz(5.0, -70.0, R_T + 14000.0)
    pos1 = SB.a_mundo(-45.0, -110.0, 55.0)
    r0, r1 = np.linalg.norm(pos0) - R_T, np.linalg.norm(pos1) - R_T
    pos = slerp(pos0, pos1, u) * (R_T + math.exp(lerp(math.log(r0), math.log(r1), u)))
    mira = SB.P * (0.5 + 0.5 * smooth(pr(u, 0.0, 0.55)))
    uc = smooth(pr(u, 0.35, 1.0))
    cam = Cam(pos, mira, nrm(np.array([0, 0, 1.0]) * (1 - uc) + U * uc), 40, cerca=0.3)
    lz = L3(cam)
    globo(lz, (0, 0, 0), R_T, op=ap(t, t0, 0.8), paso=15, op_costa=0.8 * (1 - 0.6 * uc))
    if u > 0.35:
        mapa_sb(lz, smooth(pr(u, 0.35, 0.85)))
    # anillos que «llaman» a Starbase
    for k in range(3):
        fase = ((t - t0) * 0.6 + k / 3) % 1.0
        r = lerp(40, 400, fase) * (1 - 0.9 * uc) + lerp(2, 25, fase) * uc
        lz.linea(np.array(circulo3d(SB.P, U, r, n=64)), 0.6 * (1 - fase), 1.0)
    lz.puntos(SB.P, 4.0, 1.0)
    etiqueta3d(lz, SB.P, "STARBASE, TEXAS", "A POCOS KM DE MÉXICO", dx=-260, dy=-110, op=ap(t, ww("presenta", 0, "starbase")), px=30)
    om = ap(t, ww("presenta", 0, "mexico")) * (1 - smooth(pr(u, 0.8, 0.98)))
    for lat, lon, txt in ((30.5, -99.0, "ESTADOS UNIDOS"), (22.5, -101.5, "MÉXICO"), (24.5, -90.5, "GOLFO DE MÉXICO")):
        x, y = cam.px(latlon_xyz(lat, lon, R_T))
        if 0 < x < W and 0 < y < H:
            lz.texto(txt, x, y, 24, "SemiBold Condensed", om * 0.85, "mm", esp=0.3)
    of = vent(t, ww("presenta", 0, "domingo"), F1("presenta", 0) + 0.8)
    lz.texto("DOMINGO 20 DE DICIEMBRE", W - 90, 470, 60, "Bold Condensed", of, "rm", esp=0.05)
    lz.texto("15:00 · HORA DEL CENTRO DE MÉXICO", W - 92, 530, 26, "SemiBold Condensed", of * 0.9, "rm", esp=0.14)
    hud(lz, t, reloj=ap(t, t0 + 1.0), sh=0.0, nave=0.0)
    return lz


def p_pila(t):
    """El cohete de pie: la cámara SUBE en espiral del propulsor a la nave (vista de abajo arriba)."""
    t0 = F0("presenta", 2) - 0.3
    t1 = F0("presenta", 4) - 0.3
    k = pr(t, t0, t1)
    base = P_MESA + U * 20 * M
    z_foco = lerp(28, 100, e_inout(pr(t, F0("presenta", 3) - 0.6, F0("presenta", 3) + 1.2)))
    foco = base + U * z_foco * M
    az = math.radians(lerp(-40, 70, k))
    el = math.radians(lerp(-18, 6, k))
    dist = lerp(0.27, 0.21, k)
    d = math.cos(el) * (math.sin(az) * E + math.cos(az) * N) + math.sin(el) * U
    cam = Cam(foco + d * dist, foco, U, 44, cerca=0.0005, centro=(W * 0.40, H * 0.5))
    lz = L3(cam)
    S.mesa_lanzamiento(lz, P_MESA, U, M, op=0.5, ref=N)
    S.super_heavy(lz, base, U, M, 1.0, 1.0, ref=N, w=1.3)
    S.nave(lz, base + U * S.Z_NAVE * M, U, M, op=1.0, ref=N, rot=math.pi / 2, flaps=0.0)
    o2 = vent(t, F0("presenta", 2), F0("presenta", 3) - 0.1)
    o3 = vent(t, F0("presenta", 3), t1 + 0.3)
    if o2 > 0:
        bloque(lz, 1240, 380, "SUPER HEAVY · B23", "PROPULSOR · 71 M", o2, px=64)
        n = int(33 * e_out(pr(t, ww("presenta", 2, "treinta") - 0.2, ww("presenta", 2, "raptor") + 0.3)))
        cx0, cy0 = 1390, 640
        lz.c2(cx0, cy0, 120, o2 * 0.5, w=1.0)
        for i, (kk, mx, my, rt) in enumerate(S.motores_sh()):
            lz.c2(cx0 + mx * 27, cy0 + my * 27, 10, o2 * (1.0 if i < n else 0.25), w=1.2, lleno=i < n)
        lz.texto(f"{n} RAPTOR", cx0, cy0 + 160, 34, "Bold Condensed", o2, "mm", esp=0.08)
    if o3 > 0:
        bloque(lz, 1240, 380, "NAVE · S43", "STARSHIP · 6 MOTORES", o3, px=64)
        for i, txt in enumerate(("TERCERA VERSIÓN (V3)", "MÁS ALTA", "MÁS COMBUSTIBLE")):
            oi = o3 * ap(t, ww("presenta", 3, "tercera") + i * 0.35)
            lz.c2(1250, 520 + i * 50, 5, oi, lleno=True)
            lz.texto(txt, 1270, 520 + i * 50, 30, "SemiBold Condensed", oi, "lm", esp=0.1)
    _hud0(lz, t)
    return lz


def _estatua(lz, x0, op, esc=1.0):
    """Estatua de la Libertad esquemática (93 m con pedestal) en el plano E-U, base en x0."""
    if op <= 0.01:
        return
    def P(e, u):
        return x0 + (E * e + U * u) * M * esc
    ped = [(-14, 0), (14, 0), (11, 20), (9, 47), (-9, 47), (-11, 20)]
    lz.linea(np.array([P(*q) for q in ped]), op, 1.2, cerrada=True)
    for uu in (8, 20, 34):
        lz.linea(np.array([P(-12 + uu * 0.06, uu), P(12 - uu * 0.06, uu)]), op * 0.5, 0.8)
    cuerpo = [(-6, 47), (6, 47), (5, 60), (4.5, 72), (3, 79), (-3, 79), (-4.5, 72), (-5, 60)]
    lz.linea(np.array([P(*q) for q in cuerpo]), op, 1.2, cerrada=True)
    lz.linea(np.array([P(0, 79), P(0, 83)]), op, 1.2)
    lz.linea(np.array(circulo3d(P(0, 84.5), N, 2.2, n=24)), op, 1.2)
    for a in np.linspace(-0.9, 0.9, 7):
        lz.linea(np.array([P(math.sin(a) * 2.2, 84.5 + math.cos(a) * 2.2), P(math.sin(a) * 4.0, 84.5 + math.cos(a) * 4.0)]), op * 0.8, 1.0)
    lz.linea(np.array([P(3, 76), P(5, 86), P(5.5, 92)]), op, 1.4)                       # brazo con la antorcha
    lz.linea(np.array(circulo3d(P(5.5, 92.5), N, 1.0, n=16)), op, 1.2)
    lz.linea(np.array([P(-4.5, 70), P(-8, 66), P(-7, 62)]), op, 1.2)                     # la tabla


def p_altura(t):
    """124 m junto a la Estatua de la Libertad (93 m con pedestal): las dos crecen desde el suelo."""
    t0 = F0("presenta", 4) - 0.3
    k = pr(t, t0, F0("presenta", 5))
    base = P_MESA + U * 0 * M
    foco = base + U * 62 * M - E * 30 * M
    cam = Cam(foco + (-N * 0.29 + E * lerp(-0.03, 0.03, k) + U * 0.01), foco, U, 40, cerca=0.001)
    lz = L3(cam)
    rejilla_suelo(lz, P_MESA, E, N, 0.25, 0.01, op=0.18)
    S.super_heavy(lz, base, U, M, 1.0, 1.0, ref=N, w=1.2)
    S.nave(lz, base + U * S.Z_NAVE * M, U, M, op=1.0, ref=N, rot=math.pi / 2, flaps=0.0)
    xs = base - E * 62 * M
    ue = e_out(pr(t, ww("presenta", 4, "estatua") - 0.3, ww("presenta", 4, "estatua") + 1.0))
    _estatua(lz, xs, ue)
    # reglas de altura
    for (x0, h, txt, a) in ((base + E * 14 * M, 124.4, "124 M", ww("presenta", 4, "ciento") - 0.2),
                            (xs - E * 20 * M, 93.0, "93 M", ww("presenta", 4, "estatua") + 0.2)):
        uu = e_out(pr(t, a, a + 1.2))
        if uu <= 0:
            continue
        lz.linea(np.array([x0, x0 + U * h * uu * M]), uu, 1.6)
        for z in range(0, int(h * uu), 10):
            lz.linea(np.array([x0 + U * z * M, x0 + U * z * M + E * 3 * M]), uu * 0.7, 1.0)
        x, y = cam.px(x0 + U * (h * uu + 4) * M)
        lz.texto(txt, x, y - 18, 46, "Bold Condensed", uu, "mm", esp=0.06, fondo=True)
    x, y = cam.px(xs + U * -6 * M)
    lz.texto("ESTATUA DE LA LIBERTAD + PEDESTAL", x, y + 26, 22, "SemiBold Condensed", ue * 0.9, "mm", esp=0.14, fondo=True)
    _hud0(lz, t)
    return lz


def p_carga(t):
    """Bodega en corte: 24 satélites que se apilan como fichas; 3 con un ojo (cámara)."""
    t0 = F0("presenta", 5) - 0.3
    k = pr(t, t0, F0("presenta", 6))
    base = P_MESA + U * (20 + S.Z_NAVE) * M
    foco = base + U * 24 * M
    az = math.radians(lerp(-60, -20, k))
    d = math.cos(0.25) * (math.sin(az) * E + math.cos(az) * N) + math.sin(0.25) * U
    cam = Cam(foco + d * lerp(0.13, 0.11, k), foco, U, 40, cerca=0.0005, centro=(W * 0.62, H * 0.52))
    lz = L3(cam)
    S.nave(lz, base, U, M, op=0.35, ref=N, rot=math.pi / 2, flaps=0.0, escudo=False)
    a = ww("presenta", 5, "veinticuatro")
    n = int(24 * e_out(pr(t, a - 0.2, a + 1.8)))
    for i in range(n):
        z = 14.0 + i * 0.8
        c = base + U * z * M
        q = [c + (E * sx * 3.3 + N * sy * 1.3) * M for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        lz.relleno(np.array(q), 0.0)
        lz.linea(np.array(q), 0.9, 1.0, cerrada=True)
        if i in (5, 12, 19):
            oc = ap(t, F1("presenta", 5) - 1.2 + (i % 7) * 0.1)
            lz.linea(np.array(circulo3d(c + E * 3.3 * M, E, 0.5 * M, n=16)), oc, 1.4)
    lz.texto(f"{n}", 140, 430, 150, "Bold Condensed", ap(t, a), "lm", esp=0.04)
    lz.texto("SATÉLITES STARLINK V3", 146, 535, 32, "SemiBold Condensed", ap(t, a), "lm", esp=0.14)
    oc = ap(t, F1("presenta", 5) - 1.2)
    lz.texto("3 LLEVAN CÁMARA", 146, 585, 28, "SemiBold Condensed", oc, "lm", esp=0.14)
    lz.texto("PARA FOTOGRAFIAR EL ESCUDO TÉRMICO", 146, 622, 20, "SemiBold Condensed", oc * 0.8, "lm", esp=0.14)
    _hud0(lz, t)
    return lz


def p_doble(t):
    """La torre y sus palillos: dos trabajos, uno detrás de otro (1 PROPULSOR · 2 NAVE)."""
    t0 = F0("presenta", 6) - 0.3
    k = pr(t, t0, T1("presenta"))
    foco = P_TORRE + U * 85 * M + E * 18 * M
    az = math.radians(lerp(200, 160, k))
    d = math.cos(0.12) * (math.sin(az) * E + math.cos(az) * N) + math.sin(0.12) * U
    cam = Cam(foco + d * 0.21, foco, U, 40, cerca=0.001, centro=(W * 0.42, H * 0.5))
    lz = L3(cam)
    rejilla_suelo(lz, SB.P, E, N, 0.5, 0.015, op=0.16)
    S.mesa_lanzamiento(lz, P_MESA, U, M, op=0.5, ref=N)
    ab = 0.15 + 0.6 * (0.5 + 0.5 * math.sin((t - t0) * 2.4))
    S.torre_captura(lz, P_TORRE, U, E, M, alto=146.0, z_brazos=95.0, apertura=ab, op=0.85, w=1.1)
    etiqueta3d(lz, P_TORRE + U * 95 * M + E * 30 * M, "LOS PALILLOS", "BRAZOS DE CAPTURA", dx=-240, dy=-90,
               op=ap(t, ww("presenta", 6, "brazos")), px=28)
    od = ap(t, ww("presenta", 6, "doble"))
    for i, txt in enumerate(("1 · PROPULSOR", "2 · NAVE")):
        oi = od * ap(t, ww("presenta", 6, "doble") + i * 0.4)
        lz.texto(txt, 1300, 470 + i * 80, 58, "Bold Condensed", oi, "lm", esp=0.05)
    _hud0(lz, t)
    return lz


# ================================================================== PLAN
def pl_dos_cambios(t):
    """«Cambió dos cosas»: el propulsor de canto con dos marcadores que se encienden."""
    t0 = F0("plan", 3) - 0.3
    k = pr(t, t0, F0("plan", 6) - 0.3)
    base = P_MESA + U * 20 * M
    foco = base + U * 36 * M
    az = math.radians(lerp(80, 110, k))
    d = math.cos(0.05) * (math.sin(az) * E + math.cos(az) * N) + math.sin(0.05) * U
    cam = Cam(foco + d * 0.19, foco, U, 40, cerca=0.0005, centro=(W * 0.34, H * 0.5))
    lz = L3(cam)
    S.super_heavy(lz, base, U, M, 1.0, 1.0, ref=N, w=1.2)
    # 1) depósito con la reserva: nivel de combustible que sube y una franja de reserva que se agranda
    a1 = F0("plan", 4)
    o1 = ap(t, a1 - 0.2)
    if o1 > 0:
        x0, y0, hh, ww_ = 1150, 300, 520, 90
        lz.l2([(x0, y0), (x0 + ww_, y0), (x0 + ww_, y0 + hh), (x0, y0 + hh)], o1, 1.6, cerrada=True)
        niv = 0.82
        lz.r2(x0 + 4, y0 + hh * (1 - niv), x0 + ww_ - 4, y0 + hh - 4, 0.25 * o1)
        res0, res1 = 0.08, 0.13
        rr = lerp(res0, res1, e_out(pr(t, ww("plan", 4, "reserva") - 0.2, ww("plan", 4, "reserva") + 0.9)))
        lz.r2(x0 + 4, y0 + hh * (1 - rr), x0 + ww_ - 4, y0 + hh - 4, 0.8 * o1)
        lz.texto("COMBUSTIBLE", x0 + ww_ / 2, y0 - 30, 26, "SemiBold Condensed", o1, "mm", esp=0.16)
        lz.texto("RESERVA PARA VOLVER", x0 + ww_ + 24, y0 + hh * (1 - rr / 2), 30, "Bold Condensed",
                 o1 * ap(t, ww("plan", 4, "reserva")), "lm", esp=0.06)
        lz.texto("MÁS QUE EN EL VUELO 15", x0 + ww_ + 24, y0 + hh * (1 - rr / 2) + 36, 22, "SemiBold Condensed",
                 o1 * 0.85 * ap(t, ww("plan", 4, "reserva") + 0.4), "lm", esp=0.14)
    # 2) apagado un segundo antes: dos marcas en una regla de tiempo
    a2 = F0("plan", 5)
    o2 = ap(t, a2 - 0.2)
    if o2 > 0:
        lz.r2(1100, 640, 1860, 900, 0.0)
        y = 800
        lz.l2([(1150, y), (1800, y)], o2, 1.4)
        for s in range(130, 146, 2):
            x = 1150 + (s - 130) / 16 * 650
            lz.l2([(x, y - 8), (x, y + 8)], o2 * 0.6, 1.0)
        xv = 1150 + (139 - 130) / 16 * 650
        xn = 1150 + (138 - 130) / 16 * 650
        lz.l2([(xv, y - 40), (xv, y)], o2 * 0.5, 1.4)
        lz.texto("VUELO 15 · T+2:19", xv + 8, y - 54, 22, "SemiBold Condensed", o2 * 0.6, "lm", esp=0.12)
        on = ap(t, ww("plan", 5, "segundo") - 0.1)
        xx = lerp(xv, xn, e_out(pr(t, ww("plan", 5, "segundo") - 0.1, ww("plan", 5, "segundo") + 0.6)))
        lz.l2([(xx, y), (xx, y + 50)], on, 2.2)
        lz.texto("VUELO 16 · T+2:18", xx - 8, y + 72, 30, "Bold Condensed", on, "rm", esp=0.08)
        lz.texto("APAGADO DE MOTORES (MECO)", 1150, 690, 26, "SemiBold Condensed", o2, "lm", esp=0.16)
    lz.texto("2 CAMBIOS", 90, 140, 64, "Bold Condensed", ap(t, ww("plan", 3, "dos") - 0.1), "lm", esp=0.05)
    _hud0(lz, t)
    return lz


def pl_satelites(t):
    """26 → 24: dos casillas se vacían."""
    lz = vacio()
    t0 = F0("plan", 6) - 0.3
    o = ap(t, t0)
    a = ww("plan", 6, "menos")
    for i in range(26):
        col, fil = i % 13, i // 13
        x, y = 360 + col * 92, 430 + fil * 150
        sale = i >= 24
        k = e_out(pr(t, a - 0.1 + (i - 24) * 0.25, a + 0.6 + (i - 24) * 0.25)) if sale else 0.0
        oi = o * ap(t, t0 + i * 0.03) * (1 - 0.8 * k)
        dy = -90 * k
        q = [(x - 34, y - 52 + dy), (x + 34, y - 52 + dy), (x + 34, y + 52 + dy), (x - 34, y + 52 + dy)]
        lz.l2(q, oi, 1.4, cerrada=True)
        if not sale:
            lz.l2([(x - 34, y), (x + 34, y)], oi * 0.4, 1.0)
        else:
            lz.l2([(x - 20, y - 20 + dy), (x + 20, y + 20 + dy)], o * k, 1.6)
            lz.l2([(x - 20, y + 20 + dy), (x + 20, y - 20 + dy)], o * k, 1.6)
    n = 26 - int(round(2 * e_out(pr(t, a, a + 1.0))))
    lz.texto(f"{n}", W / 2, 230, 130, "Bold Condensed", o, "mm", esp=0.04)
    lz.texto("SATÉLITES EN LA BODEGA", W / 2, 320, 30, "SemiBold Condensed", o, "mm", esp=0.16)
    lz.texto("MENOS PESO · MÁS COMBUSTIBLE DE SOBRA", W / 2, 820, 28, "SemiBold Condensed", o * ap(t, a + 1.0) * 0.9, "mm", esp=0.14)
    _hud0(lz, t)
    return lz


def pl_reloj(t):
    """Animación nueva 2: RELOJ DE 22 HORAS: la aguja barre del propulsor (T+6:29) a la nave (T+22:32)."""
    t0 = F0("plan", 7) - 0.3
    t_sh = ww("plan", 7, "propulsor")
    t_nv = ww("plan", 7, "nave")
    t_fin = T1("plan")
    k_sh = e_out(pr(t, t_sh - 0.4, t_sh + 1.4))
    k_sh = k_sh if t < t_nv else 1.0 + smooth(pr(t, t_nv, t_nv + 0.8)) * 0.6
    horas = lerp(0.11, 22.54, e_inout(pr(t, t_nv - 0.2, F0("plan", 8) + 0.6)))
    horas = horas if t >= t_nv - 0.2 else 0.11 * smooth(pr(t, t_sh, t_sh + 1.0))
    k_nv = e_out(pr(t, ww("plan", 8, "dos") - 1.4, ww("plan", 8, "dos") + 0.4))
    az = lerp(25, 55, pr(t, t0, t_fin))
    rot = [(0.11, "PROPULSOR", "T+6:29", ap(t, t_sh)), (22.54, "NAVE", "T+22:32", ap(t, t_nv + 0.6))]
    lz = NV.reloj22(t, horas, k_sh, k_nv, az=az, el=lerp(26, 18, pr(t, t0, t_fin)), dist=lerp(400, 360, pr(t, t0, t_fin)),
                    op_global=ap(t, t0), rotulos=rot)
    lz.texto("UNA TORRE · DOS CAPTURAS", 70, 70, 40, "Bold Condensed", ap(t, t0 + 0.2), "lm", esp=0.06)
    lz.texto("CASI 22 HORAS Y MEDIA ENTRE UNA Y OTRA", 72, 112, 20, "SemiBold Condensed", ap(t, t_nv + 0.4) * 0.85, "lm", esp=0.18)
    return lz


# ================================================================== HISTORIAL (animación nueva 1: MARCADOR DE CAPTURAS)
FILAS = [("VUELO 5", "B12", "si"), ("VUELO 6", "B13", "mar"), ("VUELO 7", "B14", "si"), ("VUELO 8", "B15", "si"),
         ("VUELOS 9-14", "SIN INTENTO", "no"), ("VUELO 15", "B22 · V3", "mar"), ("VUELO 16", "B23 · V3", "pend")]


def h_marcador(t):
    """Fila de torres: la cámara corre por la fila según la voz; cada torre se «cuenta» cuando la voz la nombra."""
    # foco (índice de torre) y revelado por frase
    marcas = [(T0("historial"), -0.9), (F0("historial", 1), 0.0), (F0("historial", 2), 1.0), (F0("historial", 3), 2.5),
              (F0("historial", 5), 4.0), (F0("historial", 7), 5.0), (F0("historial", 8), 5.6), (T1("historial"), 6.0)]
    ta = [a for a, b in marcas]
    fb = [b for a, b in marcas]
    foco = float(np.interp(t, ta, fb))
    rev = [ap(t, ww("historial", 1, "cinco"), 1.2), ap(t, ww("historial", 2, "seis"), 1.2), ap(t, ww("historial", 3, "siete"), 1.2),
           ap(t, ww("historial", 3, "ocho"), 1.2), ap(t, F0("historial", 5), 1.2), ap(t, ww("historial", 7, "veintidos"), 1.2),
           ap(t, F0("historial", 7) + 0.2, 1.2) * 0.0 + ap(t, F0("historial", 8) - 2.0, 1.0)]
    lz = NV.marcador(t, FILAS, foco, rev, op_global=ap(t, T0("historial")),
                     titulo=("CAPTURAS DEL PROPULSOR", "UNA TORRE POR VUELO"))
    # reúso: los dos atrapados que volvieron a volar
    orr = vent(t, F0("historial", 4), F0("historial", 5) + 0.3)
    if orr > 0:
        lz.texto("B14 Y B15 VOLVIERON A VOLAR", W / 2, 960, 44, "Bold Condensed", orr, "mm", esp=0.06, fondo=True)
        lz.texto("VUELO 9 · VUELO 11", W / 2, 1006, 22, "SemiBold Condensed", orr * 0.85, "mm", esp=0.2, fondo=True)
    return lz


def h_naves(t):
    """Marcador de NAVES: solo una atrapada (S42)."""
    t0 = F0("historial", 8) - 0.3
    filas = [("VUELOS 1-14", "NINGUNA", "no"), ("VUELO 15", "S42", "si"), ("VUELO 16", "S43", "pend")]
    lz = NV.marcador(t, filas, lerp(0.2, 1.2, e_inout(pr(t, t0, T1("historial")))),
                     [1.0, ap(t, ww("historial", 8, "cuarenta"), 1.0), ap(t, ww("historial", 8, "cuarenta") + 0.8, 1.0)],
                     op_global=ap(t, t0), quien="nave", titulo=("CAPTURAS DE LA NAVE", "UNA TORRE POR VUELO"))
    return lz


# ================================================================== IMPORTA (animación nueva 3: LO QUE SE TIRA)
def _cam_fila(t, t0, t1, x0, x1, dist0=430, dist1=430):
    k = e_inout(pr(t, t0, t1))
    x = lerp(x0, x1, k)
    d = lerp(dist0, dist1, k)
    return Cam((x - 10, -d, 120), (x, 0, 58), fov=40, cerca=0.5)


_FILA_X = {"sat": -195.0, "stl": -70.0, "f9": 45.0, "ss": 170.0}


def _fila_cam(t):
    """Cámara de la fila: todos → cada cohete por turno (a la IZQUIERDA del cuadro, la foto va a la derecha) → todos."""
    a0 = T0("importa")
    a1, a2, a3, a4, a5 = (F0("importa", i) for i in (1, 2, 3, 4, 5))
    # (t, x del foco, distancia, altura del foco, x de pantalla del foco)
    pts = [(a0, -12, 560, 55, 0.5), (a1 - 0.3, -12, 560, 55, 0.5), (a1 + 0.9, -195, 250, 52, 0.34), (a2 - 0.2, -195, 235, 52, 0.34),
           (a2 + 0.9, -70, 175, 34, 0.34), (a3 - 0.2, -70, 165, 34, 0.34), (a3 + 0.9, 45, 165, 38, 0.66), (a4 - 0.2, 45, 155, 38, 0.66),
           (a4 + 0.9, 170, 250, 60, 0.5), (a5 - 0.6, 170, 235, 60, 0.5), (a5, -12, 560, 55, 0.5)]
    ta = [p[0] for p in pts]
    x, d, z, cx = (float(np.interp(t, ta, [p[i] for p in pts])) for i in (1, 2, 3, 4))
    return Cam((x - 0.18 * d, -d, z + 0.16 * d), (x, 0, z), fov=40, cerca=0.5, centro=(W * cx, H * 0.5))


def i_fila(t):
    """Animación nueva 3: LO QUE SE TIRA. Cuatro cohetes en fila a escala; lo desechable se apaga y baja un poco."""
    a0 = T0("importa")
    cam = _fila_cam(t)

    def k(a):
        return smooth(pr(t, a, a + 1.4))
    ks = k(ww("importa", 1, "entero"))
    kt = k(ww("importa", 2, "tanque"))
    kf = k(ww("importa", 3, "segunda") + 0.3)
    est = dict(sat=((1 - 0.88 * ks,) * 4, (0.15 * ks,) * 4), stl=((1.0, 1 - 0.88 * kt, 1.0), (0.0, 0.15 * kt, 0.0)),
               f9=(1.0, 1 - 0.88 * kf), ss=(1.0, 1.0))
    lz, bases = NV.se_tira(t, cam, est, op_global=ap(t, a0))
    datos = [("sat", "SATURNO V", "SE TIRA TODO", ww("importa", 1, "entero")),
             ("stl", "TRANSBORDADOR", "SE TIRA EL TANQUE", ww("importa", 2, "tanque")),
             ("f9", "FALCON 9", "SE TIRA LA 2.ª ETAPA", ww("importa", 3, "segunda")),
             ("ss", "STARSHIP", "VUELVEN LAS DOS PARTES", ww("importa", 4, "nada"))]
    fx = float(np.interp(t, *_FOCO_T(a0)))
    todos = abs(fx - (-12.0)) < 25
    for key, nom, veredicto, a in datos:
        x, y = cam.px(bases[key])
        if not (np.isfinite(x) and 60 < x < W - 60):
            continue
        es = abs(_FILA_X[key] - fx) < 40
        if not (todos or es):
            continue
        lz.texto(nom, x, y + 40, 34 if es else 26, "Bold Condensed", ap(t, a0 + 0.3), "mm", esp=0.06, fondo=True)
        if es or (todos and t > a):
            lz.texto(veredicto, x, y + 80 if es else y + 72, 24 if es else 18, "SemiBold Condensed", ap(t, a + 0.6), "mm",
                     esp=0.16, fondo=True)
    return lz


def _FOCO_T(a0):
    a = [F0("importa", i) for i in (1, 2, 3, 4, 5)]
    ts = [a0, a[0] - 0.3, a[0] + 0.9, a[1] - 0.2, a[1] + 0.9, a[2] - 0.2, a[2] + 0.9, a[3] - 0.2, a[3] + 0.9, a[4] - 0.6, a[4]]
    xs = [-12, -12, -195, -195, -70, -70, 45, 45, 170, 170, -12]
    return ts, xs


def i_luna(t):
    """La nave de pie en el polo sur de la Luna (versión para astronautas de la NASA). Escala de la nave EXAGERADA (símbolo)."""
    t0 = F0("importa", 6) - 0.3
    k = e_inout(pr(t, t0, T1("importa") + 0.5))
    R = 1737.0
    pole = np.array([0.0, 0.0, 1.0])
    p_sup = pole * R
    az = math.radians(lerp(-30, 10, k))
    lado = np.array([math.sin(az), -math.cos(az), 0.0])
    dist = lerp(2300, 1500, k)
    cam = Cam(p_sup + lado * dist + pole * dist * 0.10, p_sup + pole * dist * 0.10, pole, 40, cerca=1.0,
              centro=(W * 0.62, H * 0.56))
    lz = L3(cam)
    globo(lz, np.zeros(3), R, op=ap(t, t0), paso=10, costas=False, op_rej=0.18)
    for i in range(14):                                     # cráteres sueltos cerca del polo
        a = rnd(i) * 2 * math.pi
        r0 = 60 + rnd(i, 1) * 520
        c = nrm(pole * R + np.array([math.cos(a), math.sin(a), 0.0]) * r0) * R
        lz.linea(np.array(circulo3d(c, nrm(c), 20 + rnd(i, 2) * 45, n=28)), 0.35 * ap(t, t0 + 0.3), 0.9)
    perp = np.cross(pole, lado)
    globo(lz, p_sup + pole * dist * 0.1 - lado * 384000.0 + pole * 95000.0 + perp * 120000.0, 6371.0, op=0.8 * ap(t, t0 + 0.6),
          paso=30, op_rej=0.25)
    S.nave(lz, p_sup, pole, 6.0, op=ap(t, t0 + 0.4), ref=lado, w=1.3)
    o = ap(t, ww("importa", 6, "luna") - 0.2)
    lz.texto("ARTEMIS · NASA", 90, 120, 26, "SemiBold Condensed", o * 0.85, "lm", esp=0.24)
    lz.texto("STARSHIP PARA LA LUNA", 90, 170, 58, "Bold Condensed", o, "lm", esp=0.05)
    lz.texto("NAVE A ESCALA EXAGERADA", 92, 222, 18, "SemiBold Condensed", o * 0.6, "lm", esp=0.2)
    return lz


# ================================================================== lista de planos de este módulo
def PLANOS():
    p = []
    # presenta
    p += [(T0("presenta"), p_mapa),
          (F0("presenta", 1) - 0.3, rp("b23", 216.0, F0("presenta", 1) - 0.3, "PLATAFORMA 2 · STARBASE", "EL PROPULSOR B23, DICIEMBRE",
                                       vel=0.8, tfin=239.0, zoom=1.32)),
          (F0("presenta", 2) - 0.3, p_pila),
          (F0("presenta", 3) + 0.9, rp("s43", 200.5, F0("presenta", 3) + 0.9, "NAVE S43", "ENCENDIDO DE SUS 6 MOTORES, 5 DIC",
                                       vel=0.9, tfin=219.0, zoom=1.35, cy=0.46)),
          (F0("presenta", 4) - 0.3, p_altura), (F0("presenta", 5) - 0.3, p_carga), (F0("presenta", 6) - 0.3, p_doble)]
    # plan
    p += [(T0("plan"), rp("dp", 166.0, T0("plan"), "VUELO 15 · 13 NOV", "HACE CINCO SEMANAS", vel=0.9, tfin=190.0, zoom=1.12)),
          (F0("plan", 1) - 0.3, rp("dp", 1462.0, F0("plan", 1) - 0.3, "LA NAVE 42, ATRAPADA", "14 NOV · PRIMERA VEZ EN LA HISTORIA",
                                   vel=0.9, tfin=1560.0, zoom=1.12)),
          (F0("plan", 2) - 0.3, rp("b22", 258.0, F0("plan", 2) - 0.3, "EL PROPULSOR B22", "ABORTÓ Y CAYÓ AL GOLFO", vel=0.5,
                                   tfin=269.5, zoom=1.3, cy=0.4)),
          (F0("plan", 3) - 0.3, pl_dos_cambios), (F0("plan", 6) - 0.3, pl_satelites), (F0("plan", 7) - 0.3, pl_reloj)]
    # historial: marcador intercalado con las capturas reales de cada vuelo
    p += [(T0("historial"), h_marcador),
          (ww("historial", 1, "cinco") + 0.9, rp("f5a", 44.0, ww("historial", 1, "cinco") + 0.9, "VUELO 5 · B12", "13 OCT 2024",
                                                vel=0.9, tfin=63.0, zoom=1.35, cy=0.38)),
          (F0("historial", 2) - 0.3, rp("f6", 36.0, F0("historial", 2) - 0.3, "VUELO 6 · B13", "LA TORRE CANCELÓ · AL MAR",
                                       vel=0.9, tfin=43.0, zoom=1.15)),
          (F0("historial", 3) - 0.3, rp("f7", 122.0, F0("historial", 3) - 0.3, "VUELO 7 · B14", "ATRAPADO", vel=0.9, tfin=139.0,
                                       zoom=1.12)),
          (ww("historial", 3, "ocho") + 0.4, rp("f8", 48.0, ww("historial", 3, "ocho") + 0.4, "VUELO 8 · B15", "ATRAPADO", vel=0.9,
                                               tfin=84.0, zoom=1.35, cy=0.4)),
          (F0("historial", 4) - 0.3, h_marcador),
          (F0("historial", 7) + 0.8, rp("dp", 318.0, F0("historial", 7) + 0.8, "VUELO 15 · B22", "EL PRIMER V3 EN INTENTARLO",
                                       vel=0.7, tfin=323.0, zoom=1.12)),
          (F0("historial", 8) - 0.3, h_naves)]
    # importa
    p += [(T0("importa"), i_fila),
          (F0("importa", 1) + 0.2, con_foto(i_fila, nombre="saturno", cx=1480, cy=470, ancho=520, t0=F0("importa", 1) + 0.2,
                                           t1=F0("importa", 2) - 0.4, rotulo="SATURNO V · APOLO 11", sub="1969", estilo=1)),
          (F0("importa", 2) + 0.2, con_foto(i_fila, nombre="transbordador", cx=1480, cy=470, ancho=520, t0=F0("importa", 2) + 0.2,
                                           t1=F0("importa", 3) - 0.4, rotulo="TRANSBORDADOR", sub="1981-2011", estilo=0)),
          (F0("importa", 3) + 0.2, con_foto(i_fila, nombre="falcon_aterriza", cx=470, cy=470, ancho=520, t0=F0("importa", 3) + 0.2,
                                           t1=F0("importa", 4) - 0.4, rotulo="FALCON 9", sub="1.ª ETAPA REUTILIZABLE", estilo=2)),
          (F0("importa", 5) - 0.3, rp("dp", 1600.0, F0("importa", 5) - 0.3, "EL SANTO GRIAL", "UN COHETE QUE SE REUTILIZA ENTERO",
                                     vel=0.8, tfin=1690.0, zoom=1.12)),
          (F0("importa", 6) - 0.3, i_luna)]
    # futuro
    p += [(T0("futuro"), rp("b23", 0.5, T0("futuro"), "PROPULSOR B24", "YA EN FLORIDA", vel=0.8, tfin=6.8, zoom=1.32)),
          (F0("futuro", 2) - 0.3, rp("b23", 7.0, F0("futuro", 2) - 0.3, "KENNEDY, FLORIDA", "DESPEGARÁ DE LA 39A", vel=0.29,
                                     tfin=9.6, zoom=1.32))]
    return p


def sfx():
    v = []
    try:
        v += [(ww("presenta", 2, "treinta"), "hud", -8, 0.0, None), (F0("presenta", 6) + 0.6, "brazos", -6, 0.0, None),
              (ww("plan", 5, "segundo"), "tic", -6, 0.0, None), (ww("plan", 7, "propulsor") + 0.6, "toque", -8, 0.0, None),
              (ww("plan", 8, "dos"), "toque", -6, 0.0, None)]
        for pal, n in (("cinco", 1), ("seis", 2), ("siete", 3), ("ocho", 3)):
            v.append((ww("historial", n, pal), "hud", -8, 0.0, None))
        v += [(ww("importa", 1, "entero"), "whoosh", -8, 0.0, None), (ww("importa", 2, "tanque"), "whoosh", -8, 0.0, None),
              (ww("importa", 3, "segunda"), "whoosh", -8, 0.0, None), (T0("presenta") + 0.2, "pulso", -6, 0.0, None)]
    except KeyError:
        pass
    return v
