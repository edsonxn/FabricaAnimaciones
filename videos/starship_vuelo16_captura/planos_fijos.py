# -*- coding: utf-8 -*-
"""Planos de lo YA OCURRIDO en el vuelo 16 (intento, segundo, motor, cuarta, relevo, orbita, futuro).
Mundo LOCAL en metros (z arriba) salvo los planos con globo o costa, que van en km con la Tierra en el origen.
Animaciones nuevas (§R48): s_segundo (1 s = 25 t en autos), m_relevo (motor de relevo, tablero real), r_torre (la torre se
desocupa del atardecer al amanecer), o_inspectores (3 satélites barren el escudo), c_linea (21 meses de espera), o_desvios."""
import math

import numpy as np

import linea3d_starship as S
from comun import (BOO, COSTA_SB, FALLA, H, POS2D, R_T, RELEVO, SB, W, AZ, Cam, F0, F1, L3, T0, T1, ap, chorro, circulo3d, clamp,
                   curva_suave, e_inout, e_out, etiqueta3d, fmt_t, foto, globo, hud_mision, latlon_xyz, lerp, mision,
                   nrm, pr, real, rejilla_suelo, rnd, slerp, smooth, vent, ww)

X, Y, Z = np.array([1.0, 0, 0]), np.array([0, 1.0, 0]), np.array([0, 0, 1.0])
O3 = np.zeros(3)
B, SB_ = "Bold Condensed", "SemiBold Condensed"


# ------------------------------------------------------------------ utilería
def rp(clip, s0, ta, rotulo=None, sub=None, vel=1.0, tfin=None, zoom=1.2, cy=0.42, cx=0.5, credito=True, sat=0.8, dt=None):
    """Video real: el clip va en `s0` cuando el video global vale `ta`. dt = T+ del segundo 0 del clip (reloj de misión)."""
    def f(t):
        s = s0 + (t - ta) * vel
        if tfin is not None:
            s = min(s, tfin)
        s = max(s, 0.0)
        return real(t, clip, s, zoom=zoom, cy=cy, cx=cx, rotulo=rotulo, sub=sub, credito=credito, sat=sat,
                    tmision=None if dt is None else s + dt)
    return f


def camara(foco, az, el, dist, fov=40, centro=(0.5, 0.5), cerca=0.3):
    a, e = math.radians(az), math.radians(el)
    foco = np.asarray(foco, float)
    return Cam(foco + np.array([math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)]) * dist, foco, Z, fov,
               cerca=cerca, centro=(W * centro[0], H * centro[1]))


