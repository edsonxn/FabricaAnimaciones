# -*- coding: utf-8 -*-
"""PLANO A (frases 0-1): en la cocina la niña levanta el Pepper X en arco, lo MUERDE (anticipación, ¡crunch!), «el más picante
del mundo»; tarjeta Scoville (jalapeño 8 000 vs. Pepper X 2 693 000: la barra se sale del papel); luego la reacción con efectos
en capas: arde la boca (fuego), lloran los ojos (fuentes), escurre la nariz, suda, y la cocina se vuelve HORNO.
La mano (piezas_chile.mano) va con brazo IK: siempre toca el chile; al quemarse lo avienta y se abanica (dedos con retraso)."""
import math

import cv2
import numpy as np

from acuarela import (H, W, TINTA, brillo, clamp, cinta, curva, e_back, e_out, elipse, forma, lavado, lerp, linea, mancha_pts,
                      pr, rgb, rotulo, rrect, suave, terminar)
from comun import ww
from personajes import BLANCO, ROSA, gota
from personajes_ia import SUETER, nina
from piezas_chile import AMARILLO_F, NARANJA, ROJO, brazo_ik, chile_x, cocina, jalapeno, llamas, mano
from utileria import vapor

T_INI = 0.0
G = "gancho"
tImagina, tMuerdes, tChile, tPicante, tMundo = ww(G, 0, "imagina"), ww(G, 0, "muerdes"), ww(G, 0, "chile"), ww(G, 0, "picante"), ww(G, 0, "mundo")
tUno, tCientos, tVeces, tJalapeno = ww(G, 0, "uno"), ww(G, 0, "cientos"), ww(G, 0, "veces"), ww(G, 0, "jalapeno")
tEn, tArde, tLloran, tEscurre, tSudas, tComo, tHorno = (ww(G, 1, "en"), ww(G, 1, "arde"), ww(G, 1, "lloran"), ww(G, 1, "escurre"),
                                                        ww(G, 1, "sudas"), ww(G, 1, "como"), ww(G, 1, "horno"))
T_FIN = ww(G, 2, "pero")

NX, NY, NS = 620, 836, 3.0          # niña: centro del torso y escala
MESA = 812                          # desde aquí la mesa tapa
SM = 0.86 * NS                      # escala de la mano
CS = 0.85 * SM                       # escala del chile en la mano
HOMBRO = (NX + 40 * NS, NY - 40 * NS)
BOCA = (NX, NY - 78 * NS)
OJOS = ((NX - 27 * NS, NY - 110 * NS), (NX + 27 * NS, NY - 110 * NS))
NARIZ = (NX, NY - 94 * NS)
CAB = (NX, NY - 118 * NS)


def zoom(im, cx, cy, z):
    if z <= 1.001:
        return im
    M = np.array([[z, 0, cx - z * cx], [0, z, cy - z * cy]], np.float32)
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def a_mundo(p, z, c=CAB):
    """Punto de la escena → pantalla con el zoom de cámara aplicado."""
    return (c[0] + z * (p[0] - c[0]), c[1] + z * (p[1] - c[1]))


# ------------------------------------------------------------ cámara
def camara(t):
    z = 1.0 + 0.32 * suave(pr(t, tEn - 0.1, tArde + 0.2))           # se acerca a la cara cuando empieza a arder
    z -= 0.2 * suave(pr(t, tComo - 0.3, tHorno))                    # y se aleja para que se vea el horno
    return z


# ------------------------------------------------------------ la mano: claves (t, muñeca, ángulo, cierre) con arco
def _con_punta(punta, ang):
    """Muñeca para que la PUNTA del chile quede en `punta` con la mano apuntando a `ang`."""
    d = 28 * SM + 46 * CS
    return (punta[0] - d * math.cos(ang), punta[1] - d * math.sin(ang))


A_BOCA = math.pi - 0.18
CLAVES = [
    (0.00, (905, 800), -0.25, 0.62, 0),
    (tImagina - 0.12, (912, 818), -0.18, 0.66, 0),                  # anticipación: baja un poco antes de levantar
    (tImagina + 0.45, (860, 560), -0.95, 0.62, 70),                # sube en arco (e_back) y presenta el chile
    (tMuerdes + 0.02, (880, 600), -0.7, 0.62, 0),                  # se acomoda
    (tChile - 0.06, _con_punta((BOCA[0] + 18, BOCA[1] - 4), A_BOCA), A_BOCA, 0.66, -40),   # a la boca
    (tChile + 0.12, _con_punta((BOCA[0] + 26, BOCA[1] - 2), A_BOCA), A_BOCA, 0.7, 0),      # ¡crunch!
    (tPicante + 0.1, (870, 615), -0.62, 0.62, 50),                 # lo retira, mordido
]


