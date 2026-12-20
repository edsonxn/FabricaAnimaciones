# -*- coding: utf-8 -*-
"""Animaciones NUEVAS del vuelo 16 (§R48), mundo LOCAL en metros (z arriba):
  1. MARCADOR DE CAPTURAS: fila de torres en 3D, una por vuelo; en cada una el propulsor atrapado (✓), al mar (✗) o sin intento (—).
  2. RELOJ DE 22 HORAS: una sola torre, un dial de 24 h tendido en el suelo; la aguja barre de la captura del propulsor a la de la nave.
  3. LO QUE SE TIRA: Saturno V, transbordador, Falcon 9 y Starship en fila; lo desechable se apaga y cae, lo que vuelve se marca.
Funciones puras: reciben `t` local (s) y devuelven un L3 listo para `final(t)`."""
import math

import numpy as np

import linea3d_cohetes as F9
import linea3d_starship as S
from linea3d import (L3, Cam, ancho_texto, circulo3d, clamp, cuerpo_revolucion, e_inout, e_out, lerp, nrm, pr, rejilla_suelo,
                     smooth)
from motor import H, W

X, Y, Z = np.array([1.0, 0, 0]), np.array([0, 1.0, 0]), np.array([0, 0, 1.0])


def _ola(lz, c, ancho, t, op, fase=0.0):
    """Agua esquemática: tres líneas onduladas en el suelo delante de una torre."""
    for k in range(3):
        xs = np.linspace(-ancho / 2, ancho / 2, 60)
        ys = np.full_like(xs, 14.0 + k * 9.0)
        zs = 0.8 * np.sin(xs * 0.35 + t * 2.2 + k + fase)
        P = np.asarray(c) + np.stack([xs, ys, zs], 1)
        lz.linea(P, op * (0.55 - 0.12 * k), 1.0)


# ------------------------------------------------------------------ 1. MARCADOR DE CAPTURAS
PASO_M = 150.0          # separación entre torres (m)


