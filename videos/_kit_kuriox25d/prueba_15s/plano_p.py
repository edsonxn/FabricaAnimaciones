# -*- coding: utf-8 -*-
"""PLANO ÚNICO de la prueba 2.5D (palomita), un solo plano secuencia con la cámara viajando entre hojas pintadas:
  1 «¿Por qué revienta una palomita?»   multiplano: granos a 5 profundidades, la cámara se desliza (parallax), palomitas que
                                         revientan al fondo, «?» sobre el grano héroe
  2 «Abramos un grano. Bajo la cáscara»  los demás se apartan, la cámara orbita a 3/4 y el grano se ABRE en vista explosionada:
                                         la media cáscara gira como puerta (bisagra con canto), la otra se va atrás; Kuri alumbra
  3 «guarda agua: casi el 14 %»          la cámara entra entre las capas; gotas a distintas profundidades; disco 14 % que se voltea
  4 «A 180 grados… vapor»                se cierra, termómetro sube, el fuego ilumina las capas desde abajo, vapor por las juntas
  5 «la cáscara revienta… ¡espuma!»      las medias cáscaras salen girando en 3D, la espuma crece hacia la cámara, ¡POP!"""
import math

import numpy as np

import acuarela25d as D
import piezas_palomita as P
from acuarela import brillo, clamp, e_back, e_in, e_out, lerp, pr, rgb, suave
from comun import TOTAL, ww

G = "palomita"
tPor, tRevienta, tPalomita = ww(G, 0, "por"), ww(G, 0, "revienta"), ww(G, 0, "palomita")
tAbramos, tGrano = ww(G, 0, "abramos"), ww(G, 0, "grano")
tBajo, tCascara, tGuarda, tAgua, tCatorce = ww(G, 1, "bajo"), ww(G, 1, "cascara"), ww(G, 1, "guarda"), ww(G, 1, "agua"), ww(G, 1, "catorce")
t180, tGrados, tVapor = ww(G, 2, "ciento"), ww(G, 2, "grados"), ww(G, 2, "vapor")
tRev2, tAlmidon, tInfla, tEspuma = ww(G, 2, "revienta"), ww(G, 2, "almidon"), ww(G, 2, "infla"), ww(G, 2, "espuma")

HO = dict(
    fondo=D.Hoja("fondo", P.fondo_cocina, hierve=False),
    sarten=D.Hoja("sarten", P.sarten),
    grano=D.Hoja("grano", P.grano),
    ci=D.Hoja("ci", lambda im, t: P.cascara(im, t, -1)),
    cd=D.Hoja("cd", lambda im, t: P.cascara(im, t, 1)),
    endo=D.Hoja("endo", P.endospermo),
    germ=D.Hoja("germ", P.germen),
    gota=D.Hoja("gota", P.gota_agua),
    vapor=D.Hoja("vapor", P.vapor_bola),
    pal=D.Hoja("pal", P.palomita),
    llama=D.Hoja("llama", P.llama_luz, hierve=False),
    pastel=D.Hoja("pastel", P.pastel, clave=lambda t: int(round(10 * e_out(pr(t, tCatorce - 0.1, tCatorce + 0.6))))),
    termo=D.Hoja("termo", P.termometro, clave=lambda t: int(round(12 * e_out(pr(t, t180 - 0.2, tGrados + 0.2))))),
    preg=D.Hoja("preg", P.letrero("?", 150, rgb("5aa9de"), 3)),
    cas=D.Hoja("cas", P.letrero("CÁSCARA", 84, P.AMBAR_OSC, 4)),
    pop=D.Hoja("pop", P.letrero("¡POP!", 210, rgb("e0574a"), 5)),
    kuri=D.Hoja("kuri", P.kuri_hoja(["normal", "feliz", "susto"]),
                clave=lambda t: 1 if t > tEspuma + 0.3 else 2 if t > tRev2 - 0.05 else (1 if tAgua < t < t180 else 0)),
)

