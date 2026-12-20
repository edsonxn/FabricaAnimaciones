# -*- coding: utf-8 -*-
"""Planos de las escenas que la PREVIA (19-dic tarde) suma al tramo pre-vuelo: gancho, minuto, riesgos y cierre.
Todo es el PLAN oficial de SpaceX (datos.md), sin resultado: nada se marca como logrado.
Animaciones nuevas: LA DOBLE CAPTURA (gancho), LA CINTA DEL DÍA (22 h en escala logarítmica), EL ASCENSO DE PERFIL,
LAS TRES REVISIONES (globo), EL MURO DE CONDICIONES (mil casillas), LA NAVE SANA (lista oficial) y LAS VENTANAS (calendario)."""
import math

import numpy as np

from comun import (H, M, SB, W, L3, Cam, R_T, S, AZ, ASC, ap, rnd, chorro, clamp, e_inout, e_out, etiqueta3d, F0, F1, globo,
                   hud_mision, hud_reloj, panel_nave, panel_sh, latlon_xyz, lerp, mapa_sb, nrm, pr, real, rejilla_suelo, smooth,
                   T0, T1, vacio, vent, ww, circulo3d, curva_suave, fmt_t)

E, N, U = SB.E, SB.N, SB.U
X, Y, Z = np.array([1.0, 0, 0]), np.array([0, 1.0, 0]), np.array([0, 0, 1.0])


def rp(clip, s0, ta, rotulo=None, sub=None, vel=1.0, tfin=None, zoom=1.2, cy=0.45, cx=0.5, credito=True, sat=0.75):
    def f(t):
        s = s0 + (t - ta) * vel
        if tfin is not None:
            s = min(s, tfin)
        return real(t, clip, max(s, 0.0), zoom=zoom, cy=cy, cx=cx, rotulo=rotulo, sub=sub, credito=credito, sat=sat)
    return f


def _hud_sim(lz, m, op=1.0, paneles=True):
    """HUD con un reloj de misión SIMULADO (el plan), no el de la retransmisión."""
    hud_mision(lz, op)
    hud_reloj(lz, m, op)
    if paneles:
        panel_sh(lz, 64, 960, m, op)
        panel_nave(lz, W - 64, 960, m, op)
    lz.texto("PLAN OFICIAL · TIEMPOS APROXIMADOS", W - 64, 62, 18, "SemiBold Condensed", op * 0.7, "rm", esp=0.18)


def _tramos(t, anclas):
    ta = np.array([a for a, b in anclas])
    tm = np.array([b for a, b in anclas])
    for i in range(1, len(ta)):
        if ta[i] <= ta[i - 1]:
            ta[i] = ta[i - 1] + 0.05
    return float(np.interp(t, ta, tm))


# ================================================================== GANCHO: LA DOBLE CAPTURA
PC = np.array([11.0 / 2 + 13.5, 0.0, 0.0])          # punto de captura (centro entre los brazos), mundo local en metros


def g_captura(t):
    t0 = T0("gancho")
    t_sh0 = F0("gancho", 0) + 0.6                      # el propulsor empieza a bajar
    t_sh1 = ww("gancho", 1, "despegue") + 0.2          # brazos cerrados sobre el propulsor
    t_x = ww("gancho", 1, "casi") - 0.2                # salto de 22 horas
    t_nv1 = F1("gancho", 1) + 0.3                      # brazos cerrados sobre la nave
    t_fin = T1("gancho")
    k_sh = e_out(pr(t, t_sh0, t_sh1))
    k_x = smooth(pr(t, t_x - 0.3, t_x + 1.2))
    k_nv = e_out(pr(t, t_x + 0.6, t_nv1))
    # reloj simulado: 6:04 -> 6:29 mientras baja el propulsor; luego salto logarítmico a 22:31:51 -> 22:32:09
    if t < t_x:
        m = lerp(364.0, 389.0, k_sh)
    else:
        lm = lerp(math.log(389.0), math.log(81111.0), smooth(pr(t, t_x, t_x + 1.1)))
        m = math.exp(lm) if t < t_x + 1.1 else lerp(81111.0, 81129.0, k_nv)
    # cámara: abajo, mirando hacia los brazos; sube cuando los brazos suben a la nave
    zb = lerp(66.0, 100.0, k_x)
    az = math.radians(lerp(28, 58, pr(t, t0, t_fin)))
    el = math.radians(lerp(14, 20, k_x))
    foco = PC + Z * lerp(80.0, 92.0, k_x)
    dist = lerp(270.0, 245.0, pr(t, t0, t_fin))
    cam = Cam(foco + np.array([math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)]) * dist, foco, Z, 42,
              cerca=0.5, centro=(W * 0.40, H * 0.52))
    lz = L3(cam)
    og = ap(t, t0, 0.5)
    rejilla_suelo(lz, PC, X, Y, 300.0, 20.0, op=0.12 * og)
    ab = 0.75
    if t < t_x:
        ab = lerp(0.75, 0.0, smooth(pr(k_sh, 0.85, 1.0)))
    else:
        ab = lerp(0.0, 0.75, k_x) if k_nv <= 0 else lerp(0.75, 0.0, smooth(pr(k_nv, 0.85, 1.0)))
    tc = dict(alto=146.0, z_brazos=zb, apertura=ab, op=0.75 * og, w=1.1)
    S.torre_captura(lz, np.zeros(3), Z, X, 1.0, brazos="lejano", **tc)     # orden: lejano → vehículo → cercano
    # propulsor: baja con 3 motores encendidos y queda en los brazos; con el salto de horas se desvanece
    o_sh = og * (1 - k_x)
    if o_sh > 0.01:
        dz = lerp(95.0, 0.0, k_sh)
        b = PC + Z * (66.0 - S.Z_PERNOS_SH + dz)
        S.super_heavy(lz, b, Z, 1.0, op=o_sh, ref=X, motores=True, w=1.2)
        fuego = 1.0 - smooth(pr(k_sh, 0.92, 1.0))
        if fuego > 0.02:
            chorro(lz, b, -Z, 34 * fuego, 5.0, t, n=60, op=o_sh * fuego, semilla=3)
    # nave: baja ya de pie, con 3 -> 2 -> 1 motores
    if k_nv > 0:
        dz = lerp(80.0, 0.0, k_nv)
        b = PC + Z * (100.0 - S.Z_PERNOS_NAVE + dz)
        S.nave(lz, b, Z, 1.0, op=og, ref=X, rot=math.pi / 2, flaps=0.15, w=1.2)
        fuego = 1.0 - smooth(pr(k_nv, 0.92, 1.0))
        if fuego > 0.02:
            chorro(lz, b, -Z, 22 * fuego, 3.4, t, n=45, op=og * fuego, semilla=7)
    S.torre_captura(lz, np.zeros(3), Z, X, 1.0, torre=False, brazos="cercano", **tc)
    # rótulos grandes
    o1 = vent(t, ww("gancho", 1, "propulsor") - 0.2, t_x + 0.3)
    lz.texto("1 · PROPULSOR", 1290, 420, 64, "Bold Condensed", o1, "lm", esp=0.05)
    lz.texto("T+ 00:06:29 · OBJETIVO", 1294, 480, 26, "SemiBold Condensed", o1 * 0.9, "lm", esp=0.14)
    o2 = vent(t, ww("gancho", 1, "nave") - 0.2, t_fin + 1.0)
    lz.texto("2 · NAVE", 1290, 420, 64, "Bold Condensed", o2, "lm", esp=0.05)
    lz.texto("T+ 22:32:09 · OBJETIVO", 1294, 480, 26, "SemiBold Condensed", o2 * 0.9, "lm", esp=0.14)
    if t_x - 0.2 < t < t_x + 1.6:
        oo = vent(t, t_x - 0.2, t_x + 1.6, 0.3)
        lz.texto("+ 22 HORAS", W * 0.40, 200, 90, "Bold Condensed", oo, "mm", esp=0.04)
    op_obj = ap(t, F0("gancho", 2) - 0.1)
    lz.texto("PRIMERA RECUPERACIÓN COMPLETA", 90, 140, 50, "Bold Condensed", op_obj, "lm", esp=0.05)
    lz.texto("DE UN COHETE ORBITAL · SI SALE BIEN", 92, 190, 24, "SemiBold Condensed", op_obj * 0.85, "lm", esp=0.16)
    _hud_sim(lz, m, og, paneles=False)
    return lz