def _pose_mano(t):
    if t >= tArde - 0.05:
        return None
    if t <= CLAVES[0][0]:
        k = CLAVES[0]
        return k[1], k[2], k[3]
    for a, b in zip(CLAVES, CLAVES[1:]):
        if a[0] <= t <= b[0]:
            u = pr(t, a[0], b[0])
            e = e_back(u, 1.2) if b[4] > 60 else suave(u)
            x = lerp(a[1][0], b[1][0], e)
            y = lerp(a[1][1], b[1][1], e) - b[4] * math.sin(math.pi * clamp(u))
            return (x, y), lerp(a[2], b[2], suave(u)), lerp(a[3], b[3], suave(u))
    k = CLAVES[-1]                                                  # sostiene el chile y se mece suave
    f = t - k[0]
    return (k[1][0] + 6 * math.sin(f * 2.1), k[1][1] + 5 * math.sin(f * 2.9)), k[2] + 0.05 * math.sin(f * 2.1 - 0.5), k[3]


def _mano_abanico(t):
    """Después de aventar el chile: se abanica la boca. La muñeca guía, el giro llega tarde y los dedos más tarde aún."""
    u = pr(t, tArde - 0.05, tArde + 0.35)
    w = 2 * math.pi * 3.0
    f = t - tArde
    x = BOCA[0] + 330 + 36 * math.sin(w * f)
    y = BOCA[1] + 40 + 10 * math.sin(2 * w * f)
    p0 = (930, 470)                                                 # donde suelta el chile
    p = (lerp(p0[0], x, suave(u)), lerp(p0[1], y, suave(u)))
    ang = -math.pi / 2 + 0.1 + 0.4 * math.sin(w * f - 0.7)        # giro con retraso
    cierra = 0.08 + 0.1 * (0.5 + 0.5 * math.sin(w * f - 1.5))        # los dedos se doblan aún más tarde
    if t < tArde + 0.05:                                            # el aventón: sube, abre la mano
        v = pr(t, tArde - 0.3, tArde + 0.05)
        p = (lerp(870, p0[0], e_out(v)), lerp(615, p0[1], e_out(v)))
        ang, cierra = lerp(-0.62, -1.25, e_out(v)), lerp(0.62, 0.0, pr(t, tArde - 0.05, tArde + 0.05))
    return p, ang, cierra


# ------------------------------------------------------------ la niña y su cara
def _cara(t):
    if t < tArde - 0.6:
        if tChile - 0.05 < t < tChile + 0.25:
            return "apretados", "abierta"
        if tMuerdes - 0.05 < t < tChile - 0.05:
            return "normal", "abierta"                              # abre la boca grande antes de morder
        if tChile + 0.25 < t < tJalapeno + 0.3:
            return "normal", ("o" if int((t - tChile) * 4.2) % 2 else "linea")   # mastica
        if t > tJalapeno + 0.3:
            return ("parpadeo" if (t - tJalapeno) % 0.5 < 0.12 else "abiertos"), "duda"   # ...algo no va bien
        return "normal", "sonrisa"
    if t < tArde + 0.25:
        return "apretados", "abierta"
    return "susto", "abierta"


def _rot(t):
    r = -0.05 * math.sin(math.pi * pr(t, tMuerdes - 0.05, tChile))         # se echa para atrás (anticipación)
    r += 0.05 * math.sin(math.pi * pr(t, tChile - 0.05, tChile + 0.35))     # y se lanza al morder
    r += 0.03 * math.sin(t * 31) * pr(t, tArde - 0.1, tArde + 0.1) * (1 - pr(t, tLloran, tLloran + 0.4))   # sacudida al arder
    return r


