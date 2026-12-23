# -*- coding: utf-8 -*-
"""SFX sintetizados de corcho_botella, anclados a las mismas palabras que la animación (planos A-J). Propios: descorche (golpe seco +
resonancia del cuello + gas), siseo de gas, espuma, vidrio, metal, sable, borbotón, choque de copa. Nada reciclado de otra pista."""
import numpy as np

from sfx_proc import (SR, _rng, _t, barrido, bip, boing, bp, burbuja, destello, env, hp, lp, norm, osc, pop, rafaga_burbujas, ruido, signo, whoosh)
from sonidos_chile import bajon, barrer, congelar, ficha, papel_, plip, sello, tachon, termo_sube, tic_tac, tramo


def suma(dur, *capas):
    out = np.zeros(int(dur * SR), np.float32)
    for t, x in capas:
        i = int(t * SR)
        x = np.asarray(x, np.float32)[:max(0, len(out) - i)]
        out[i:i + len(x)] += x
    return out


def gas(dur=1.2, seed=0, f=3500):
    """Siseo de gas que sale y se apaga."""
    return norm(hp(ruido(dur, seed), f) * env(dur, 0.004, dur * 0.45), 0.5)


def descorche(seed=0, fuerza=1.0):
    """¡POP!: el tapón deja el cuello (clic), la botella resuena (400→250 Hz) y detrás sale el gas."""
    d = 0.22
    g = osc(barrido(560, 240, d), d) * env(d, 0.0015, 0.06) + 0.45 * osc(barrido(1150, 520, d), d) * env(d, 0.001, 0.03)
    s = osc(barrido(120, 48, 0.3), 0.3) * env(0.3, 0.002, 0.10)
    c = bp(ruido(0.03, seed), 900, 7000) * env(0.03, 0.0005, 0.010)
    return norm(suma(1.6, (0, 0.9 * g), (0, 0.8 * s * fuerza), (0, 0.9 * c), (0.015, 0.30 * gas(1.5, seed + 1, 2500))), 0.95)


def espuma(dur=2.0, seed=0):
    """Chorro de espuma: agua con aire + borbotones."""
    x = bp(ruido(dur, seed), 700, 7000) * env(dur, 0.05, dur * 0.6, 2.0)
    r = _rng(seed)
    return norm(suma(dur, (0, x * 0.6), *[(r.uniform(0, dur * 0.7), burbuja(seed + k, r.uniform(0.7, 1.6)) * 0.35) for k in range(int(dur * 14))]), 0.6)


def vidrio(seed=0, f=1900, dur=0.9):
    """Toque de vidrio (copa, botella): parciales de campana."""
    return norm(sum(osc(f * m, dur) * env(dur, 0.001, dur * 0.35 / (1 + k)) / (1 + 0.8 * k) for k, m in enumerate((1, 2.32, 4.25, 6.63))), 0.45)


def rompe(seed=0):
    """Vidrio que revienta: golpe + lluvia de trocitos."""
    r = _rng(seed)
    return norm(suma(1.3, (0, sello(seed) * 0.6), (0, hp(ruido(0.25, seed), 2500) * env(0.25, 0.001, 0.09)),
                     *[(0.03 + r.uniform(0, 0.8) ** 1.5, vidrio(seed + k, r.uniform(2400, 5200), 0.25) * r.uniform(0.15, 0.6)) for k in range(16)]), 0.7)


def metal(seed=0, f=2700, dur=0.5):
    """Alambre, cuchara, ficha metálica."""
    return norm(sum(osc(f * m, dur) * env(dur, 0.001, dur * 0.3 / (1 + k)) / (1 + k) for k, m in enumerate((1, 1.51, 2.14, 3.3))), 0.4)


def alambre(dur=1.0, seed=0):
    """Alambrito que se desenrosca: chirridos cortos."""
    return norm(suma(dur, *[(k * dur / 7, metal(seed + k, 1900 + 230 * (k % 3), 0.12) * 0.7) for k in range(6)]), 0.35)


def sable(dur=0.55, seed=0):
    """Hoja que se desliza por el vidrio."""
    f = barrido(2600, 5200, dur)
    return norm(osc(f, dur) * 0.25 * env(dur, 0.05, dur * 0.5) + hp(ruido(dur, seed), 4500) * env(dur, 0.08, dur * 0.4) * 0.5, 0.35)


def borboton(n=8, seed=0, dur=1.2):
    return tramo(rafaga_burbujas(n, seed, dur), 0.05)


