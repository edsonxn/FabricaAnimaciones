# -*- coding: utf-8 -*-
"""MG del video «CHOVY se quedó SOLO» con el kit DOCU POLÉMICO de LoL (nucleo/mg_docu_lol.py). Cada escena se pre-renderiza a
medios/_fuente/mg_<id>.mp4 con la duración de su tramo de voz (TIEMPOS, sacado de timeline.json) y efectos.py la usa como clip,
mezclada con el VOD oficial y los videos de YouTube. DATOS REALES: investigacion/expediente_chovy.md.
NUEVAS (R48): vitrina (palmarés con hueco), línea de 8 Mundiales con verdugos, camino iluminado, cartas de las 4 partidas,
traspaso de camisetas GEN→HLE, plantilla antes/después; las del kit (expediente, muro, vs, cita, veredicto) vuelven con cambios.
    python mg_chovy.py hoja [ids] | <id> [<id>…] | todo
"""
import json
import math
import os
import subprocess
import sys

from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
import mg_docu_lol as LD  # noqa: E402
from mg_docu_lol import (D, ORO, ORO_C, ORO_OSC, HEX, ROJO, ROJO_OSC, NOCHE, PANEL, PANEL2, BLANCO, HUESO, GRIS,  # noqa: E402
                         AZUL_EQ, ROJO_EQ, COND, cl, seg, eo, eio, back, lerp, mezcla)

JUG = os.path.join(AQUI, "pegatinas", "jugadores")
EQD = os.path.join(AQUI, "iconos", "equipos")
ICO = os.path.join(AQUI, "iconos")
FUE = os.path.join(AQUI, "medios", "_fuente")
HLE_C, GEN_C = (243, 112, 33), (170, 140, 80)
_CL, _BU = {}, {}


def eq(n):
    for ext in (".png", ".webp"):
        p = os.path.join(EQD, n + ext)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(n)


def busto(n, alto=1.0):
    """Recorte desde ARRIBA (cara + hombros) de la foto oficial: la tarjeta siempre enseña la cara (R44)."""
    k = (n, alto)
    if k not in _BU:
        im = D.imagen(os.path.join(JUG, n + ".png"))
        x0, y0, x1, y1 = im.split()[3].getbbox()
        cx, lado = (x0 + x1) / 2, 470 * alto
        _BU[k] = im.crop((int(cx - lado / 2), max(0, y0 - 20), int(cx + lado / 2), int(max(0, y0 - 20) + lado * 1.05)))
    return _BU[k]


def clip(nombre, ini, vel=1.0):
    k = (nombre, ini, vel)
    if k not in _CL:
        _CL[k] = LD.Clip(os.path.join(FUE, nombre), ini, vel)
    return _CL[k]


def escribe(L, x, y, txt, tam, t, t0, col=BLANCO, vel=26, peso="Bold", ancla="ls"):
    n = int(max(0, (t - t0) * vel))
    if n <= 0:
        return
    s = txt[:n]
    L.texto(x, y, s, tam, col, ancla, 255, peso)
    if n < len(txt) or int(t * 3) % 2:
        w, _ = L.medir(s, tam, peso)
        L.rect(x + w + 6, y - tam * .8, x + w + 6 + tam * .45, y + 2, 0, fill=ORO, a=200)


def tarjeta(L, n, cx, cy, w, col=ORO, a=1.0, nombre=None, sub=None, gris=False, brillo=False):
    """Tarjeta de jugador: marco hextech, busto (cara), nombre abajo."""
    h = w * 1.25
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    LD.marco(L, x0, y0, x1, y1, col, 3 if not brillo else 5, 18, fill=mezcla(NOCHE, col, .16), a=255 * a, g=brillo)
    im = busto(n)
    if gris:
        im = LD.tratar(im, sat=0, luz=.55)
    L.pegar(im, cx, y0 + (h - w * .3) / 2 + 2, cubrir=(w - 12, h - w * .3 - 8), a=a)
    L.rect(x0 + 2, y1 - w * .3, x1 - 2, y1 - 2, 0, fill=mezcla(NOCHE, col, .35), a=235 * a)
    L.texto(cx, y1 - w * .17, (nombre or n).upper(), w * .15, ORO_C if not gris else GRIS, "mm", 255 * a, COND, track=2)
    if sub:
        L.texto(cx, y1 - w * .055, sub, w * .07, col, "mm", 255 * a, "SemiBold", track=2)
    return x0, y0, x1, y1


def copa(L, cx, cy, s, col=ORO, a=255, g=False):
    """Copa estilizada (trofeo genérico)."""
    L.poli([(cx - s * .5, cy - s * .55), (cx + s * .5, cy - s * .55), (cx + s * .38, cy - s * .05), (cx + s * .12, cy + s * .12),
            (cx - s * .12, cy + s * .12), (cx - s * .38, cy - s * .05)], col, a)
    L.arco(cx - s * .5, cy - s * .32, s * .2, 90, 270, col, s * .07, a, g)
    L.arco(cx + s * .5, cy - s * .32, s * .2, -90, 90, col, s * .07, a, g)
    L.rect(cx - s * .06, cy + s * .1, cx + s * .06, cy + s * .36, 0, fill=col, a=a)
    L.rect(cx - s * .3, cy + s * .34, cx + s * .3, cy + s * .48, 4, fill=col, a=a, g=g)