# ================================================================== MINUTO 0 / 8: LA CINTA DEL DÍA (escala logarítmica)
POSTES = [(58, "MAX-Q", "T+ 0:58", 1), (138, "MECO", "T+ 2:18", 2), (389, "CAPTURA PROPULSOR", "T+ 6:29", 3),
          (488, "SECO", "T+ 8:08", 1), (2087, "STARLINK", "T+ 34:47", 2), (5256, "REVISIÓN HAWÁI", "T+ 1:27", 1),
          (25373, "REVISIÓN CHILE", "T+ 7:02", 2), (74312, "REVISIÓN HAWÁI", "T+ 20:38", 1),
          (77727, "SALIDA DE ÓRBITA", "T+ 21:35", 2), (79801, "ENTRADA", "T+ 22:10", 1), (81129, "CAPTURA NAVE", "T+ 22:32", 3)]
MARCAS = [(60, "1 MIN"), (600, "10 MIN"), (3600, "1 H"), (36000, "10 H")]


def xc(m):
    return 70.0 * math.log10(1.0 + max(m, 0.0) / 12.0)


def cinta(t, m_cur, x_foco, dist, az, el, op=1.0, focos=None):
    """Una cinta tendida en el suelo con el día entero; cada evento es un poste. `m_cur` = segundo de misión que ya pasó."""
    a, b = math.radians(az), math.radians(el)
    foco = np.array([x_foco, 0.0, 6.0])
    cam = Cam(foco + np.array([math.sin(a) * math.cos(b), -math.cos(a) * math.cos(b), math.sin(b)]) * dist, foco, Z, 40, cerca=0.3)
    lz = L3(cam)
    xf = xc(81129) + 8
    for yy in (-4.0, 4.0):
        lz.linea(np.array([[-6, yy, 0], [xf, yy, 0]]), op * 0.55, 1.1)
    xm = xc(m_cur)
    lz.relleno(np.array([[0, -4, 0], [xm, -4, 0], [xm, 4, 0], [0, 4, 0]]), op * 0.18) if xm > 0.2 else None
    for mm, txt in MARCAS:
        x = xc(mm)
        lz.linea(np.array([[x, -4, 0], [x, -9, 0]]), op * 0.5, 1.0)
        px, py = cam.px(np.array([x, -13, 0]))
        lz.texto(txt, px, py, 18, "SemiBold Condensed", op * 0.6, "mm", esp=0.16)
    for i, (mm, nom, tt, nivel) in enumerate(POSTES):
        x = xc(mm)
        h = 10.0 + 9.0 * nivel
        pasado = m_cur >= mm
        oi = op * (1.0 if pasado else 0.35)
        if focos is not None and i not in focos and pasado:
            oi *= 0.55
        lz.linea(np.array([[x, 0, 0], [x, 0, h]]), oi, 1.6 if pasado else 1.0)
        px, py = cam.px(np.array([x, 0, h]))
        lz.c2(px, py, 6, oi, w=1.3, lleno=pasado)
        lz.texto(nom, px, py - 34, 22, "Bold Condensed", oi, "mm", esp=0.06, fondo=pasado)
        lz.texto(tt, px, py - 14, 16, "SemiBold Condensed", oi * 0.85, "mm", esp=0.14)
    # el «ahora» que recorre la cinta
    p0 = cam.px(np.array([xm, 0, 0]))
    lz.c2(p0[0], p0[1], 9, op, w=2.0)
    lz.c2(p0[0], p0[1], 3.5, op, w=1.0, lleno=True)
    return lz, cam