def _lagrimas(im, t, z):
    u = pr(t, tLloran - 0.1, tLloran + 0.3)
    if u <= 0:
        return
    for i, (ex, ey) in enumerate(OJOS):
        d = -1 if i == 0 else 1
        x0, y0 = a_mundo((ex + d * 20, ey + 6), z)
        lavado(im, cinta([(x0, y0), (x0 + d * 8, y0 + 50 * z)], 14 * z * u, 6), rgb("8fd0f2"), 0.45, 8800 + i)
        for k in range(9):
            ph = (t * 1.7 + k / 9) % 1.0
            if (t - tLloran) < ph / 1.7:
                continue
            x = x0 + d * (30 + 330 * ph) * z * u
            y = y0 - 150 * ph * z + 520 * ph * ph * z
            gota(im, x, y, 0.46 * z * (1 - 0.4 * ph), t, seed=8810 + 10 * i + k)


def _moco(im, t, z):
    u = e_out(pr(t, tEscurre - 0.05, tEscurre + 0.6))
    if u <= 0:
        return
    x, y = a_mundo(NARIZ, z)
    L = 20 * NS * z * u
    sw = 10 * z * math.sin(t * 5.5)                                 # se mece como péndulo
    pts = [(x + 6 * z, y + 4 * z), (x + 8 * z + sw * 0.4, y + L * 0.5), (x + 6 * z + sw, y + L)]
    forma(im, cinta(pts, 12 * z, 10 * z), rgb("b9e07a"), t, 8900, tinta=2.2 * z, alfa=0.85)
    forma(im, elipse(pts[-1][0], pts[-1][1] + 6 * z, 12 * z, 14 * z), rgb("b9e07a"), t, 8901, tinta=2.2 * z, alfa=0.85)
    brillo(im, pts[-1][0] - 3 * z, pts[-1][1] + 2 * z, 3 * z, BLANCO, 0.9)


def _sudor(im, t, z):
    u = pr(t, tSudas - 0.1, tSudas + 0.3)
    if u <= 0:
        return
    cx, cy = a_mundo(CAB, z)
    for k in range(8):
        ph = (t * 1.25 + k / 8) % 1.0
        d = -1 if k % 2 else 1
        a = -math.pi / 2 + d * (0.5 + 0.35 * (k % 4) / 3)
        r0 = 175 * NS / 2.6 * z
        x = cx + math.cos(a) * (r0 + 220 * ph * z)
        y = cy + math.sin(a) * (r0 + 120 * ph * z) + 330 * ph * ph * z
        gota(im, x, y, 0.3 * z * u, t, seed=9000 + k, alfa=1 - ph * 0.6)
    for d in (-1, 1):                                               # rayitas de calor en las sienes
        for j in range(3):
            x = cx + d * (200 + 22 * j) * z
            y = cy - (40 - 26 * j) * z
            linea(im, [(x, y), (x + d * 26 * z, y - 10 * z)], 4 * z, seed=9100 + j + d, t=t, alfa=0.8 * u)


def _horno(im, t):
    u = suave(pr(t, tComo - 0.2, tHorno + 0.2))
    if u <= 0:
        return
    lavado(im, np.array([(0, 0), (W, 0), (W, H), (0, H)], np.float32), rgb("ff9a3c"), 0.45 * u, 9200, humedo=4)
    brillo(im, W / 2, 120, 700, rgb("ff7a2a"), 0.35 * u)
    m = 60 + 40 * (1 - e_out(u))                                    # marco de la puerta del horno que se cierra alrededor
    for k, (a, b) in enumerate((((m, m), (W - m, m)), ((W - m, m), (W - m, H - m)), ((W - m, H - m), (m, H - m)), ((m, H - m), (m, m)))):
        forma(im, cinta([a, b], 70, 70, cap=3), rgb("4a4a52"), t, 9210 + k, tinta=4, alfa=u)
    for k in range(5):                                              # resistencias al rojo vivo arriba
        x0 = 260 + k * 300
        pts = [(x0 + 25 * j, 150 + (14 if j % 2 else -14)) for j in range(9)]
        linea(im, pts, 9, col=rgb("ff4a2a"), seed=9220 + k, t=t, alfa=u)
        brillo(im, x0 + 100, 150, 90, rgb("ff5a2a"), 0.5 * u * (0.8 + 0.2 * math.sin(t * 9 + k)))
    for k in range(6):                                              # el aire ondula
        vapor(im, 200 + k * 300, H - 120, 1.6, t + k * 0.37, n=2, seed=9240 + 3 * k, alfa=0.55 * u)