# =========================================================== M01 · el caso (sobre el VOD de la final)
def esc_caso(L, t, T):
    src = T.get("vod")
    if src and os.path.exists(os.path.join(FUE, src[0])):
        fr = LD.tratar(clip(src[0], src[1]).cuadro(t), sat=.3, luz=.55, tinte=(20, 60, 110), k=.45)
        z = 1.0 + .06 * t / T["dur"]
        L.pegar(fr, 960, 540, cubrir=(1920 * z, 1080 * z))
    y = lerp(-40, 1120, (t * .4) % 1)
    L.linea([(0, y), (1920, y)], ROJO, 2, 80, puntas=False, g=True)
    LD.kicker(L, 150, 240, "EXPEDIENTE · CRÓNICAS DE LIGOLEYEN", t, .1)
    D.palabras(L, 150, 410, "EL CASO", 84, t, .4, HUESO, peso=COND, ancla="l")
    LD.golpe(L, 150, 600, "CHOVY", 250, t, 1.0, ORO_C, g=True, ancla="ls")
    u = eo(seg(t, 1.8, 2.5))
    L.linea([(150, 640), (150 + 900 * u, 640)], ORO, 4, 230, g=True, puntas=False)
    if t > 2.1:
        LD.pastilla(L, 150, 700, "8 MUNDIALES  ·  0 TÍTULOS", 32, esc=back(seg(t, 2.1, 2.5)), ancla="l")
    if t > T.get("pregunta", 3.4):
        t0 = T.get("pregunta", 3.4)
        u = eo(seg(t, t0, t0 + .3))
        L.rect(150, 770, 150 + 1040 * u, 850, 4, fill=ROJO_OSC, a=235)
        escribe(L, 180, 830, "¿EL MEJOR... O EL PROBLEMA?", 54, t, t0 + .2, BLANCO, 30, COND)
    im = busto("Chovy")
    k = eo(seg(t, 1.0, 1.8))
    L.pegar(LD.tratar(im, sat=.15, luz=.9), 1440 + 80 * (1 - k), 560, h=760, a=.85 * k)
    dx, dy = LD.sacudida(t, 1.05, 14)
    return dict(zoom=1.02 + .03 * t / T["dur"], cx=.5 + dx / 400, cy=.5 + dy / 300,
                fuente_txt="Final de Worlds 2026 · LoL Esports" if src else None)


# =========================================================== M02 · expediente del acusado (con foto, datos reales)
CAMPOS = [("JUGADOR", "CHOVY", None), ("POSICIÓN", "MID", None), ("EQUIPO", "GEN.G", "GEN"), ("MUNDIALES JUGADOS", "8", None),
          ("MUNDIALES GANADOS", "0", None)]


def esc_expediente(L, t, T):
    LD.kicker(L, 110, 110, "EL ACUSADO", t, .1)
    u = eo(seg(t, 0, .6))
    x0 = lerp(-900, 180, u)
    LD.marco(L, x0, 190, x0 + 1560, 930, ORO, 3, 30, fill=PANEL)
    L.rect(x0 + 40, 160, x0 + 340, 200, 8, fill=PANEL2)
    L.texto(x0 + 190, 182, "CONFIDENCIAL", 22, ORO, "mm", 255, "Bold", track=4)
    k = back(seg(t, .5, 1.0))
    if k > .02:
        L.rect(x0 + 70, 250, x0 + 590, 860, 6, fill=BLANCO)
        L.rect(x0 + 86, 266, x0 + 574, 760, 0, fill=(18, 30, 44))
        L.pegar(busto("Chovy"), x0 + 330, 513, cubrir=(488 * k, 494 * k))
        L.texto(x0 + 330, 812, "SUJETO: JEONG JI-HOON", 30, NOCHE, "mm", 255, COND, track=2)
    for i, (et, val, logo) in enumerate(CAMPOS):
        y = 320 + i * 110
        t0 = 1.0 + i * .42
        a = eo(seg(t, t0, t0 + .3))
        if a <= 0:
            continue
        L.texto(x0 + 700, y, et, 24, GRIS, "ls", 255 * a, "SemiBold", track=3)
        L.linea([(x0 + 700, y + 62), (x0 + 1460, y + 62)], ORO_OSC, 1.5, 200 * a, puntas=False)
        escribe(L, x0 + 700, y + 50, val, 58, t, t0 + .1, ROJO if i == 4 else (ORO_C if i else ORO), 22, COND)
        if logo and t > t0 + .5:
            L.pegar(eq(logo), x0 + 960, y + 30, h=80 * back(seg(t, t0 + .5, t0 + .8)))
    ts = T.get("sello", 3.6)
    LD.sello(L, x0 + 1180, 760, "ACUSADO", t, ts, 100)
    dx, dy = LD.sacudida(t, ts + .05, 16)
    return dict(zoom=1.0 + .03 * eio(seg(t, 0, T["dur"])), cx=.5 + dx / 400, cy=.5 + dy / 300)