def m_dia(t):
    """«Así va a ser el día»: el «ahora» recorre las 22 horas y media de una punta a la otra."""
    t0 = F0("minuto", 0) - 0.3
    t1 = F0("minuto", 1) - 0.3
    k = pr(t, t0, t1)
    m_cur = math.exp(lerp(math.log(1.0), math.log(81129.0), e_inout(pr(t, t0 + 0.8, t1 - 0.4))))
    lz, cam = cinta(t, m_cur, lerp(120, 200, k), lerp(330, 300, k), lerp(-18, -8, k), lerp(34, 28, k), op=ap(t, t0, 0.4))
    lz.texto("EL DÍA, MINUTO A MINUTO", 90, 150, 56, "Bold Condensed", ap(t, t0 + 0.2), "lm", esp=0.05)
    lz.texto("ESCALA LOGARÍTMICA: CADA MARCA ES 10 VECES MÁS TIEMPO", 92, 200, 20, "SemiBold Condensed",
             ap(t, t0 + 0.6) * 0.8, "lm", esp=0.16)
    _hud_sim(lz, m_cur, ap(t, t0, 0.4), paneles=False)
    return lz


def m_final(t):
    """Los últimos 18 segundos ampliados: 3 -> 2 -> 1 motores y los brazos."""
    t0 = F0("minuto", 8) - 0.3
    a_dos = ww("minuto", 8, "dos")
    a_uno = ww("minuto", 8, "uno")
    a_cap = ww("minuto", 8, "torre")
    m = _tramos(t, [(t0, 81111.0), (a_dos, 81121.0), (a_uno, 81128.0), (a_cap, 81129.0)])
    lz = vacio()
    o = ap(t, t0, 0.4)
    x0, x1, y = 300, 1620, 560
    lz.texto("LOS ÚLTIMOS 18 SEGUNDOS", x0, 300, 64, "Bold Condensed", o, "lm", esp=0.05)
    lz.texto("DE LA NAVE ANTES DE LOS BRAZOS", x0 + 4, 360, 24, "SemiBold Condensed", o * 0.85, "lm", esp=0.16)
    lz.l2([(x0, y), (x1, y)], o * 0.6, 1.4)

    def bx(mm):
        return lerp(x0, x1, (mm - 81111.0) / 18.0)
    for mm, n, txt in ((81111, 3, "22:31:51"), (81121, 2, "22:32:01"), (81128, 1, "22:32:08"), (81129, 0, "22:32:09")):
        x = bx(mm)
        on = o * (1.0 if m >= mm else 0.35)
        lz.l2([(x, y - 14), (x, y + 14)], on, 1.6)
        lz.texto("T+ " + txt, x, y + (96 if n == 0 else 48), 24, "SemiBold Condensed", on * 0.9, "mm", esp=0.1)
        if n == 0:
            lz.l2([(x, y + 14), (x, y + 78)], on * 0.5, 1.0)
        for j in range(n):
            lz.c2(x - (n - 1) * 17 + j * 34 - (30 if n == 1 else 0), y - 56, 13, on, w=1.6, lleno=m >= mm)
        if n:
            lz.texto(f"{n} MOTOR" + ("ES" if n > 1 else ""), x - (30 if n == 1 else 0), y - 100, 24, "Bold Condensed", on, "mm", esp=0.08)
        else:
            lz.texto("BRAZOS", x + 20, y - 150, 40, "Bold Condensed", on, "lm", esp=0.06)
            lz.l2([(x, y - 14), (x + 14, y - 130)], on * 0.5, 1.0)
    lz.l2([(x0, y), (bx(min(m, 81129.0)), y)], o, 4.0)
    # pulso en la punta (que el plano nunca quede quieto) y, tras la captura, latido de BRAZOS
    xp = bx(min(m, 81129.0))
    for k in range(3):
        f = ((t * 0.9) + k / 3.0) % 1.0
        lz.c2(xp, y, 10 + 46 * f, o * (1.0 - f) * 0.8, w=1.4, lleno=False)
    lz.c2(xp, y, 7, o, w=1.4, lleno=True)
    _hud_sim(lz, m, o, paneles=True)
    return lz


# ================================================================== MINUTO 1-3: EL ASCENSO DE PERFIL (escala exagerada)
BOO_PLAN = curva_suave([(0, 0, 0), (10, 0, 0.2), (20, 0.05, 1.0), (30, 0.3, 2.6), (45, 1.3, 6.5), (58, 3.0, 11), (80, 7, 20),
                        (110, 18, 38), (139, 35, 65), (146, 40, 70), (160, 47, 80), (182, 50, 92), (220, 46, 102),
                        (260, 38, 100), (300, 27, 82), (340, 14, 50), (364, 5, 18), (380, 1.0, 5), (389, 0.0, 0.07),
                        (900, 0.0, 0.07)], paso=0.25, suav=6)


def pa(m):
    s, h = ASC(min(max(m, 0.0), 1590.0))
    return SB.gran_circulo(AZ, s, h)


def pb(m):
    s, h = BOO_PLAN(min(max(m, 0.0), 900.0))
    return SB.gran_circulo(AZ, s, h)


def _dir(f, m):
    return nrm(f(m + 0.6) - f(m - 0.6))