# ------------------------------------------------------------ tarjeta Scoville
def _scoville(im, t):
    u_in = pr(t, tUno - 0.15, tUno + 0.3)
    u_out = pr(t, tJalapeno + 0.55, tJalapeno + 0.9)
    if u_in <= 0 or u_out >= 1:
        return
    e = e_back(u_in, 1.4) * (1 - e_in2(u_out))
    cx, base = 1480, 760
    def P(x, y):                                                    # crece desde la base (bisagra abajo)
        return (cx + (x - cx) * e, base + (y - base) * e + 380 * e_in2(u_out))
    card = rrect(cx, 470, 720, 610, 40)
    card = np.array([P(*p) for p in card], np.float32)
    forma(im, card, rgb("fbf3e2"), t, 9300, tinta=4.2, sombra=(rgb("e0cfae"), 10, 14, 0.5))
    if e < 0.6:
        return
    ax, ay = P(1180, 690)
    rotulo(im, "PICOR", *P(1330, 235), int(78 * e), rgb("e0453a"), t, 9301)
    rotulo(im, "escala Scoville", *P(1330, 300), int(42 * e), rgb("6a4a3a"), t, 9310)
    linea(im, [P(1170, 690), P(1790, 690)], 4, seed=9302, t=t)
    # jalapeño: barrita minúscula
    hj = 10 * e_out(pr(t, tUno + 0.2, tUno + 0.6))
    forma(im, np.array([P(1300, 690), P(1380, 690), P(1380, 690 - hj), P(1300, 690 - hj)], np.float32), rgb("3f8f3a"), t, 9303, tinta=2.5)
    sq = 1 + 0.25 * math.sin(math.pi * pr(t, tJalapeno, tJalapeno + 0.35))          # rebota cuando lo nombran
    jalapeno(im, *P(1340, 735), 1.5 * e * sq, t, rot=-0.15)
    rotulo(im, "8 000", *P(1340, 640), int(58 * e), rgb("3f8f3a"), t, 9304)
    # Pepper X: la barra se dispara y se sale del papel
    hx = 760 * e_out(pr(t, tCientos - 0.1, tCientos + 0.5))
    top = 690 - hx
    tiembla = 4 * math.sin(t * 40) * pr(t, tCientos + 0.4, tCientos + 0.6)
    forma(im, np.array([P(1650 + tiembla, 690), P(1730 + tiembla, 690), P(1730 + tiembla, top), P(1650 + tiembla, top)], np.float32),
          ROJO, t, 9305, tinta=2.5)
    if hx > 200:
        llamas(im, *P(1690, top + 10), 0.45 * e, t, n=3, seed=9306, f=clamp(hx / 600))
    chile_x(im, *P(1690, 735), 1.45 * e, t, rot=-0.2, mordida=0.0, seed=9307)
    if t > tCientos + 0.3:
        rotulo(im, "2 693 000", *P(1440, 540), int(64 * e), ROJO, t, 9308, esc=e_back(pr(t, tCientos + 0.3, tCientos + 0.6)))
    if t > tVeces - 0.05:
        v = pr(t, tVeces - 0.05, tVeces + 0.25)
        rotulo(im, "¡CIENTOS DE VECES MÁS!", *P(1470, 420), int(52 * e), NARANJA, t, 9309, rot=-0.12,
               esc=lerp(1.7, 1.0, e_out(v)), alfa=clamp(v * 3))


def e_in2(u):
    return u * u


