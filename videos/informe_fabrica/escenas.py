# -*- coding: utf-8 -*-
"""Informe «¿Por qué tarda tanto un video?» — plano secuencia dibujado por código (kit pix.py + fabrica.py).
Una sola función `cuadro(t)` dibuja todo el video; cada escena entra deslizándose y se va hacia la izquierda.
Debajo, a partir de «la mañana», la LÍNEA DEL DÍA (08:00-17:00) con 4 carriles que crecen al ritmo de la voz.
Todos los números salen de datos medidos: `datos_tokens.json`, `datos_contexto.json` y el ESTADO.md (tiempos de la PC)."""
import functools
import json
import math

import cv2
import numpy as np

from fabrica import (AMBAR, BLANCO, CIAN, CIAN2, CORAL, CREMA, GRIS, GRIS2, LILA, LIMA, NEGRO, NOCHE1, PANEL, PANEL2, ROJO,
                     TINTA, acabado, claude, contador, estrella, fondo, hhmm, icono, panel_dia, pc, pill, rayado, tarjeta, tu,
                     xm, FMT)
from pix import ESC, FIN, INI, TOTAL, P, ancho_texto, e_back, e_in, e_out, golpe, lerp, mix, pop, pr, rnd, smooth, ww

# ------------------------------------------------------------------ datos reales
TOK = json.load(open("datos_tokens.json", encoding="utf-8"))
CTX = json.load(open("datos_contexto.json", encoding="utf-8"))       # [min desde 08:00, tokens del cuaderno] por paso
CTX_MAX = max(c for _, c in CTX)


@functools.lru_cache(maxsize=1)
def MINI():
    return np.ascontiguousarray(cv2.imread("img/miniatura.jpg")[..., ::-1])


@functools.lru_cache(maxsize=1)
def MOS():
    return np.ascontiguousarray(cv2.imread("img/clips_tiles.png")[..., ::-1])


@functools.lru_cache(maxsize=3)
def MOS_N(n):
    """Mosaico con los primeros `n` clips encendidos y el resto apagado."""
    m = MOS()
    vis = np.zeros(190, bool)
    vis[:n] = True
    mask = np.kron(vis.reshape(10, 19), np.ones((54, 96), bool))
    return np.ascontiguousarray(np.where(mask[..., None], m, (m * 0.12).astype(np.uint8)))


@functools.lru_cache(maxsize=200)
def TESELA(i):
    r, c = divmod(i % 190, 19)
    return np.ascontiguousarray(MOS()[r * 54:(r + 1) * 54, c * 96:(c + 1) * 96])


# ------------------------------------------------------------------ anclas a la voz
FALTAN = []


def A(esc, frase, *pals, frac=0.5, fin=False):
    """Segundo en que la voz dice alguna de `pals` (dígitos o palabras); si Whisper la escribió distinto, cae en `frac` de la frase."""
    for pal in pals:
        try:
            return ww(esc, frase, pal, fin=fin)
        except (KeyError, IndexError):
            pass
    FALTAN.append(f"{esc}:{frase} {pals}")
    t0, t1 = INI(esc, frase), FIN(esc, frase)
    return t0 + (t1 - t0) * frac


def T0(e):
    return ESC[e]["t0"]


# gancho
g_27 = A("gancho", 0, "27", "veintisiete", frac=0.75)
g_tardo = A("gancho", 1, "tardo", frac=0.08)
g_8 = A("gancho", 1, "8", "ocho", frac=0.3)
g_fab = A("gancho", 1, "fabrica", frac=0.9)
g_por = INI("gancho", 2)
g_abr = A("gancho", 2, "abrirla", "abrir", frac=0.8)
# equipo
e0 = INI("equipo", 0)
e_tres = A("equipo", 0, "tres", "3", frac=0.8)
e_mand = A("equipo", 1, "mandaste", frac=0.5)
e_tres2 = A("equipo", 1, "tres", "3", frac=0.8)
e_piensa = A("equipo", 2, "piensa", frac=0.45)
e_escribe = A("equipo", 2, "escribe", frac=0.65)
e_revisa = A("equipo", 2, "revisa", frac=0.85)
e_pesado = A("equipo", 3, "pesado", frac=0.4)
e_voz = A("equipo", 3, "voz", frac=0.6)
e_efectos = A("equipo", 3, "efectos", frac=0.78)
e_render = A("equipo", 3, "render", frac=0.92)
# mañana
m0 = INI("manana", 0)
m_cinco = A("manana", 0, "cinco", "5", frac=0.7)
m1 = INI("manana", 1)
m_media = A("manana", 1, "media", frac=0.15)
m_tema = A("manana", 1, "tema", frac=0.4)
m_invest = A("manana", 1, "investiga", frac=0.6)
m_guion = A("manana", 1, "guion", frac=0.9)
m2 = INI("manana", 2)
m_busca = A("manana", 2, "busca", frac=0.25)
m_juego = A("manana", 2, "juego", frac=0.65, fin=True)
m_tres = A("manana", 2, "tres", "3", frac=0.9)
m3 = INI("manana", 3)
m_voz = A("manana", 3, "voz", frac=0.4)
m_hora = A("manana", 3, "hora", frac=0.85)
# tokens
k0 = INI("tokens", 0)
k1 = INI("tokens", 1)
k_670 = A("tokens", 1, "670", "seiscientos", frac=0.3)
k_guion = A("tokens", 1, "guion", frac=0.6)
k_codigo = A("tokens", 1, "codigo", frac=0.75)
k_ordenes = A("tokens", 1, "ordenes", frac=0.9)
k2 = INI("tokens", 2)
k_leer = A("tokens", 2, "leer", frac=0.5)
k3 = INI("tokens", 3)
k_817 = A("tokens", 3, "817", "ochocientos", frac=0.15)
k_150 = A("tokens", 3, "150", "ciento", frac=0.6)
k_leidos = A("tokens", 3, "leidos", frac=0.95, fin=True)
k4 = INI("tokens", 4)
k_pagara = A("tokens", 4, "pagara", frac=0.3)
k_63 = A("tokens", 4, "63", "sesenta", frac=0.75)
# tarde
d0 = INI("tarde", 0)
d1 = INI("tarde", 1)
d_efectos = A("tarde", 1, "efectos", frac=0.4)
d_hora = A("tarde", 1, "hora", frac=0.85)
d2 = INI("tarde", 2)
d_render = A("tarde", 2, "render", frac=0.3)
d_cae = A("tarde", 2, "cae", frac=0.45)
d_memoria = A("tarde", 2, "memoria", frac=0.9)
d3 = INI("tarde", 3)
d_espera = A("tarde", 3, "espera", frac=0.15)
d_otros = A("tarde", 3, "otros", frac=0.6)
d_maquina = A("tarde", 3, "maquina", frac=0.95)
d4 = INI("tarde", 4)
d_bueno = A("tarde", 4, "bueno", frac=0.25)
d_49 = A("tarde", 4, "49", "cuarenta", frac=0.45)
d_55 = A("tarde", 4, "55", "cincuenta", frac=0.85)
d_fin = FIN("tarde", 4)
# cierre
c0 = INI("cierre", 0)
c_cuatro = A("cierre", 0, "cuatro", "4", frac=0.3)
c_dos = A("cierre", 0, "dos", "2", frac=0.55)
c_media = A("cierre", 0, "media", frac=0.75)
c_fila = A("cierre", 0, "fila", frac=0.95)
c1 = INI("cierre", 1)
c_recortar = A("cierre", 1, "recortar", frac=0.25)
c_fila2 = A("cierre", 1, "fila", frac=0.4)
c_turno = A("cierre", 1, "turno", frac=0.7)
c_caiga = A("cierre", 1, "caiga", frac=0.95)