def m_ascenso(t):
    t0 = F0("minuto", 1) - 0.3
    t1 = F1("minuto", 3) + 0.4
    m = _tramos(t, [(t0, 0.0), (ww("minuto", 1, "maxima"), 58.0), (ww("minuto", 2, "apaga"), 138.0),
                    (ww("minuto", 2, "separarse"), 141.0), (F0("minuto", 3) + 0.2, 150.0), (ww("minuto", 3, "regresar"), 182.0),
                    (ww("minuto", 3, "brazos"), 389.0)])
    k = pr(t, t0, t1)
    dh = math.sin(math.radians(AZ)) * E + math.cos(math.radians(AZ)) * N
    lado = nrm(np.cross(U, dh))
    ctr = SB.gran_circulo(AZ, lerp(18, 26, k), lerp(42, 52, k))
    cam = Cam(ctr - lado * lerp(185, 170, k) + U * 18 - dh * 10, ctr, U, 40, cerca=1.0, centro=(W * 0.46, H * 0.5))
    lz = L3(cam)
    o = ap(t, t0, 0.4)
    mapa_sb(lz, 0.8 * o)
    rejilla_suelo(lz, SB.P + dh * 30, dh, lado, 160.0, 10.0, op=0.12 * o)
    # el plan completo, punteado; lo recorrido, sólido
    P = np.array([pa(x) for x in np.linspace(0, 200, 160)])
    lz.linea(P, o * 0.3, 1.0, guion=3)
    B = np.array([pb(x) for x in np.linspace(140, 389, 160)])
    lz.linea(B, o * 0.3, 1.0, guion=3)
    if m > 0.5:
        lz.linea(np.array([pa(x) for x in np.linspace(0, min(m, 200), 120)]), o, 1.8)
    if m > 141:
        lz.linea(np.array([pb(x) for x in np.linspace(140, m, 120)]), o, 1.8)
    ESC = 200.0 * M                                    # cohete 200 veces más grande para que se vea
    if m < 141:
        p, a = pa(m), (_dir(pa, m) if m > 3 else U)
        S.super_heavy(lz, p, a, ESC, 1.0, o, ref=lado, w=1.2)
        S.nave(lz, p + a * S.Z_NAVE * ESC, a, ESC, op=o, ref=lado, rot=math.pi / 2, w=1.2)
        if m > 0:
            chorro(lz, p, -a, 10.0, 1.2, t, n=50, op=o, semilla=1)
    else:
        pn, an = pa(m), _dir(pa, m)
        S.nave(lz, pn, an, ESC, op=o, ref=lado, rot=math.pi / 2, w=1.2)
        chorro(lz, pn, -an, 5.0, 0.7, t, n=40, op=o, semilla=2)
        pbb = pb(m)
        gira = smooth(pr(m, 141, 150))
        ab = nrm(_dir(pa, 139.0) * (1 - gira) - _dir(pb, max(m, 151)) * gira) if m < 389 else U
        if m >= 364:
            ab = U
        S.super_heavy(lz, pbb, ab, ESC, 1.0, o, ref=lado, w=1.2)
        if 145 <= m < 182 or 364 <= m < 389:
            chorro(lz, pbb, -ab, 8.0, 1.0, t, n=40, op=o, semilla=4)
    # etiquetas en su punto de la trayectoria
    etiqueta3d(lz, pa(58), "MAX-Q", "T+ 0:58 · MÁXIMA PRESIÓN DEL AIRE", dx=-260, dy=-80,
               op=o * ap(t, ww("minuto", 1, "maxima") - 0.1), px=26)
    etiqueta3d(lz, pa(139), "SEPARACIÓN EN CALIENTE", "T+ 2:20", dx=120, dy=-110,
               op=o * ap(t, ww("minuto", 2, "separarse") - 0.1), px=26)
    etiqueta3d(lz, SB.P + U * 1.0, "TORRE · STARBASE", "CAPTURA PREVISTA T+ 6:29", dx=-300, dy=-150,
               op=o * ap(t, ww("minuto", 3, "brazos") - 0.4), px=26)
    lz.texto("DEL DESPEGUE A LA TORRE", 90, 160, 52, "Bold Condensed", o, "lm", esp=0.05)
    lz.texto("COHETE 200 VECES MÁS GRANDE · TRAYECTORIA ESQUEMÁTICA", 92, 210, 18, "SemiBold Condensed", o * 0.7, "lm", esp=0.18)
    _hud_sim(lz, m, o)
    return lz


# ================================================================== MINUTO 5: LAS TRES REVISIONES (globo)
REV = [(20.8, -157.5, "1 · HAWÁI", "T+ 1:27", "hawai"), (-27.5, -71.0, "2 · CHILE", "T+ 7:02", "chile"),
       (20.8, -157.5, "3 · HAWÁI OTRA VEZ", "T+ 20:38", "hawai")]