def marcador(t, filas, foco, revela, op_global=1.0, quien="sh", titulo=None):
    """filas = [(rotulo_vuelo, rotulo_pieza, resultado), …] con resultado 'si' | 'mar' | 'no' | 'pend'.
    `foco` = índice (float) de la torre que mira la cámara; `revela[i]` = 0..1 cuánto se ha contado la fila i."""
    lz = L3(Cam((0, -10, 0), (0, 0, 0)))
    n = len(filas)
    fx = foco * PASO_M
    cam = Cam((fx - 70.0, -560.0, 135.0), (fx + 25.0, 0.0, 78.0), fov=36.0, cerca=0.5)
    lz = L3(cam)
    rejilla_suelo(lz, np.array([fx, 60.0, 0.0]), X, Y, 900.0, 45.0, op=0.12 * op_global)
    for i, (rv, rp, res) in enumerate(filas):
        r = revela[i] if i < len(revela) else 0.0
        bx = i * PASO_M
        dist = abs(i - foco)
        op = op_global * clamp(1.15 - dist * 0.22, 0.25, 1.0)
        base = np.array([bx, 0.0, 0.0])
        ab = 0.0 if res == "si" else 0.75
        ab = lerp(0.75, ab, smooth(clamp(r * 1.6 - 0.3)))
        tc = dict(alto=146.0, z_brazos=66.0 if quien == "sh" else 70.0, apertura=ab, op=0.55 * op, w=0.9)
        S.torre_captura(lz, base, Z, X, 1.0, brazos="lejano" if res == "si" else "ambos", **tc)
        pc = base + X * (11.0 / 2 + 13.5)                     # eje del cohete entre los brazos
        if res == "si":
            kz = e_out(clamp(r * 1.6))
            dz = lerp(90.0, 0.0, kz)
            if quien == "sh":
                S.super_heavy(lz, pc + Z * (66.0 - S.Z_PERNOS_SH + dz), Z, 1.0, op=op * clamp(r * 3), ref=X, motores=False,
                              w=1.0)
            else:
                S.nave(lz, pc + Z * (70.0 - S.Z_PERNOS_NAVE + dz), Z, 1.0, op=op * clamp(r * 3), ref=X, rot=math.pi / 2,
                       flaps=0.15, w=1.0)
            S.torre_captura(lz, base, Z, X, 1.0, torre=False, brazos="cercano", **tc)
        elif res == "mar":
            _ola(lz, pc + X * 60, 140.0, t, op * clamp(r * 2), fase=i)
            k = smooth(clamp(r * 1.4))
            p_mar = pc + X * 60 + Y * 20 + Z * lerp(120.0, 4.0, k)
            if k < 0.98:
                if quien == "sh":
                    S.super_heavy(lz, p_mar, Z, 0.55, op=op * (1 - k) * clamp(r * 4), ref=X, motores=False, w=0.8)
                else:
                    S.nave(lz, p_mar, Z, 0.55, op=op * (1 - k) * clamp(r * 4), ref=X, w=0.8)
        elif res == "pend":
            tt = (t * 1.6 + i) % 2.0
            lz.linea(np.array(circulo3d(pc + Z * 80, Z, 12 + 6 * tt, n=48)), op * clamp(r * 3) * (1 - tt / 2) * 0.8, 1.2)
        # rótulos y sello
        px, py = cam.px(base + X * 12 + Z * (-4.0))
        if np.isfinite(px):
            lz.texto(rv, px, py + 40, 44, "Bold Condensed", op, "mm", esp=0.05, fondo=True)
            lz.texto(rp, px, py + 80, 26, "SemiBold Condensed", op * 0.9, "mm", esp=0.16, fondo=True)
            sx, sy = cam.px(pc + Z * 182.0)
            ko = smooth(clamp(r * 2.2 - 1.1))
            if ko > 0.01:
                if res == "si":
                    lz.l2([(sx - 22, sy), (sx - 6, sy + 16), (sx + 24, sy - 20)], op * ko, 3.0)
                elif res == "mar":
                    for s in (1, -1):
                        lz.l2([(sx - 18, sy - 18 * s), (sx + 18, sy + 18 * s)], op * ko, 3.0)
                elif res == "no":
                    lz.l2([(sx - 20, sy), (sx + 20, sy)], op * ko * 0.8, 3.0)
                else:
                    lz.texto("?", sx, sy, 48, "Bold Condensed", op * ko, "mm")
                tag = {"si": "ATRAPADO" if quien == "sh" else "ATRAPADA", "mar": "AL MAR", "no": "SIN INTENTO",
                       "pend": "HOY"}[res]
                lz.texto(tag, sx, sy - 42, 20, "SemiBold Condensed", op * ko * 0.9, "mm", esp=0.2, fondo=True)
    if titulo:
        lz.texto(titulo[0], 64, 70, 40, "Bold Condensed", op_global, "lm", esp=0.06)
        if len(titulo) > 1:
            lz.texto(titulo[1], 66, 112, 20, "SemiBold Condensed", op_global * 0.85, "lm", esp=0.18)
    return lz