# =========================================================== M03 · vitrina: todo menos el Mundial (NUEVA)
VITRINA = [("LCK", 6, "LIGA DE COREA"), ("MSI", 2, "2024 · 2025"), ("EWC", 1, "COPA DEL MUNDO 2025"), ("ORO", 1, "JUEGOS ASIÁTICOS"),
           ("MVP", 5, "DE TEMPORADA LCK")]


def esc_vitrina(L, t, T):
    LD.kicker(L, 110, 110, "EL PALMARÉS", t, .1)
    ts = T.get("items", [.6 + i * .7 for i in range(len(VITRINA))])
    tm = T.get("mundial", ts[-1] + 1.5)
    foco = eo(seg(t, tm, tm + .8))
    for j, yy in enumerate((520, 900)):  # noqa                                   # repisas
        L.rect(120, yy, 1800, yy + 18, 4, fill=ORO_OSC, a=255 * eo(seg(t, 0, .5)))
        L.rect(120, yy + 18, 1800, yy + 30, 0, fill=NOCHE, a=180)
    for i, (sig, n, sub) in enumerate(VITRINA):
        cx = 280 + i * 340 if i < 4 else 280
        cy = 400 if i < 4 else 780
        u = back(seg(t, ts[i], ts[i] + .5))
        if u <= .02:
            continue
        a = 255 * lerp(1, .35, foco)
        if sig == "MVP":
            L.circulo(cx, cy - 10, 95 * u, fill=mezcla(NOCHE, ORO, .25), borde=ORO, w=5, a=a)
            L.texto(cx, cy - 10, "MVP", 60 * u, ORO_C, "mm", a, COND)
        else:
            copa(L, cx, cy - 20, 230 * u, ORO if sig != "ORO" else (230, 190, 80), a, g=foco < .1)
        num = int(round(n * eo(seg(t, ts[i] + .2, ts[i] + .9))))
        L.texto(cx + 120, cy - 130, f"×{num}", 72, ORO_C, "lm", a, COND)
        L.texto(cx, cy + 165, sig, 44, ORO_C, "mm", a, COND, track=2)
        L.texto(cx, cy + 200, sub, 20, HUESO, "mm", a * .9, "SemiBold", track=2)
    if t > tm:                                                            # el hueco del Mundial, con foco
        cx, cy = 1250, 740
        L.poli([(cx - 70, 0), (cx + 70, 0), (cx + 330, 900), (cx - 330, 900)], (255, 240, 200), 40 * foco)
        L.rect(cx - 190, cy - 150, cx + 190, cy + 150, 10, borde=ORO_C, w=3, a=255 * foco)
        L.discontinua([(cx - 120, cy - 100), (cx + 120, cy - 100), (cx + 120, cy + 60), (cx - 120, cy + 60), (cx - 120, cy - 100)],
                      GRIS, 3, 220 * foco)
        L.texto(cx, cy - 20, "?", 120 * foco, GRIS, "mm", 200 * foco, COND)
        L.texto(cx, cy + 110, "MUNDIAL", 44, ORO_C, "mm", 255 * foco, COND, track=3)
        LD.golpe(L, cx + 330, cy - 40, "0", 230, t, tm + .6, ROJO, g=True)
    dx, dy = LD.sacudida(t, tm + .65, 14)
    return dict(zoom=1.0 + .25 * eio(seg(t, tm, tm + 1.2)), cx=lerp(.5, .62, eio(seg(t, tm, tm + 1.2))) + dx / 400,
                cy=lerp(.5, .62, eio(seg(t, tm, tm + 1.2))) + dy / 300)


# =========================================================== M04 · 8 Mundiales, 8 verdugos (NUEVA)
LINEA = [(2019, "GRF", "GRIFFIN", "CUARTOS", "IG", "INVICTUS GAMING", "3-1"),
         (2020, None, "DRX", "CUARTOS", None, "DAMWON", "3-0"),
         (2021, "HLE", "HANWHA LIFE", "CUARTOS", "T1", "T1", "3-0"),
         (2022, "GEN", "GEN.G", "SEMIFINAL", None, "DRX", "3-1"),
         (2023, "GEN", "GEN.G", "CUARTOS", "BLG", "BILIBILI", "3-2"),
         (2024, "GEN", "GEN.G", "SEMIFINAL", "T1", "T1", "3-1"),
         (2025, "GEN", "GEN.G", "SEMIFINAL", "KT", "KT ROLSTER", "3-1"),
         (2026, "GEN", "GEN.G", "FINAL", "BLG", "BILIBILI", "3-1")]
PASO = 470


def _escudo(L, cx, cy, logo, txt, s, a):
    L.circulo(cx, cy, s * .62, fill=mezcla(NOCHE, ORO, .12), borde=ORO_OSC, w=3, a=a)
    if logo:
        L.pegar(eq(logo), cx, cy, h=s * .9, a=a / 255)
    else:
        L.texto(cx, cy, txt, s * .36, ORO_C, "mm", a, COND)