def m_revisiones(t):
    t0 = F0("minuto", 5) - 0.3
    t1 = F1("minuto", 5) + 0.4
    k = pr(t, t0, t1)
    lon_c = lerp(-150.0, -95.0, e_inout(k))
    pos = latlon_xyz(lerp(-5.0, -10.0, k), lon_c, R_T + 15500.0)
    cam = Cam(pos, np.zeros(3), (0, 0, 1.0), 40, cerca=10.0)
    lz = L3(cam)
    o = ap(t, t0, 0.4)
    globo(lz, (0, 0, 0), R_T, op=o, paso=15, op_costa=0.85)
    # órbita inclinada 30,5° (esquemática) y la nave dando vueltas
    inc = math.radians(30.5)
    ang = np.linspace(0, 2 * math.pi, 240)
    raan = math.radians(-100.0)
    P = np.stack([np.cos(ang), np.sin(ang) * math.cos(inc), np.sin(ang) * math.sin(inc)], 1)
    rot = np.array([[math.cos(raan), -math.sin(raan), 0], [math.sin(raan), math.cos(raan), 0], [0, 0, 1]])
    P = P @ rot.T * (R_T + 600.0)
    vis = (P @ nrm(pos)) > R_T * 0.15
    for i in range(len(P) - 1):
        if vis[i] and vis[i + 1]:
            lz.linea(P[i:i + 2], o * 0.8, 1.3)
    fase = (t - t0) * 0.9
    q = np.array([math.cos(fase), math.sin(fase) * math.cos(inc), math.sin(fase) * math.sin(inc)]) @ rot.T * (R_T + 600.0)
    if q @ nrm(pos) > R_T * 0.15:
        px, py = cam.px(q)
        lz.c2(px, py, 7, o, w=1.5, lleno=True)
    vueltas = int(lerp(0, 14, pr(t, t0, t1)))
    lz.texto(f"VUELTA {max(vueltas, 1)}", W - 90, 200, 40, "Bold Condensed", o, "rm", esp=0.06)
    lz.texto("UNA VUELTA ≈ 90 MINUTOS", W - 90, 240, 20, "SemiBold Condensed", o * 0.8, "rm", esp=0.16)
    anclas = [ww("minuto", 5, "hawai"), ww("minuto", 5, "chile"), ww("minuto", 5, "hawai", n=1)]
    for j, (la, lo, txt, tt, _) in enumerate(REV):
        oj = o * ap(t, anclas[j] - 0.15)
        if oj <= 0.01:
            continue
        p = latlon_xyz(la, lo, R_T + 2.0)
        if p @ nrm(pos) < R_T * 0.1:
            continue
        px, py = cam.px(p)
        for kk in range(2):
            rr = 10 + 26 * (((t - anclas[j]) * 0.8 + kk * 0.5) % 1.0)
            lz.c2(px, py, rr, oj * (1 - (rr - 10) / 26) * 0.8, w=1.2)
        lz.c2(px, py, 6, oj, w=1.4, lleno=True)
        dy = -70 if j != 2 else 70
        lz.l2([(px, py), (px + 40, py + dy)], oj * 0.6, 1.0)
        lz.texto(txt, px + 46, py + dy, 30, "Bold Condensed", oj, "lm", esp=0.05, fondo=True)
        lz.texto(tt + " · ¿SIGUE SANA?", px + 48, py + dy + 30, 18, "SemiBold Condensed", oj * 0.85, "lm", esp=0.14, fondo=True)
    lz.texto("3 REVISIONES ANTES DE VOLVER", 90, 150, 52, "Bold Condensed", ap(t, t0 + 0.2), "lm", esp=0.05)
    mm = _tramos(t, [(t0, 4510.0), (anclas[0], 5256.0), (anclas[1], 25373.0), (anclas[2], 74312.0), (t1, 76000.0)])
    _hud_sim(lz, mm, o, paneles=False)
    return lz


# ================================================================== RIESGOS 0-2: EL MURO DE CONDICIONES
def r_muro(t):
    t0 = T0("riesgos")
    t_mil = ww("riesgos", 1, "miles")
    t_falla = ww("riesgos", 2, "falla")
    t_mar = ww("riesgos", 2, "mar")
    t_13 = ww("riesgos", 2, "trece")
    t_22 = ww("riesgos", 2, "veintidos")
    k = pr(t, t0, T1("riesgos"))
    foco = np.array([0.0, 0.0, 0.0])
    a = math.radians(lerp(-24, -14, k))
    cam = Cam(foco + np.array([math.sin(a), -math.cos(a), 0.32]) * lerp(95, 82, k), foco, Z, 40, cerca=0.3,
              centro=(W * 0.40, H * 0.52))
    lz = L3(cam)
    o = ap(t, t0, 0.4)
    nx, ny = 40, 25
    llenas = int(nx * ny * e_out(pr(t, t_mil - 0.3, F1("riesgos", 1))))
    mala = (23, 11)
    rojo = t >= t_falla - 0.05
    for j in range(ny):
        for i in range(nx):
            idx = j * nx + i
            x, z = (i - nx / 2) * 1.6, (ny / 2 - j) * 1.6
            orden = int(rnd(idx, 9) * nx * ny)
            ok = orden < llenas
            es_mala = (i, j) == mala
            oo = o * (0.25 + 0.75 * ok)
            if rojo and not es_mala:
                oo *= 0.35
            q = [cam.px(np.array([x - 0.6, 0, z - 0.6])), cam.px(np.array([x + 0.6, 0, z - 0.6])),
                 cam.px(np.array([x + 0.6, 0, z + 0.6])), cam.px(np.array([x - 0.6, 0, z + 0.6]))]
            if es_mala and rojo:
                c = cam.px(np.array([x, 0, z]))
                lz.l2(q, o, 2.0, cerrada=True)
                r = 22
                lz.l2([(c[0] - r, c[1] - r), (c[0] + r, c[1] + r)], o, 3.0)
                lz.l2([(c[0] - r, c[1] + r), (c[0] + r, c[1] - r)], o, 3.0)
                lz.c2(c[0], c[1], 40 + 10 * math.sin(t * 6), o * 0.7, w=1.6)
            elif ok:
                lz.relleno(np.array([[x - 0.5, 0, z - 0.5], [x + 0.5, 0, z - 0.5], [x + 0.5, 0, z + 0.5], [x - 0.5, 0, z + 0.5]]),
                           oo * 0.8)
            else:
                lz.l2(q, oo, 0.8, cerrada=True)
    oc = ap(t, F0("riesgos", 0) - 0.1)
    lz.texto("CADA CAPTURA SE PUEDE CANCELAR", 1330, 200, 40, "Bold Condensed", oc * (1 - ap(t, t_mil - 0.3)), "lm", esp=0.05)
    lz.texto("HASTA EL ÚLTIMO MOMENTO", 1332, 246, 22, "SemiBold Condensed", oc * (1 - ap(t, t_mil - 0.3)) * 0.85, "lm", esp=0.16)
    om = ap(t, t_mil - 0.2) * (1 - ap(t, t_falla - 0.2))
    lz.texto(f"{llenas:,}".replace(",", " "), 1330, 210, 96, "Bold Condensed", om, "lm", esp=0.04)
    lz.texto("CONDICIONES · DEL COHETE Y DE LA TORRE", 1332, 280, 22, "SemiBold Condensed", om * 0.85, "lm", esp=0.16)
    lz.texto("(«MILES», SEGÚN SPACEX · DIBUJO ILUSTRATIVO)", 1332, 312, 16, "SemiBold Condensed", om * 0.6, "lm", esp=0.16)
    of = ap(t, t_falla - 0.1)
    lz.texto("UNA SOLA FALLA", 1330, 210, 64, "Bold Condensed", of, "lm", esp=0.05)
    lz.texto("→ SE CANCELA · AL MAR", 1332, 270, 30, "SemiBold Condensed", of * ap(t, t_mar - 0.3), "lm", esp=0.1)
    lz.texto("VUELO 6 · B13", 1330, 400, 34, "Bold Condensed", of * ap(t, t_13 - 0.2), "lm", esp=0.05)
    lz.texto("LA TORRE DIJO QUE NO", 1332, 436, 20, "SemiBold Condensed", of * ap(t, t_13 - 0.2) * 0.85, "lm", esp=0.16)
    lz.texto("VUELO 15 · B22", 1330, 510, 34, "Bold Condensed", of * ap(t, t_22 - 0.2), "lm", esp=0.05)
    lz.texto("EL PROPULSOR DIJO QUE NO", 1332, 546, 20, "SemiBold Condensed", of * ap(t, t_22 - 0.2) * 0.85, "lm", esp=0.16)
    hud_mision(lz, o)
    return lz