# ------------------------------------------------------------------ 2. RELOJ DE 22 HORAS
def reloj22(t, horas, k_sh, k_nave, az=35.0, el=24.0, dist=330.0, op_global=1.0, rotulos=None):
    """`horas` = posición de la aguja (0..24). k_sh 0..1 = el propulsor baja a los brazos (y luego se va a un lado si > 1);
    k_nave 0..1 = la nave baja a los brazos."""
    a, b = math.radians(az), math.radians(el)
    c0 = np.array([20.0, 0.0, 55.0])
    cam = Cam(c0 + np.array([math.sin(a) * math.cos(b), -math.cos(a) * math.cos(b), math.sin(b)]) * dist, c0, fov=40.0,
              cerca=0.5)
    lz = L3(cam)
    pc = np.array([11.0 / 2 + 13.5, 0.0, 0.0])
    Rr = 95.0
    # dial de 24 h tendido en el suelo, centrado en el cohete
    lz.linea(np.array(circulo3d(pc, Z, Rr, n=160)), 0.6 * op_global, 1.3)
    lz.linea(np.array(circulo3d(pc, Z, Rr - 10, n=160)), 0.25 * op_global, 0.8)
    for hh in range(24):
        ang = math.pi / 2 - 2 * math.pi * hh / 24
        d = np.array([math.cos(ang), math.sin(ang), 0.0])
        largo = 14 if hh % 6 == 0 else 7
        lz.linea(np.array([pc + d * Rr, pc + d * (Rr - largo)]), 0.7 * op_global, 1.2 if hh % 6 == 0 else 0.8)
        if hh % 6 == 0:
            x, y = cam.px(pc + d * (Rr + 16))
            lz.texto(f"{hh} H", x, y, 22, "SemiBold Condensed", 0.75 * op_global, "mm", esp=0.12)
    # arco barrido y aguja
    ang_h = math.pi / 2 - 2 * math.pi * horas / 24
    if horas > 0.01:
        arco = [pc + np.array([math.cos(math.pi / 2 - 2 * math.pi * hh / 24), math.sin(math.pi / 2 - 2 * math.pi * hh / 24),
                               0.0]) * (Rr - 5) for hh in np.linspace(0, horas, max(3, int(horas * 8)))]
        lz.linea(np.array(arco), 0.95 * op_global, 3.0)
    d = np.array([math.cos(ang_h), math.sin(ang_h), 0.0])
    lz.linea(np.array([pc, pc + d * (Rr - 6)]), op_global, 2.0)
    # torre y piezas
    ab = 0.75
    if 0.0 < k_sh <= 1.0:
        ab = lerp(0.75, 0.0, smooth(pr(k_sh, 0.75, 1.0)))
    if 0.0 < k_nave <= 1.0:
        ab = lerp(0.75, 0.0, smooth(pr(k_nave, 0.75, 1.0)))
    tc = dict(alto=146.0, z_brazos=66.0 if k_nave <= 0 else 100.0, apertura=ab, op=0.7 * op_global, w=1.0)
    S.torre_captura(lz, np.zeros(3), Z, X, 1.0, brazos="lejano", **tc)
    if k_sh > 0:
        if k_sh <= 1.0:
            dz = lerp(140.0, 0.0, e_out(pr(k_sh, 0.0, 1.0)))
            S.super_heavy(lz, pc + Z * (66.0 - S.Z_PERNOS_SH + dz), Z, 1.0, op=op_global, ref=X, motores=False, w=1.1)
        else:
            # propulsor ya depositado: queda de pie a un lado, sobre su soporte
            S.super_heavy(lz, pc + Y * 70 + X * 30, Z, 1.0, op=0.45 * op_global * clamp(2.0 - k_sh), ref=X, motores=False,
                          w=0.9)
    if k_nave > 0:
        dz = lerp(150.0, 0.0, e_out(pr(k_nave, 0.0, 1.0)))
        S.nave(lz, pc + Z * (100.0 - S.Z_PERNOS_NAVE + dz), Z, 1.0, op=op_global, ref=X, rot=math.pi / 2, flaps=0.15,
               w=1.1)
    S.torre_captura(lz, np.zeros(3), Z, X, 1.0, torre=False, brazos="cercano", **tc)
    if rotulos:
        for (hh, txt, sub, o) in rotulos:
            if o <= 0.01:
                continue
            ang = math.pi / 2 - 2 * math.pi * hh / 24
            p = pc + np.array([math.cos(ang), math.sin(ang), 0.0]) * (Rr + 4)
            x, y = cam.px(p)
            lz.c2(x, y, 7, o * op_global, w=1.6, lleno=True)
            lz.l2([(x, y), (x, y - 70)], o * op_global * 0.6, 1.0)
            lz.texto(txt, x, y - 96, 30, "Bold Condensed", o * op_global, "mm", esp=0.05, fondo=True)
            if sub:
                lz.texto(sub, x, y - 76, 18, "SemiBold Condensed", o * op_global * 0.85, "mm", esp=0.16, fondo=True)
    return lz


# ------------------------------------------------------------------ 3. LO QUE SE TIRA
def _saturno(lz, base, esc, op, partes=(1, 1, 1, 1), caida=(0, 0, 0, 0)):
    """Saturno V esquemático (m): S-IC 0-42 · S-II 42-67 · S-IVB 67-85 · Apolo + torre de escape 85-111. Diámetro 10 m."""
    tramos = [((0, 5.05), (42, 5.05)), ((42, 5.05), (67, 5.05)), ((67, 3.3), (85, 3.3)), ((85, 3.3), (111, 0.3))]
    for k, ((z0, r0), (z1, r1)) in enumerate(tramos):
        if partes[k] <= 0.01:
            continue
        dz = -caida[k] * 60.0
        b = base + Z * (z0 + dz) * esc
        if k == 3:
            perfil = [(0, 3.3), (8, 3.3), (12, 1.9), (13, 0.6), (26, 0.3)]
        elif k == 2:
            perfil = [(-6, 5.05), (0, 3.3), (z1 - z0, 3.3)]
        else:
            perfil = [(0, r0), (z1 - z0, r1)]
        cuerpo_revolucion(lz, b, Z, perfil, op=op * partes[k], w=1.1, gen=8)
    if partes[0] > 0.01:
        for i in range(4):
            a = math.pi / 4 + i * math.pi / 2
            p = base + (X * math.cos(a) + Y * math.sin(a)) * 5.4 * esc + Z * (-caida[0] * 60.0) * esc
            lz.linea(np.array([p, p + (X * math.cos(a) + Y * math.sin(a)) * 3 * esc, p + Z * 10 * esc]), op * partes[0], 1.0,
                     cerrada=True)