def esc_linea(L, t, T):
    ts = T.get("anios", [1 + i * 3 for i in range(8)])
    # la cámara sigue al último año revelado
    act = sum(1 for x in ts if t >= x) - 1
    xa = lambda i: 380 + i * PASO                                         # noqa: E731
    cam_obj = 0 if act < 2 else min(xa(act) - 1100, xa(7) - 1500)
    cam = cam_obj
    for i in range(1, 8):                                                 # transición suave entre posiciones
        if ts[i] - .6 < t < ts[i] + .6 and i >= 2:
            u = eio(seg(t, ts[i] - .6, ts[i] + .2))
            prev = 0 if i - 1 < 2 else min(xa(i - 1) - 1100, xa(7) - 1500)
            cam = lerp(prev, min(xa(i) - 1100, xa(7) - 1500), u)
    LD.kicker(L, 110, 100, "8 MUNDIALES · 8 VERDUGOS", t, .1)
    yl = 560
    u0 = eo(seg(t, 0, 1.0))
    L.linea([(60, yl), (60 + 1800 * u0, yl)], ORO_OSC, 4, 255, puntas=False)
    for i, (an, logo, eqn, ronda, vlogo, vnom, mar) in enumerate(LINEA):
        x = xa(i) - cam
        if x < -300 or x > 2220 or t < ts[i]:
            continue
        u = back(seg(t, ts[i], ts[i] + .45))
        fin = i == 7
        L.circulo(x, yl, 20 * u, fill=ROJO if not fin else ORO, borde=ORO_C, w=3, g=True)
        L.texto(x, yl - 330, str(an), 74 * u, ORO_C, "mm", 255, COND)
        _escudo(L, x, yl - 190, logo, eqn, 150 * u, 255)
        L.texto(x, yl - 85, eqn, 26, HUESO, "mm", 255 * cl(u), "SemiBold", track=2)
        LD.pastilla(L, x, yl + 60, ronda, 24, fondo=ORO if fin else PANEL2, tinta=NOCHE if fin else ORO_C, esc=cl(u))
        v = back(seg(t, ts[i] + .5, ts[i] + .95))
        if v > .02:
            L.linea([(x, yl + 90), (x, yl + 130)], ROJO, 3, 200, puntas=False)
            _escudo(L, x, yl + 220, vlogo, vnom, 150 * v, 255)
            L.texto(x, yl + 330, vnom, 28, ROJO, "mm", 255 * cl(v), COND, track=2)
            L.texto(x, yl + 375, mar, 40, BLANCO, "mm", 255 * cl(v), COND)
            if i == 1 and t > ts[1] + T.get("canyon", 2.2):                 # 2020: el jungla de DAMWON era Canyon
                k = back(seg(t, ts[1] + T.get("canyon", 2.2), ts[1] + T.get("canyon", 2.2) + .5))
                tarjeta(L, "Canyon", x + 230, yl + 230, 170 * k, ROJO, sub="JUNGLA DE DAMWON", brillo=True)
        if t > ts[i] + 1.0:                                               # tachón rojo sobre el año
            uc = eo(seg(t, ts[i] + 1.0, ts[i] + 1.3))
            L.linea([(x - 110, yl - 300), (x - 110 + 220 * uc, yl - 360)], ROJO, 9, 230, g=True)
    return dict(zoom=1.0, cx=.5, cy=.5)


# =========================================================== M05 · muro de agradecimientos (comentarios REALES)
COMS_GRACIAS = ["Ugy7xJwM6CLuTPsLLid4AaABAg", "Ugyb1O7bslh_04efIcx4AaABAg", "UgwxjbSBA9EWgHzuCs54AaABAg.AdQcWItnjkBAdRvxqO6dB8",
                "Ugy9606X8BR9bQyc3tB4AaABAg.AdPgknb0_iMAdQCuVqFC6Y"]
POS_G = [(520, 360, -3), (1400, 330, 3), (560, 760, 2), (1380, 760, -2)]


def esc_muro(L, t, T):
    LD.kicker(L, 110, 100, "GRACIAS POR COMENTAR", t, .1)
    ts = T.get("coms", [.3 + i * 2.5 for i in range(4)])
    act = max([i for i in range(4) if t >= ts[i]], default=-1)
    for i in range(4):
        if t < ts[i]:
            continue
        ruta = os.path.join(AQUI, "pegatinas", f"com_{COMS_GRACIAS[i]}.png")
        u = back(seg(t, ts[i], ts[i] + .5), 1.2)
        if i == act:
            L.pegar(ruta, 960, 640 + 500 * (1 - u), w=1250, giro=(-1.5 if i % 2 else 1.5))
        else:                                                   # los anteriores se van arriba, chicos
            v = eio(seg(t, ts[i + 1], ts[i + 1] + .5))
            x, y = lerp(960, 330 + i * 630, v), lerp(640, 250, v)
            L.pegar(ruta, x, y, w=lerp(1250, 560, v), a=lerp(1, .5, v), giro=(-1.5 if i % 2 else 1.5))
    return dict(zoom=1.0 + .02 * t / T["dur"])


# =========================================================== M06 · el camino a la final (NUEVA)
CAMINO = [("FASE SUIZA", "3-0", ["IG", "HLE", "LYON"]), ("CUARTOS", "3-0", ["LYON"]), ("SEMIFINAL", "3-0", ["IG"]),
          ("LA FINAL", "?", ["BLG"])]