# ------------------------------------------------------------------ ayudantes de Claude (color del gorro = su subcarril)
AYUD = ["investiga", "pegatinas", "animaciones", "clips", "efectos"]
HCOL = dict(investiga=LILA, pegatinas=(0.98, 0.56, 0.78), animaciones=AMBAR, clips=(0.36, 0.88, 0.72), efectos=(1.0, 0.60, 0.28))


# ------------------------------------------------------------------ segmentos de la línea del día (minutos desde las 08:00)
def _segmentos():
    S = []

    def s(id_, lane, a, b, col, ta, tb, sub=None, estilo=None, txt=None):
        S.append(dict(id=id_, lane=lane, a=a, b=b, color=col, ta=ta, tb=tb, sub=sub, estilo=estilo, txt=txt))

    s("cl1", "claude", 25, 57, CORAL, m1, FIN("manana", 1))
    s("cl2", "claude", 57, 245, CORAL, m_busca, FIN("manana", 2))
    s("cl3", "claude", 245, 287, CORAL, m3 + 0.3, FIN("manana", 3))
    s("clv", "claude", 287, 508, mix(CORAL, PANEL, 0.62), d0, d_fin)                 # vigila y espera
    s("clm", "claude", 508, 526, CORAL, d_fin + 0.1, d_fin + 0.7)                    # monetización en Studio
    s("inv", "ayudantes", 34, 50, HCOL["investiga"], m_media, m_guion, sub="investiga")
    s("peg", "ayudantes", 58, 63, HCOL["pegatinas"], m2, m2 + 0.4, sub="pegatinas")
    s("ani", "ayudantes", 73, 88, HCOL["animaciones"], m2 + 0.2, m2 + 0.8, sub="animaciones")
    s("cli", "ayudantes", 72, 245, HCOL["clips"], m_busca, m_tres, sub="clips")
    s("efa", "ayudantes", 137, 214, HCOL["efectos"], lerp(m_busca, m_tres, 0.45), lerp(m_busca, m_tres, 0.85), sub="efectos")
    s("voz", "pc", 57, 135, CIAN, m_voz - 0.3, m_hora, txt="voz")
    s("baj", "pc", 143, 156, CIAN2, m_hora, m_hora + 0.3)
    s("hoj", "pc", 178, 188, CIAN2, m_hora + 0.2, m_hora + 0.5)
    s("chq", "pc", 281, 289, CIAN2, d0 + 0.3, d0 + 0.9)
    s("efe", "pc", 289, 343, CIAN, d_efectos - 0.2, d_hora, txt="efectos")
    s("mez", "pc", 343, 347, CIAN2, d_hora, d_hora + 0.3)
    s("caida", "pc", 347, 361, ROJO, d_render, d_cae + 0.1)
    s("fila", "pc", 362, 438, AMBAR, d_espera, d_maquina, estilo="rayado")
    s("ren", "pc", 438, 493, mix(CIAN, LIMA, 0.45), d_bueno, d_55, txt="render")
    s("fin", "pc", 493, 508, CIAN2, d_55, d_fin + 0.3)
    return S


SEGS = _segmentos()
RELOJ = [(m1 - 0.2, 25), (m1, 25), (FIN("manana", 1), 57), (m_busca, 72), (FIN("manana", 2) - 0.2, 245),
         (d0, 287), (d0 + 0.9, 289), (d_hora + 0.3, 347), (d_cae + 0.1, 361), (d_espera, 362), (d_maquina, 438), (d_bueno, 438),
         (d_55, 493), (d_fin + 0.7, 526)]
TU_MSG = [(25, m0 + 0.6), (30, m0 + 0.8), (393, lerp(d_espera, d_maquina, (393 - 362) / 76))]


def kf(t, pares):
    if t <= pares[0][0]:
        return pares[0][1]
    for (ta, a), (tb, b) in zip(pares, pares[1:]):
        if t <= tb:
            return lerp(a, b, smooth(pr(t, ta, tb)))
    return pares[-1][1]


def bump(t, a, b, r=0.3):
    return smooth(pr(t, a - r, a + r * 0.3)) * (1 - smooth(pr(t, b - r * 0.3, b + r)))


# ------------------------------------------------------------------ piezas propias del informe
def circulo_icono(p, nombre, x, y, k, color=BLANCO, fondo_=PANEL2, t=0.0, r=58):
    if k <= 0.01:
        return
    with p.pivote(x, y, k):
        p.circ(x + 5, y + 9, r, NEGRO, 0.3 * min(1, k))
        p.circ(x, y, r, fondo_, min(1, k))
        icono(p, nombre, x, y, 1.0, color, min(1, k), t)


def bocadillo(p, txt, hora, x, y, k, op=1.0):
    if k <= 0.01 or op <= 0.01:
        return
    px = 32
    w = ancho_texto(txt, px, "bold") + 56
    with p.pivote(x - w / 2 + 30, y + 40, k):
        tarjeta(p, x - w / 2, y - 38, x + w / 2, y + 38, CREMA, op, r=30)
        p.poly([(x - w / 2 + 26, y + 30), (x - w / 2 + 8, y + 62), (x - w / 2 + 58, y + 34)], CREMA, op)
        p.texto(txt, x, y + 1, px, TINTA, "bold", op)
        pill(p, hora, x + w / 2 + 52, y, 22, PANEL2, GRIS, op, "semi", padx=0.5, pady=0.25)


def reloj_grande(p, x, y, r, m, op):
    """Reloj de pared: cuña ámbar = tiempo transcurrido desde las 08:25; las manecillas giran con `m` (min desde las 08:00)."""
    p.circ(x + 8, y + 14, r + 14, NEGRO, op * 0.3)
    p.circ(x, y, r + 14, CREMA, op)
    p.circ(x, y, r, PANEL2, op)
    a0 = math.radians((8 * 60 + 25) / 720 * 360 - 90)
    a1 = math.radians((8 * 60 + m) / 720 * 360 - 90)
    if a1 > a0 + 0.01:
        pts = [(x, y)] + [(x + r * 0.96 * math.cos(a), y + r * 0.96 * math.sin(a)) for a in np.linspace(a0, a1, 48)]
        p.poly(pts, AMBAR, op * 0.42)
    for k in range(12):
        a = math.radians(k * 30 - 90)
        r0 = r * (0.80 if k % 3 == 0 else 0.86)
        p.linea((x + r0 * math.cos(a), y + r0 * math.sin(a)), (x + r * 0.93 * math.cos(a), y + r * 0.93 * math.sin(a)),
                9 if k % 3 == 0 else 5, CREMA, op)
    ah = a1
    am = math.radians((m % 60) / 60 * 360 - 90)
    p.linea((x, y), (x + r * 0.52 * math.cos(ah), y + r * 0.52 * math.sin(ah)), 16, BLANCO, op)
    p.linea((x, y), (x + r * 0.78 * math.cos(am), y + r * 0.78 * math.sin(am)), 9, CORAL, op)
    p.circ(x, y, 15, CORAL, op)