# ================================================================== RIESGOS 3: LA NAVE SANA (lista oficial de SpaceX)
def r_nave(t):
    t0 = F0("riesgos", 3) - 0.3
    t1 = F0("riesgos", 4) - 0.3
    k = pr(t, t0, t1)
    foco = np.array([0.0, 0.0, 26.0])
    a = math.radians(lerp(-40, 10, k))
    cam = Cam(foco + np.array([math.sin(a), -math.cos(a), 0.15]) * 120, foco, Z, 40, cerca=0.3, centro=(W * 0.32, H * 0.5))
    lz = L3(cam)
    o = ap(t, t0, 0.4)
    rejilla_suelo(lz, np.zeros(3), X, Y, 120.0, 10.0, op=0.12 * o)
    S.nave(lz, np.zeros(3), Z, 1.0, op=o, ref=X, rot=math.pi / 2, flaps=0.15, escudo=True, w=1.3)
    items = [("SISTEMAS DE REENTRADA", "sistemas"), ("QUEMA FINAL DE ATERRIZAJE", "aterrizar"), ("APROXIMACIÓN A LA TORRE", "sanos")]
    lz.texto("SOLO VUELVE A LA TORRE SI ESTÁN SANOS:", 1040, 330, 28, "Bold Condensed", ap(t, t0 + 0.3), "lm", esp=0.06)
    for i, (txt, pal) in enumerate(items):
        oi = ap(t, ww("riesgos", 3, pal) - 0.2 + i * 0.25)
        y = 420 + i * 90
        lz.l2([(1040, y - 22), (1084, y - 22), (1084, y + 22), (1040, y + 22)], oi, 1.6, cerrada=True)
        ck = ap(t, ww("riesgos", 3, "sanos") + 0.1 + i * 0.25)
        lz.l2([(1048, y), (1060, y + 12), (1078, y - 14)], ck, 2.6)
        lz.texto(txt, 1104, y, 34, "Bold Condensed", oi, "lm", esp=0.05)
    lz.texto("SI NO: NO REGRESA A STARBASE", 1040, 720, 26, "SemiBold Condensed", ap(t, F1("riesgos", 3) - 0.2) * 0.9, "lm", esp=0.14)
    hud_mision(lz, o)
    return lz


# ================================================================== RIESGOS 5: LAS VENTANAS (calendario)
DIAS = [("DOM", "20 DIC", "domingo"), ("LUN", "21 DIC", "lunes"), ("MAR", "22 DIC", "martes"), ("LUN", "4 ENE", "cuatro")]