def esc_camino(L, t, T):
    LD.kicker(L, 110, 100, "WORLDS 2026 · EL CAMINO DE GEN.G", t, .1)
    ts = T.get("etapas", [.5, 2.0, 3.5, 5.0])
    xs = [300, 760, 1220, 1650]
    y = 560
    for i in range(3):
        if t > ts[i] + .3:
            u = eo(seg(t, ts[i] + .3, ts[i + 1]))
            L.linea([(xs[i] + 150, y), (xs[i] + 150 + (xs[i + 1] - xs[i] - 300) * u, y)], ORO, 8, g=True, puntas=False)
    for i, (nom, mar, rivales) in enumerate(CAMINO):
        u = back(seg(t, ts[i], ts[i] + .5))
        if u <= .02:
            continue
        x = xs[i]
        fin = i == 3
        col = ROJO if fin else ORO
        LD.marco(L, x - 150, y - 200 * u, x + 150, y + 200 * u, col, 4 if fin else 3, 20, fill=mezcla(NOCHE, col, .14), g=fin)
        if u > .8:
            L.texto(x, y - 150, nom, 34, ORO_C, "mm", 255, COND, track=2)
            for j, r in enumerate([] if fin else rivales):
                L.pegar(eq(r), x + (j - (len(rivales) - 1) / 2) * 90, y - 50, h=80 if len(rivales) > 1 else 120)
            if fin:
                L.pegar(eq("GEN"), x - 80, y - 50, h=80)
                L.texto(x, y - 50, "vs", 28, HUESO, "mm", 255, "SemiBold")
                L.pegar(eq("BLG"), x + 80, y - 50, h=80)
            LD.golpe(L, x, y + 100, mar, 110, t, ts[i] + .25, ROJO if fin else ORO_C, g=True)
    tp = T.get("cien")
    if tp and t > tp:
        LD.pastilla(L, 1220, 820, "PARTIDA N.º 100 EN MUNDIALES", 30, fondo=ORO, esc=back(seg(t, tp, tp + .4)))
    tr = T.get("revancha")
    if tr and t > tr:
        LD.sello(L, 1220, 320, "REVANCHA DE 2019", t, tr, 46, HEX, giro=8)
    return dict(zoom=1.0 + .04 * eio(seg(t, 0, T["dur"])))


# =========================================================== M07 · las 4 partidas de la final, carta a carta (NUEVA)
CARTAS = [(1, "GEN", "Syndra", "38:59", (19, 4)), (2, "BLG", "Orianna", "53:16", (14, 19)), (3, "BLG", "Annie", "37:39", (8, 20)),
          (4, "BLG", "Akali", "42:58", (11, 21))]


def esc_cartas(L, t, T):
    LD.kicker(L, 110, 100, "LA FINAL · GEN.G vs BILIBILI", t, .1)
    ts = T.get("cartas", [.4, 2.4, 4.4, 6.4])
    marc = [0, 0]
    for i, (n, gan, camp, dur, (kg, kb)) in enumerate(CARTAS):
        x = 300 + i * 440
        u = seg(t, ts[i], ts[i] + .6)
        if u <= 0:
            continue
        gira = abs(math.cos(math.pi * eo(u)))                             # la carta da media vuelta (de dorso a cara)
        cara = u > .5
        w = 360 * max(.04, gira)
        y0, y1 = 250, 830
        col = AZUL_EQ if gan == "GEN" else ROJO_EQ
        LD.marco(L, x - w / 2, y0, x + w / 2, y1, ORO if not cara else col, 3, 18, fill=PANEL if cara else PANEL2, g=cara and u >= 1)
        if not cara:
            L.texto(x, 540, "?", 120 * gira, ORO_OSC, "mm", 255, COND)
            continue
        marc[0 if gan == "GEN" else 1] += 1
        k = gira
        L.texto(x, 300, f"PARTIDA {n}", 34 * k, ORO_C, "mm", 255, COND, track=2)
        L.pegar(os.path.join(ICO, camp + ".png"), x, 430, h=150 * k)
        L.texto(x, 530, f"CHOVY · {camp.upper()}", 24 * k, HUESO, "mm", 255, "SemiBold", track=1)
        L.texto(x, 600, f"{kg}  –  {kb}", 54 * k, BLANCO, "mm", 255, COND)
        L.texto(x, 645, "ASESINATOS GEN – BLG", 16 * k, GRIS, "mm", 255, "SemiBold", track=1)
        L.pegar(eq(gan), x, 725, h=80 * k)
        L.texto(x, 795, f"GANA {'GEN.G' if gan == 'GEN' else 'BILIBILI'} · {dur}", 22 * k, col, "mm", 255, COND, track=2)
    if t > ts[0] + .6:                                                    # marcador de la serie
        L.texto(960, 920, f"GEN.G  {marc[0]}  –  {marc[1]}  BILIBILI", 64, ORO_C, "mm", 255, COND, g=True)
    to = T.get("baron")                                                   # partida 4: la pelea del Barón (VOD 29695-29727)
    if to and t > to:
        x = 300 + 3 * 440
        LD.pastilla(L, x, 200, "MIN 26 · BARÓN: BLG GANA 3 x 1", 22, fondo=ROJO, tinta=BLANCO, esc=back(seg(t, to, to + .4)))
    tc = T.get("campeon")
    if tc and t > tc:
        LD.sello(L, 960, 520, "BLG CAMPEÓN DEL MUNDO", t, tc, 92, ROJO, giro=-8)
    dx, dy = LD.sacudida(t, (tc or 99) + .05, 18)
    return dict(zoom=1.0, cx=.5 + dx / 400, cy=.5 + dy / 300)