def edificio(p, t, op, abre, adentro=1.0):
    """Fábrica plana: techo de dientes, chimenea con humo, ventanas tibias y portón que se abre (`abre` 0..1)."""
    x0, x1, y0, y1 = 510, 1410, 400, 820
    p.rrect(x0 + 10, y0 + 16, x1 + 10, y1 + 10, 18, NEGRO, op * 0.3)
    p.rect(1230, 220, 1300, 420, mix(PANEL2, LINEA_, 0.2), op)                       # chimenea
    for k in range(4):
        u = (t * 0.35 + k / 4) % 1
        p.circ(1265 + 30 * math.sin(u * 5 + k), 200 - 190 * u, 22 + 34 * u, GRIS2, op * 0.55 * (1 - u))
    dientes = []
    for k in range(5):
        xa = x0 + k * (x1 - x0) / 5
        dientes += [(xa, y0), (xa + (x1 - x0) / 5 * 0.72, y0 - 90), (xa + (x1 - x0) / 5, y0 - 90), (xa + (x1 - x0) / 5, y0)]
    p.poly([(x0, y0)] + dientes + [(x1, y0)], mix(PANEL2, CORAL, 0.18), op)
    p.rect(x0, y0, x1, y1, PANEL2, op)
    p.rect(x0, y0, x1, y0 + 16, mix(PANEL2, NEGRO, 0.3), op)
    for k in range(6):                                                                   # ventanas
        if 2 <= k <= 3:
            continue
        wx = x0 + 70 + k * 135
        brillo = 0.55 + 0.45 * (0.5 + 0.5 * math.sin(t * 2 + k))
        p.rrect(wx, 600, wx + 90, 690, 12, mix(NOCHE1, AMBAR, brillo * 0.85), op)
    p.rrect(780, 430, 1140, 520, 22, AMBAR, op)                                          # letrero
    p.texto("FÁBRICA", 960, 476, 58, TINTA, "black", op)
    dx0, dx1, dy0 = 840, 1080, 600                                                       # portón
    p.rect(dx0, dy0, dx1, y1, mix(CREMA, AMBAR, 0.4), op)
    p.glow(960, 720, 240, AMBAR, 0.35 * abre * op)
    with p.clip(dx0, dy0, dx1, y1):
        if adentro > 0:
            tu(p, 895, 812, 0.42, t, op * adentro)
            claude(p, 962, 812, 0.40, t, op * adentro)
            pc(p, 1030, 812, 0.36, t, op * adentro)
        hw = (dx1 - dx0) / 2
        for lado in (-1, 1):
            xa = 960 + lado * hw * abre
            xb = xa + lado * hw
            xa, xb = min(xa, xb), max(xa, xb)
            p.rect(xa, dy0, xb, y1, mix(PANEL2, GRIS2, 0.55), op)
            for f in range(5):
                p.rect(xa + 8, dy0 + 16 + 40 * f, xb - 8, dy0 + 22 + 40 * f, mix(PANEL2, NEGRO, 0.3), op)
    p.rect(dx0 - 10, dy0 - 12, dx1 + 10, dy0, mix(PANEL2, NEGRO, 0.35), op)


LINEA_ = (0.235, 0.275, 0.400)


def tira(p, x0, y, n, op, paso=96, roto=0.0, t=0.0, base=0):
    """Tira de película con `n` cuadros (teselas reales del juego). `roto` 0..1 = se desarma y cae."""
    for i in range(n):
        x = x0 + i * paso
        dy = 0.0
        if roto > 0:
            dy = 420 * roto ** 2 * (0.6 + rnd(i, 3))
            x += (rnd(i, 4) - 0.5) * 160 * roto
        o = op * (1 - smooth(pr(roto, 0.5, 1.0)))
        if o <= 0.01:
            continue
        p.rrect(x - 44, y + dy - 34, x + 44, y + dy + 34, 6, TINTA, o)
        p.imagen(TESELA(base + i * 7), x - 38, y + dy - 22, x + 38, y + dy + 22, o, r=3)
        for h in range(3):
            p.rect(x - 34 + 26 * h, y + dy - 31, x - 22 + 26 * h, y + dy - 26, GRIS, o)
            p.rect(x - 34 + 26 * h, y + dy + 26, x - 22 + 26 * h, y + dy + 31, GRIS, o)


def carrete(p, x, y, r, t, op, vel=1.0):
    p.circ(x + 6, y + 10, r, NEGRO, op * 0.3)
    p.circ(x, y, r, GRIS2, op)
    p.circ(x, y, r * 0.86, TINTA, op)
    for k in range(5):
        a = t * vel + k * 2 * math.pi / 5
        p.circ(x + r * 0.5 * math.cos(a), y + r * 0.5 * math.sin(a), r * 0.2, GRIS2, op)
    p.circ(x, y, r * 0.14, GRIS, op)


def sol(p, x, y, r, color, op, t, rayos=True):
    """Sol plano: alto y amarillo en «la mañana», bajo y naranja en «la tarde»."""
    if op <= 0.01:
        return
    p.glow(x, y, r * 3.2, color, 0.22 * op)
    if rayos:
        for k in range(10):
            a = t * 0.3 + k * math.pi / 5
            p.linea((x + r * 1.3 * math.cos(a), y + r * 1.3 * math.sin(a)), (x + r * 1.65 * math.cos(a), y + r * 1.65 * math.sin(a)),
                    7, color, op)
    p.circ(x, y, r, color, op)


def tarjeta_video(p, x, y, w, op, miniatura=True, t=0.0):
    h = w * 9 / 16
    tarjeta(p, x - w / 2 - 8, y - h / 2 - 8, x + w / 2 + 8, y + h / 2 + 8, PANEL2, op, r=16)
    if miniatura:
        p.imagen(MINI(), x - w / 2, y - h / 2, x + w / 2, y + h / 2, op, r=10)
    else:
        p.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 10, GRIS2, op)
        icono(p, "pelicula", x, y, w / 160, GRIS, op)


# ------------------------------------------------------------------ escenas
def gancho(p, t, o):
    fx = {}
    sal = smooth(pr(t, g_por - 0.25, g_por + 0.45))
    oc = o * (1 - sal)
    # 1) el video de Warcraft
    k = pop(t, INI("gancho", 0) - 0.2, 0.42)
    mov = e_out(pr(t, g_tardo - 0.3, g_tardo + 0.5))
    if k > 0 and oc > 0.01:
        cx, cy = lerp(960, 1340, mov), lerp(450, 390, mov) - 520 * e_in(sal)
        w = lerp(980, 720, mov) * k
        h = w * 9 / 16
        with p.pivote(cx, cy, 1.0):
            tarjeta(p, cx - w / 2 - 10, cy - h / 2 - 10, cx + w / 2 + 10, cy + h / 2 + 30, PANEL2, oc, r=22)
            p.imagen(MINI(), cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, oc, r=14)
            u = smooth(pr(t, INI("gancho", 0), FIN("gancho", 0) + 0.6))
            p.rrect(cx - w / 2, cy + h / 2 + 10, cx + w / 2, cy + h / 2 + 20, 5, GRIS2, oc)
            p.rrect(cx - w / 2, cy + h / 2 + 10, cx - w / 2 + max(10, w * u), cy + h / 2 + 20, 5, ROJO, oc)
            g = golpe(t, g_27, 0.5)
            bs = (1 + 0.35 * g) * w / 980
            with p.pivote(cx + w / 2 - 90 * bs, cy + h / 2 - 44 * bs, bs):
                bx, by = cx + w / 2 - 90 * bs, cy + h / 2 - 44 * bs
                p.rrect(bx - 78, by - 30, bx + 78, by + 30, 10, NEGRO, oc * 0.85)
                p.texto("27:34", bx, by + 1, 40, AMBAR if g > 0.05 else BLANCO, "black", oc)
            pill(p, "Crónicas de Warcraft · 30-nov", cx, cy - h / 2 - 48, 28, CORAL, TINTA, oc * smooth(pr(t, 0.2, 0.8)), "black")
    # 2) el reloj del día
    kr = pop(t, g_tardo - 0.15, 0.45)
    if kr > 0 and oc > 0.01:
        m = lerp(25, 526, smooth(pr(t, g_tardo + 0.1, g_fab + 0.3)))
        with p.pivote(560, 430, kr):
            reloj_grande(p, 560, 430 - 520 * e_in(sal), 215, m, oc)
            pill(p, hhmm(m), 560, 720 - 520 * e_in(sal), 48, BLANCO, TINTA, oc, "black", padx=0.5, pady=0.25)
        k8 = pop(t, g_8 - 0.05, 0.4)
        if k8 > 0:
            with p.pivote(1340, 720, k8):
                p.texto("8 h 20 min", 1340, 720 - 520 * e_in(sal), 118, AMBAR, "black", oc, sombra=0.5)
    # 3) la fábrica
    kf_ = e_back(pr(t, g_por - 0.2, g_por + 0.45))
    if kf_ > 0.01:
        abre = smooth(pr(t, g_abr - 0.1, g_abr + 0.55))
        z = 1 + 5.5 * e_in(pr(t, g_abr + 0.35, T0("equipo") + 0.05))
        with p.pivote(960, 720, z):
            with p.grupo(0, 220 * (1 - kf_)):
                edificio(p, t, o * min(1, kf_ * 1.5), abre)
        kq = pop(t, g_por + 0.05, 0.4) * (1 - smooth(pr(t, g_abr - 0.2, g_abr + 0.2)))
        if kq > 0.01:
            with p.pivote(960, 170, kq):
                p.texto("?", 960, 170 + 12 * math.sin(t * 5), 210, AMBAR, "black", o, sombra=0.5)
    return fx