def r_calendario(t):
    t0 = F0("riesgos", 5) - 0.3
    t1 = T1("riesgos")
    k = pr(t, t0, t1)
    foco = np.array([66.0, 0.0, 0.0])
    a = math.radians(lerp(-14, 6, k))
    cam = Cam(foco + np.array([math.sin(a), -math.cos(a), 0.62]) * lerp(140, 128, k), foco, Z, 40, cerca=0.3)
    lz = L3(cam)
    o = ap(t, t0, 0.4)
    xs = [0.0, 30.0, 60.0, 130.0]
    for i, ((d, f, pal), x) in enumerate(zip(DIAS, xs)):
        ta = ww("riesgos", 5, "setenta") - 0.3 if i == 0 else ww("riesgos", 5, pal) - 0.2
        oi = o * (0.3 + 0.7 * ap(t, ta))
        c = np.array([x, 0, 0])
        q = np.array([c + (-11, -14, 0), c + (11, -14, 0), c + (11, 14, 0), c + (-11, 14, 0), c + (-11, -14, 0)], float)
        lz.linea(q, oi, 1.6)
        lz.linea(np.array([c + (-11, 8, 0), c + (11, 8, 0)], float), oi * 0.6, 1.0)
        px, py = cam.px(c + np.array([0, 11, 0]))
        lz.texto(d, px, py, 22, "SemiBold Condensed", oi, "mm", esp=0.14)
        px, py = cam.px(c + np.array([0, -2, 0]))
        lz.texto(f, px, py, 34, "Bold Condensed", oi, "mm", esp=0.04)
        if i == 0:
            # anillo de 75 minutos sobre el domingo
            kk = e_out(pr(t, ww("riesgos", 5, "setenta") - 0.2, ww("riesgos", 5, "minutos") + 0.6))
            P = np.array([c + np.array([math.sin(u) * 19, math.cos(u) * 19, 0.4]) for u in np.linspace(0, 2 * math.pi * kk, 80)])
            if kk > 0.02:
                lz.linea(P, o, 2.2)
            px, py = cam.px(c + np.array([0, -26, 0]))
            lz.texto("15:00 A 16:15 CDMX", px, py, 22, "SemiBold Condensed", o * kk, "mm", esp=0.12, fondo=True)
            lz.texto("VENTANA DE 75 MIN", px, py + 26, 18, "SemiBold Condensed", o * kk * 0.8, "mm", esp=0.16, fondo=True)
        if i in (1, 2):
            px, py = cam.px(c + np.array([0, -26, 0]))
            lz.texto("RESPALDO", px, py, 20, "SemiBold Condensed", oi, "mm", esp=0.16, fondo=True)
    og = o * ap(t, ww("riesgos", 5, "cuatro") - 0.4)
    if og > 0.01:
        P = np.stack([np.linspace(71, 119, 48), np.zeros(48), np.zeros(48)], 1)
        lz.linea(P, og * 0.7, 1.2, guion=2)
        px, py = cam.px(np.array([95, 0, 4]))
        lz.texto("13 DÍAS SIN VENTANA", px, py - 12, 22, "SemiBold Condensed", og, "mm", esp=0.14, fondo=True)
    lz.texto("SI EL DOMINGO NO DESPEGA", 90, 150, 52, "Bold Condensed", ap(t, ww("riesgos", 5, "domingo") - 0.3), "lm", esp=0.05)
    hud_mision(lz, o)
    return lz


# ================================================================== CIERRE: la pila en la plataforma, al atardecer
def c_torre(t):
    t0 = T0("cierre")
    t1 = T1("cierre")
    k = pr(t, t0, t1)
    a = math.radians(lerp(210, 245, k))
    foco = np.array([20.0, 0.0, 70.0])
    cam = Cam(foco + np.array([math.sin(a), -math.cos(a), 0.02]) * lerp(300, 250, k), foco, Z, 40, cerca=0.3,
              centro=(W * 0.36, H * 0.55))
    lz = L3(cam)
    o = ap(t, t0, 0.5)
    hz = np.array([[-900, 600, 0], [900, 600, 0]], float)
    lz.linea(hz, o * 0.5, 1.0)
    rejilla_suelo(lz, np.zeros(3), X, Y, 400.0, 20.0, op=0.1 * o)
    S.torre_captura(lz, np.zeros(3), Z, X, 1.0, alto=146.0, z_brazos=95.0, apertura=0.7, op=0.8 * o, w=1.1, brazos="lejano")
    base = np.array([60.0, 0.0, 20.0])
    S.mesa_lanzamiento(lz, np.array([60.0, 0.0, 0.0]), Z, 1.0, alto=20.0, op=0.6 * o, ref=Y)
    S.super_heavy(lz, base, Z, 1.0, 1.0, o, ref=Y, w=1.2)
    S.nave(lz, base + Z * S.Z_NAVE, Z, 1.0, op=o, ref=Y, rot=math.pi / 2, w=1.2)
    S.torre_captura(lz, np.zeros(3), Z, X, 1.0, alto=146.0, z_brazos=95.0, apertura=0.7, op=0.8 * o, w=1.1, torre=False,
                    brazos="cercano")
    o0 = vent(t, F0("cierre", 0) + 0.3, F0("cierre", 1) - 0.1)
    lz.texto("¿EL PRIMER COHETE ORBITAL", 1150, 380, 52, "Bold Condensed", o0, "lm", esp=0.05)
    lz.texto("QUE VUELVE COMPLETO?", 1150, 440, 52, "Bold Condensed", o0, "lm", esp=0.05)
    o1 = vent(t, F0("cierre", 1) - 0.1, F0("cierre", 2) - 0.1)
    lz.texto("LA CAPTURA, EN 3D", 1150, 380, 52, "Bold Condensed", o1, "lm", esp=0.05)
    lz.texto("EN EL SIGUIENTE VIDEO", 1152, 434, 24, "SemiBold Condensed", o1 * 0.85, "lm", esp=0.16)
    os_ = o1 * ap(t, ww("cierre", 1, "suscribete") - 0.2)
    if os_ > 0.01:
        x, y = 1152, 540
        lz.l2([(x, y - 34), (x + 330, y - 34), (x + 330, y + 34), (x, y + 34)], os_, 2.0, cerrada=True)
        lz.texto("SUSCRÍBETE", x + 165, y, 40, "Bold Condensed", os_, "mm", esp=0.08)
        cx, cy = x + 380, y
        sw = 1 + 0.15 * math.sin((t - ww("cierre", 1, "suscribete")) * 9) * math.exp(-max(0.0, t - ww("cierre", 1, "suscribete")))
        lz.l2([(cx - 14 * sw, cy + 14), (cx - 12, cy - 6), (cx - 6, cy - 16), (cx + 6, cy - 16), (cx + 12, cy - 6),
               (cx + 14 * sw, cy + 14), (cx - 14 * sw, cy + 14)], os_, 2.0)
        lz.c2(cx, cy + 20, 4, os_, w=1.6, lleno=True)
    o2 = ap(t, F0("cierre", 2) - 0.1)
    lz.texto("¿ATRAPAN LAS DOS?", 1150, 380, 64, "Bold Condensed", o2, "lm", esp=0.05)
    for i, txt in enumerate(("PROPULSOR", "NAVE")):
        y = 480 + i * 70
        lz.l2([(1152, y - 20), (1192, y - 20), (1192, y + 20), (1152, y + 20)], o2, 1.6, cerrada=True)
        lz.texto(txt, 1212, y, 34, "Bold Condensed", o2, "lm", esp=0.06)
    lz.texto("DÉJALO EN LOS COMENTARIOS", 1152, 620, 22, "SemiBold Condensed", o2 * 0.85, "lm", esp=0.16)
    hud_mision(lz, o)
    return lz