# =========================================================== M08 · mid contra mid (L06 cambiada: KDA y MVP)
FILAS = [("ASESINATOS", 17, 13, "{:.0f}", False), ("MUERTES", 17, 6, "{:.0f}", True), ("ASISTENCIAS", 18, 41, "{:.0f}", False),
         ("KDA", 2.06, 9.0, "{:.2f}", False)]


def esc_vs(L, t, T):
    u = eo(seg(t, 0, .6))
    L.poli([(-1100 * (1 - u), 0), (1010 - 1100 * (1 - u), 0), (910 - 1100 * (1 - u), 1080), (-1100 * (1 - u), 1080)],
           mezcla(NOCHE, AZUL_EQ, .25), 255)
    L.poli([(1010 + 1100 * (1 - u), 0), (1920 + 1100 * (1 - u), 0), (1920 + 1100 * (1 - u), 1080), (910 + 1100 * (1 - u), 1080)],
           mezcla(NOCHE, ROJO_EQ, .25), 255)
    if u > .9:
        L.linea([(1010, 0), (910, 1080)], ORO, 4, 230, g=True)
    k1, k2 = eo(seg(t, .3, 1.0)), eo(seg(t, .45, 1.15))
    L.pegar(busto("Chovy"), 470 - 700 * (1 - k1), 390, h=470)
    L.pegar(busto("Knight"), 1450 + 700 * (1 - k2), 390, h=470)
    L.texto(470, 110, "CHOVY", 70, ORO_C, "mm", 255 * k1, COND, track=2)
    L.texto(1450, 110, "KNIGHT", 70, ORO_C, "mm", 255 * k2, COND, track=2)
    if k1 > .5:
        L.pegar(eq("GEN"), 220, 110, h=80 * k1)
        L.pegar(eq("BLG"), 1700, 110, h=80 * k2)
    tm = T.get("mvp", 1.6)
    if t > tm:
        LD.pastilla(L, 1450, 640, "MVP DE LA FINAL", 34, fondo=ORO, esc=back(seg(t, tm, tm + .4)))
    ts = T.get("filas", [2.4 + j * 1.0 for j in range(4)])
    for j, (nom, a, b, fmt, menos) in enumerate(FILAS):
        y = 735 + j * 82
        uj = eo(seg(t, ts[j], ts[j] + .6))
        if uj <= 0:
            continue
        m = max(a, b)
        L.texto(960, y - 28, nom, 20, HUESO, "mm", 230 * uj, "SemiBold", track=2)
        wa, wb = 500 * a / m * uj, 500 * b / m * uj
        gana_a = (a < b) if menos else (a > b)
        L.rect(940 - wa, y - 10, 940, y + 14, 6, fill=AZUL_EQ, a=255 if gana_a else 120, g=gana_a and uj > .95)
        L.rect(980, y - 10, 980 + wb, y + 14, 6, fill=ROJO_EQ, a=120 if gana_a else 255, g=(not gana_a) and uj > .95)
        L.texto(940 - wa - 16, y + 2, fmt.format(a * uj), 34, BLANCO, "rm", 255 * uj)
        L.texto(980 + wb + 16, y + 2, fmt.format(b * uj), 34, BLANCO, "lm", 255 * uj)
    L.texto(960, 1050, "LA FINAL COMPLETA · 4 PARTIDAS", 18, GRIS, "mm", 200 * u, "SemiBold", track=2)
    return dict(zoom=1.02)


# =========================================================== M09 · la cita (texto exacto traducido, con su cara)
def esc_cita(L, t, T):
    n, txt, quien = T["quien"], T["texto"], T["pie"]
    u = eo(seg(t, 0, .6))
    L.rect(0, 0, 1920, 1080, 0, fill=mezcla(NOCHE, tuple(T.get("col", ORO)), .08), a=255 * u)
    L.pegar(LD.tratar(busto(n), sat=.6), 430 - 200 * (1 - u), 560, h=820, a=u)
    L.texto(820, 300, "“", 260, tuple(T.get("col", ORO)), "mm", 255 * u, COND, g=True)
    lineas, linea = [], ""
    for p in txt.split():
        if len(linea) + len(p) > 30:
            lineas.append(linea)
            linea = p
        else:
            linea = (linea + " " + p).strip()
    lineas.append(linea)
    t0 = .6
    for i, ln in enumerate(lineas):
        escribe(L, 800, 420 + i * 92, ln, 72, t, t0, ORO_C, 34, COND)
        t0 += len(ln) / 34
    if t > t0:
        L.linea([(800, 420 + len(lineas) * 92 - 10), (800 + 300 * eo(seg(t, t0, t0 + .4)), 420 + len(lineas) * 92 - 10)],
                tuple(T.get("col", ORO)), 3, 230, puntas=False)
        L.texto(800, 420 + len(lineas) * 92 + 40, quien, 30, tuple(T.get("col", ORO)), "ls", 255 * eo(seg(t, t0, t0 + .4)), "Bold", track=3)
    return dict(zoom=1.0 + .05 * eio(seg(t, 0, T["dur"])), cx=.55)