def equipo(p, t, o):
    fx = {}
    f = [bump(t, INI("equipo", 1), INI("equipo", 2)), bump(t, INI("equipo", 2), INI("equipo", 3)),
         bump(t, INI("equipo", 3), FIN("equipo", 3) + 0.3)]
    xs = [400, 960, 1520]
    for i in range(3):
        k = pop(t, e0 - 0.1 + 0.14 * i, 0.4)
        if k <= 0:
            continue
        dim = 1 - 0.62 * max(f[j] for j in range(3) if j != i)
        s = 1.32 + 0.12 * f[i]
        oi = o * dim
        with p.pivote(xs[i], 770, k):
            if i == 0:
                tu(p, xs[i], 770, s, t, oi)
                col, nom = LIMA, "TÚ"
            elif i == 1:
                claude(p, xs[i], 770, s, t, oi)
                col, nom = CORAL, "CLAUDE"
            else:
                carga = lerp(0.25, 0.95, smooth(pr(t, e_pesado - 0.2, e_pesado + 0.6)))
                pc(p, xs[i], 770, s, t, oi, carga)
                col, nom = CIAN, "LA PC"
            pill(p, nom, xs[i], 830, 40, col, TINTA, oi, "black", padx=0.7, pady=0.3)
    # TÚ: tres mensajes en todo el día
    msgs = [("¿Viernes? Es mucho tiempo", "08:25", e_mand - 0.15), ("Adelántalo, hazlo", "08:30", e_mand + 0.3),
            ("Mejor en español", "14:33", e_tres2 - 0.1)]
    for i, (txt, hora, ta) in enumerate(msgs):
        bocadillo(p, txt, hora, 460, 130 + 112 * i, pop(t, ta, 0.4), o * (1 - 0.5 * max(f[1], f[2])))
    # CLAUDE: piensa, escribe, revisa
    for i, (nom, ta) in enumerate((("bombilla", e_piensa), ("lapiz", e_escribe), ("lupa", e_revisa))):
        circulo_icono(p, nom, 815 + 145 * i, 300, pop(t, ta - 0.05, 0.4) * o * (1 - 0.5 * f[2]), AMBAR, PANEL2, t, r=64)
    # LA PC: voz, efectos, render
    for i, (nom, ta) in enumerate((("onda", e_voz), ("chispas", e_efectos), ("pelicula", e_render))):
        circulo_icono(p, nom, 1375 + 145 * i, 250, pop(t, ta - 0.05, 0.4) * o, CIAN, PANEL2, t, r=64)
    return fx


def manana(p, t, o):
    fx = {}
    ent = e_out(pr(t, m0 - 0.1, m0 + 0.5))
    # Claude y sus 5 ayudantes
    f2 = bump(t, m2, m3 + 0.2)
    sol(p, 120, lerp(190, 110, e_out(pr(t, m0 - 0.2, m0 + 1.2))), 44, AMBAR, o, t)
    claude(p, 270, 780, 1.15, t, o)
    for i, nom in enumerate(AYUD):
        k = pop(t, m_cinco - 0.3 + 0.1 * i, 0.4)
        if k <= 0:
            continue
        foco = (nom == "investiga" and bump(t, m1, m2) > 0.5) or (nom == "clips" and f2 > 0.5)
        dim = 1.0 if foco or (bump(t, m1, m2) < 0.5 and f2 < 0.5) else 0.45
        x = 545 + 165 * i
        salto = 26 * abs(math.sin(t * 6)) if foco else 0
        s = 0.62 + (0.08 if foco else 0)
        with p.pivote(x, 765, k):
            claude(p, x, 765 - salto, s, t + i, o * dim, gorro=HCOL[nom])
            p.texto(nom, x, 790, 24, HCOL[nom], "bold", o * dim)
    # frase 1: guion en media hora
    of1 = o * bump(t, m1, m2, 0.35)
    if of1 > 0.01:
        lineas = int(13 * smooth(pr(t, m_tema - 0.2, FIN("manana", 1))))
        x0, y0 = 1340, 170
        tarjeta(p, x0, y0, x0 + 360, y0 + 470, CREMA, of1, r=22)
        p.rrect(x0 + 30, y0 + 30, x0 + 220, y0 + 56, 8, CORAL, of1)
        for j in range(lineas):
            ww_ = 220 + 80 * rnd(j, 7)
            p.rrect(x0 + 30, y0 + 86 + 28 * j, x0 + 30 + ww_, y0 + 100 + 28 * j, 6, GRIS2, of1)
        for i, (nom, ta) in enumerate((("bombilla", m_tema), ("lupa", m_invest), ("lapiz", m_guion))):
            circulo_icono(p, nom, 1210, 220 + 135 * i, pop(t, ta - 0.05, 0.4) * of1, AMBAR, PANEL2, t)
        kp = pop(t, m_media, 0.4)
        if kp > 0:
            with p.pivote(1520, 700, kp):
                pill(p, "30 min", 1520, 700, 44, AMBAR, TINTA, of1, "black")
    # frase 2: 190 clips en casi 3 horas
    of2 = o * f2
    if of2 > 0.01:
        n = int(round(190 * smooth(pr(t, m_busca, m_juego))))
        x0, x1, y0 = 700, 1840, 95
        y1 = y0 + (x1 - x0) * 540 / 1824
        tarjeta(p, x0 - 12, y0 - 12, x1 + 12, y1 + 12, PANEL2, of2, r=18)
        p.imagen(MOS_N(n), x0, y0, x1, y1, of2, r=8)
        contador(p, n, 1060, 525, 96, BLANCO, of2, anchor="rm")
        p.texto("clips del juego", 1080, 537, 44, HCOL["clips"], "bold", of2, anchor="lm")
        kp = pop(t, m_tres - 0.1, 0.4)
        if kp > 0:
            with p.pivote(1690, 525, kp):
                pill(p, "2 h 53 min", 1690, 525, 44, AMBAR, TINTA, of2, "black")
    # frase 3: la PC fabrica la voz
    of3 = o * smooth(pr(t, m3 - 0.1, m3 + 0.4))
    if of3 > 0.01:
        xpc = lerp(2150, 1620, e_out(pr(t, m3 - 0.1, m3 + 0.55)))
        pc(p, xpc, 780, 1.02, t, of3, 0.75)
        x0, x1, y0, y1 = 1000, 1440, 300, 470
        tarjeta(p, x0, y0, x1, y1, PANEL2, of3, r=24)
        u = smooth(pr(t, m_voz - 0.3, m_hora))
        for j in range(36):
            x = x0 + 26 + j * 11.3
            act = x < x0 + 26 + (x1 - x0 - 52) * u
            hh = (10 + 52 * abs(math.sin(j * 1.7 + t * 8)) * (0.4 + 0.6 * rnd(j, 2))) if act else 4
            p.rrect(x - 3.5, 385 - hh, x + 3.5, 385 + hh, 3.5, CIAN if act else GRIS2, of3)
        nf = int(round(186 * u))
        contador(p, nf, 1200, 240, 84, BLANCO, of3, anchor="rm")
        p.texto("frases", 1218, 252, 40, CIAN, "bold", of3, anchor="lm")
        kp = pop(t, m_hora - 0.1, 0.4)
        if kp > 0:
            with p.pivote(1220, 540, kp):
                pill(p, "1 h 18 min", 1220, 540, 44, AMBAR, TINTA, of3, "black")
    del ent
    return fx