# ================================================================== lista de planos de este módulo
def PLANOS():
    p = []
    # gancho: la doble captura en 3D y el B22 en el mar
    p += [(T0("gancho"), g_captura),
          (ww("gancho", 2, "ultima") - 0.2, rp("dp", 313.0, ww("gancho", 2, "ultima") - 0.2, "VUELO 15 · NOVIEMBRE",
                                              "EL PROPULSOR B22 TERMINÓ EN EL MAR", vel=0.8, tfin=323.0, zoom=1.12))]
    # minuto a minuto
    p += [(F0("minuto", 0) - 0.3, m_dia), (F0("minuto", 1) - 0.3, m_ascenso),
          (ww("minuto", 2, "nave") - 0.2, rp("dp", 209.5, ww("minuto", 2, "nave") - 0.2, "SEPARACIÓN EN CALIENTE",
                                             "ASÍ FUE EN EL VUELO 15", vel=0.6, tfin=216.5, zoom=1.12)),
          (F0("minuto", 3) - 0.3, m_ascenso),
          (F0("minuto", 4) - 0.3, rp("dp", 229.5, F0("minuto", 4) - 0.3, "LA NAVE SIGUE SUBIENDO", "IMAGEN DEL VUELO 15",
                                     vel=0.6, tfin=233.8, zoom=1.12)),
          (ww("minuto", 4, "soltar") - 0.3, rp("dp", 253.0, ww("minuto", 4, "soltar") - 0.3, "24 STARLINK V3",
                                              "3 CON CÁMARAS PARA REVISAR EL ESCUDO", vel=0.7, tfin=259.5, zoom=1.12)),
          (F0("minuto", 5) - 0.3, m_revisiones),
          (F0("minuto", 6) - 0.3, rp("dp", 1270.0, F0("minuto", 6) - 0.3, "SALIDA DE ÓRBITA · T+ 21:35",
                                     "1 MOTOR RAPTOR · 10 SEGUNDOS", vel=0.7, tfin=1276.5, zoom=1.12)),
          (F0("minuto", 7) - 0.3, rp("dp", 1277.0, F0("minuto", 7) - 0.3, "ENTRADA · T+ 22:10", "PLASMA ALREDEDOR DE LA NAVE",
                                     vel=0.7, tfin=1288.5, zoom=1.12)),
          (ww("minuto", 7, "panza") - 0.2, rp("dp", 1385.0, ww("minuto", 7, "panza") - 0.2, "PLANEO DE PANZA",
                                              "IMAGEN DEL VUELO 15", vel=0.6, tfin=1390.5, zoom=1.12)),
          (F0("minuto", 8) - 0.3, m_final)]
    # riesgos
    p += [(T0("riesgos"), r_muro), (F0("riesgos", 3) - 0.3, r_nave),
          (F0("riesgos", 4) - 0.3, rp("dp", 1337.0, F0("riesgos", 4) - 0.3, "ESCUDO TÉRMICO · VUELO 15",
                                      "EN EL 16: LOSETAS CURVAS Y MÁS ANCLAJES", vel=0.8, tfin=1351.0, zoom=1.12)),
          (F0("riesgos", 5) - 0.3, r_calendario)]
    # cierre
    p += [(T0("cierre"), c_torre)]
    return p


def sfx():
    v = []
    try:
        v += [(T0("gancho") + 0.1, "pulso", -6, 0.0, None), (ww("gancho", 1, "despegue") - 0.4, "brazos", -6, 0.0, None),
              (ww("gancho", 1, "despegue") + 0.2, "toque", -8, 0.0, None), (ww("gancho", 1, "casi") - 0.2, "whoosh", -8, 0.0, None),
              (F1("gancho", 1) - 0.2, "brazos", -6, 0.0, None), (F1("gancho", 1) + 0.4, "toque", -8, 0.0, None),
              (F0("minuto", 0), "whoosh", -10, 0.0, None)]
        for pal, fr in (("maxima", 1), ("apaga", 2), ("separarse", 2), ("brazos", 3)):
            v.append((ww("minuto", fr, pal), "hud", -8, 0.0, None))
        for pal, n in (("hawai", 0), ("chile", 0), ("hawai", 1)):
            v.append((ww("minuto", 5, pal, n=n), "tic", -6, 0.0, None))
        v += [(ww("minuto", 8, "dos"), "tic", -6, 0.0, None), (ww("minuto", 8, "uno"), "tic", -6, 0.0, None),
              (ww("minuto", 8, "torre"), "brazos", -8, 0.0, None),
              (ww("riesgos", 2, "falla"), "pulso", -8, 0.0, None),
              (ww("riesgos", 3, "sanos") + 0.1, "tic", -6, 0.0, None), (ww("riesgos", 3, "sanos") + 0.35, "tic", -6, 0.0, None),
              (ww("riesgos", 3, "sanos") + 0.6, "tic", -6, 0.0, None),
              (ww("riesgos", 5, "lunes"), "hud", -8, 0.0, None), (ww("riesgos", 5, "martes"), "hud", -8, 0.0, None),
              (ww("riesgos", 5, "cuatro"), "hud", -8, 0.0, None),
              (ww("cierre", 1, "suscribete"), "hud", -6, 0.0, None)]
    except KeyError:
        pass
    return v