# =========================================================== M10 · traspaso: las camisetas cambian (NUEVA)
def esc_traspaso(L, t, T):
    LD.kicker(L, 110, 100, T.get("kicker", "LO QUE SE LLEVÓ HANWHA LIFE"), t, .1)
    tf = T.get("fin", .6)                                                # 16-nov: fin de contrato
    tc, tk, tr = T.get("canyon", 3.0), T.get("kiin", 4.5), T.get("career", 6.0)
    fila = T.get("fila")                                                 # la plantilla de HLE 2027 completa
    if fila and t > fila:
        u = eo(seg(t, fila, fila + .6))
        nombres = [("Kiin", "TOP", True), ("Canyon", "JUNGLA", True), ("Zeka", "MID", False), ("Gumayusi", "TIRADOR", False),
                   ("Career", "SOPORTE", False)]
        for i, (n, pos, exg) in enumerate(nombres):
            x = 260 + i * 350
            tarjeta(L, n, x, 560 + 400 * (1 - back(seg(t, fila + i * .12, fila + i * .12 + .5))), 290, HLE_C, sub=pos, brillo=exg)
            if exg and u > .9:
                LD.pastilla(L, x, 330, "EX GEN.G", 24, fondo=ROJO, tinta=BLANCO)
        L.pegar(eq("HLE"), 960, 930, h=110 * u)
        tg = T.get("guma")
        if tg and t > tg:
            LD.pastilla(L, 260 + 3 * 350, 820, "2 VECES CAMPEÓN DEL MUNDO", 20, fondo=ORO, esc=back(seg(t, tg, tg + .4)))
        return dict(zoom=1.0)
    for i, (n, pos, tt) in enumerate((("Kiin", "TOP", tk), ("Canyon", "JUNGLA", tc))):
        x = 560 + i * 520
        hle = t > tt + .3
        u = seg(t, tt, tt + .6)
        gira = abs(math.cos(math.pi * eo(u))) if 0 < u < 1 else 1.0
        col = HLE_C if hle else GEN_C
        tarjeta(L, n, x, 540, 380 * max(.05, gira), col, sub=pos, brillo=hle)
        if gira > .6:
            L.pegar(eq("HLE" if hle else "GEN"), x + 150, 330, h=90)
        if t > tf and not hle:
            LD.pastilla(L, x, 830, "16 NOV · FIN DE CONTRATO", 22, fondo=ROJO, tinta=BLANCO, esc=back(seg(t, tf, tf + .4)))
        if hle:
            LD.pastilla(L, x, 830, ("24" if n == "Canyon" else "26") + " NOV · HANWHA LIFE", 22, fondo=HLE_C, tinta=NOCHE,
                        esc=back(seg(t, tt + .3, tt + .7)))
    if t > tr:
        k = back(seg(t, tr, tr + .5))
        tarjeta(L, "Career", 1560, 540, 300 * k, HLE_C, sub="SOPORTE", brillo=True)
        LD.pastilla(L, 1560, 790, "28 NOV · HANWHA LIFE", 22, fondo=HLE_C, tinta=NOCHE, esc=k)
    return dict(zoom=1.0 + .03 * eio(seg(t, 0, T["dur"])))


# =========================================================== M11 · Gen.G antes y después (NUEVA)
G26 = [("Kiin", "TOP"), ("Canyon", "JUNGLA"), ("Chovy", "MID"), ("Ruler", "TIRADOR"), ("Duro", "SOPORTE")]
G27 = {0: "Siwoo", 1: "Sharvel", 4: "Cloud"}
VIENE = {"Siwoo": "DPLUS KIA", "Sharvel": "DN SOOPERS", "Cloud": "ACADEMIA T1"}


def esc_plantilla(L, t, T):
    LD.kicker(L, 110, 100, "GEN.G · LA FINAL  →  2027", t, .1)
    ts = T.get("sale", 1.0)
    tn = T.get("nuevos", [2.0, 3.0, 4.0])
    tq = T.get("quedan", 5.5)
    tc = T.get("contrato", 7.0)
    for i, (n, pos) in enumerate(G26):
        x = 260 + i * 350
        if i in G27:
            j = list(G27).index(i)
            cae = eio(seg(t, ts + j * .15, ts + j * .15 + .6))
            if cae < 1:
                tarjeta(L, n, x, 520 + 700 * cae, 290, GEN_C, sub=pos, gris=t > ts, a=1 - cae * .5)
            if t > tn[j]:
                nv = G27[i]
                k = back(seg(t, tn[j], tn[j] + .5))
                tarjeta(L, nv, x, 520 - 500 * (1 - k), 290, HEX, sub=pos)
                if k > .9:
                    LD.pastilla(L, x, 260, "NUEVO · " + VIENE[nv], 20, fondo=HEX, tinta=NOCHE)
        else:
            q = t > tq
            tarjeta(L, n, x, 520, 290 * (1 + .08 * eo(seg(t, tq, tq + .4)) if q else 1), ORO, sub=pos, brillo=q)
            if q:
                LD.pastilla(L, x, 260, "SE QUEDA", 22, fondo=ORO, esc=back(seg(t, tq, tq + .4)))
    if t > .02:
        L.pegar(eq("GEN"), 960, 860, h=90 * eo(seg(t, 0, .5)))
    if t > tc:
        u = eo(seg(t, tc, tc + .4))
        L.rect(560, 930, 560 + 800 * u, 1010, 6, fill=ROJO_OSC, a=240)
        escribe(L, 590, 985, "CONTRATO DE CHOVY: HASTA 2027", 46, t, tc + .2, BLANCO, 30, COND)
    return dict(zoom=1.0 + .03 * eio(seg(t, 0, T["dur"])))