def tokens(p, t, o):
    fx = {}
    mv = e_out(pr(t, k1 - 0.25, k1 + 0.5))
    cx, s = lerp(960, 330, mv), lerp(1.15, 0.95, mv)
    claude(p, cx, 800, s, t, o)
    kq = pop(t, k0 - 0.05, 0.4) * (1 - smooth(pr(t, k1 - 0.1, k1 + 0.3)))
    if kq > 0.01:
        with p.pivote(cx + 170, 360, kq):
            p.texto("?", cx + 170, 360 + 10 * math.sin(t * 5), 200, AMBAR, "black", o, sombra=0.5)
        icono(p, "moneda", cx - 190, 420 + 8 * math.sin(t * 4 + 1), 1.8 * kq, AMBAR, o)
    sal4 = smooth(pr(t, k4 - 0.2, k4 + 0.4))
    # ESCRIBE: 670 mil = 0,67 de un cuadro de 1 millón
    oe = o * smooth(pr(t, k1, k1 + 0.4)) * (1 - sal4)
    SQ = 52
    if oe > 0.01:
        uz = smooth(pr(t, k2 - 0.2, k2 + 0.6))
        ex, ey = lerp(860, 760, uz), 250
        zt = lerp(2.4, 1.0, uz)                                           # grande al decirlo; chico junto a lo que LEE
        if t < k2 + 0.3:                                                 # fichas que salen de Claude hacia el cuadro
            for j in range(12):
                v = (t * 1.1 + j / 12) % 1
                x = lerp(cx + 60, ex, v)
                y = lerp(620, ey, v) - 120 * math.sin(v * math.pi)
                p.rrect(x - 7, y - 7, x + 7, y + 7, 3, CORAL, oe * smooth(pr(t, k1 + 0.2, k1 + 0.6)) * (1 - smooth(pr(t, k2 - 0.1, k2 + 0.3))) * (1 - v))
        with p.pivote(ex, ey, zt):
            p.texto("escribe", ex, ey - 70, 44, CORAL, "black", oe)
            p.rrect(ex - SQ / 2, ey - SQ / 2, ex + SQ / 2, ey + SQ / 2, 8, None, oe, borde=CORAL, w=3)
            fr = TOK["TOTAL"]["out"] / 1e6 * smooth(pr(t, k_670 - 0.4, k_670 + 0.4))
            p.rrect(ex - SQ / 2, ey + SQ / 2 - SQ * fr, ex + SQ / 2, ey + SQ / 2, 8, CORAL, oe)
            p.texto("670 mil", ex, ey + 74, 58, BLANCO, "black", oe)
            for i, (nom, ta) in enumerate((("nota", k_guion), ("chip", k_codigo), ("chat", k_ordenes))):
                circulo_icono(p, nom, ex - 120 + 120 * i, ey + 190, pop(t, ta - 0.05, 0.4) * oe, CORAL, PANEL2, t, r=46)
    # el cuaderno: lo relee en cada paso
    ob = o * smooth(pr(t, k2 - 0.1, k2 + 0.4))
    if ob > 0.01:
        bx, by = 330, 420
        icono(p, "libro", bx, by, 2.4, mix(LILA, BLANCO, 0.15), ob * (1 - sal4))
        u = (t * 1.6) % 1
        p.linea((bx - 80 + 160 * u, by - 70), (bx - 80 + 160 * u, by + 70), 6, CIAN, ob * (1 - sal4) * 0.9)
        p.texto("cuaderno", bx, by + 110, 30, LILA, "bold", ob * (1 - sal4))
    oc = o * bump(t, k2 + 0.1, k3 + 0.3, 0.35)
    if oc > 0.01:
        x0, x1, y0, y1 = 960, 1800, 150, 640
        tarjeta(p, x0, y0, x1, y1, PANEL2, oc, r=24)
        p.texto("tamaño del cuaderno en cada paso", x0 + 30, y0 + 40, 28, GRIS, "bold", oc, anchor="lm")
        u = smooth(pr(t, k2 + 0.1, FIN("tokens", 2) + 0.2))
        n = max(2, int(len(CTX) * u))
        pts = [(x0 + 30 + (x1 - x0 - 60) * i / (len(CTX) - 1), y1 - 30 - (y1 - y0 - 110) * c / CTX_MAX) for i, (_, c) in enumerate(CTX[:n])]
        p.poly(pts + [(pts[-1][0], y1 - 30), (pts[0][0], y1 - 30)], LILA, oc * 0.25)
        p.polilinea(pts, 5, LILA, oc)
        p.circ(*pts[-1], 9, BLANCO, oc)
        if u > 0.9:
            i_max = max(range(len(CTX)), key=lambda i: CTX[i][1])
            px_, py_ = pts[min(i_max, n - 1)]
            pill(p, f"{round(CTX_MAX / 1000)} mil", px_, py_ - 34, 26, LILA, TINTA, oc * smooth(pr(u, 0.9, 1)), "black")
    # LEE: 150 cuadros de 1 millón
    og = o * smooth(pr(t, k3 - 0.1, k3 + 0.4)) * (1 - sal4)
    if og > 0.01:
        gx0, gy0, paso = 980, 150, 54
        llen = TOK["TOTAL"]["cr"] / 1e6 * smooth(pr(t, k_817 - 0.2, k_leidos))
        p.texto("lee", gx0 + 15 * paso / 2 - 4, gy0 - 44, 44, CIAN, "black", og)
        for i in range(150):
            r_, c_ = divmod(i, 15)
            x, y = gx0 + c_ * paso, gy0 + r_ * paso
            p.rrect(x, y, x + SQ, y + SQ, 8, PANEL2, og)
            fr = max(0.0, min(1.0, llen - i))
            if fr > 0:
                p.rrect(x, y + SQ * (1 - fr), x + SQ, y + SQ, 8, CIAN, og)
        contador(p, int(llen), gx0 + 15 * paso / 2 - 4, gy0 + 10 * paso + 44, 64, BLANCO, og, sufijo=" millones")
        npasos = int(round(TOK["TOTAL"]["pasos"] * smooth(pr(t, k_817 - 0.3, k_leidos))))
        contador(p, npasos, 330, 215, 64, BLANCO, og, anchor="rm")
        p.texto("pasos", 350, 225, 34, GRIS, "bold", og, anchor="lm")
        kx = pop(t, k_leidos + 0.1, 0.4)
        if kx > 0:
            with p.pivote(760, 560, kx):
                pill(p, f"×{round(TOK['TOTAL']['cr'] / TOK['TOTAL']['out'])}", 760, 560, 52, AMBAR, TINTA, og, "black")
        p.texto("cada cuadro = 1 millón de tokens", 1380, 820, 26, GRIS, "semi", og)
    # 63 dólares si se pagara por uso
    o4 = o * sal4
    if o4 > 0.01:
        for i in range(14):
            ta = k_pagara + 0.07 * i
            u = e_out(pr(t, ta, ta + 0.35))
            if u <= 0:
                continue
            yy = lerp(-60, 780 - 15 * i, u)
            p.elip(640 + 6 * math.sin(i * 2.3), yy, 46, 16, mix(AMBAR, NEGRO, 0.25), o4)
            p.elip(640 + 6 * math.sin(i * 2.3), yy - 6, 46, 16, AMBAR, o4)
        usd = TOK["TOTAL"]["costo_usd"] * smooth(pr(t, k_pagara, k_63))
        with p.pivote(1240, 300, 1 + 0.15 * golpe(t, k_63, 0.5)):
            p.texto(f"${usd:.0f}", 1240, 300, 210, AMBAR, "black", o4, sombra=0.5)
            p.texto("dólares a precio de API", 1240, 430, 32, GRIS, "bold", o4)
        partes = [("Claude", TOK["jefe"], CORAL), ("clips", TOK["clips"], HCOL["clips"]), ("efectos", TOK["efectos"], HCOL["efectos"]),
                  ("investiga", TOK["investigacion"], HCOL["investiga"]), ("animaciones", TOK["animaciones"], HCOL["animaciones"]),
                  ("pegatinas", TOK["pegatinas"], HCOL["pegatinas"])]
        tot = TOK["TOTAL"]["costo_usd"]
        x, y, W_ = 760, 560, 1060
        u = smooth(pr(t, k_63 - 0.2, k_63 + 0.9))
        for i, (nom, d, col) in enumerate(partes):
            w = W_ * d["costo_usd"] / tot
            ui = smooth(pr(u, i * 0.1, i * 0.1 + 0.5))
            if ui > 0:
                p.rrect(x + 2, y - 40, x + max(6, (w - 4) * ui), y + 40, 10, col, o4)
                if w > 150:
                    p.texto(f"${d['costo_usd']:.0f}", x + w / 2, y + 2, 40, TINTA, "black", o4 * ui)
                    p.texto(nom, x + w / 2, y + 70, 28, col, "bold", o4 * ui)
                    p.texto(f"{d['procesados'] / 1e6:.0f} M tokens", x + w / 2, y + 104, 22, GRIS, "semi", o4 * ui)
            x += w
        resto = sum(d["costo_usd"] for _, d, _ in partes[3:])
        p.texto(f"otros 3: ${resto:.0f}", x - 90, y + 70, 24, GRIS, "bold", o4 * smooth(pr(u, 0.7, 1)))
        p.texto("con tu plan MAX no se cobra aparte", 1290, 780, 28, GRIS, "semi", o4 * smooth(pr(t, k_63 + 0.6, k_63 + 1.2)))
    return fx