# granos del multiplano (x, y, z, giro, escala, semilla de salto); los que revientan al fondo: (índice, tiempo)
FONDO_POP = [(-950, -120, 480, tEspuma + 0.25, 0.95, 20), (1000, 260, 400, tEspuma + 0.65, 0.9, -30),
             (-700, 420, 300, tEspuma + 1.05, 0.8, 60), (1150, -150, 560, tEspuma + 1.4, 0.95, -10),
             (150, 560, 650, tEspuma + 1.75, 0.9, 110)]
PISO = 175                         # el fondo de la sartén (los granos se apoyan en él: y = PISO - 150·escala)
GRANOS = [(-760, 1100, 30, 0.85, 1), (620, 1000, -40, 0.85, 2), (-150, 900, 70, 0.8, 3), (460, 600, -20, 0.8, 4),
          (-560, 450, 15, 0.8, 5), (250, 330, 50, 0.75, 6), (-330, 200, -60, 0.75, 7), (-620, -300, 35, 0.7, 8),
          (520, -380, -25, 0.7, 9), (80, 750, 10, 0.8, 10)]
REVIENTAN = {0: tRevienta - 0.05, 1: tPalomita + 0.05, 3: tPalomita + 0.45}


def _salto(t, seed):
    """Brinquitos de grano en sartén caliente (aplastar y estirar al caer)."""
    u = (t * 1.3 + seed * 0.37) % 1.0
    h = 4 * u * (1 - u) if u < 0.35 / 0.35 else 0
    h = max(0.0, math.sin(min(u, 0.3) / 0.3 * math.pi)) if u < 0.3 else 0.0
    return -26 * h, 1 + 0.08 * (1 - h) * (u >= 0.3 and u < 0.36)


def camara(t):
    cl = [
        (0.0, (-420, -560, -1500), (-160, 60, 300), D.F),                # desde arriba: se ve la sartén como suelo
        (tAbramos - 0.2, (160, -420, -1250), (40, 20, 100), D.F),
        (tBajo + 0.1, (600, -220, -1000), (-20, 0, 0), D.F),             # órbita a 3/4 por la derecha: la puerta abre a la izq.
        (tAgua - 0.15, (430, -120, -780), (-30, -10, 0), D.F),
        (tCatorce + 0.5, (340, -80, -720), (120, -10, 0), D.F),          # entre las capas, con el 14 % a la derecha
        (t180 + 0.25, (330, -160, -1050), (90, 0, 0), D.F),             # se aleja: grano entreabierto + termómetro
        (tRev2 - 0.1, (240, -120, -900), (60, 0, 0), D.F),
        (tEspuma + 0.3, (-60, -80, -1550), (40, -40, 0), D.F),
        (TOTAL, (300, -40, -1420), (60, -30, 0), D.F),                  # deriva lateral: el parallax separa las capas
    ]
    c = D.camara_claves(t, cl, apertura=7.0, bruma=(1100, 3200, P.PAPEL_COL, 0.55))
    sac = 26 * math.exp(-max(0.0, t - tRev2) * 5) * (t > tRev2)          # sacudida del reventón
    if sac > 0.5:
        c = D.Camara(c.pos + (sac * math.sin(t * 91), sac * math.cos(t * 73), 0), c.mira, c.lente, apertura=c.apertura,
                     bruma=c.bruma)
    return c


def luz(t):
    calor = suave(pr(t, t180 - 0.3, tVapor)) * (1 - 0.5 * suave(pr(t, tRev2 + 0.3, tEspuma)))
    focos = [((0, 420, -180), (1.0, 0.45, 0.12), 0.2 + 1.1 * calor, 700)]
    k = suave(pr(t, tAbramos, tBajo)) * (1 - suave(pr(t, t180 - 0.2, t180 + 0.4)))
    if k > 0:                                                           # la lámpara de Kuri pinta de turquesa lo que tiene cerca
        kx, ky, kz = _kuri_pos(t)
        focos.append(((kx + 40, ky - 60, kz), (0.25, 0.85, 0.8), 0.55 * k, 520))
    return D.Luz(dir=(-0.5, 0.45, 0.75), amb=0.8, dif=0.3, focos=focos, sombra=0.42)