def caja(lz, c, dx, dy, dz, op=1.0, w=1.0, ex=X, ey=Y, ez=Z, tapa=True):
    """Caja con centro en la base `c`; oculta lo de atrás con relleno negro por caras visibles."""
    c = np.asarray(c, float)
    q = [c + ex * sx * dx / 2 + ey * sy * dy / 2 for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    s = [p + ez * dz for p in q]
    caras = [q[::-1], s] + [[q[i], q[(i + 1) % 4], s[(i + 1) % 4], s[i]] for i in range(4)]
    for f in caras:
        f = np.array(f)
        n = np.cross(f[1] - f[0], f[2] - f[1])
        if n @ (lz.cam.pos - f.mean(0)) > 0:
            if tapa:
                lz.relleno(f, 0.0)
            lz.linea(f, op, w, cerrada=True)


def auto(lz, c, op=1.0, w=1.0):
    """Auto de alambre (4,5 x 1,8 x 1,45 m) apoyado en `c`, a lo largo de X."""
    c = np.asarray(c, float)
    per = np.array([(-2.2, .35), (-2.25, .85), (-1.55, .95), (-1.0, 1.42), (.55, 1.42), (1.25, .95), (2.15, .8), (2.25, .35)])
    lados = [np.array([c + X * x + Y * y + Z * z for x, z in per]) for y in (0.88, -0.88)]
    for i in range(1, len(per) - 1):                       # techo y cofre
        f = np.array([lados[0][i], lados[0][i + 1], lados[1][i + 1], lados[1][i]])
        lz.relleno(f, 0.0)
        lz.linea(f, op * 0.6, w * 0.8, cerrada=True)
    cerca = lados[1] if (lz.cam.pos - c) @ -Y > 0 else lados[0]
    lz.relleno(cerca, 0.0)
    lz.linea(cerca, op, w, cerrada=True)
    yy = -0.9 if cerca is lados[1] else 0.9
    lz.linea(np.array([c + X * x + Y * yy + Z * z for x, z in ((-1.35, .95), (-.92, 1.32), (.48, 1.32), (1.0, .95))]), op * 0.7, w * 0.7,
             cerrada=True)
    for x in (-1.35, 1.4):
        r = np.array(circulo3d(c + X * x + Y * yy + Z * 0.36, Y, 0.36, n=20))
        lz.relleno(r, 0.0)
        lz.linea(r, op, w)
        lz.linea(np.array(circulo3d(c + X * x + Y * yy + Z * 0.36, Y, 0.16, n=12)), op * 0.7, w * 0.7)


def olas(lz, c, tam, t, op, filas=9, amp=0.9, lado=0):
    """lado: 1 = solo las filas de atrás, -1 = solo las de delante (para meter algo entre ellas)."""
    for k in range(filas):
        y = lerp(-tam * 0.5, tam * 0.5, k / (filas - 1))
        if lado * y < 0 or (lado < 0 and y == 0):
            continue
        xs = np.linspace(-tam, tam, 150)
        zs = amp * np.sin(xs * 0.09 + t * 1.6 + k * 1.7) + amp * 0.5 * np.sin(xs * 0.21 - t * 1.1 + k)
        lz.linea(np.asarray(c) + np.stack([xs, np.full_like(xs, y), zs], 1), op * (0.65 - 0.25 * k / filas), 1.0)


def paloma(lz, x, y, op, r=20, w=3.0):
    lz.l2([(x - r, y), (x - r * 0.25, y + r * 0.75), (x + r * 1.1, y - r * 0.9)], op, w)


def cruz(lz, x, y, op, r=18, w=3.0):
    for s in (1, -1):
        lz.l2([(x - r, y - r * s), (x + r, y + r * s)], op, w)


def titulo(lz, txt, sub, op, x=90, y=190, px=56, anchor="lm"):
    lz.texto(txt, x, y, px, B, op, anchor, esp=0.05, fondo=op > 0.6)
    if sub:
        lz.texto(sub, x + (2 if anchor[0] == "l" else -2), y + px * 0.62 + 18, 25, SB_, op * 0.95, anchor, esp=0.12, fondo=op > 0.6)


# ================================================================== INTENTO
def i_fuga(t):
    """Domingo: cuenta detenida. La fuga está en la tubería de la plataforma; el cohete, sano."""
    t0, t1 = T0("intento"), F0("intento", 1) - 0.3
    a_f, a_c = ww("intento", 0, "fuga"), ww("intento", 0, "cohete")
    a_x = ww("intento", 0, "cancelo")
    k = e_inout(pr(t, t0, a_f + 0.6))
    foco = np.array([lerp(20, 52, k), 0.0, lerp(75, 30, k)])
    lz = L3(camara(foco, lerp(18, 34, pr(t, t0, t1)), lerp(9, 13, k), lerp(330, 170, k), 40, (0.60, 0.52)))
    o = ap(t, t0, 0.5)
    rejilla_suelo(lz, np.array([40.0, 0, 0]), X, Y, 320.0, 20.0, op=0.12 * o)
    tc = dict(alto=146.0, z_brazos=92.0, apertura=0.8, op=0.6 * o, w=1.0)
    S.torre_captura(lz, O3, Z, X, 1.0, brazos="lejano", **tc)
    base = np.array([40.0, 0, 20.0])
    S.mesa_lanzamiento(lz, np.array([40.0, 0, 0]), Z, 1.0, alto=20.0, op=0.7 * o, ref=Y)
    S.pila(lz, base, Z, 1.0, o, ref=Y, rot=0.0, w=1.2)
    S.torre_captura(lz, O3, Z, X, 1.0, torre=False, brazos="cercano", **tc)
    # tanques y tubería de la plataforma
    for j in range(4):
        c = np.array([128.0 + (j % 2) * 16, 16.0 + (j // 2) * 18, 0.0])
        for z in (0, 12, 24):
            lz.linea(np.array(circulo3d(c + Z * z, Z, 6.0, n=32)), o * 0.7, 1.0)
        for s in (-1, 1):
            r = nrm(np.cross(Z, lz.cam.pos - c)) * 6 * s
            lz.linea(np.array([c + r, c + r + Z * 24]), o * 0.8, 1.1)
    tubo = np.array([(122, 16, 3), (100, 16, 3), (84, 0, 3), (62, 0, 3), (52, 0, 12)], float)
    for d in (-0.8, 0.8):
        lz.linea(tubo + Z * d, o * 0.9, 1.3)
    s = (t * 0.5) % 1.0                                     # gas que corre por el tubo
    for j in range(8):
        f = (s + j / 8) % 1.0
        if t < a_x:
            i = f * (len(tubo) - 1)
            p = tubo[int(i)] * (1 - i % 1) + tubo[int(i) + 1] * (i % 1)
            lz.puntos(p, 2.6, o * 0.9)
    pf = np.array([84.0, 0, 4.0])
    of = ap(t, a_f - 0.2, 0.3)
    if of > 0.01:
        chorro(lz, pf, nrm(np.array([0.25, -0.35, 1.0])), 26.0, 4.0, t, n=80, op=of, semilla=5, abre=2.6)
        x, y = lz.cam.px(pf)
        for q in range(2):
            r = 22 + 44 * ((t * 0.9 + q / 2) % 1.0)
            lz.c2(x, y, r, of * (1 - (r - 22) / 44), w=2.0)
        etiqueta3d(lz, pf, "FUGA EN LA PLATAFORMA", dx=110, dy=120, op=of, px=34)
    oc = ap(t, a_c - 0.2)
    if oc > 0.01:
        etiqueta3d(lz, base + Z * 34, "EL COHETE, SANO", dx=110, dy=-120, op=oc, px=30)
    # reloj de la cuenta: se congela en T-20:54
    ts = min(-1254.0, -1254.0 - (a_f - t)) if t < a_f else -1254.0
    titulo(lz, "DOMINGO 20 DE DICIEMBRE", "PRIMER INTENTO", ap(t, t0 + 0.3), y=230)
    parp = 1.0 if t < a_f else (1.0 if (t * 2.0) % 1.0 < 0.65 else 0.35)
    lz.texto(fmt_t(ts), 90, 400, 92, B, ap(t, t0 + 0.6) * parp, "lm", esp=0.04)
    ox = ap(t, a_x - 0.1, 0.25)
    if ox > 0.01:
        an = 470
        lz.l2([(84, 470), (84 + an, 470), (84 + an, 550), (84, 550)], ox, 3.0, cerrada=True)
        lz.texto("CANCELADO", 84 + an / 2, 511, 62, B, ox, "mm", esp=0.12)
    hud_mision(lz, o)
    return lz


# ================================================================== SEGUNDO
def s_segundo(t):
    """Un segundo = 25 toneladas: cronómetro tendido y, después, una balanza que se llena de autos."""
    t0, a = F0("segundo", 1) - 0.3, F0("segundo", 2) - 0.2
    t1 = F0("segundo", 3) - 0.3
    a25 = ww("segundo", 2, "veinticinco")
    k = e_inout(pr(t, a - 0.5, a + 1.2))
    foco = np.array([lerp(0.0, 80.0, k), 0, lerp(0.0, 5.0, k)])
    lz = L3(camara(foco, lerp(-14, 24, pr(t, t0, t1)), lerp(52, 16, k), lerp(34, 33, k), 40, (lerp(0.62, 0.57, k), lerp(0.50, 0.60, k))))
    o = ap(t, t0, 0.4)
    # cronómetro de 60 s (el minuto 2) tendido en el suelo
    ov = o * (1 - k)
    if ov > 0.01:
        for r, op in ((10.0, 1.0), (9.4, 0.4), (3.0, 0.3)):
            lz.linea(np.array(circulo3d(O3, Z, r, n=120)), ov * op, 1.6)
        for q in range(60):
            aa = math.pi / 2 - 2 * math.pi * q / 60
            d = np.array([math.cos(aa), math.sin(aa), 0])
            lz.linea(np.array([d * (8.6 if q % 5 else 8.0), d * 9.4]), ov * (0.5 if q % 5 else 0.9), 1.4)
        def dir_s(q):
            aa = math.pi / 2 - 2 * math.pi * q / 60
            return np.array([math.cos(aa), math.sin(aa), 0])
        ta = ww("segundo", 1, "segundo")
        q = lerp(8.0, 18.0, e_out(pr(t, t0, ta)))
        lz.linea(np.array([O3, dir_s(q) * 9.0]), ov, 3.0)
        lz.puntos(O3, 6, ov)
        cu = np.array([O3] + [dir_s(z) * 9.4 for z in np.linspace(18, 19, 8)] + [O3])
        ox = ov * ap(t, ta - 0.1, 0.25)
        lz.relleno(cu, 0.75 * ox)
        lz.linea(cu, ox, 2.0)
        for s_, tx, dr, oo in ((19, "ANTES  2:19", 12.6, 0.6), (18, "AHORA  2:18", 12.6, 1.0)):
            x, y = lz.cam.px(dir_s(s_ + (1.9 if s_ == 19 else -0.6)) * dr)
            lz.texto(tx, x, y, 34, B, ox * oo, "lm", esp=0.05, fondo=True)
    # balanza
    ob = o * k
    if ob > 0.01:
        C = np.array([80.0, 0, 0])
        rejilla_suelo(lz, C, X, Y, 60.0, 4.0, op=0.13 * ob)
        n = 17
        kn = pr(t, a25 - 1.6, F1("segundo", 2) - 0.2)
        puestos = kn * n
        inc = lerp(0.20, 0.0, smooth(clamp(puestos / n)))
        piv = C + Z * 11.0
        lz.linea(np.array([C + X * -1.6, piv, C + X * 1.6]), ob, 1.6)
        lz.linea(np.array(circulo3d(C, Z, 2.4, n=40)), ob, 1.4)
        L = 10.0
        d = np.array([math.cos(inc), 0, -math.sin(inc)])
        lz.linea(np.array([piv - d * L, piv + d * L]), ob, 2.6)
        lz.puntos(piv, 6, ob)
        izq, der = piv - d * L, piv + d * L                    # izquierda = autos, derecha = combustible
        for p, sg in ((izq, 0), (der, 1)):
            pl = p - Z * 7.2
            for q in range(3):
                aa = 2 * math.pi * q / 3 + 0.5
                lz.linea(np.array([p, pl + np.array([math.cos(aa), math.sin(aa), 0]) * 5.4]), ob * 0.6, 0.9)
            r = np.array(circulo3d(pl, Z, 5.4, n=60))
            lz.relleno(r, 0.0)
            lz.linea(r, ob, 1.8)
            if sg:                                             # tanque de combustible de 1 segundo
                for z in (0.05, 1.5, 3.0):
                    lz.linea(np.array(circulo3d(pl + Z * z, Z, 2.2, n=40)), ob * (1 if z != 1.5 else 0.5), 1.4)
                rr = nrm(np.cross(Z, lz.cam.pos - pl)) * 2.2
                for s_ in (1, -1):
                    lz.linea(np.array([pl + rr * s_, pl + rr * s_ + Z * 3.0]), ob, 1.4)
                x, y = lz.cam.px(pl + Z * 1.5)
                lz.texto("1 S", x, y, 40, B, ob, "mm", fondo=True)
            else:
                orden = []
                for i in range(n):
                    cp, j = divmod(i, 6)
                    orden.append((cp, (j % 3 - 1) * 1.98, (j // 3 - 0.5) * 4.7, i))
                orden.sort(key=lambda q: (q[0], -q[1]))
                for cp, yy, xx, i in orden:
                    e = clamp(puestos - i)
                    if e <= 0:
                        continue
                    auto(lz, pl + X * xx + Y * yy + Z * (cp * 1.5 + 9.0 * (1 - e_out(e))), ob * min(1, e * 3), 0.9)
        tn = 25 * clamp(kn * 1.02)
        otx = ap(t, a25 - 1.6)
        lz.texto(f"{tn:.0f} TONELADAS", 90, 200, 96, B, ob * otx, "lm", esp=0.03, fondo=True)
        lz.texto("DE COMBUSTIBLE, EN UN SEGUNDO", 94, 275, 30, SB_, ob * otx, "lm", esp=0.12)
        lz.texto("EL PESO DE UNOS 17 AUTOS", 94, 322, 26, SB_, ob * ap(t, F1("segundo", 2) - 1.0) * 0.95, "lm", esp=0.12)
        titulo(lz, "33 MOTORES A TODA POTENCIA", None, ob * (1 - ap(t, a25 - 1.7)), y=200, px=56)
    titulo(lz, "APAGAR UN SEGUNDO ANTES", "DE 33 MOTORES A SOLO 5", ov * ap(t, t0 + 0.4), y=330, px=60)
    hud_mision(lz, o)
    return lz


B22 = BOO
B16 = curva_suave([(0, 0, 0), (10, 0, 0.2), (20, 0.05, 1.0), (30, 0.3, 2.6), (45, 1.3, 6.5), (58, 3.0, 11), (80, 7, 20),
                   (110, 18, 38), (139, 35, 65), (146, 40, 70), (160, 47, 80), (182, 49, 90), (220, 43, 100), (260, 33, 98),
                   (300, 21, 82), (340, 9, 53), (370, 2.4, 20), (380, 0.7, 8), (390, 0.0, 0.1), (900, 0.0, 0.1)], paso=0.25, suav=6)


def _pb(f, m):
    w = 12.0 * smooth(pr(m, 100, 150)) * smooth(pr(392 - m, 0, 40))          # sin esquinas en la curva
    s, h = np.mean([f(min(max(m + d, 0), 900.0)) for d in np.linspace(-w, w, 9)], 0)
    return SB.gran_circulo(AZ, s, h)


def s_regreso(t):
    """Vuelo 15 contra vuelo 16: el mismo giro; uno se corta y cae al mar, el otro llega a la torre."""
    t0, t1 = F0("segundo", 4) - 0.3, T1("segundo")
    a15, a16 = ww("segundo", 4, "arruino"), ww("segundo", 4, "esta vez")
    k = pr(t, t0, t1)
    f = SB.gran_circulo(AZ, 24.0, 45.0)
    dh = SB.E * math.sin(math.radians(lerp(172, 196, k))) + SB.N * math.cos(math.radians(lerp(172, 196, k)))
    cam = Cam(f + dh * lerp(205, 185, k) + SB.U * 42, f, SB.U, 42, cerca=0.3, centro=(W * 0.56, H * 0.50))
    lz = L3(cam)
    o = ap(t, t0, 0.4)
    lz.lineas(COSTA_SB, o * 0.8, 1.1)
    rejilla_suelo(lz, f - SB.U * 45, SB.E, SB.N, 130.0, 10.0, op=0.10 * o)
    lz.linea(np.array([SB.P, SB.P + SB.U * 4]), o, 2.4)
    etiqueta3d(lz, SB.P + SB.U * 4, "TORRE", dx=-90, dy=-60, op=o, px=26)
    P0 = np.array([_pb(B16, m) for m in np.linspace(0, 146, 120)])
    lz.linea(P0, o * 0.5, 1.2)
    for f_, a, b, tx, dy, dx, res in ((B22, a15 - 0.4, a16 - 0.6, "VUELO 15", 120, 150, 0), (B16, a16 - 0.3, t1 - 0.6, "VUELO 16", -60, -170, 1)):
        q = lerp(146, 392, e_inout(pr(t, a, b)))
        oo = o * ap(t, a, 0.3)
        if oo <= 0.01:
            continue
        att = 1.0 if res or t < a16 else 0.5
        P = np.array([_pb(f_, m) for m in np.linspace(146, max(q, 146.5), 160)])
        corte = 164 if not res else 180
        n = max(2, int(160 * clamp((corte - 146) / max(q - 146, 0.5))))
        lz.linea(P[:n], oo * att, 4.0)
        if n < 160:
            lz.linea(P[n - 1:], oo * att * 0.75, 1.3, guion=3 if not res else None)
        x, y = cam.px(P[-1])
        lz.c2(x, y, 7, oo * att, lleno=True)
        if q > corte:
            pc = _pb(f_, corte)
            etiqueta3d(lz, pc, tx + (" · SE CORTÓ ANTES" if not res else " · COMPLETO"), dx=140, dy=70 if not res else -60, op=oo * att, px=30)
        fin = ap(t, b - 0.1, 0.3)
        if fin > 0.01:
            xx, yy = cam.px(_pb(f_, 392))
            if res:
                paloma(lz, xx - 4, yy - 34, oo * fin, 18)
            else:
                cruz(lz, xx, yy, oo * fin * att, 13)
                lz.texto("AL MAR", xx + 26, yy + 26, 28, B, oo * fin * att, "lm", esp=0.08, fondo=True)
    titulo(lz, "EL ENCENDIDO DE REGRESO", "TRAZO GRUESO = MOTORES ENCENDIDOS · ESQUEMÁTICO", o, y=190, px=50)
    hud_mision(lz, o)
    return lz


# ================================================================== MOTOR DE RELEVO
def _motor3d(i):
    x, y = POS2D[i]
    return np.array([x, -y, 0.0])


def m_relevo(t):
    t0 = ww("motor", 1, "encendieron") - 0.5
    a2, a3 = F0("motor", 2), F0("motor", 3)
    a_esc = ww("motor", 3, "escogio")
    a_dej = ww("motor", 3, "dejo")
    t1 = F1("motor", 3) + 0.4
    # base del propulsor vista desde abajo: plano XY del tablero, toberas hacia la cámara (+Z)
    k2 = e_inout(pr(t, a2 - 0.3, a2 + 1.0)) * (1 - e_inout(pr(t, a3 - 0.4, a3 + 0.8)))
    az = lerp(-22, 20, pr(t, t0, t1))
    d = lerp(15.5, 8.2, k2)
    pos = np.array([math.sin(math.radians(az)) * d * 0.55, -d * 0.42, d * 0.86])
    cam = Cam(pos, O3, Y, 40, cerca=0.1, centro=(W * 0.62, H * 0.50))
    lz = L3(cam)
    o = ap(t, t0, 0.35)
    for r, z, op in ((4.5, -1.6, 1.0), (4.5, -5.0, 0.5), (4.5, -9.0, 0.3), (3.15, -1.6, 0.25), (1.75, -1.6, 0.25)):
        lz.linea(np.array(circulo3d(Z * z, Z, r, n=90)), o * op, 1.4)
    for q in range(12):
        aa = 2 * math.pi * q / 12
        e = np.array([math.cos(aa), math.sin(aa), 0]) * 4.5
        lz.linea(np.array([e - Z * 1.6, e - Z * 9]), o * 0.25, 0.8)
    medio = list(range(3, 13))
    a_doce = ww("motor", 1, "doce")
    enc = {}
    for j, i in enumerate([1, 2] + medio):
        enc[i] = ap(t, t0 + 0.25 + j * 0.05, 0.15)
    k_ap = smooth(pr(t, a_dej - 0.5, a_dej + 0.2))              # el anillo medio se apaga salvo tres
    for i in medio:
        if i not in RELEVO:
            enc[i] *= 1 - k_ap
    orden = sorted(range(33), key=lambda i: -np.linalg.norm(cam.pos - _motor3d(i)))
    # barrido de la computadora por el anillo medio
    kb = pr(t, a_esc - 0.1, a_dej - 0.3)
    for i in orden:
        c = _motor3d(i)
        g = 0.58 if i < 13 else 0.52
        r1 = np.array(circulo3d(c, Z, g, n=30))
        r0 = np.array(circulo3d(c - Z * 1.6, Z, g * 0.35, n=20))
        e = enc.get(i, 0.0)
        ext = i >= 13
        lz.relleno(r1, 0.0)
        lz.linea(r0, o * 0.3, 0.7)
        for q in range(0, 30, 6):
            lz.linea(np.array([r0[int(q * 20 / 30)], r1[q]]), o * (0.25 if ext else 0.5), 0.7)
        if e > 0.02:
            lz.relleno(r1, (0.72 + 0.12 * math.sin(t * 30 + i * 2.1)) * e * o)
        lz.linea(r1, o * (0.35 if ext else 1.0), 1.0 if ext else 1.8)
        if e > 0.02:
            chorro(lz, c, Z, 3.2 * e, 0.36, t, n=12, op=o * e * 0.5, semilla=i, abre=1.2, w=0.9)
    # motor que no encendió
    cf = _motor3d(FALLA)
    xf, yf = cam.px(cf)
    rf = cam.escala(cf) * 0.45 if cam.escala(cf) < 1e6 else 30
    ox = o * ap(t, a_doce - 0.15, 0.2)
    cruz(lz, xf, yf, ox * (0.55 + 0.45 * (1 if (t * 2.2) % 1 < 0.6 else 0)), max(16, min(rf, 60)), 4.0)
    # central: aro de los tres
    oc = o * vent(t, ww("motor", 2, "tres") - 0.2, a3 - 0.1)
    if oc > 0.01:
        lz.linea(np.array(circulo3d(Z * 0.05, Z, 1.85, n=60)), oc, 2.6)
    # barrido
    if 0 < kb < 1:
        aa = math.radians(-360 * kb)
        p = np.array([math.cos(aa), math.sin(aa), 0]) * 2.45
        lz.linea(np.array([O3 + Z * 0.1, p + Z * 0.1]), o, 2.4)
        lz.linea(np.array(circulo3d(p + Z * 0.1, Z, 0.8, n=30)), o, 2.6)
    od = o * ap(t, a_dej - 0.1, 0.3)
    if od > 0.01:
        for j, i in enumerate(RELEVO):
            r = 0.78 + 0.12 * math.sin(t * 5 + j)
            lz.linea(np.array(circulo3d(_motor3d(i) + Z * 0.05, Z, r, n=40)), od, 2.6)
    # rótulos
    o1 = o * (1 - ap(t, a2 - 0.4, 0.3))
    n = int(round(sum(1 for i, e in enc.items() if e > 0.5)))
    lz.texto(f"{min(n, 12)} DE 13", 90, 400, 120, B, o1, "lm", esp=0.02)
    lz.texto("MOTORES PARA FRENAR", 94, 490, 32, SB_, o1, "lm", esp=0.12)
    o2 = o * vent(t, a2 - 0.1, a3 - 0.1)
    titulo(lz, "MOTOR CENTRAL", "NO ENCENDIÓ", o2, y=390, px=68)
    lz.texto("LOS DEL CENTRO LO SOSTIENEN AL FINAL", 92, 500, 26, SB_, o2 * ap(t, ww("motor", 2, "sostienen") - 0.2), "lm", esp=0.1)
    o3 = o * vent(t, a3 - 0.05, a_esc - 0.05, 0.25)
    titulo(lz, "¿CANCELAR?", None, o3, y=390, px=72)
    lz.texto("NO", 92, 490, 96, B, o3 * ap(t, ww("motor", 3, "no") - 0.05, 0.12), "lm")
    o4 = o * vent(t, a_esc, a_dej - 0.05, 0.25)
    titulo(lz, "BUSCANDO RELEVO…", "ANILLO DE EN MEDIO", o4, y=390, px=62)
    titulo(lz, "MOTOR DE RELEVO", "SIGUEN 3 DEL ANILLO DE EN MEDIO", od, y=390, px=68)
    lz.texto("CINCO ENCENDIDOS · SECUENCIA DEL TABLERO DE SPACEX", 92, 500, 22, SB_, od * 0.9, "lm", esp=0.1)
    lz.texto(fmt_t(mision(t)), 90, 900, 46, B, o * 0.9, "lm", esp=0.05)
    hud_mision(lz, o)
    return lz


# ================================================================== CUARTA
CAPT = [(0.0, "VUELO 5", "OCT 2024"), (3.1, "VUELO 7", "ENE 2025"), (4.8, "VUELO 8", "MAR 2025"), (26.3, "VUELO 16", "DIC 2026")]
PM = 48.0                                                       # metros por mes en la línea


def c_linea(t):
    """La larga espera: una carretera de meses con los cuatro propulsores atrapados, de pie en su fecha."""
    t0, t1 = T0("cuarta"), F0("cuarta", 1) - 0.3
    a_u, a_m = ww("cuarta", 0, "ultimo"), ww("cuarta", 0, "marzo")
    a_t = ww("cuarta", 0, "todos")
    k0 = e_inout(pr(t, t0, a_u))
    k1 = e_inout(pr(t, a_m + 0.2, a_t + 0.9))
    fx = lerp(lerp(40, 4.0 * PM, k0), 24.0 * PM, k1)
    alto = 62 + 95 * math.sin(math.pi * clamp(k1))
    cam = Cam((fx - 175, -245 - 200 * math.sin(math.pi * k1), alto), (fx + 25, 0, 38), Z, 42, cerca=0.5)
    lz = L3(cam)
    o = ap(t, t0, 0.4)
    for y in (-26, 26):
        xs = np.linspace(-100, 30 * PM, 160)
        lz.linea(np.stack([xs, np.full_like(xs, y), 0 * xs], 1), o * 0.8, 1.3)
    for m, an in ((-0.9 + 3.5, "2025"), (14.6, "2026")):
        x, y = cam.px((m * PM, 40, 0))
        lz.linea(np.array([(m * PM, -40, 0), (m * PM, 40, 0)], float), o, 2.4)
        if -100 < x < W + 100:
            lz.texto(an, x, y - 26, 34, B, o * 0.9, "mm", esp=0.08, fondo=True)
    for m in range(-1, 30):
        lz.linea(np.array([(m * PM, -26, 0), (m * PM, 26, 0)], float), o * 0.35, 0.9)
    for j, (m, v, f) in enumerate(CAPT):
        p = np.array([m * PM, 0, 0])
        apar = [t0 + 0.2, t0 + 0.9, t0 + 1.6, a_t - 0.2][j]
        e = e_out(pr(t, apar, apar + 0.8))
        if e <= 0:
            continue
        S.super_heavy(lz, p + Z * 70 * (1 - e), Z, 1.0, op=o * min(1, e * 2), ref=X, motores=False, w=1.1)
        lz.linea(np.array(circulo3d(p, Z, 12, n=40)), o * e, 1.4)
        x, y = cam.px(p - Y * 30)
        if -200 < x < W + 200:
            lz.texto(v, x, y + 34, 36, B, o * e, "mm", esp=0.05, fondo=True)
            lz.texto(f, x, y + 68, 24, SB_, o * e, "mm", esp=0.12, fondo=True)
            x2, y2 = cam.px(p + Z * 86)
            paloma(lz, x2, y2, o * e, 16)
    og = o * vent(t, a_m + 0.5, t1 + 0.6)
    meses = int(round(lerp(0, 21, k1)))
    lz.texto(f"{meses} MESES", W - 90, 250, 96, B, og, "rm", esp=0.03)
    lz.texto("SIN ATRAPAR UN PROPULSOR", W - 92, 325, 28, SB_, og, "rm", esp=0.12)
    titulo(lz, "PROPULSORES ATRAPADOS", "EN LA TORRE DE STARBASE", o, y=190, px=50)
    hud_mision(lz, o)
    return lz


def c_version(t):
    """Versión 1 y versión 3 lado a lado, a escala: 71 m contra 72,3 m."""
    t0, t1 = F0("cuarta", 1) - 0.3, F0("cuarta", 2) - 0.3
    k = pr(t, t0, t1)
    kz = e_inout(pr(t, ww("cuarta", 1, "alto") - 0.6, ww("cuarta", 1, "alto") + 0.5))
    foco = np.array([0, 0, lerp(38, 64, kz)])
    lz = L3(camara(foco, lerp(-26, 16, k), lerp(5, 2, kz), lerp(158, 58, kz), 40, (0.56, lerp(0.60, 0.52, kz))))
    o = ap(t, t0, 0.4)
    rejilla_suelo(lz, O3, X, Y, 140.0, 10.0, op=0.12 * o)
    kv = 71.0 / S.ALTO_SH
    for x, esc, tx, h_, a in ((-11, kv, "VERSIÓN 1", "71 M", t0), (11, 1.0, "VERSIÓN 3 · B23", "72.3 M", ww("cuarta", 1, "tercera") - 0.4)):
        oo = o * ap(t, a, 0.4)
        S.super_heavy(lz, np.array([x, 0, 0.0]), Z, esc, op=oo * (0.6 if x < 0 else 1.0), ref=X, w=1.2, rot=0.3)
        zt = S.ALTO_SH * esc
        s_ = -1 if x < 0 else 1
        P = np.array([(x + s_ * 4.6, 0, zt), (x + s_ * 13, 0, zt)], float)
        lz.linea(P, oo, 1.8)
        px, py = lz.cam.px(P[1])
        px = min(px, W - 290) if s_ > 0 else px
        an = "rm" if s_ < 0 else "lm"
        lz.texto(h_, px + s_ * 14, py, 56, B, oo, an, esp=0.03, fondo=True)
        lz.texto(tx, px + s_ * 14, py + 48, 26, SB_, oo, an, esp=0.1, fondo=True)
    titulo(lz, "EL PRIMERO DE LA TERCERA VERSIÓN", None, o * (1 - kz), y=190, px=50)
    lz.texto("+ COMBUSTIBLE", W * 0.56, 880, 44, B, o * ap(t, ww("cuarta", 1, "combustible") - 0.2), "mm", esp=0.1, fondo=True)
    hud_mision(lz, o)
    return lz


RACHA = [("VUELO 12", "22 MAY"), ("VUELO 13", "24 JUL"), ("VUELO 14", "28 SEP"), ("VUELO 15", "13 NOV")]


def c_racha(t):
    """Cuatro propulsores de 2026 bajan al golfo, uno tras otro, y se hunden."""
    t0, t1 = F0("cuarta", 2) - 0.3, T1("cuarta")
    k = pr(t, t0, t1)
    lz = L3(camara((0, 0, 34), lerp(-16, 12, k), 9, lerp(255, 225, k), 42, (0.5, 0.56)))
    o = ap(t, t0, 0.4)
    olas(lz, O3, 330.0, t, o, filas=11, amp=1.3, lado=1)
    a0 = ww("cuarta", 2, "despues")
    paso = max(0.6, (F1("cuarta", 2) - a0 - 1.0) / 4)
    for j, (v, f) in enumerate(RACHA):
        a = a0 + j * paso
        e = pr(t, a, a + 1.5)
        x = -112.0 + j * 75.0
        if e <= 0:
            continue
        z = lerp(120, 0, clamp(e / 0.55)) if e < 0.55 else lerp(0, -58, smooth((e - 0.55) / 0.45))
        eje = nrm(np.array([0.28 * smooth(pr(e, 0.5, 1.0)), 0, 1]))
        S.super_heavy(lz, np.array([x, 0, z]), eje, 0.95, op=o * min(1, e * 5) * lerp(1, 0.55, pr(e, 0.55, 1)), ref=X, motores=False, w=1.1)
        if e < 0.55:
            chorro(lz, np.array([x, 0, z]), -Z, 24, 3.4, t, n=36, op=o, semilla=j)
        # tapa el tramo sumergido y dibuja la superficie
        if z < 0:
            q = np.array([(x - 9, -5, 0), (x + 28, -5, 0), (x + 16, -5, -75), (x - 12, -5, -75)], float)
            lz.relleno(q, 0.0)
            for r in range(3):
                rr = 8 + 22 * ((e * 1.2 + r / 3) % 1.0)
                lz.linea(np.array(circulo3d((x, 0, 0), Z, rr, n=50)), o * (1 - rr / 32), 1.4)
        os_ = o * ap(t, a + 0.7, 0.25)
        px, py = lz.cam.px((x, 0, 44))
        cruz(lz, px, py, os_, 18, 4.0)
        lz.texto(v, px, py - 84, 36, B, os_, "mm", esp=0.05, fondo=True)
        lz.texto(f, px, py - 48, 24, SB_, os_, "mm", esp=0.12, fondo=True)
    olas(lz, O3, 330.0, t, o, filas=11, amp=1.3, lado=-1)
    titulo(lz, "2026: CUATRO PERDIDOS SEGUIDOS", None, o, x=W / 2, y=960, px=54, anchor="mm")
    hud_mision(lz, o)
    return lz


# ================================================================== RELEVO: LA TORRE SE DESOCUPA
def r_torre(t):
    """Una sola toma en cámara rápida: atardecer, el propulsor baja a la plataforma, se va de noche al hangar; amanece con
    niebla y la torre está vacía."""
    t0, t1 = F0("relevo", 1) - 0.3, T1("relevo")
    a_baj = ww("relevo", 1, "bajaron")
    a_noc = ww("relevo", 1, "noche")
    a_am = F0("relevo", 2)
    a_v = ww("relevo", 2, "vacia")
    k = pr(t, t0, t1)
    lz = L3(camara((26, 0, 64), lerp(-34, 30, e_inout(k)), lerp(4, 7, k), lerp(290, 250, k), 42, (0.60, 0.56)))
    o = ap(t, t0, 0.5)
    noche = smooth(pr(t, a_baj + 0.6, a_noc)) * (1 - smooth(pr(t, a_am - 0.2, a_am + 1.6)))
    # cielo: estrellas de noche, sol que se pone y vuelve a salir
    for i in range(150):
        x, y = rnd(i, 1) * W, 120 + rnd(i, 2) * 560
        lz.c2(x, y, 1.2 + 1.4 * rnd(i, 3), o * noche * (0.35 + 0.65 * rnd(i, 4)) * (0.8 + 0.2 * math.sin(t * 3 + i)), lleno=True)
    lz.r2(0, H * 0.74, W, H, 0.0)
    hz = lz.cam.px(np.array([26, 6000, 0.0]))[1]
    if t < a_noc:
        q = smooth(pr(t, t0, a_noc - 0.4))
        sx, sy = lerp(620, 480, q), lerp(hz - 105, hz + 90, q)
    else:
        q = smooth(pr(t, a_am - 0.4, t1))
        sx, sy = lerp(1560, 1700, q), lerp(hz + 90, hz - 200, q)
    lz.c2(sx, sy, 58, o * 0.9, w=2.2)
    for j in range(16):
        aa = 2 * math.pi * j / 16 + t * 0.12
        lz.l2([(sx + math.cos(aa) * 72, sy + math.sin(aa) * 72), (sx + math.cos(aa) * 92, sy + math.sin(aa) * 92)], o * 0.7, 1.8)
    lz.r2(0, hz, W, H, 0.0)
    lz.l2([(0, hz), (W, hz)], o * 0.7, 1.2)
    rejilla_suelo(lz, np.array([26.0, 0, 0]), X, Y, 420.0, 20.0, op=0.14 * o)
    # propulsor: colgado -> plataforma -> hangar
    kb = e_inout(pr(t, a_baj - 0.4, a_baj + 1.7))
    kv = e_inout(pr(t, a_noc - 1.4, a_noc + 1.6))
    zb = lerp(92.0, 20.0 + S.Z_PERNOS_SH + 1, kb)
    abre = smooth(pr(t, a_baj + 1.6, a_baj + 2.4)) * 0.85
    pc = np.array([11.0 / 2 + 13.5, 0, 0])
    tc = dict(alto=146.0, z_brazos=lerp(zb, 104.0, smooth(pr(t, a_noc + 0.8, a_am + 1.0))), apertura=abre, op=0.85 * o, w=1.2)
    S.mesa_lanzamiento(lz, pc, Z, 1.0, alto=20.0, op=0.75 * o, ref=Y)
    S.torre_captura(lz, O3, Z, X, 1.0, brazos="lejano", **tc)
    b = pc + Z * (zb - S.Z_PERNOS_SH - 1.0) + np.array([420.0, -60.0, 0]) * kv - Z * 17 * smooth(pr(kv, 0, 0.12))
    vis = 1 - smooth(pr(kv, 0.75, 1.0))
    if vis > 0.02:
        S.super_heavy(lz, b, Z, 1.0, op=o * vis, ref=X, w=1.3)
        if kv > 0:
            caja(lz, b - Z * 3.0, 16, 11, 2.6, op=o * vis, w=1.2)
    S.torre_captura(lz, O3, Z, X, 1.0, torre=False, brazos="cercano", **tc)
    # niebla del amanecer: bancos que se levantan
    kn = smooth(pr(t, a_am - 1.0, a_am + 0.4)) * (1 - 0.85 * smooth(pr(t, ww("relevo", 2, "levanto"), t1)))
    if kn > 0.02:
        sube = 60 * smooth(pr(t, a_am, t1))
        for i in range(46):
            yy = hz + 70 - rnd(i, 7) * 330 - sube * (0.5 + rnd(i, 8))
            xx = (rnd(i, 9) * (W + 700) + t * (18 + 26 * rnd(i, 5))) % (W + 700) - 350
            L = 160 + 330 * rnd(i, 6)
            xs = np.linspace(xx - L / 2, xx + L / 2, 26)
            lz.l2(np.stack([xs, yy + 7 * np.sin(xs * 0.018 + i)], 1), o * kn * (0.25 + 0.4 * rnd(i, 4)), 2.0)
    for tx, sb, a, b_ in (("UNA HORA DESPUÉS", "EL PROPULSOR BAJA A LA PLATAFORMA", t0 + 0.2, a_noc - 1.2),
                          ("EN LA NOCHE", "RUMBO AL HANGAR", a_noc - 1.1, a_am - 0.2),
                          ("MARTES, AL AMANECER", "TORRE VACÍA, LISTA PARA LA NAVE", a_am, t1 + 1)):
        titulo(lz, tx, sb, o * vent(t, a, b_), y=230, px=58)
    hud_mision(lz, o)
    return lz


# ================================================================== ÓRBITA
def o_orbita(t):
    """De una curva que cae a un anillo cerrado: un motor, veinte segundos."""
    t0, t1 = ww("orbita", 0, "un solo") - 0.4, F0("orbita", 1) - 0.3
    a_b, a_o = ww("orbita", 0, "veinte"), ww("orbita", 0, "orbita")
    k = pr(t, t0, t1)
    pos = nrm(np.array([math.cos(math.radians(lerp(-70, -45, k))), math.sin(math.radians(lerp(-70, -45, k))), 0.42])) * (R_T + 14500)
    cam = Cam(pos, O3, Z, 40, cerca=10.0, centro=(W * 0.60, H * 0.52))
    lz = L3(cam)
    o = ap(t, t0, 0.35)
    globo(lz, (0, 0, 0), R_T, op=o, paso=15, op_costa=0.8)
    inc, raan = math.radians(30.5), math.radians(-112)
    R3 = np.array([[math.cos(raan), -math.sin(raan), 0], [math.sin(raan), math.cos(raan), 0], [0, 0, 1]])

    def pt(u, r):
        return R3 @ np.array([math.cos(u), math.sin(u) * math.cos(inc), math.sin(u) * math.sin(inc)]) * r
    ub = math.radians(75)
    R1 = R_T + 750.0                                              # altura exagerada para que se vea

    def vis(P):
        d = P - cam.pos
        s = np.clip(-(d @ cam.pos) / np.sum(d * d, -1), 0, 1)
        q = cam.pos + d * s[:, None]
        return np.where((np.linalg.norm(q, axis=1) < R_T) & (s < 0.999), 0.12, 1.0)
    # sin encendido: la curva vuelve a la Tierra
    us = np.linspace(ub - 1.1, ub + 1.75, 120)
    rs = np.array([R1 - (max(0, abs(u - ub) - 0.35) ** 2) * 640 for u in us])
    P = np.array([pt(u, max(r, R_T)) for u, r in zip(us, rs)])
    kf = e_out(pr(t, a_b - 0.1, a_o + 0.2))
    ls = o * (1 - 0.65 * kf)
    lz.linea(P, vis(P) * ls, 1.5, guion=3)
    un = np.linspace(ub, ub + 2 * math.pi * max(kf, 0.001), 260)
    Q = np.array([pt(u, R1) for u in un])
    lz.linea(Q, vis(Q) * o, 3.2)
    un_ = lerp(ub - 0.5, ub, smooth(pr(t, t0, a_b))) + 0.5 * pr(t, a_b, t1)
    p = pt(un_, R1)
    e = nrm(pt(un_ + 0.01, R1) - p)
    x, y = cam.px(p)
    lz.c2(x, y, 9, o, lleno=True)
    quema = vent(t, a_b - 0.4, a_o - 0.1, 0.2)
    if quema > 0.02:
        chorro(lz, p, -e, 1500, 130, t, n=50, op=o * quema, semilla=2)
    seg = 20 * pr(t, a_b - 0.4, a_o - 0.1)
    titulo(lz, "1 MOTOR", None, o, y=370, px=96)
    lz.texto(f"{seg:.0f} SEGUNDOS", 92, 470, 64, B, o * ap(t, a_b - 0.4), "lm", esp=0.04)
    lz.texto("EN ÓRBITA", 92, 560, 54, B, o * ap(t, a_o - 0.1), "lm", esp=0.08)
    lz.texto("ALTURA EXAGERADA PARA QUE SE VEA", 92, 880, 20, SB_, o * 0.7, "lm", esp=0.12)
    hud_mision(lz, o)
    return lz


def _starlink(lz, c, ex, ey, op, w=1.0, cam_=False, alas=0.0):
    ez = np.cross(ex, ey)
    caja(lz, c, 6.4, 2.9, 0.45, op, w, ex, ey, ez)
    if alas > 0.02:
        for s in (1, -1):
            a = c + ex * s * 3.2 + ez * 0.22
            q = np.array([a + ey * 1.2, a + ey * 1.2 + ex * s * 8 * alas, a - ey * 1.2 + ex * s * 8 * alas, a - ey * 1.2])
            lz.relleno(q, 0.0)
            lz.linea(q, op, w * 0.9, cerrada=True)
            for f in (0.33, 0.66):
                lz.linea(np.array([q[0] * (1 - f) + q[1] * f, q[3] * (1 - f) + q[2] * f]), op * 0.6, w * 0.6)
    if cam_:
        lz.linea(np.array(circulo3d(c - ez * 0.3, ez, 0.7, n=20)), op, w * 1.4)


def o_dulces(t):
    """La ranura de la nave suelta los 24 Starlink uno por uno."""
    t0, t1 = F0("orbita", 1) - 0.3, F0("orbita", 2) - 0.3
    a = ww("orbita", 1, "solto")
    k = pr(t, t0, t1)
    lz = L3(camara((24, 0, 24), lerp(6, 32, k), lerp(14, 6, k), lerp(92, 82, k), 42, (0.60, 0.50)))
    o = ap(t, t0, 0.4)
    # Tierra al fondo
    A = np.linspace(-0.5, 0.5, 80)
    for r, op in ((1500, 0.8), (1480, 0.35), (1430, 0.2)):
        lz.l2(np.stack([W / 2 + r * np.sin(A) * 1.35, 2330 - r * np.cos(A)], 1), o * op, 1.6)
    base = np.zeros(3)
    sal = np.array([4.5, 0, 25.0])                                 # ranura en el costado
    n, paso = 24, (F1("orbita", 1) + 0.2 - a) / 24
    sats = []
    for i in range(n):
        dt = t - (a + i * paso)
        if dt > 0:
            d = 44.0 * dt
            sats.append((d, i, dt))
    for d, i, dt in sorted(sats, reverse=True):
        c = sal + X * d + Z * 0.10 * d
        g = 0.55 * dt * (1 if i % 2 else -1)
        ex = np.array([math.cos(g), math.sin(g), 0])
        _starlink(lz, c, ex, np.cross(Z, ex), o * clamp(dt * 4) * clamp(1.5 - d / 120, 0.25, 1), 1.1, cam_=i in (5, 12, 19))
    S.nave(lz, base, Z, 1.0, op=o, ref=-X, rot=0.0, flaps=0.0, w=1.3)
    ran = np.array([sal + Y * s * 3.4 * 0 + np.array([math.cos(b_) * 4.5 - 4.5, math.sin(b_) * 4.5, z]) for b_, z in
                    ((-0.75, -0.7), (0.75, -0.7), (0.75, 0.7), (-0.75, 0.7)) for s in (1,)])
    lz.relleno(ran, 0.55 * o)
    lz.linea(ran, o, 2.0, cerrada=True)
    lz.texto(f"{len(sats)}", 90, 400, 170, B, o * ap(t, a), "lm", esp=0.02)
    lz.texto("SATÉLITES STARLINK", 96, 515, 34, SB_, o * ap(t, a), "lm", esp=0.12)
    etiqueta3d(lz, sal, "RANURA", dx=-60, dy=-190, op=o * vent(t, ww("orbita", 1, "ranura") - 0.2, a + 1.6), px=30)
    hud_mision(lz, o)
    return lz


def o_inspectores(t):
    """Los tres inspectores: satélites con cámara que barren el escudo; las losetas revisadas quedan marcadas."""
    t0, t1 = F0("orbita", 2) - 0.3, F0("orbita", 4) - 0.3
    a_v = ww("orbita", 2, "voltear")
    a_e = ww("orbita", 3, "escudo")
    k = pr(t, t0, t1)
    ke = e_inout(pr(t, a_v, a_e + 0.5))
    # nave tendida a lo largo de X, escudo hacia la cámara (-Y)
    cam = camara((lerp(6, 0, ke), -6, lerp(4, 0, ke)), lerp(-30, 14, k), lerp(16, 6, ke), lerp(104, 84, ke), 42, (0.5, 0.50))
    lz = L3(cam)
    o = ap(t, t0, 0.4)
    A = np.linspace(-0.5, 0.5, 80)
    for r, op in ((1500, 0.7), (1475, 0.3)):
        lz.l2(np.stack([W / 2 + r * np.sin(A) * 1.35, 2390 - r * np.cos(A)], 1), o * op, 1.6)
    base = np.array([-26.0, 0, 0])
    S.nave(lz, base, X, 1.0, op=o, ref=-Y, rot=0.0, flaps=0.25, w=1.3)
    # tres satélites y sus conos, cada uno barre un tercio del escudo
    tercios = [(3.0, 17.0), (17.0, 31.0), (31.0, 45.0)]
    kb = pr(t, a_v + 0.6, F1("orbita", 3) - 0.6)
    vistas = 0
    ang = np.linspace(-1.25, 1.25, 9)

    def sup(x, th):
        r = float(np.interp(x, [0, 36, 40, 44, 47.5], [S.R, S.R, S.R * .96, S.R * .82, S.R * .6])) + 0.06
        return base + X * x - Y * math.cos(th) * r + Z * math.sin(th) * r
    for j, (xa, xb) in enumerate(tercios):
        n = 14
        frente = lerp(xa, xb, smooth(clamp(kb * 1.02)))
        for q in range(n):
            x0 = xa + q * (xb - xa) / n
            x1 = x0 + (xb - xa) / n
            if x1 > frente + 0.01 or kb <= 0:
                break
            for w_ in range(len(ang) - 1):
                c = [sup(x0, ang[w_]), sup(x1, ang[w_]), sup(x1, ang[w_ + 1]), sup(x0, ang[w_ + 1])]
                vistas += 1
                lz.relleno(np.array(c), 0.20 * o)
                lz.linea(np.array(c), o * 0.55, 0.8, cerrada=True)
        apa = ap(t, ww("orbita", 2, "tres") + j * 0.2, 0.3)
        pos = np.array([lerp(xa + xb, 2 * frente, 0.7) / 2 - 26.0, -25.0 - 3 * (j == 1), 15.0 - 26.0 * (j == 1) + 1.2 * math.sin(t + j * 2)])
        if kb > 0 and kb < 1:
            ta, tb = sup(frente, ang[0]), sup(frente, ang[-1])
            for q in (ta, tb):
                lz.linea(np.array([pos, q]), o * apa * 0.75, 1.1)
            lz.linea(np.array([sup(frente, h) for h in ang]), o * apa, 3.4)
        ey = nrm(np.array([0, 0, 1.0]) - Y * (0.4 if j != 1 else -0.4))
        _starlink(lz, pos, X, ey, o * apa, 1.3, cam_=True, alas=smooth(pr(t, t0 + 0.6, t0 + 1.8)))
        x, y = cam.px(pos + Z * (3.4 if j != 1 else -3.6))
        lz.texto(f"CÁMARA {j + 1}", x, y, 26, SB_, o * apa * vent(t, t0, a_e - 0.4), "mm", esp=0.12, fondo=True)
    oe = o * ap(t, a_e - 0.3)
    titulo(lz, "TRES INSPECTORES", "SATÉLITES CON CÁMARA", o * (1 - ap(t, a_e - 0.5)), y=880, px=56)
    titulo(lz, "ESCUDO TÉRMICO", "LOSETA POR LOSETA · DESDE AFUERA", oe, y=880, px=56)
    lz.texto("REVISIÓN", W - 90, 865, 26, SB_, oe, "rm", esp=0.12)
    lz.texto(f"{100 * clamp(kb):.0f} %", W - 90, 925, 72, B, oe, "rm")
    hud_mision(lz, o)
    return lz


def o_desvios(t):
    """Tres desvíos: en cada control, la vía sigue a la torre o baja al mar."""
    t0, t1 = ww("orbita", 4, "tres") - 0.4, T1("orbita")
    a = [ww("orbita", 5, "hawai"), ww("orbita", 5, "chile"), ww("orbita", 5, "hawai", n=1)]
    s = [ww("orbita", 5, "sigue", n=j) for j in range(3)]
    xs = [-85.0, -20.0, 45.0]
    k = pr(t, t0, t1)
    ta = [t0, a[0], s[0] + 0.3, a[1], s[1] + 0.3, a[2], s[2] + 0.3, t1]
    xv = [-150, -85, -85, -20, -20, 45, 45, 84]
    for j in range(1, 8):
        ta[j] = max(ta[j], ta[j - 1] + 0.05)
    x = float(np.interp(t, ta, xv))
    lz = L3(camara((lerp(-34, 22, k), 0, 6), lerp(-12, 12, k), 17, lerp(215, 200, k), 42, (0.5, 0.50)))
    o = ap(t, t0, 0.4)
    olas(lz, np.array([0, -10, -44.0]), 260, t, o * 0.8, filas=7, amp=1.4)

    def via(P, op, w=1.6):
        P = np.array(P)
        lz.linea(P + Y * 2.2, op, w)
        lz.linea(P - Y * 2.2, op, w)
        for p in P[::3]:
            lz.linea(np.array([p - Y * 3, p + Y * 3]), op * 0.6, 0.9)
    via([np.array([q, 0, 12.0]) for q in np.linspace(-200, 98, 90)], o)
    for j, xc in enumerate(xs):
        listo = ap(t, s[j], 0.3)
        q = np.linspace(0, 1, 24)
        via([np.array([xc + 46 * u, -26 * u ** 1.5, 12 - 56 * u ** 1.8]) for u in q], o * lerp(0.8, 0.22, listo), 1.3)
        lz.linea(np.array(circulo3d((xc, 0, 12), Z, 7.0, n=40)), o, 2.0)
        px, py = lz.cam.px((xc, 0, 12))
        oo = o * ap(t, a[j] - 0.15)
        lz.l2([(px, py - 14), (px, py - 84)], oo, 1.2)
        lz.texto(("HAWÁI", "CHILE", "HAWÁI")[j], px, py - 158, 44, B, oo, "mm", esp=0.06, fondo=True)
        lz.texto("SIGUE", px - 14, py - 110, 34, B, o * listo, "mm", esp=0.08, fondo=True)
        paloma(lz, px + 58, py - 112, o * listo, 13)
        lz.texto("¿?", px, py - 110, 38, B, o * ap(t, t0 + 0.4) * (1 - listo), "mm", fondo=True)
        ex, ey = lz.cam.px((xc + 46, -26, -44))
        lz.texto("AL MAR", ex, ey + 30, 24, SB_, o * lerp(0.9, 0.35, listo), "mm", esp=0.12, fondo=True)
    # torre al final
    tb = np.array([112.0, 0, 8.0])
    S.torre_captura(lz, tb, Z, -X, 0.36, alto=146.0, z_brazos=100.0, apertura=0.5, op=o * 0.9, w=1.0)
    tx, ty = lz.cam.px(tb + Z * 60)
    lz.texto("TORRE", tx, ty - 12, 34, B, o, "mm", esp=0.08, fondo=True)
    S.nave(lz, np.array([x - 14, 0, 17.0]), X, 0.55, op=o, ref=-Z, rot=0.0, flaps=0.1, w=1.2, motores=True)
    titulo(lz, "¿SIGUE O AL MAR?", "TRES CONTROLES DURANTE EL VIAJE", o, y=175, px=54)
    hud_mision(lz, o)
    return lz


# ================================================================== FUTURO
def _f_mapa(t):
    """Del sur de Texas a Florida: el siguiente cohete."""
    t0, t1 = T0("futuro"), F0("futuro", 1) - 0.3
    a, b = nrm(latlon_xyz(25.997, -97.158, 1.0)), nrm(latlon_xyz(28.608, -80.604, 1.0))
    k = e_inout(pr(t, t0, ww("futuro", 0, "florida") + 0.8))
    m = slerp(a, b, k)
    cam = Cam(nrm(m + np.array([0, 0, -0.16])) * (R_T + lerp(2600, 1350, k)), m * R_T, Z, 40, cerca=5.0, centro=(W * 0.36, H * 0.5))
    lz = L3(cam)
    o = ap(t, t0, 0.4)
    globo(lz, (0, 0, 0), R_T, op=o, paso=5, op_costa=1.0, op_rej=0.18, tol=0.02)
    n = 60
    P = np.array([slerp(a, b, u) * (R_T + 170 * math.sin(math.pi * u)) for u in np.linspace(0, max(k, 0.02), n)])
    lz.linea(P, o, 2.2, guion=3)
    for p, tx, dy, dx, oo in ((a, "STARBASE, TEXAS", 70, -60, 1 - k), (b, "PLATAFORMA 39A", -110, -120, ap(t, ww("futuro", 0, "florida")))):
        etiqueta3d(lz, p * R_T, tx, dx=dx, dy=dy, op=o * oo, px=32)
    x, y = cam.px(b * R_T)
    for q in range(3):
        r = 12 + 46 * ((t * 0.7 + q / 3) % 1)
        lz.c2(x, y, r, o * k * (1 - (r - 12) / 46), w=1.8)
    titulo(lz, "PROPULSOR 24", "PRIMERA PRUEBA DE CARGA, HECHA", o * ap(t, ww("futuro", 0, "propulsor") - 0.2), y=190, px=56)
    hud_mision(lz, o)
    return lz, cam.px(b * R_T)


def f_florida(t):
    lz, an = _f_mapa(t)
    a = ww("futuro", 0, "apolo") - 1.1
    if t < a:
        return lz
    return foto(lz, t, "apolo11_39a", 1500, 520, 560, a, F0("futuro", 1) + 0.6, "APOLO 11 · 1969", "PLATAFORMA 39A · FOTO: NASA", estilo=1,
                asp=0.86, foco=(0.55, 0.45), ancla=an)


def f_falta(t):
    """Lo que falta en Florida: 33 huecos sin motor y la nave en Texas, en línea punteada."""
    t0, t1 = F0("futuro", 1) - 0.3, F0("futuro", 2) - 0.3
    a_m, a_n, a_e = ww("futuro", 1, "motores"), ww("futuro", 1, "nave"), ww("futuro", 1, "ese despegue")
    k = pr(t, t0, t1)
    k2 = e_inout(pr(t, a_n - 0.7, a_n + 0.5))
    foco = np.array([0, 0, lerp(9, 66, k2)])
    lz = L3(camara(foco, lerp(-24, 26, k), lerp(-50, 3, k2), lerp(44, 215, k2), 42, (0.62, lerp(0.46, 0.52, k2)), cerca=0.2))
    o = ap(t, t0, 0.4)
    b = Z * 6.0
    if k2 > 0.3:
        rejilla_suelo(lz, O3, X, Y, 200.0, 20.0, op=0.12 * o * k2)
    S.super_heavy(lz, b, Z, 1.0, op=o, ref=X, motores=False, w=1.3)
    kk = o * (1 - k2 * 0.6)
    for i, (x, y) in enumerate(POS2D):                              # huecos sin motor
        c = b + np.array([x, y, 1.4])
        r = np.array(circulo3d(c, Z, 0.55, n=20))
        for q in range(0, 20, 4):
            lz.linea(r[q:q + 3], kk * ap(t, a_m - 0.4 + i * 0.015, 0.2), 1.3)
    # nave: silueta punteada que falta encima
    on = o * ap(t, a_n - 0.2)
    if on > 0.01:
        zb = b + Z * (S.Z_NAVE + 5)
        lat = nrm(np.cross(Z, lz.cam.pos))
        per = [(0, S.R), (30, S.R), (36, S.R), (40, S.R * .96), (44, S.R * .82), (47.5, S.R * .6), (50.3, S.R * .32), (52.1, 0)]
        for s in (1, -1):
            lz.linea(np.array([zb + Z * z + lat * float(np.interp(z, [q[0] for q in per], [q[1] for q in per])) * s for z in np.linspace(0, 52.1, 80)]), on, 2.0, guion=3)
        lz.linea(np.array([zb + lat * S.R * q for q in np.linspace(-1, 1, 21)]), on, 2.0, guion=3)
        etiqueta3d(lz, zb + Z * 30, "LA NAVE SIGUE EN TEXAS", dx=170, dy=-20, op=on, px=32)
    titulo(lz, "FALTAN LOS MOTORES", "33 HUECOS VACÍOS", o * vent(t, a_m - 0.4, a_n - 0.3), y=390, px=60)
    oe = o * ap(t, a_e - 0.1)
    titulo(lz, "FINES DE ENERO", "LO MÁS PRONTO QUE PODRÍA DESPEGAR", oe, y=390, px=64)
    hud_mision(lz, o)
    return lz


def f_traspaso(t):
    """Dos naves se juntan en órbita y una llena a la otra."""
    t0, t1 = F0("futuro", 2) - 0.3, F0("futuro", 3) - 0.3
    a_j, a_p = ww("futuro", 2, "juntar"), ww("futuro", 2, "pasar")
    k = pr(t, t0, t1)
    kj = e_inout(pr(t, a_j - 0.6, a_p - 0.2))
    sep = lerp(46, 12.5, kj)
    lz = L3(camara((0, 0, 0), lerp(-26, 22, k), lerp(20, 8, k), lerp(118, 88, k), 42, (0.54, 0.54)))
    o = ap(t, t0, 0.4)
    A = np.linspace(-0.5, 0.5, 80)
    for r, op in ((1500, 0.8), (1475, 0.35), (1430, 0.2)):
        lz.l2(np.stack([W / 2 + r * np.sin(A) * 1.35, 2370 - r * np.cos(A)], 1), o * op, 1.6)
    kf = pr(t, a_p, F1("futuro", 2) + 0.3)
    zs = {1: sep / 2, -1: -sep / 2}
    for s in (1, -1):
        c = np.array([-25.0, 0, zs[s]])
        S.nave(lz, c, X, 1.0, op=o, ref=Z * s, rot=0.0, flaps=0.0, w=1.3)
        niv = lerp(0.92, 0.30, kf) if s > 0 else lerp(0.18, 0.80, kf)    # tanque: nivel lleno
        q = np.array([c + X * 5 - Y * 4.6 + Z * 2.2, c + X * (5 + 26 * niv) - Y * 4.6 + Z * 2.2,
                      c + X * (5 + 26 * niv) - Y * 4.6 - Z * 2.2, c + X * 5 - Y * 4.6 - Z * 2.2])
        marco_ = np.array([c + X * 5 - Y * 4.6 + Z * 2.2, c + X * 31 - Y * 4.6 + Z * 2.2, c + X * 31 - Y * 4.6 - Z * 2.2, c + X * 5 - Y * 4.6 - Z * 2.2])
        lz.relleno(marco_, 0.0)
        lz.relleno(q, 0.62 * o)
        lz.linea(marco_, o, 1.6, cerrada=True)
    # gas para acercarse y mangueras
    if 0 < kj < 1:
        for s in (1, -1):
            chorro(lz, np.array([10.0, 0, zs[s] + 5 * s]), Z * s, 9, 0.8, t, n=26, op=o * math.sin(math.pi * kj), semilla=4 + s)
    if kj > 0.95:
        for x in (-14, -2):
            lz.linea(np.array([(x, -2, zs[1] - 4.5), (x, -2, zs[-1] + 4.5)]), o, 3.0)
            for q in range(5):
                f = (t * 1.3 + q / 5) % 1
                lz.puntos(np.array([x, -2.4, lerp(zs[1] - 4.5, zs[-1] + 4.5, f)]), 4.0, o * ap(t, a_p))
    titulo(lz, "NADIE LO HA INTENTADO", "DOS STARSHIP EN ÓRBITA · ESQUEMÁTICO", o * (1 - ap(t, a_p - 0.4)), y=190, px=54)
    titulo(lz, "COMBUSTIBLE HELADO", "DE UNA NAVE A LA OTRA", o * ap(t, a_p - 0.1), y=190, px=54)
    hud_mision(lz, o)
    return lz


def f_luna(t):
    """Sin recarga, el viaje acaba cerca de la Tierra; con recarga, llega a la Luna."""
    t0, t1 = F0("futuro", 3) - 0.3, T1("futuro")
    a_c, a_l = ww("futuro", 3, "con"), ww("futuro", 3, "luna")
    k = pr(t, t0, t1)
    kc = e_inout(pr(t, a_c - 0.3, a_l + 0.4))
    foco = np.array([lerp(0, 88, kc), 0, 0])
    lz = L3(camara(foco, lerp(-16, 14, k), lerp(26, 15, k), lerp(110, 230, kc), 40, (0.5, 0.53)))
    o = ap(t, t0, 0.4)
    globo(lz, (0, 0, 0), 22.0, op=o, paso=30, op_costa=0.9)
    lz.linea(np.array(circulo3d(O3, nrm(np.array([0.15, -0.35, 1])), 29.0, n=120)), o, 2.4)
    PL = np.array([176.0, 0, 6.0])
    ol = o * ap(t, a_c - 0.2)
    if ol > 0.01:
        d = nrm(lz.cam.pos - PL)
        c = np.array(circulo3d(PL, d, 7.5, n=60))
        lz.relleno(c, 0.0)
        lz.linea(c, ol, 2.0)
        u = nrm(np.cross(Z, d)); v = np.cross(d, u)
        for i in range(9):
            r, q = 5.6 * math.sqrt(rnd(i, 1)), 2 * math.pi * rnd(i, 2)
            lz.linea(np.array(circulo3d(PL + d * 0.2 + u * r * math.cos(q) + v * r * math.sin(q), d, 0.5 + 1.2 * rnd(i, 3), n=18)), ol * 0.7, 1.0)
        us = np.linspace(0, 1, 120)
        P = np.array([[29 + 139 * w_, -26 * math.sin(math.pi * w_) , 10 * math.sin(math.pi * w_) + 4 * w_] for w_ in us])
        m = max(2, int(120 * kc))
        lz.linea(P[:m], ol, 3.0)
        x, y = lz.cam.px(P[m - 1])
        lz.c2(x, y, 8, ol, lleno=True)
        x, y = lz.cam.px(PL - Z * 10)
        lz.texto("LA LUNA", x, y + 36, 40, B, o * ap(t, a_l - 0.2), "mm", esp=0.08, fondo=True)
    q = (t * 0.55) % (2 * math.pi)
    C = np.array(circulo3d(O3, nrm(np.array([0.15, -0.35, 1])), 29.0, n=120))
    x, y = lz.cam.px(C[int(q / (2 * math.pi) * 119)])
    lz.c2(x, y, 7, o * (1 - ol), lleno=True)
    titulo(lz, "SIN RECARGA", "HASTA AQUÍ LLEGA", o * (1 - ap(t, a_c - 0.4)), y=190, px=56)
    titulo(lz, "CON RECARGA", "DISTANCIAS SIN ESCALA", ol, y=190, px=56)
    lz.texto("CONTRATO DE LA NASA: LLEVAR ASTRONAUTAS A LA LUNA", W / 2, 880, 30, SB_, o * ap(t, ww("futuro", 3, "contrato") - 0.3), "mm", esp=0.1, fondo=True)
    hud_mision(lz, o)
    return lz


# ================================================================== MONTAJE
def PLANOS():
    D = {"asc": -15.0, "sep": 133.0, "cap": 349.0, "orb": 499.0}
    ib, ic = F0("intento", 1) - 0.3, F0("intento", 2) - 0.3
    p = [(T0("intento"), i_fuga),
         (ib, rp("asc", 7.6, ib, "LUNES 21 DE DICIEMBRE", "SEGUNDO INTENTO", dt=D["asc"], zoom=1.24, cy=0.42)),
         (ic, rp("asc", 16.0, ic, None, None, dt=D["asc"], zoom=1.24)),
         (ww("intento", 2, "levantaron") - 0.2, rp("asc", 24.4, ww("intento", 2, "levantaron") - 0.2, "124 METROS", "33 MOTORES ENCENDIDOS",
                                                 dt=D["asc"], zoom=1.24))]
    s0, s3 = F0("segundo", 0) - 0.3, F0("segundo", 3) - 0.3
    sm = ww("segundo", 3, "media") - 0.9
    p += [(s0, rp("b22", 176.0, s0, "VUELO 15 · NOVIEMBRE", "SIN COMBUSTIBLE PARA VOLVER: AL MAR", zoom=2.2, cx=0.245, cy=0.44)),
          (F0("segundo", 1) - 0.3, s_segundo),
          (s3, rp("sep", 11.0, s3, "SEPARACIÓN EN CALIENTE", None, dt=D["sep"], zoom=1.24)),
          (sm, rp("sep", 34.0, sm, "MEDIA VUELTA", "EL PROPULSOR REGRESA A TEXAS", dt=D["sep"], zoom=2.4, cx=0.5, cy=0.30)),
          (F0("segundo", 4) - 0.3, s_regreso)]
    m0, m1, m4, m5 = F0("motor", 0) - 0.3, F0("motor", 1) - 0.3, F0("motor", 4) - 0.3, F0("motor", 5) - 0.3
    p += [(m0, rp("cap", 4.2, m0, "DE COLA Y SIN MOTORES", None, dt=D["cap"], zoom=1.24)),
          (m1, rp("cap", 15.0, m1, "ENCENDIDO DE ATERRIZAJE", None, dt=D["cap"], zoom=1.24)),
          (ww("motor", 1, "encendieron") - 0.5, m_relevo),
          (m4, rp("cap", 31.6, m4, "DE 5 MOTORES A 2", None, dt=D["cap"], zoom=1.24)),
          (m5, rp("cap", 97.0, m5, "ATRAPADO", "6 MINUTOS Y MEDIO DESPUÉS DE DESPEGAR", zoom=1.24))]
    p += [(T0("cuarta"), c_linea), (F0("cuarta", 1) - 0.3, c_version), (F0("cuarta", 2) - 0.3, c_racha)]
    r0 = T0("relevo")
    p += [(r0, rp("cap", 69.0, r0, "SIGUIENTE CITA: LA NAVE", "AL DÍA SIGUIENTE, EN LA MISMA TORRE", zoom=1.24)), (F0("relevo", 1) - 0.3, r_torre)]
    o0, o4 = T0("orbita"), F0("orbita", 4) - 0.3
    p += [(o0, rp("orb", 2.0, o0, "NAVE 43", "EN CAMINO A LA ÓRBITA", dt=D["orb"], zoom=1.24)),
          (ww("orbita", 0, "un solo") - 0.4, o_orbita), (F0("orbita", 1) - 0.3, o_dulces), (F0("orbita", 2) - 0.3, o_inspectores),
          (o4, rp("orb", 70.0, o4, "CASI UN DÍA EN ÓRBITA", "UNA VUELTA CADA 90 MINUTOS", zoom=1.24)),
          (ww("orbita", 4, "tres") - 0.4, o_desvios)]
    p += [(T0("futuro"), f_florida), (F0("futuro", 1) - 0.3, f_falta), (F0("futuro", 2) - 0.3, f_traspaso), (F0("futuro", 3) - 0.3, f_luna)]
    return p


def sfx():
    E = [("intento", 0, "fuga", 0, "whoosh", -10), ("intento", 0, "cancelo", 0, "pulso", -6), ("intento", 1, "cero", 0, "pulso", -8),
         ("segundo", 1, "segundo", 0, "hud", -6), ("segundo", 2, "veinticinco", 0, "pulso", -8), ("segundo", 4, "corto", 0, "hud", -8),
         ("segundo", 4, "completo", 0, "hud", -6), ("motor", 1, "doce", 0, "pulso", -8), ("motor", 2, "arranco", 0, "hud", -8),
         ("motor", 3, "escogio", 0, "tic", -6), ("motor", 3, "dejo", 0, "hud", -6), ("motor", 4, "brazos", 0, "brazos", -6),
         ("motor", 4, "cerro", 0, "toque", -8), ("cuarta", 0, "marzo", 0, "whoosh", -10), ("cuarta", 1, "alto", 0, "hud", -8),
         ("cuarta", 2, "cuatro", 0, "tic", -6), ("relevo", 1, "bajaron", 0, "brazos", -10), ("relevo", 2, "amanecer", 0, "whoosh", -10),
         ("orbita", 0, "veinte", 0, "hud", -8), ("orbita", 1, "solto", 0, "tic", -6), ("orbita", 3, "escudo", 0, "hud", -8),
         ("orbita", 5, "sigue", 0, "hud", -6), ("orbita", 5, "sigue", 1, "hud", -6), ("orbita", 5, "sigue", 2, "hud", -6),
         ("futuro", 0, "florida", 0, "whoosh", -10), ("futuro", 1, "motores", 0, "tic", -8), ("futuro", 2, "pasar", 0, "hud", -8),
         ("futuro", 3, "con", 0, "whoosh", -10)]
    v = []
    for e, f, w_, n, nom, db in E:
        try:
            v.append((ww(e, f, w_, n=n), nom, db, 0.0, None))
        except (KeyError, IndexError):
            print("sfx sin ancla:", e, f, w_)
    return v