def tarde(p, t, o):
    fx = {}
    roja = smooth(pr(t, d_cae - 0.05, d_cae + 0.1)) * (1 - smooth(pr(t, d3 - 0.1, d3 + 0.5)))
    carga = 0.35 + 0.55 * max(bump(t, d_efectos, d2, 0.3), bump(t, d_bueno, d_fin, 0.3), 0.6 * bump(t, d_render, d_cae, 0.2))
    PX = 1000
    sol(p, 130, lerp(130, 230, smooth(pr(t, d0 - 0.2, d_fin))), 50, (1.0, 0.55, 0.28), o, t)
    claude(p, 170, 790, 0.6, t, o * 0.85, ojos=0.45)
    icono(p, "lupa", 240, 590, 0.75, CORAL, o * 0.7)
    pc(p, PX, 790, 1.2, t, o, carga, roja)
    fx["golpe"] = 0.9 * golpe(t, d_cae, 0.7)
    # efectos: chispas que giran alrededor
    of1 = o * bump(t, d1, d2 + 0.2)
    if of1 > 0.01:
        for k in range(3):
            a = t * 1.8 + k * 2.09
            estrella(p, PX + 250 * math.cos(a), 610 + 170 * math.sin(a), 30, AMBAR, of1, t * 2 + k)
        kp = pop(t, d_hora - 0.1, 0.4)
        if kp > 0:
            with p.pivote(1450, 640, kp):
                pill(p, "54 min", 1450, 640, 46, AMBAR, TINTA, of1, "black")
    # render que se cae: se acabó la memoria
    of2 = o * bump(t, d2, d3 + 0.2)
    if of2 > 0.01:
        ent = e_out(pr(t, d_render - 0.5, d_cae))
        roto = smooth(pr(t, d_cae, d_cae + 1.2))
        with p.clip(0, 0, PX - 90, 1080):
            tira(p, lerp(-700, 260, ent), 520, 7, of2, roto=roto, t=t, base=11)
        x0, y0 = 1270, 330
        tarjeta(p, x0, y0, x0 + 420, y0 + 120, PANEL2, of2, r=20)
        icono(p, "chip", x0 + 60, y0 + 60, 0.9, mix(CIAN, ROJO, roja), of2)
        u = smooth(pr(t, d_render - 0.3, d_cae))
        p.rrect(x0 + 120, y0 + 44, x0 + 390, y0 + 76, 16, NOCHE1, of2)
        p.rrect(x0 + 120, y0 + 44, x0 + 120 + 270 * max(0.08, u), y0 + 76, 16, mix(LIMA, ROJO, smooth(pr(u, 0.5, 1))), of2)
        p.texto("RAM", x0 + 255, y0 + 22, 22, GRIS, "black", of2)
        if t > d_cae:
            kx = pop(t, d_cae, 0.35)
            with p.pivote(x0 + 210, y0 + 170, kx):
                pill(p, "RAM 100 %", x0 + 210, y0 + 170, 40, ROJO, BLANCO, of2, "black")
    # la fila: otros videos ocupaban la máquina
    of3 = o * bump(t, d3, d4 + 0.3)
    if of3 > 0.01:
        for i in range(3):
            ta = lerp(d_espera, d_maquina, 0.15 + 0.28 * i)
            u = smooth(pr(t, ta, ta + 1.1))
            if u >= 1:
                continue
            x = lerp(-150, PX - 40, u)
            sc = lerp(1, 0.4, smooth(pr(u, 0.7, 1)))
            y = lerp(330, 610, smooth(pr(u, 0.55, 1.0))) - 50 * math.sin(min(u, 0.55) / 0.55 * math.pi)
            tarjeta_video(p, x, y, 250 * sc, of3 * (1 - smooth(pr(u, 0.85, 1))), miniatura=False)
        tarjeta_video(p, 470, 660, 230, of3 * (1 - smooth(pr(t, d_bueno - 0.1, d_bueno + 0.6))))
        icono(p, "arena", 470, 520 + 8 * math.sin(t * 3), 1.4, AMBAR, of3 * (1 - smooth(pr(t, d_bueno - 0.2, d_bueno + 0.2))), t)
        kp = pop(t, d_espera + 0.2, 0.4)
        if kp > 0:
            with p.pivote(1430, 430, kp):
                pill(p, "1 h 16 min", 1430, 430, 46, AMBAR, TINTA, of3 * (1 - smooth(pr(t, d4 - 0.2, d4 + 0.2))), "black")
    # el render bueno: 49 012 cuadros en 55 minutos
    of4 = o * smooth(pr(t, d4 - 0.1, d4 + 0.3))
    if of4 > 0.01:
        u = e_in(pr(t, d_bueno - 0.1, d_bueno + 0.5))
        if u < 1:
            tarjeta_video(p, lerp(470, PX, u), lerp(660, 610, u), 230 * (1 - 0.8 * u), of4)
        prog = smooth(pr(t, d_49 - 0.5, d_55))
        for j in range(10):
            v = (t * 1.3 + j / 10) % 1
            if prog <= 0 or prog >= 1:
                continue
            x = lerp(PX + 90, 1560, v)
            y = 640 - 90 * math.sin(v * math.pi)
            p.imagen(TESELA(j * 13 + int(t * 1.3)), x - 34, y - 19, x + 34, y + 19, of4 * (1 - smooth(pr(v, 0.85, 1))), r=4)
        carrete(p, 1640, 600, 100 + 40 * prog, t, of4, 1.5 + 4 * prog)
        contador(p, 49012 * prog, 1640, 380, 64, BLANCO, of4)
        p.texto("cuadros", 1640, 440, 32, GRIS, "bold", of4)
        kp = pop(t, d_55 - 0.1, 0.4)
        if kp > 0:
            with p.pivote(1640, 780, kp):
                pill(p, "55 min", 1640, 780, 44, AMBAR, TINTA, of4, "black")
        kc = pop(t, d_fin + 0.3, 0.4)
        if kc > 0:
            circulo_icono(p, "check", PX, 330, kc, TINTA, LIMA, t, r=60)
    return fx