# ------------------------------------------------------------ cuadro
def cuadro_crudo(t, con_llamas=True):
    t = min(t, T_FIN - 0.05) if t < T_FIN else t
    im = cocina().copy()
    z = camara(t)
    cara, boca = _cara(t)
    nina(im, NX, NY, NS, t, rot=_rot(t), cara=cara, boca=boca, brazos=(0.25, 0.15), codos=(0.2, 0.1), seed=100)
    # nariz (la niña del kit no tenía)
    linea(im, curva([(NARIZ[0] - 6, NARIZ[1] - 6), (NARIZ[0] + 4, NARIZ[1] + 2), (NARIZ[0] - 4, NARIZ[1] + 6)], 5), 3.2, seed=8700, t=t)
    # cara roja que sube como termómetro
    rojo = suave(pr(t, tJalapeno + 0.2, tArde + 0.4))
    if rojo > 0:
        for d in (-1, 1):
            lavado(im, elipse(CAB[0] + d * 120, CAB[1] + 70, 46 + 40 * rojo, 30 + 26 * rojo), ROJO, 0.5 * rojo, 8710 + d, humedo=8)
        lavado(im, elipse(CAB[0], CAB[1] - 90, 120 * rojo, 40 * rojo + 4), ROJO, 0.3 * rojo, 8712, humedo=8)
    im[MESA:] = cocina()[MESA:]                                     # la mesa va delante del cuerpo
    # plato con jalapeños sobre la mesa
    forma(im, elipse(950, 888, 170, 44), BLANCO, t, 8720, tinta=3.6, sombra=(rgb("d8d0c0"), 0, 10, 0.5))
    jalapeno(im, 900, 878, 1.25, t, rot=0.1, seed=8721)
    jalapeno(im, 1000, 872, 1.2, t, rot=-0.25, seed=8722)
    # brazo + mano
    pm = _pose_mano(t)
    if pm is not None:
        (mx, my), ang, cie = pm
        mord = 1.0 if t > tChile + 0.04 else 0.0
        brazo_ik(im, HOMBRO, (mx, my), 36 * NS, 34 * NS, 17 * NS, t, SUETER, seed=8730, codo_lado=1)

        def sost(im2, mx=mx, my=my, ang=ang):
            c = (mx + 28 * SM * math.cos(ang), my + 28 * SM * math.sin(ang))
            chile_x(im2, c[0], c[1], CS, t, rot=ang, mordida=mord, seed=8740, brillo_f=pr(t, tPicante - 0.2, tPicante + 0.3))
        mano(im, mx, my, ang, SM, t, cierra=cie, lado=1, seed=8750, antes=sost)
        if tChile - 0.02 < t < tChile + 0.5:                         # migajas del mordisco en arco
            for k in range(7):
                v = pr(t, tChile, tChile + 0.5)
                a = -2.3 + 0.35 * k
                x = BOCA[0] + 30 + math.cos(a) * 140 * v
                y = BOCA[1] + math.sin(a) * 90 * v + 260 * v * v
                forma(im, elipse(x, y, 7, 6), rgb("dfe48a"), t, 8760 + k, tinta=1.6)
    else:
        (mx, my), ang, cie = _mano_abanico(t)
        brazo_ik(im, HOMBRO, (mx, my), 36 * NS, 34 * NS, 17 * NS, t, SUETER, seed=8730, codo_lado=-1)
        mano(im, mx, my, ang, SM, t, cierra=cie, lado=-1, seed=8750)
        v = pr(t, tArde - 0.05, tArde + 1.1)                         # el chile aventado vuela girando y sale del cuadro
        if v < 1:
            x = 990 + 980 * v
            y = 450 - 520 * v + 700 * v * v
            chile_x(im, x, y, CS, t, rot=-1.25 + 11 * v, mordida=1.0, seed=8740)
    _scoville(im, t)
    im = zoom(im, CAB[0], CAB[1], z)
    # efectos encima, ya en coordenadas de pantalla
    if con_llamas and t > tArde - 0.08:
        bx, by = a_mundo((BOCA[0], BOCA[1] + 8), z)
        estallido = 1 + 0.5 * math.exp(-max(0.0, t - tArde) * 6)
        for d in (-1, 1):
            llamas(im, bx + d * 70 * z, by + 6 * z, 1.0 * z, t, n=4, ang=-math.pi / 2 + d * 1.42, seed=8600 + 50 * (d + 1),
                   f=estallido * e_out(pr(t, tArde - 0.08, tArde + 0.12)))
    _lagrimas(im, t, z)
    _moco(im, t, z)
    _sudor(im, t, z)
    if t > tHorno - 0.4:
        for d in (-1, 1):                                           # vapor por las orejas
            x, y = a_mundo((CAB[0] + d * 190, CAB[1] + 10), z)
            vapor(im, x, y, 1.2, t, n=2, seed=8650 + d, alfa=0.9 * pr(t, tHorno - 0.4, tHorno))
    _horno(im, t)
    return im


def cuadro(t):
    im = cuadro_crudo(t)
    terminar(im, t)
    return im