def _kuri_pos(t):
    u = e_back(pr(t, tAbramos + 0.1, tBajo + 0.2))
    x = lerp(-1100, -270, u) + 10 * math.sin(t * 2.1)
    y = lerp(60, -90, u) + 12 * math.sin(t * 2.7)
    sale = e_in(pr(t, t180 - 0.1, t180 + 0.6))
    if t < tRev2 + 0.2:
        return lerp(x, -1250, sale), y, -150
    vuelve = e_back(pr(t, tRev2 + 0.2, tRev2 + 0.9))               # regresa asustado al reventón
    return lerp(-1250, -470, vuelve), lerp(-200, -250, vuelve) + 12 * math.sin(t * 2.7), -150
    return x, y, -200


def poses(t):
    L = [HO["fondo"].en(0, -150, 3200, 5.0, sombra=0, luz=False, orden=-2)]
    aparta = e_in(pr(t, tAbramos - 0.1, tAbramos + 0.7))
    # 1 · multiplano de granos
    # la sartén se queda de SUELO todo el video (el crítico a ciegas: «flotan sobre papel vacío»): baja un poco al abrirse el grano
    L.append(HO["sarten"].en(0, PISO + 150 * aparta, 350 + 520 * aparta, 2.2, rx=-90, sombra=0, orden=-1))
    if aparta < 1:
        for i, (x, z, g, s, sd) in enumerate(GRANOS):
            y = PISO - 150 * s
            dy, st = _salto(t, sd)
            x2, y2 = x * (1 + 1.4 * aparta), y + 300 * aparta
            tr = REVIENTAN.get(i)
            if tr is not None and t > tr:
                u = e_back(pr(t, tr, tr + 0.35), 2.4)
                L.append(HO["pal"].en(x2, y2 - 40 * u, z, s * 0.55 * u + 0.05, rz=g * 0.3, alfa=1 - aparta, sombra=90))
                if t < tr + 0.5:
                    L.append(HO["vapor"].en(x2 + 60, y2 - 120 * pr(t, tr, tr + 0.5), z - 40, 1.4 * s, alfa=(1 - pr(t, tr, tr + 0.5)) * (1 - aparta), sombra=0))
                continue
            L.append(HO["grano"].en(x2, y2 + dy, z, s * st, rz=g * 0.25 + 8 * math.sin(t * 2 + sd), ry=18 * math.sin(t * 1.3 + sd),
                                    alfa=1 - aparta, sombra=40, grosor=10))
    # 2-5 · el grano héroe
    # al calentarse se cierra A MEDIAS: se sigue viendo por dentro cómo el agua se vuelve vapor (lo que dice la voz, se ve)
    abre = e_back(pr(t, tAbramos + 0.25, tBajo + 0.1), 1.3) * (1 - 0.5 * e_back(pr(t, t180 - 0.1, t180 + 0.35), 1.2))
    sep = e_out(pr(t, tAbramos + 0.15, tAbramos + 0.75)) * (1 - 0.55 * e_out(pr(t, t180 - 0.1, t180 + 0.35)))
    rev = pr(t, tRev2 - 0.05, tRev2 + 0.9)
    hinch = 1 + 0.06 * suave(pr(t, tVapor - 0.3, tRev2)) + 0.025 * math.sin(t * 40) * suave(pr(t, tVapor, tRev2)) * (rev == 0)
    tiembla = 6 * suave(pr(t, tGrados, tRev2)) * math.sin(t * 57) * (rev == 0)
    S = 1.25 * hinch
    if t < tAbramos + 0.15:                                             # entero mientras habla del grano
        dy, _ = _salto(t, 0)
        L.append(HO["grano"].en(0, PISO - 172 + dy * 0.5, 0, 1.15, ry=14 * math.sin(t * 1.6), rz=6 * math.sin(t * 1.1), grosor=16, sombra=80))
        q = e_back(pr(t, tPalomita - 0.15, tPalomita + 0.2), 2.2) * (1 - pr(t, tAbramos - 0.2, tAbramos + 0.1))
        if q > 0:
            L.append(HO["preg"].en(150, -230 - 12 * math.sin(t * 4), -120, q, rz=12, sombra=40))
    elif rev == 0 or t < tRev2 + 0.05:
        # vista explosionada: la cáscara izquierda es una puerta con bisagra en el corte (ancla = centro del grano)
        L.append(HO["cd"].en(tiembla, 0, 150 * sep, S, rz=tiembla * 0.4, grosor=18, sombra=70))
        L.append(HO["germ"].en(tiembla, 0, -40 * sep - 6, S, sombra=30))
        L.append(HO["endo"].en(tiembla, 0, 0, S, sombra=60))
        for k, (gx, gy, gz, gs) in enumerate([(-40, -60, -30, 1.1), (30, 10, 20, 0.9), (-10, 90, -60, 0.8), (45, -100, 40, 0.7),
                                              (-55, 30, 50, 0.75)]):
            u = e_back(pr(t, tAgua - 0.1 + 0.08 * k, tAgua + 0.25 + 0.08 * k), 2.0)
            hv = e_out(pr(t, tVapor - 0.35 + 0.07 * k, tVapor + 0.25 + 0.07 * k))      # la gota se vuelve burbuja de vapor
            if u > 0 and sep > 0.05:
                px, py, pz = gx * S + tiembla, gy * S + 5 * math.sin(t * 3 + k) - 30 * hv, (gz - 70) * sep
                if hv < 1:
                    L.append(HO["gota"].en(px, py, pz, gs * u * (1 - hv), sombra=25))
                if hv > 0:
                    w = 1 + 0.12 * math.sin(t * 14 + k)
                    L.append(HO["vapor"].en(px, py, pz - 5, gs * (0.5 + 1.1 * hv) * w, alfa=min(1, hv * 2), sombra=20, luz=False))
        L.append(HO["ci"].en(tiembla, 0, -150 * sep, S, ry=-72 * abre, rz=tiembla * 0.4, grosor=18, sombra=70))
        q = e_back(pr(t, tCascara - 0.15, tCascara + 0.2), 2.0) * (1 - pr(t, tGuarda + 0.2, tGuarda + 0.5))
        if q > 0:
            L.append(HO["cas"].en(-120, -270, -190, 0.7 * q, ry=-10, rz=-6, sombra=50))
        # vapor que se escapa por las juntas
        v = pr(t, tVapor - 0.3, tRev2 + 0.2)
        for k in range(6):
            u = (t * 1.6 + k / 6) % 1
            if v > 0:
                x0 = (-1 if k % 2 else 1) * (70 + 30 * u) * S
                L.append(HO["vapor"].en(x0 + 15 * math.sin(t * 5 + k), -150 * S - 220 * u, -60, (0.6 + 0.9 * u) * v,
                                        alfa=(1 - u) * v, sombra=0, luz=False))
    else:
        u = e_out(rev)
        L.append(HO["ci"].en(lerp(0, -780, u), lerp(0, -260, u) + 500 * u * u, lerp(0, -520, u), S, ry=-40 - 300 * u,
                             rz=-160 * u, grosor=18, sombra=60, alfa=1 - pr(t, tRev2 + 0.6, tRev2 + 0.9)))
        L.append(HO["cd"].en(lerp(0, 760, u), lerp(0, -220, u) + 460 * u * u, lerp(0, -300, u), S, ry=280 * u, rz=140 * u,
                             grosor=18, sombra=60, alfa=1 - pr(t, tRev2 + 0.6, tRev2 + 0.9)))
    if t > tRev2 - 0.05:
        g = e_back(pr(t, tRev2 - 0.05, tInfla + 0.15), 1.6)
        asienta = e_back(pr(t, tEspuma - 0.1, tEspuma + 0.3), 3.0)
        sq = 1 + 0.08 * math.sin(pr(t, tEspuma - 0.1, tEspuma + 0.4) * math.pi * 2) * (1 - pr(t, tEspuma, tEspuma + 0.6))
        L.append(HO["pal"].en(0, -20 * g, -120 * g, 0.15 + 0.95 * g * sq, ry=lerp(70, 0, g) + 10 * math.sin(t * 1.2),
                              rz=lerp(-40, 0, g), grosor=26 * g, sombra=120))
        for k in range(8):                                              # bocanadas de vapor del reventón
            u = pr(t, tRev2, tRev2 + 1.0)
            a = k / 8 * 2 * math.pi + 0.3
            if 0 < u < 1:
                L.append(HO["vapor"].en(math.cos(a) * 520 * e_out(u), math.sin(a) * 340 * e_out(u) - 80, -150 + 40 * math.sin(a),
                                        1.2 + 1.6 * u, alfa=1 - u, sombra=0, luz=False))
        pq = e_back(pr(t, tRev2 + 0.05, tRev2 + 0.35), 2.2)
        if pq > 0:
            L.append(HO["pop"].en(470, -250, -60, pq * 0.7, rz=-10 + 3 * math.sin(t * 9), sombra=90))
    for (px, py, pz, tp, pe, pr0) in FONDO_POP:
        gp = e_back(pr(t, tp, tp + 0.3), 2.4)
        if gp > 0:
            sal = 90 * math.sin(pr(t, tp, tp + 0.5) * math.pi) * (t < tp + 0.5)
            L.append(HO["pal"].en(px, py - sal, pz, pe * gp, rz=pr0 + 8 * math.sin(t * 1.7 + pz), ry=20 * math.sin(t + px),
                                  grosor=12, sombra=60))
    # el 14 % (Gökmen 2004): disco que se voltea en el espacio
    f = e_back(pr(t, tCatorce - 0.25, tCatorce + 0.25), 1.4)
    fo = e_in(pr(t, t180 - 0.7, t180 - 0.15))                          # sale volando hacia arriba ANTES de que entre el termómetro
    if f > 0 and fo < 1:
        L.append(HO["pastel"].en(390 + 120 * fo, -40 - 700 * fo, -20 + 200 * fo, 0.72, ry=lerp(95, -12, f) + 70 * fo,
                                 rz=-25 * fo, grosor=12, sombra=80, alfa=min(1, f * 3) * (1 - fo)))
    # termómetro 180 °C (Virot y Ponomarenko 2015)
    th = e_back(pr(t, t180 - 0.1, t180 + 0.35), 1.4) * (1 - e_in(pr(t, tRev2 - 0.1, tRev2 + 0.25)))
    if th > 0:
        L.append(HO["termo"].en(lerp(900, 470, th), 70, -100, 0.75, ry=lerp(60, -15, th), grosor=10, sombra=70))
    # fuego abajo (luz que suma) · Kuri
    fu = suave(pr(t, t180 - 0.3, tVapor))
    if fu > 0:
        L.append(HO["llama"].en(0, 330, 200, 2.0, alfa=fu, sombra=0, luz=False))
    kx, ky, kz = _kuri_pos(t)
    if -1150 < kx:
        L.append(HO["kuri"].en(kx, ky, kz, 0.8, rz=6 * math.sin(t * 2.3), sombra=90, brilla=0.25))
    return L


def cuadro_crudo(t):
    return D.componer(t, poses(t), camara(t), fondo=P.PAPEL_COL, luz=luz(t))


def cuadro(t):
    from acuarela import terminar
    return terminar(cuadro_crudo(t), t)