def cierre(p, t, o):
    fx = {}
    X0_, Y, HH = 160, 440, 100
    esc = 1600 / 500
    partes = [("claude", 262, CORAL, c_cuatro, "4 h 22 min"), ("pc", 123, CIAN, c_dos, "2 h 03 min"),
              ("fila", 90, AMBAR, c_media, "1 h 30 min"), ("subir", 25, LIMA, c_fila + 0.15, "25 min")]
    corte = smooth(pr(t, c_fila2 - 0.1, c_fila2 + 0.7))
    cierra = smooth(pr(t, c_turno - 0.3, c_turno + 0.4))
    ut = e_out(pr(t, T0("cierre") - 0.05, c0 + 0.5))                    # el día entero como una sola barra vacía
    fin_barra = X0_ + 1600 * ut - 90 * esc * cierra
    if ut > 0.01:
        p.rrect(X0_ - 8, Y - HH / 2 - 8, fin_barra + 8, Y + HH / 2 + 8, 20, NOCHE1, o * 0.9)
        p.rrect(X0_ - 8, Y - HH / 2 - 8, fin_barra + 8, Y + HH / 2 + 8, 20, None, o * 0.9, borde=LINEA_, w=3)
        p.texto("08:25", X0_, Y + HH / 2 + 30, 24, GRIS, "semi", o * ut, anchor="lm")
        p.texto("16:46", fin_barra, Y + HH / 2 + 30, 24, GRIS, "semi", o * ut * (1 - smooth(pr(t, c_fila - 0.1, c_fila + 0.3))), anchor="rm")
    x = X0_
    for nom, mins, col, ta, txt in partes:
        w = mins * esc
        u = e_out(pr(t, ta - 0.2, ta + 0.35))
        dx = -90 * esc * cierra if nom == "subir" else 0.0
        dy = 520 * e_in(corte) if nom == "fila" else 0.0
        of = o * (1 - (smooth(pr(corte, 0.4, 1)) if nom == "fila" else 0))
        if u > 0 and of > 0.01:
            xa, xb = x + dx + 3, x + dx + max(8, (w - 3) * u)
            if nom == "fila":
                rayado(p, xa, Y - HH / 2 + dy, xb, Y + HH / 2 + dy, AMBAR, of, paso=18, w=6)
                p.rrect(xa, Y - HH / 2 + dy, xa + 14 * esc * u, Y + HH / 2 + dy, 8, ROJO, of)       # el render caído
            else:
                p.rrect(xa, Y - HH / 2, xb, Y + HH / 2, 14, col, of)
            ki = pop(t, ta - 0.1, 0.4)
            cxs = x + dx + w / 2
            with p.pivote(cxs, Y - 140 + dy, ki):
                if nom == "claude":
                    claude(p, cxs, Y - 70, 0.52, t, of)
                elif nom == "pc":
                    pc(p, cxs, Y - 70, 0.44, t, of, 0.7)
                elif nom == "fila":
                    icono(p, "arena", cxs, Y - 140 + dy, 1.7, AMBAR, of, t)
                else:
                    icono(p, "nube", cxs, Y - 130, 1.4, LIMA, of)
            p.texto(txt, cxs, Y + 96 + dy, 40 if nom != "subir" else 28, col, "black", of * smooth(pr(u, 0.5, 1)))
        x += w
    kt = pop(t, c0 + 0.1, 0.4)
    if kt > 0:
        o_old = o * (1 - smooth(pr(t, c_turno - 0.1, c_turno + 0.3)))
        with p.pivote(960, 140, kt):
            p.texto("8 h 20 min", 960, 140, 96, AMBAR, "black", o_old, sombra=0.4)
        kn = pop(t, c_turno + 0.1, 0.45)
        if kn > 0:
            with p.pivote(960, 140, kn):
                p.texto("6 h 50 min", 960, 140, 96, LIMA, "black", o, sombra=0.4)
    # la tijera corta la fila
    ks = smooth(pr(t, c_recortar - 0.4, c_recortar + 0.2)) * (1 - smooth(pr(t, c_fila2 + 0.3, c_fila2 + 0.7)))
    if ks > 0.01:
        xc = X0_ + (262 + 123) * esc
        icono(p, "tijera", lerp(xc + 500, xc + 10, ks), Y - 10, 1.6, BLANCO, o * ks, t)
    # cada render con su turno
    otn = o * smooth(pr(t, c_turno - 0.2, c_turno + 0.3))
    if otn > 0.01:
        pc(p, 1380, 1000, 0.82, t, otn, 0.6)
        for i in range(3):                                   # en fila ordenada; el primero ya entra a la PC
            u = smooth(pr(t, c_turno + 0.3, c_turno + 1.3)) if i == 0 else 0.0
            x = lerp(1040 - 260 * i, 1380, u)
            tarjeta_video(p, x, 830 - 50 * math.sin(u * math.pi), 210 * (1 - 0.7 * u), otn * (1 - smooth(pr(u, 0.8, 1))),
                          miniatura=(i == 0))
            pill(p, str(i + 1), x - 92, 762, 36, AMBAR, TINTA, otn * (1 - u), "black", padx=0.55, pady=0.2)
        kc = pop(t, c_caiga - 0.1, 0.4)
        if kc > 0:
            circulo_icono(p, "check", 1380, 690, kc, TINTA, LIMA, t, r=56)
    return fx