# =========================================================== M12 · veredicto (L08 cambiada: MALDITO ↔ CULPABLE)
def esc_veredicto(L, t, T):
    LD.kicker(L, 110, 100, "EL VEREDICTO", t, .1)
    src = T.get("vod")
    if src and os.path.exists(os.path.join(FUE, src[0])):
        k = eo(seg(t, 0, .6))
        LD.pantalla_clip(L, clip(src[0], src[1]).cuadro(t), lerp(-400, 520, k), 520, 760)
    else:
        L.pegar(busto("Chovy"), 520, 560, h=700)
    cx, cy, R = 1380, 640, 330
    ug = eo(seg(t, .4, 1.1))
    pasos = 40
    for i in range(int(pasos * ug)):
        a0 = 180 + i * 180 / pasos
        L.arco(cx, cy, R, a0 + .6, a0 + 180 / pasos - .6, mezcla(HEX, ROJO, i / pasos), 38, g=True)
    if ug > .9:
        L.texto(cx - R + 20, cy + 60, "MALDITO", 30, HEX, "mm", 255, COND, track=2)
        L.texto(cx + R - 20, cy + 60, "CULPABLE", 30, ROJO, "mm", 255, COND, track=2)
    tf, tc = T.get("favor", 1.2), T.get("contra", 3.5)
    ang = 40 * LD_res(t - tf) + 100 * LD_res(t - tc)                   # a favor: poco; en contra: mucho; queda en 2027
    th = math.radians(180 + ang)
    tip = (cx + (R - 50) * math.cos(th), cy + (R - 50) * math.sin(th))
    L.linea([(cx, cy), tip], ORO_C, 9, g=True)
    L.circulo(cx, cy, 26, fill=NOCHE, borde=ORO, w=6, g=True)
    tj = T.get("jurado", 99)
    if t > T.get("decide", 99):
        LD.golpe(L, cx, cy + 170, "2027 DECIDE", 100, t, T["decide"], ORO_C, g=True)
    if t > tj:
        LD.pastilla(L, cx, cy + 290, "TÚ ERES EL JURADO", 34, fondo=ROJO, tinta=BLANCO, esc=back(seg(t, tj, tj + .4)))
    return dict(zoom=1.02, fuente_txt="Final de Worlds 2026 · LoL Esports" if src else None)


def LD_res(u):
    return 0.0 if u <= 0 else 1 - math.exp(-4.5 * u) * math.cos(8 * u)


ESC = dict(caso=esc_caso, expediente=esc_expediente, vitrina=esc_vitrina, linea=esc_linea, muro=esc_muro, camino=esc_camino,
           cartas=esc_cartas, vs=esc_vs, cita=esc_cita, traspaso=esc_traspaso, plantilla=esc_plantilla, veredicto=esc_veredicto)


def escenas():
    """{nombre_de_clip: (función, T)}; T (duración y marcas) sale de mg_tiempos.json (lo escribe efectos.py) o de valores por omisión."""
    p = os.path.join(AQUI, "mg_tiempos.json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


def cuadro(fn, T, t):
    L = D.Lienzo()
    cam = ESC[fn](L, t, T)
    return D.componer(L, t, **cam)


def render(nombre, spec):
    fn, T = spec["fn"], spec
    out = os.path.join(FUE, f"mg_{nombre}.mp4")
    os.makedirs(FUE, exist_ok=True)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{D.W}x{D.H}", "-r",
                          str(D.FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", out],
                         stdin=subprocess.PIPE)
    for f in range(int(T["dur"] * D.FPS)):
        p.stdin.write(cuadro(fn, T, f / D.FPS))
    p.stdin.close()
    p.wait()
    print("listo", out)


def hoja(sel=None, n=6):
    E = escenas()
    ids = sel or list(E)
    filas = []
    for k in ids:
        T = E[k]
        filas.append([Image.frombytes("RGB", (D.W, D.H), cuadro(T["fn"], T, T["dur"] * (i + .5) / n)).resize((320, 180))
                      for i in range(n)])
    hh = Image.new("RGB", (320 * n, 180 * len(filas)))
    for r, fila in enumerate(filas):
        for c, im in enumerate(fila):
            hh.paste(im, (c * 320, r * 180))
    out = os.path.join(AQUI, "previews", "mg_hoja.jpg")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    hh.save(out, quality=85)
    print(out)


if __name__ == "__main__":
    a = sys.argv[1:]
    E = escenas()
    if a and a[0] == "hoja":
        hoja(a[1:] or None)
    else:
        for k in (a if a and a[0] != "todo" else list(E)):
            for intento in range(4):
                try:
                    render(k, E[k])
                    break
                except MemoryError:
                    import time
                    time.sleep(20)