def fiesta(dur, seed=0):
    """Cama del comedor: rumor cálido muy bajo + copas lejanas."""
    r = _rng(seed)
    return norm(suma(dur, (0, lp(ruido(dur, seed), 260, 2) * 0.35), *[(r.uniform(0.5, dur - 1), vidrio(seed + k, r.uniform(1700, 2600)) * 0.05) for k in range(int(dur / 5))]), 0.30)


def pistas():
    import plano_a as A, plano_b as B, plano_c as C, plano_d as D, plano_e as E, plano_f as F, plano_g as G, plano_h as Hh, plano_i as I, plano_j as J
    from comun import TOTAL
    ev = []

    def a(t, x, v=0.6, pan=0.0):
        ev.append((max(0.0, t), x, v, pan))

    def cama(t0, t1, seed, v=0.20):
        a(t0, tramo(fiesta(t1 - t0, seed), 0.8), v)

    def cartel(t, k=0, pan=0.0):
        a(t - 0.05, ficha(900 + k, 620 + 60 * (k % 5)), 0.32, pan)

    cama(0.0, C.T_INI, 1)
    cama(D.T_INI, G.T_INI, 2)
    cama(Hh.T_INI, I.T_INI, 3)
    cama(J.T_INI, TOTAL, 4)
    a(C.T_INI, tramo(lp(ruido(D.T_INI - C.T_INI, 5), 160, 2) * 1.2, 0.8), 0.25)
    a(G.T_INI, tramo(lp(ruido(Hh.T_INI - G.T_INI, 6), 380, 3) * 1.6, 0.6), 0.28)
    # A · gancho
    a(0.05, vidrio(10, 1500), 0.4)
    a(A.tPres - 0.2, termo_sube(0.9, 11, 260, 900), 0.4)
    cartel(A.tLlan, 1, 0.4)
    a(A.tCor, boing(12, 280, 560, 0.3), 0.45)
    a(A.tAla, metal(13), 0.5)
    a(A.tSale, descorche(14, 0.8), 0.75)
    a(A.tPar, pop(15, 1500, 900, 0.08), 0.35)
    a(A.tEnf, congelar(16), 0.35, 0.3)
    a(A.tRec, destello(17), 0.4)
    a(A.tQue, signo(18), 0.45)
    a(A.tKuri - 0.1, bip(19), 0.40, 0.2)
    a(A.tMet - 0.1, whoosh(0.8, 20, 1800, 250), 0.45)
    a(A.tCuc, metal(21, 2300, 0.8), 0.5)
    a(A.tPelo - 0.15, boing(22, 420, 900, 0.35), 0.5, 0.3)
    # B · dentro
    a(B.T_INI, whoosh(0.7, 30, 300, 1500), 0.35)
    for k, tk in enumerate((B.tSid, B.tCav, B.tCha)):
        a(tk - 0.05, vidrio(31 + k, 1500 + 260 * k), 0.38, (-0.4, 0, 0.4)[k])
    a(B.tGas - 0.1, borboton(8, 34, 1.2), 0.35)
    a(B.tAzu, plip(35, 1200), 0.35, 0.3)
    a(B.tCaf, plip(36, 700), 0.35, 0.4)
    a(B.tDon, signo(37), 0.4)
    for k in range(5):
        a(B.tLev + 0.12 * k, pop(38 + k, 600 + 90 * k, 420, 0.09), 0.32, -0.4 + 0.2 * k)
    for k in range(4):
        a(B.tCom + 0.22 * k, bp(ruido(0.07, 45 + k), 900, 3200) * env(0.07, 0.002, 0.03), 0.6, 0.2)
    a(B.tSue, borboton(12, 50, 1.4), 0.4)
    a(B.tSal, tachon(51), 0.4)
    a(B.tPre, gas(0.9, 52), 0.38, -0.3)
    for k in range(5):
        a(B.tCin + 0.09 * k, burbuja(53 + k, 1.1), 0.4, -0.5 + 0.2 * k)
    for k in range(7):
        a(B.tSie + 0.10 * k, vidrio(60 + k, 1300 + 110 * k, 0.4), 0.30, -0.6 + 0.2 * k)
    a(B.tApr, whoosh(0.6, 68, 2000, 350), 0.45)
    a(B.tApr + 0.45, sello(69), 0.45)
    a(B.tEmp, boing(70, 200, 420, 0.4), 0.4)
    a(B.tDie, sello(71), 0.6)
    a(B.tJau, metal(72), 0.5)
    a(B.tAdo, tachon(73), 0.35)
    a(B.tCar, metal(74, 900, 0.9), 0.55)
    # C · bodega
    a(C.tSig, papel_(80), 0.35)
    for k, (x, z, s, tk) in enumerate(C.BOTS):
        a(tk, rompe(81 + k), 0.6, x / 700)
        a(tk + 0.05, espuma(0.9, 84 + k), 0.3, x / 700)
    a(C.tTra, boing(88, 260, 420, 0.3), 0.3)
    a(C.tCar, metal(89, 1100, 0.6), 0.5)
    # D · pop
    a(D.T_INI, whoosh(0.6, 100, 300, 1500), 0.3)
    a(D.tFue - 0.1, alambre(max(0.6, D.tAla - D.tFue + 0.1), 101), 0.5)
    a(D.tAla, whoosh(0.5, 102, 800, 3000), 0.4, -0.5)
    a(D.tPop - 0.02, descorche(103, 1.2), 1.25)
    a(D.tPop + 0.75, tramo(lp(whoosh(2.4, 104, 700, 160), 900) * 1.5, 0.2), 0.5)
    for k, (tk, pn) in enumerate(((D.tCua, -0.4), (D.tCin, 0.4))):
        a(tk - 0.12, descorche(105 + k, 0.7 + 0.3 * k), 0.55, pn)
        a(tk, termo_sube(0.5, 107 + k, 500, 1100 + 500 * k), 0.28, pn)
    a(D.tFri - 0.15, plip(109, 1900), 0.35, -0.4)
    a(D.tKok - 0.35, papel_(110), 0.4, -0.4)
    a(D.tMun - 0.25, whoosh(0.6, 111, 600, 2200), 0.45)
    a(D.tMun + 0.42, boing(112, 260, 420, 0.25), 0.4, 0.4)
    a(D.tPue - 0.5, sello(113), 0.45, 0.4)
    cartel(D.tPue, 2, 0.4)
    a(D.tC5 - 0.4, whoosh(0.4, 114, 500, 1800), 0.35)
    cartel(D.tC5, 3, 0.3)
    a(D.tDet, descorche(115, 1.0), 0.6)
    a(D.tDet + 0.05, tramo(gas(max(1.5, D.tF4 - D.tDet - 0.2), 116, 1800), 0.15), 0.35)
    a(D.tSon, norm(suma(0.9, (0, sello(117)), (0.03, lp(ruido(0.8, 117), 300, 2) * env(0.8, 0.002, 0.3) * 2)), 0.9), 0.6)
    a(D.tCoh - 0.2, tramo(norm(lp(ruido(2.0, 118), 700, 2), 0.6), 0.4), 0.35, 0.5)
    a(D.tF4 - 0.1, whoosh(0.8, 119, 300, 2400), 0.45)
    a(D.tCon - 0.1, congelar(120), 0.55)
    for k in range(6):
        a(D.tCon + 0.15 * k, plip(121 + k, 2100 + 180 * k), 0.25, (-0.4, 0.4)[k % 2])
    a(D.tVei, termo_sube(max(0.6, D.tNov - D.tVei), 128, 1500, 240), 0.45, 0.4)
    a(D.tNov, sello(129), 0.5)
    a(D.tHie, destello(130), 0.35)
    a(D.tCri, destello(131), 0.3, 0.3)
    a(D.tAzu - 0.2, papel_(132), 0.3, 0.5)
    a(D.tCie - 0.3, whoosh(0.6, 133, 400, 1200), 0.3, -0.4)
    a(D.tBlF - 0.2, papel_(134), 0.3, -0.5)
    a(D.tFat - 0.35, papel_(135), 0.4, -0.4)
    a(D.tFat + 0.4, signo(136), 0.35, 0.4)
    a(D.tBut - 0.3, boing(137, 180, 320, 0.35), 0.45, 0.4)
    a(D.tNub - 0.3, papel_(138), 0.35, -0.3)
    # E · ojo
    a(E.tCara - 0.8, descorche(150, 0.8), 0.6, -0.6)
    a(E.tCara - 0.7, tramo(whoosh(max(1.0, E.tPar - E.tCara), 151, 300, 1500), 0.2), 0.35)
    cartel(E.tMen, 4)
    a(E.tPar, bajon(152), 0.35)
    a(E.tFri - 0.3, suma(0.6, *[(0.07 * k, vidrio(153 + k, 2300 + 300 * k, 0.25) * 0.7) for k in range(5)]), 0.5)
    a(E.tInc - 0.4, whoosh(0.6, 158, 300, 900), 0.35)
    cartel(E.tInc + 0.2, 5, 0.3)
    a(E.tNad, tachon(159), 0.4, 0.5)
    a(E.tMan - 0.3, whoosh(0.4, 160, 1200, 400), 0.35, 0.4)
    a(E.tTra - 0.3, barrer(0.5, 161), 0.35, 0.3)
    a(E.tGir - 0.1, norm(suma(0.9, *[(0.13 * k, bp(ruido(0.09, 162 + k), 500, 1700) * env(0.09, 0.01, 0.05)) for k in range(6)]), 0.5), 0.45)
    a(E.tSus - 0.1, tramo(gas(1.6, 170, 3800), 0.12), 0.75)
    a(E.tTro - 0.05, descorche(171, 1.0), 0.55, -0.4)
    a(E.tTro + 0.15, tachon(172), 0.4, -0.4)
    a(E.tBra - 0.35, papel_(173), 0.4, -0.4)
    a(E.tAnt - 0.5, sello(174), 0.35, 0.5)
    a(E.tDa - 0.1, whoosh(0.5, 175, 500, 2400), 0.45)
    a(E.tDa + 0.45, metal(176, 700, 0.8), 0.6, 0.5)
    a(E.tSab - 0.4, sable(0.8, 177), 0.5, -0.3)
    a(E.tCor - 0.5, sable(0.6, 178), 0.4)
    a(E.tGol, norm(suma(1.6, (0, rompe(179)), (0.0, descorche(180, 1.0) * 0.8)), 0.95), 0.9, 0.2)
    a(E.tPre, gas(1.0, 181, 2200), 0.4)
    a(E.tMig - 0.35, papel_(182), 0.4, -0.4)
    for k in range(4):
        a(E.tEsp - 0.3 + 0.45 * k, sable(0.35, 183 + k), 0.35, 0.3)
    # F-G · copa y fibra
    a(F.T_INI + 0.1, borboton(14, 200, 1.6), 0.4)
    a(F.tVes, vidrio(201, 2100), 0.4)
    a(F.tVid, tachon(202), 0.35)
    a(F.tPel - 0.2, whoosh(1.0, 203, 1600, 250), 0.45)
    a(F.tPel + 0.1, boing(204, 500, 900, 0.25), 0.35)
    cartel(G.tPop, 6)
    a(G.tBol, pop(210, 700, 380, 0.14), 0.45)
    a(G.tMet, borboton(6, 211, 0.9), 0.3, -0.4)
    a(G.tCre, termo_sube(0.7, 212, 300, 700), 0.3)
    n0, t = 0, G.tMet
    while t < Hh.T_INI:
        n = int(G._fase(t))
        if n > n0:
            a(t, burbuja(220 + n, 0.9), 0.55 if n < 4 else 0.28, 0.4)
            n0 = n
        t += 1 / 48
    cartel(G.tTre, 7, -0.2)
    # H
    a(Hh.tRau - 0.35, papel_(300), 0.4, -0.4)
    a(Hh.tEsc - 0.45, whoosh(0.35, 301, 1500, 500), 0.35)
    a(Hh.tEsc + 0.02, norm(suma(0.4, (0, plip(302, 500)), (0.02, bp(ruido(0.12, 302), 700, 3000) * env(0.12, 0.002, 0.05) * 0.6)), 0.7), 0.7)
    a(Hh.tMuy, bajon(303), 0.3)
    a(Hh.tCop - 0.2, vidrio(304, 1700), 0.45, 0.4)
    a(Hh.tCop, whoosh(0.5, 305, 400, 1600), 0.35, 0.4)
    a(Hh.tF3, borboton(20, 306, 2.0), 0.4)
    a(Hh.tMil, destello(307), 0.4)
    for k in range(12):
        a(Hh.tRev + 0.2 * k, plip(308 + k, 1500 + 170 * (k % 5)), 0.28, (-0.3, 0.3)[k % 2])
    a(Hh.tNar, norm(suma(0.6, (0, bp(ruido(0.4, 321), 900, 5000) * env(0.4, 0.01, 0.12)), (0, osc(barrido(420, 180, 0.3), 0.3, "tri") * env(0.3, 0.005, 0.1) * 0.5)), 0.6), 0.45, 0.2)
    for k in range(6):
        a(Hh.tAgi - 0.2 + 0.19 * k, norm(bp(ruido(0.15, 330 + k), 300, 1500) * env(0.15, 0.02, 0.06), 0.6), 0.45, (-0.3, 0.3)[k % 2])
    a(Hh.tLle - 0.3, borboton(18, 340, 1.6), 0.45)
    cartel(Hh.tPue, 8, -0.3)
    a(Hh.tAbr + 0.1, descorche(341, 1.2), 1.0)
    a(Hh.tAbr + 0.15, tramo(espuma(max(2.0, I.T_INI - Hh.tAbr), 342), 0.2), 0.6)
    # I · cuchara
    a(I.tCuc, metal(400, 2300, 0.9), 0.5)
    a(I.tCue + 0.08, metal(401, 3100, 0.5), 0.5)
    a(I.tGas - 0.2, gas(1.4, 402), 0.35)
    cartel(I.tNov, 9)
    a(I.tAbi, vidrio(403, 1400, 0.5), 0.4, -0.6)
    a(I.tPla, metal(404, 2500, 0.6), 0.45, -0.2)
    a(I.tAce, metal(405, 2100, 0.6), 0.45, 0.2)
    a(I.tTap, norm(suma(0.3, (0, sello(406)[:int(0.25 * SR)]), (0.05, metal(406, 1500, 0.2) * 0.4)), 0.8), 0.5, 0.6)
    a(I.tDos - 0.5, tic_tac(1.2, 407), 0.45)
    a(I.tDos, papel_(408), 0.35)
    a(I.tMit - 0.6, termo_sube(0.6, 409, 900, 300), 0.4, -0.6)
    a(I.tTam - 0.1, termo_sube(0.7, 410, 900, 300), 0.4)
    a(I.tTam + 0.5, bajon(411), 0.4)
    a(I.tDec, destello(412), 0.45, 0.5)
    a(I.tNad, sello(413), 0.6)
    a(I.tRef - 0.3, whoosh(0.7, 414, 300, 1300), 0.4, 0.4)
    a(I.tRef, tramo(norm(osc(100, 2.5) * 0.4 + osc(50, 2.5) * 0.5, 0.4), 0.4), 0.35, 0.3)
    a(I.tRef + 0.1, destello(415), 0.4, 0.4)
    a(I.tDes, borboton(4, 416, 1.4), 0.4)
    a(I.tRhi - 0.35, papel_(417), 0.4, -0.4)
    for k in range(4):
        a(I.tFra + 0.16 * k, norm(bp(ruido(0.09, 418 + k), 180, 5000) * env(0.09, 0.001, 0.05), 0.5), 0.35, 0.3)
    a(I.tTpn - 0.2, pop(425, 500, 300, 0.12), 0.45, 0.5)
    a(I.tCu4, tachon(426), 0.4)
    # J · cierre
    a(J.tMuc - 0.2, gas(0.7, 500), 0.35, -0.6)
    a(J.tCor - 0.2, boing(501, 260, 520, 0.3), 0.4, -0.2)
    a(J.tFri - 0.2, plip(502, 2300), 0.4, 0.2)
    a(J.tCuc - 0.2, metal(503, 2300, 0.7), 0.45, 0.6)
    a(J.tNad, tachon(504), 0.4, 0.6)
    a(J.tCha - 0.35, papel_(505), 0.4, -0.4)
    a(J.tNo - 0.05, sello(506), 0.6, 0.4)
    a(J.tPer + 0.4, destello(507), 0.35, 0.4)
    a(J.tCas, metal(508, 2300, 0.7), 0.4)
    a(J.tDon - 0.1, descorche(509, 0.8), 0.6)
    a(J.tUlt, boing(510, 300, 700, 0.3), 0.5, 0.4)
    a(J.tSus, pop(511, 900, 420, 0.16), 0.6)
    a(J.tSus + 0.05, bip(512), 0.35, 0.3)
    a(J.tCom, vidrio(513, 1900), 0.5)
    a(J.tCom + 0.1, vidrio(514, 2350), 0.4, 0.2)
    a(J.tGua, metal(515, 2500, 0.8), 0.35, -0.5)
    a(TOTAL - 2.2, borboton(16, 516, 2.0), 0.35)
    return [e for e in ev if e[0] < TOTAL]