ORDEN = ["gancho", "equipo", "manana", "tokens", "tarde", "cierre"]
FUN = dict(gancho=gancho, equipo=equipo, manana=manana, tokens=tokens, tarde=tarde, cierre=cierre)


def vis_panel(t):
    a = smooth(pr(t, T0("manana") + 0.1, T0("manana") + 0.8)) * (1 - smooth(pr(t, T0("tokens") - 0.1, T0("tokens") + 0.5)))
    b = smooth(pr(t, T0("tarde") - 0.2, T0("tarde") + 0.5)) * (1 - smooth(pr(t, c0 - 0.2, c0 + 0.5)))
    return max(a, b)


def cuadro(t):
    p = P()
    calido = 0.85 * smooth(pr(t, T0("tarde") - 0.5, T0("tarde") + 1.5)) * (1 - smooth(pr(t, c0 - 0.3, c0 + 1.2)))
    fondo(p, t, calido)
    gol = 0.0
    for i, e in enumerate(ORDEN):
        ta = T0(e)
        tb = T0(ORDEN[i + 1]) if i + 1 < len(ORDEN) else TOTAL + 5
        if not (ta - 0.05 <= t < tb + 0.02):
            continue
        ent = 1.0 if i == 0 else e_out(pr(t, ta - 0.05, ta + 0.45))      # entra cuando la anterior ya se fue
        sal = smooth(pr(t, tb - 0.38, tb))
        o = ent * (1 - sal)
        if o <= 0.004:
            continue
        with p.grupo(lerp(150, 0, ent) - 220 * sal, 0):
            r = FUN[e](p, t, o) or {}
        gol = max(gol, r.get("golpe", 0.0))
    v = vis_panel(t)
    if v > 0.004:
        resalta = ()
        if m_busca <= t < m3:
            resalta = ("cli",)
        elif m3 <= t < T0("tokens"):
            resalta = ("voz",)
        elif d_cae <= t < d3:
            resalta = ("caida",)
        elif d3 <= t < d4:
            resalta = ("fila",)
        op_r = max(bump(t, m1, m3 - 0.2, 0.3), bump(t, d0, c0, 0.3))
        panel_dia(p, t, SEGS, kf(t, RELOJ), v, resalta, 260 * (1 - v), TU_MSG, op_r)
    Te = T0("equipo")
    flash = 0.22 * smooth(pr(t, Te - 0.3, Te)) if t < Te else 0.22 * (1 - smooth(pr(t, Te, Te + 0.45)))
    img = acabado(p.im, t, gol, flash)
    img *= smooth(pr(t, 0.0, 0.3))
    img *= 1.0 - smooth(pr(t, TOTAL - 0.8, TOTAL - 0.05))
    return img


# ------------------------------------------------------------------ sonidos (t, nombre, vol, pan, dur)
def eventos_sfx():
    v = [(INI("gancho", 0) - 0.2, "pop", 0.5, 0.0, None), (g_27, "tic", 0.5, 0.3, None), (g_tardo, "reloj", 0.55, -0.4, None),
         (g_8, "pop", 0.45, 0.4, None), (g_por - 0.15, "whoosh", 0.5, 0.0, None), (g_abr, "puertas", 0.75, 0.0, None),
         (T0("equipo") - 0.25, "whoosh", 0.55, 0.0, None)]
    v += [(e0 - 0.1 + 0.14 * i, "pop", 0.45, (-0.5, 0.0, 0.5)[i], None) for i in range(3)]
    v += [(e_mand - 0.15, "burbuja", 0.5, -0.5, None), (e_mand + 0.3, "burbuja", 0.5, -0.5, None), (e_tres2 - 0.1, "burbuja", 0.5, -0.5, None)]
    v += [(x - 0.05, "pop", 0.4, 0.0, None) for x in (e_piensa, e_escribe, e_revisa)]
    v += [(e_pesado - 0.2, "ventilador", 0.45, 0.5, None)] + [(x - 0.05, "pop", 0.4, 0.5, None) for x in (e_voz, e_efectos, e_render)]
    v += [(T0("manana") - 0.1, "whoosh", 0.5, 0.0, None)] + [(m_cinco - 0.3 + 0.1 * i, "pop", 0.3, -0.4 + 0.2 * i, None) for i in range(5)]
    v += [(m1 + 0.2, "teclas", 0.35, 0.3, None)] + [(x - 0.05, "pop", 0.35, 0.3, None) for x in (m_tema, m_invest, m_guion)]
    v += [(m2 - 0.05, "whoosh", 0.45, 0.2, None)] + [(lerp(m_busca, m_juego, i / 7), "tic", 0.28, 0.3, None) for i in range(8)]
    v += [(m_tres - 0.1, "pop", 0.4, 0.4, None), (m3 - 0.05, "whoosh", 0.45, 0.5, None), (m_voz - 0.2, "ventilador", 0.35, 0.5, None),
          (m_hora - 0.1, "pop", 0.4, 0.2, None)]
    v += [(T0("tokens") - 0.1, "whoosh", 0.5, 0.0, None), (k0 - 0.05, "pop", 0.45, 0.0, None), (k_670 - 0.1, "pop", 0.4, -0.2, None)]
    v += [(x - 0.05, "pop", 0.3, -0.2, None) for x in (k_guion, k_codigo, k_ordenes)]
    v += [(k_leer - 0.2, "pagina", 0.5, -0.4, None)] + [(lerp(k_817 - 0.2, k_leidos, i / 9), "tic", 0.26, 0.3, None) for i in range(10)]
    v += [(k_leidos + 0.1, "pop", 0.45, 0.0, None), (k_63 - 0.35, "monedas", 0.6, -0.3, None)]
    v += [(T0("tarde") - 0.1, "whoosh", 0.5, 0.0, None), (d_efectos - 0.2, "ventilador", 0.45, 0.0, None), (d_hora - 0.1, "pop", 0.4, 0.4, None),
          (d_cae, "error", 0.75, 0.0, None), (d_espera, "espera", 0.45, -0.3, None)]
    v += [(lerp(d_espera, d_maquina, 0.15 + 0.28 * i) + 0.3, "whoosh", 0.3, -0.3, None) for i in range(3)]
    v += [(d_bueno - 0.1, "whoosh", 0.45, 0.0, None)] + [(lerp(d_49 - 0.5, d_55, i / 5), "tic", 0.25, 0.5, None) for i in range(6)]
    v += [(d_55 - 0.1, "pop", 0.4, 0.5, None), (d_fin + 0.3, "listo", 0.55, 0.0, None)]
    v += [(T0("cierre") - 0.1, "whoosh", 0.45, 0.0, None)] + [(x - 0.1, "pop", 0.4, 0.0, None) for x in (c_cuatro, c_dos, c_media, c_fila + 0.15)]
    v += [(c_recortar - 0.35, "whoosh", 0.45, 0.4, None), (c_fila2, "pop", 0.45, 0.0, None), (c_turno - 0.2, "whoosh", 0.4, 0.0, None),
          (c_caiga - 0.1, "listo", 0.55, 0.0, None)]
    return sorted(v)


try:
    from escena_base import TL, Escena  # noqa: E402

    class Mundo(Escena):
        def preparar(self):
            for t, nom, vol, pan, dur in eventos_sfx():
                if self.t0 <= t < self.t1 or (self.idx == 0 and t < self.t0):
                    kw = {"dur": dur} if dur else {}
                    self.ev(t, nom, vol, pan, **kw)

        def render(self, lz, t):
            return cuadro(t)

    CLASES = {e["id"]: Mundo for e in TL["escenas"]}
except Exception:                                    # fuera del motor (hojas de prueba)
    CLASES = {}