def _transbordador_3d(lz, base, esc, op, partes=(1, 1, 1), caida=(0, 0, 0)):
    """Tanque externo (0-47 m, Ø 8,4) + 2 cohetes sólidos (45 m, Ø 3,7) + orbitador (37 m) de canto. partes: (srb, tanque, orbitador)."""
    if partes[1] > 0.01:
        b = base + Z * (-caida[1] * 60.0 + 2.0) * esc
        cuerpo_revolucion(lz, b, Z, [(0, 4.2), (36, 4.2), (44, 2.4), (47, 0.4)], op=op * partes[1], w=1.1, gen=8)
    if partes[0] > 0.01:
        for s in (1, -1):
            b = base + Y * s * 6.3 * esc + Z * (-caida[0] * 60.0) * esc
            cuerpo_revolucion(lz, b, Z, [(0, 2.3), (3, 1.85), (40, 1.85), (45, 0.3)], op=op * partes[0], w=1.0, gen=6)
    if partes[2] > 0.01:
        o = base + X * (-6.2) * esc + Z * 4.0 * esc
        pts = [(0, 0), (0, 5), (4, 6), (24, 6), (30, 3.5), (37, 0.0), (37, -1), (0, -1)]
        lz.linea(np.array([o + (Z * zz + X * (-xx)) * esc for zz, xx in pts]), op * partes[2], 1.3, cerrada=True)
        ala = [(1, 0), (14, 0), (24, 0), (6, 12), (1, 12)]
        lz.linea(np.array([o + (Z * zz + Y * yy - X * 1.0) * esc for zz, yy in ala]), op * partes[2] * 0.8, 1.1, cerrada=True)
        lz.linea(np.array([o + (Z * zz + Y * -yy - X * 1.0) * esc for zz, yy in ala]), op * partes[2] * 0.8, 1.1, cerrada=True)
        lz.linea(np.array([o + (Z * 0 - X * 5) * esc, o + (Z * -0.0 - X * 13) * esc, o + (Z * 6 - X * 8) * esc]),
                 op * partes[2], 1.1)


def se_tira(t, cam, estados, op_global=1.0):
    """estados = dict(sat=(partes, caida), stl=(partes, caida), f9=(k_e1, k_e2), ss=(k_sh, k_nave)) con 0..1 por pieza.
    Devuelve (lz, posiciones de base de cada cohete) para que el plano ponga sus rótulos."""
    lz = L3(cam)
    rejilla_suelo(lz, np.array([0.0, 0.0, 0.0]), X, Y, 480.0, 30.0, op=0.12 * op_global)
    bases = {"sat": np.array([-195.0, 0, 0]), "stl": np.array([-70.0, 0, 0]), "f9": np.array([45.0, 0, 0]),
             "ss": np.array([170.0, 0, 0])}
    p, c = estados["sat"]
    _saturno(lz, bases["sat"], 1.0, op_global, p, c)
    p, c = estados["stl"]
    _transbordador_3d(lz, bases["stl"], 1.0, op_global, p, c)
    k1, k2 = estados["f9"]
    if k1 > 0.01:
        F9.etapa1(lz, bases["f9"], Z, 1.0, op=op_global * k1, ref=X, patas=0.0, aletas=0.0, w=1.1)
    if k2 > 0.01:
        F9.etapa2(lz, bases["f9"] + Z * F9.Z_S2 * 1.0 + Z * (-(1 - k2) * 0) , Z, 1.0, op=op_global * k2, ref=X, w=1.1)
    a, b = estados["ss"]
    if a > 0.01:
        S.super_heavy(lz, bases["ss"], Z, 1.0, op=op_global * a, ref=X, motores=False, w=1.1)
    if b > 0.01:
        S.nave(lz, bases["ss"] + Z * S.Z_NAVE, Z, 1.0, op=op_global * b, ref=X, w=1.1)
    return lz, bases
