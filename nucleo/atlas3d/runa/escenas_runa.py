# -*- coding: utf-8 -*-
"""KIT RUNA · escenarios de Elden Ring (Ajolote, 29-dic-2026). Mismas coordenadas que `escenarios_fi.js`, para que cámaras y figuras no cambien.
  python -X utf8 nucleo/atlas3d/runa/escenas_runa.py alcoba|cuarto_d|iglesia [px]   → videos/_kit_atlas3d/runa/<escena>/geo.bin, geo.json, luces.json"""
import json, math, os, sys, time
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from malla import Obra, tela, refina, almohada, fbm, ruido3, giro
from texturas_runa import RAIZ
KIT = os.path.join(RAIZ, "videos", "_kit_atlas3d", "runa"); PI = math.pi; A_ = np.asarray
OSC, MED, CLA = (.62, .56, .52), (1.0, .95, .9), (1.35, 1.25, 1.15)      # tintes de roble: ennegrecido, normal, gastado
HIE, LAT, ORO = (.10, .095, .09), (.62, .42, .18), (.70, .50, .22)


# ---------------------------------------------------------------- talla: se dibuja la altura y sale relieve de verdad
class Dibujo:
    def __init__(s, w, h, res=400): s.w, s.h, s.res = w, h, res; s.a = np.zeros((int(h * res), int(w * res)), np.float32); s.m = np.ones_like(s.a, np.uint8)
    def p(s, *q): return [(int(round(x * s.res * 16)), int(round((s.h - y) * s.res * 16))) for x, y in q]
    def poli(s, pts, v, linea=None, cierra=True):
        q = np.array(s.p(*pts), np.int32).reshape(-1, 1, 2)
        cv2.fillPoly(s.a, [q], v, cv2.LINE_AA, 4) if linea is None else cv2.polylines(s.a, [q], cierra, v, max(1, int(linea * s.res)), cv2.LINE_AA, 4); return s
    def caja(s, x, y, w, h, v, linea=None): return s.poli([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], v, linea)
    def disco(s, x, y, r, v, linea=None): return s.poli([(x + r * math.cos(a), y + r * math.sin(a)) for a in np.linspace(0, 2 * PI, 40)], v, linea)
    def ojiva(s, x, y, w, h, v, linea=None):
        r = w * 1.05; k = min(h * .6, math.sqrt(max(r * r - (r - w / 2) ** 2, 1e-6))); yb = y + h - k; arc = lambda t: (w / 2 - (r - math.sqrt(max(r * r - (t * k) ** 2, 0)))) if False else w / 2 * (1 - t ** 2.1)
        I = [(x - w / 2, y), (x - w / 2, yb)] + [(x - arc(t), yb + t * k) for t in np.linspace(.1, 1, 9)] + [(x + arc(t), yb + t * k) for t in np.linspace(.9, .1, 8)] + [(x + w / 2, yb), (x + w / 2, y)]; return s.poli(I, v, linea)
    def flor(s, x, y, r, v, n=6):
        for i in range(n): a = 2 * PI * i / n + .3; s.poli([(x + r * .55 * math.cos(a) + r * .42 * (math.cos(t) * math.cos(a) - .55 * math.sin(t) * math.sin(a)), y + r * .55 * math.sin(a) + r * .42 * (math.cos(t) * math.sin(a) + .55 * math.sin(t) * math.cos(a))) for t in np.linspace(0, 2 * PI, 18)], v)
        return s.disco(x, y, r * .25, v * 1.3)
    def alto(s, blando=.004): return cv2.GaussianBlur(s.a, (0, 0), max(.5, blando * s.res))


def relieve(O, mat, org, eu, nor, d, paso=.012, blando=.004, tinte=None, contorno=None, dens=1.0, uv_v=True, ev=(0, 1, 0), var=.08, piel=.0012):
    H = d.alto(blando); nx, ny = max(2, int(d.w / paso) + 1), max(2, int(d.h / paso) + 1); a, b = np.meshgrid(np.linspace(0, d.w, nx), np.linspace(0, d.h, ny)); q = cv2.remap(H, (a * d.res).astype(np.float32), ((d.h - b) * d.res).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); org, eu, nor, ev = (A_(v, float) for v in (org, eu, nor, ev))
    V = org + a[..., None] * eu + b[..., None] * ev + (q + piel * fbm(np.stack([a * 2, b * .5, a * 0], -1), 9, 3))[..., None] * nor; cav = np.clip((q - cv2.GaussianBlur(q.astype(np.float32), (0, 0), 3)) / .006, -1, 1)[..., None]; t = A_(tinte if tinte is not None else (1, 1, 1), float) * (1 + .38 * cav) * (1 + O.r.uniform(-var, var))
    hu = contorno((a[:-1, :-1] + a[1:, 1:]) / 2, (b[:-1, :-1] + b[1:, 1:]) / 2) if contorno else None; return O.parche(mat, V, np.stack([a, b] if uv_v else [b, a], -1) + O.r.uniform(0, 5, 2), fuera=nor, tinte=t, dens=dens, hueco=hu)


def zocalo(O, x0, x1, z, nor, alto=1.05, tinte=OSC):
    """friso de madera con paño de servilleta (linenfold), base y cornisa"""
    w = x1 - x0; d = Dibujo(w, alto - .10, 300); n = max(1, round(w / .56)); pw = w / n
    for i in range(n):
        X = i * pw; d.caja(X + .055, .10, pw - .11, alto - .32, -.020)
        for k in range(5): c = X + .055 + (pw - .11) * (k + .5) / 5; lw = (pw - .11) / 5; [d.poli([(c - lw * q, .16 + .04 * (k % 2)), (c + lw * q, .16 + .04 * (k % 2)), (c + lw * q, alto - .29 - .04 * (k % 2)), (c, alto - .27 - .04 * (k % 2) + .015), (c - lw * q, alto - .29 - .04 * (k % 2))], v) for q, v in ((.44, -.014), (.30, -.007), (.14, .001))]
    eu = (1, 0, 0) if nor[2] < 0 else (1, 0, 0); relieve(O, "roble", (x0, .06, z + nor[2] * .055), eu, nor, d, .012, .003, tinte)
    O.caja("roble", w, .13, .10, (x0 + x1) / 2, .065, z + nor[2] * .05, canto=.012, tinte=tinte, bulto=.004); O.caja("roble", w, .055, .12, (x0 + x1) / 2, alto - .03, z + nor[2] * .06, canto=.018, tinte=MED, bulto=.004); O.caja("roble", w, .03, .09, (x0 + x1) / 2, alto - .075, z + nor[2] * .045, canto=.012, tinte=tinte)


def candelabro(O, x, z, h, dorado=False, r=.013, pisos=((.36, 6, -.22), (.22, 5, -.02), (0, 1, .10)), k=1.0, ang=0.0):
    t = LAT if dorado else HIE; m = "metal"
    for i in range(3): a = i * 2 * PI / 3 + .4 + ang; c, s = math.cos(a), math.sin(a); O.tubo(m, [[x + c * q, y, z + s * q] for q, y in ((.02, .20), (.09, .17), (.15, .07), (.21, .02), (.235, .035), (.22, .06))], [.014, .014, .013, .012, .010, .006], 8, tinte=t)
    O.torno(m, [[0, .12], [.03, .13], [.045, .17], [.03, .21], [r, .25], [r, h * .45], [r, h * .45], [r * 1.8, h * .45 + .015], [r * 2.5, h * .45 + .04], [r * 1.8, h * .45 + .065], [r, h * .45 + .08], [r, h + max([.06] + [q[2] - .012 for q in pisos if not q[0]])]], x, 0, z, 12, liso=3, tinte=t)
    for R, n, dy in pisos:
        for i in range(n):
            a = i * 2 * PI / n + R * 9 + ang; c, s = math.cos(a), math.sin(a); y = h + dy
            if R: O.tubo(m, [[x + c * q * R, y + b, z + s * q * R] for q, b in ((.02, -.10), (.30, -.17), (.72, -.15), (.98, -.07), (1, .0))], [.009, .009, .008, .007, .007], 7, 5, tinte=t); O.tubo(m, [[x + c * R * (.55 + .13 * math.cos(b)), y - .115 + .045 * math.sin(b), z + s * R * (.55 + .13 * math.cos(b))] for b in np.linspace(0, 5, 9)], .005, 6, 2, tinte=t)
            O.torno(m, [[.004, -.03], [.012, -.02], [.034, -.004], [.040, .006], [.036, .006], [.016, .0], [.016, .022], [.013, .022]], x + c * R, y, z + s * R, 12, liso=2, tinte=t); O.vela(x + c * R, y + .004, z + s * R, O.r.uniform(.06, .13), .0125, plato=False)


def libros(O, x0, x1, y, z, prof=.17, nor=1, alto=.40, llena=.8, cosas=True, tam=(.20, .29)):
    """una balda de verdad: tomos de distinto grueso y alto, algunos vencidos, huecos con tarros, rollos y pilas"""
    x = x0 + .02; ry = 0 if nor > 0 else PI; r = O.r
    while x < x1 - .05:
        q = r.random()
        if q > llena:
            if cosas and x1 - x > .2:
                c = r.integers(0, 4); X = x + .085
                if c == 0: O.torno("barro", [[0, .004], [.045, 0], [.06, .02], [.075, .07], [.06, .13], [.035, .155], [.045, .175], [.03, .165], [0, .10]], X, y, z, 20, r.uniform(.9, 1.25), tinte=r.choice([.7, 1.0, 1.3]) * A_([1, .95, .85]))
                elif c == 1: O.pila(X + .03, z, int(r.integers(2, 4)), y, .21, .01); x += .07
                elif c == 2: [O.tubo("papel", [[X + dx, y + .028 + dy, z - .10], [X + dx, y + .028 + dy, z + .11]], .026, 12, 0, tinte=(1.05, .98, .85), dens=1.3) for dx, dy in ((-.03, 0), (.028, 0), (0, .046))]
                else: O.torno("metal", [[0, .004], [.04, 0], [.042, .012], [.014, .03], [.012, .07], [.03, .10], [.046, .14], [.044, .17], [.038, .17], [.028, .12], [0, .10]], X, y, z, 18, tinte=LAT)
            x += .18; continue
        n = int(r.integers(2, 7)); vence = r.random() < .3
        for i in range(n):
            g = r.uniform(.024, .062); h = min(r.uniform(*tam), alto - .03)
            if x + g > x1 - .02: return
            if vence and i >= n - 2 and x + g + .1 < x1: a = r.uniform(.16, .30); O.libro(x + g / 2 + .012 + h * .5 * math.sin(a), y + .004 + g * .5 * math.sin(a), z, prof * r.uniform(.75, .95), h, g, ry, 0, a if nor > 0 else -a) if False else O.libro(x + g / 2 + .004, y + g * .5 * math.sin(a), z, prof * .9, h, g, ry, 0, -a if nor > 0 else a); x += g + h * math.sin(a) * (1 if i == n - 1 else .15); continue
            O.libro(x + g / 2, y, z + r.uniform(-.012, .012), prof * r.uniform(.72, .98), h, g, ry); x += g + .002


def marco(O, mat, x, y, z, w, h, nor, ancho=.13, tinte=ORO):
    P = A_([[0, .0], [.0, .035], [.012, .05], [.03, .046], [.045, .028], [.075, .024], [.09, .04], [.11, .055], [.125, .045], [.13, .0]]) * [ancho / .13, 1]; e = [(-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1)]
    for i in range(4):
        (a0, b0), (a1, b1) = e[i], e[i + 1]; n = 60; t = np.linspace(0, 1, n); G = np.zeros((len(P), n, 3))
        for j, (o, pr) in enumerate(P): X = (a0 + (a1 - a0) * t) * (w / 2 + o); Y = (b0 + (b1 - b0) * t) * (h / 2 + o); on = pr + (.006 * np.abs(np.sin(t * PI * (14 if a0 != a1 else 10))) if 4 <= j <= 6 else 0) + 0 * t; G[j] = np.stack([x + X, y + Y, z + nor * on], -1)
        O.parche(mat, G, np.stack(np.meshgrid(t * w, P[:, 0]), -1), fuera=(0, 0, nor), tinte=tinte, dens=1.3)
    for a in (-1, 1):
        for b in (-1, 1): O.bola(mat, .05, x + a * (w / 2 + .065), y + b * (h / 2 + .065), z + nor * .035, (1, 1, .7), 14, gajos=(8, .22), tinte=tinte)


def barril(O, x, z, k=1.0, ry=0.0, tapa=True):
    n = 17; R0, R1, H = .27 * k, .345 * k, .80 * k
    for i in range(n):
        a = 2 * PI * (i + .5) / n + ry; da = PI / n * .965; yy = np.linspace(0, H, 12); e = O.r.uniform(-.003, .003); w = np.linspace(-1, 1, 6); U, Y = np.meshgrid(w, yy); R = R0 + (R1 - R0) * np.sin(PI * (Y / H * .86 + .07)) ** 1.0 + e - .006 * np.abs(U) ** 6; an = a + U * da; V = np.stack([x + R * np.cos(an), Y, z + R * np.sin(an)], -1); O.parche("roble", V, np.stack([U * R1 * da, Y], -1) + O.r.uniform(0, 5, 2), fuera=("p", (x, H / 2, z)), tinte=A_(MED) * O.r.uniform(.62, 1.15))
    for y in (.05, .20, .57, .72): q = y * k; R = R0 + (R1 - R0) * math.sin(PI * (q / H * .86 + .07)); O.torno("metal", [[R - .002, q - .022 * k], [R + .006, q - .022 * k], [R + .007, q + .022 * k], [R - .002, q + .022 * k]], x, 0, z, 34, liso=0, tinte=A_(HIE) * [1.5, 1.2, 1.0]); O.bola("metal", .009, x + math.cos(ry + 1) * (R + .007), q, z + math.sin(ry + 1) * (R + .007), n=8, tinte=HIE)
    if tapa:
        for i in range(5): w = R0 * 2 / 5; X = -R0 + (i + .5) * w; l = 2 * math.sqrt(max(R0 ** 2 - (abs(X)) ** 2, .003)) - .02; O.caja("roble", w - .004, .022, l, x + X, H - .035 * k, z, canto=.003, tinte=A_(MED) * O.r.uniform(.7, 1.1))


def cofre(O, x, z, ry, w=.78, d=.48, h=.34):
    O.en(x, 0, z, ry); O.caja("roble", w, h, d, 0, h / 2 + .03, 0, canto=.012, bulto=.004, tinte=MED); n = 14; a = np.linspace(0, PI, n); X = np.linspace(-w / 2 - .012, w / 2 + .012, 14); G = np.stack([np.broadcast_to(X, (n, 14)), h + .04 + np.sin(a)[:, None] * .17 * np.ones(14), np.cos(a)[:, None] * (d / 2 + .012) * np.ones(14)], -1); O.parche("roble", G, np.stack([np.broadcast_to(a[:, None] * d / 2, (n, 14)), np.broadcast_to(X, (n, 14))], -1), fuera=("p", (0, h, 0)), tinte=MED)
    for l in (-1, 1): O.parche("roble", np.stack([np.full((4, n), l * (w / 2 + .012)), h + .04 + np.linspace(0, 1, 4)[:, None] * np.sin(a) * .17, np.cos(a) * np.ones((4, 1)) * (d / 2 + .012)], -1), np.stack([np.linspace(0, 1, 4)[:, None] * np.sin(a) * .17, np.cos(a) * np.ones((4, 1)) * d / 2], -1), fuera=(l, 0, 0), tinte=MED)
    for X in (-w * .33, 0, w * .33): O.caja("metal", .055, h + .02, .012, X, h / 2 + .03, d / 2 + .004, canto=.004, tinte=HIE); O.parche("metal", np.stack([X + A_([-.028, .028])[None] * np.ones((n, 1)), h + .04 + np.sin(a)[:, None] * .178 * np.ones(2), np.cos(a)[:, None] * (d / 2 + .020) * np.ones(2)], -1), np.stack([A_([0, .056])[None] * np.ones((n, 1)), a[:, None] * .2 * np.ones(2)], -1), fuera=("p", (0, h, 0)), tinte=HIE); [O.bola("metal", .010, X, y, d / 2 + .012, n=8, tinte=HIE) for y in (.08, .20, .31)]
    O.caja("metal", .13, .14, .02, 0, h - .02, d / 2 + .016, canto=.006, tinte=LAT); O.en()


def taburete(O, x, z, ry, h=.42, w=.46, d=.34):
    O.en(x, 0, z, ry)
    for a in (-1, 1):
        for b in (-1, 1): O.torno("roble", [[.012, 0], [.022, .02], [.026, .06], [.016, .09], [.024, .16], [.030, .24], [.018, .30], [.028, .33], [.028, h - .05]], a * (w / 2 - .05), 0, b * (d / 2 - .05), 14, tinte=OSC)
        O.caja("roble", .022, .03, d - .1, a * (w / 2 - .05), .10, 0, canto=.006, tinte=OSC)
    O.caja("roble", w - .1, .03, .022, 0, .10, 0, canto=.006, tinte=OSC); O.caja("roble", w, .045, d, 0, h - .045, 0, canto=.012, tinte=OSC); p = almohada(w - .02, d - .02, .12, 26, .012, 5); [O.parche("cuero", q + [0, h + .004, 0], np.stack([q[..., 0], q[..., 2]], -1), fuera=(0, 1 - 2 * i, 0), tinte=(.85, .55, .45)) for i, q in enumerate(p)]
    for i in range(16): a = 2 * PI * i / 16; O.bola("metal", .006, math.cos(a) * w * .47 * min(1, 1.2), h - .012, math.sin(a) * d * .47 * min(1, 1.2), n=6, tinte=LAT)
    O.en()


def suelo_suelto(O, x0, x1, z0, z1, n, evita=()):
    """lo que nadie barrió: papeles, astillas, terrones"""
    r = O.r
    for i in range(n):
        x, z = r.uniform(x0, x1), r.uniform(z0, z1)
        if any(a < x < b and c < z < d for a, b, c, d in evita): continue
        q = r.random()
        if q < .12: O.hoja(x, .008, z, r.uniform(0, 6), r.uniform(.10, .17), r.uniform(.14, .23), r.uniform(.01, .035))
        elif q < .6: s = .004 + .015 * r.random() ** 2; O.caja("talla", s * r.uniform(1, 2.4), s, s * r.uniform(.9, 1.7), x, s * .3 + .003, z, r.uniform(0, 3), r.uniform(-.5, .5), r.uniform(-.4, .4), canto=s * .46, bulto=s * .2, f=30, paso=.05, tinte=(.75, .7, .62))
        else: O.caja("roble", r.uniform(.04, .15), .005, r.uniform(.006, .014), x, .008, z, r.uniform(0, 3), 0, r.uniform(-.06, .06), canto=.002, tinte=CLA)


def tiestos(O, x, z, R=.32, n=11, tinte=(1, .92, .85)):
    """una vasija rota en el piso: cascos curvos de verdad, del más grande al polvo"""
    r = O.r
    for i in range(n):
        a, q = r.uniform(0, 6.28), R * math.sqrt(r.random()); k = r.uniform(.05, .16) * (1.3 - q / R * .6); O.torno("barro", [[k * .92, 0], [k, k * .35], [k * .96, k * .8], [k * .90, k * .82], [k * .93, k * .35], [k * .85, .004]], x + math.cos(a) * q, k * .16, z + math.sin(a) * q, 9, liso=2, tinte=tinte, ry=r.uniform(0, 6.28), rx=r.uniform(1.0, 1.5), rz=r.uniform(-.3, .3), arco=(0, r.uniform(.7, 1.6)))


def papeles(O, x, z, R=.5, n=9):
    for i in range(n): a, q = O.r.uniform(0, 6.28), R * math.sqrt(O.r.random()); O.hoja(x + math.cos(a) * q, .006 + i * .0022, z + math.sin(a) * q, O.r.uniform(0, 6), O.r.uniform(.11, .17), O.r.uniform(.15, .22), O.r.uniform(.008, .022), tuple(A_([.72, .66, .56]) * O.r.uniform(.75, 1.05)))


def hojarasca(O, x0, x1, z0, z1, n, peso=lambda x, z: 1.0, evita=()):
    """hojas del Árbol que metió el viento"""
    r = O.r
    for i in range(n):
        x, z = r.uniform(x0, x1), r.uniform(z0, z1)
        if r.random() > peso(x, z) or any(a < x < b and c < z < d for a, b, c, d in evita): continue
        O.hoja(x, .006, z, r.uniform(0, 6), r.uniform(.022, .042), r.uniform(.045, .085), r.uniform(.01, .03), tinte=A_([(.95, .56, .16), (.80, .40, .12), (.98, .70, .26), (.55, .32, .14)][int(r.integers(0, 4))]) * r.uniform(.75, 1.05))


def lena(O, x, y, z, l, r, ry, rz=0, t=(1, 1, 1)):
    n = 14; a = np.linspace(-l / 2, l / 2, 16); O.torno("carbon", [[0, a[0]]] + [[r * (1 + .10 * math.sin(i * 1.9)), q] for i, q in enumerate(a)] + [[0, a[-1]]], x, y, z, n, liso=0, bulto=.012, f=22, ry=ry, rx=PI / 2, rz=rz, tinte=t)


# ==================================================================================== ALCOBA DE FIA (+ pasillo)
def cama(O, cx, cz, CL, CW, cuerpo=False):
    x0, x1, z0, z1 = cx - CL / 2, cx + CL / 2, cz - CW / 2, cz + CW / 2
    for s_, z in ((-1, z0), (1, z1)):      # largueros tallados
        O.caja("roble", CL - .06, .24, .055, cx, .33, z, canto=.012, bulto=.004, tinte=OSC); O.caja("roble", CL - .06, .035, .085, cx, .46, z, canto=.012, tinte=MED)
        d = Dibujo(CL - .2, .15, 400); d.caja(.02, .02, CL - .24, .11, .008, .010); [d.flor(.12 + i * .215, .075, .042, .012) for i in range(int((CL - .3) / .215) + 1)]; relieve(O, "roble", (x0 + .1, .235, z + s_ * .029), (1, 0, 0), (0, 0, s_), d, .008, .003, OSC, dens=1.3)
    # cabecera (este) y piecero (oeste)
    for X, alto, nor in ((x1, 1.30, -1), (x0, .62, 1)):
        for z in (z0, z1):
            O.caja("roble", .115, .52, .115, X, .26, z, canto=.014, bulto=.004, tinte=OSC); q = alto - .52; O.torno("roble", [[.052, .52], [.060, .54], [.040, .57], [.046, .52 + q * .25], [.055, .52 + q * .45], [.038, .52 + q * .62], [.058, .52 + q * .70], [.058, .52 + q * .76], [.040, .52 + q * .82], [.050, alto], [.062, alto + .02], [.040, alto + .04], [.030, alto + .06], [.052, alto + .10], [.044, alto + .15], [.018, alto + .20], [.010, alto + .24], [0, alto + .265]], X, 0, z, 22, tinte=OSC, dens=1.4)
        W = CW - .10; hp = alto + (.36 if nor < 0 else .10) - .20; d = Dibujo(W, hp, 500); cr = (lambda a: alto - .22 + (.36 * np.exp(-((a - W / 2) / .26) ** 2) + .07 * np.cos((a - W / 2) * 2 * PI / .60) * np.exp(-((a - W / 2) / .5) ** 2))) if nor < 0 else (lambda a: alto - .20 + .10 * np.exp(-((a - W / 2) / .3) ** 2)); n = 5 if nor < 0 else 6; pw = (W - .06) / n; ho = alto - .34
        d.caja(0, 0, W, hp, 0); [(d.ojiva(.03 + (i + .5) * pw, .08, pw - .035, ho - .10, -.020), d.ojiva(.03 + (i + .5) * pw, .08, pw - .035, ho - .10, .008, .010), d.ojiva(.03 + (i + .5) * pw, .10, pw * .42, ho * .62, -.008, .008)) for i in range(n)]
        if nor < 0: d.disco(W / 2, alto - .06, .105, .012, .014); d.flor(W / 2, alto - .06, .085, .018, 8); [(d.disco(W / 2 + l * .27, alto - .20, .045, .012), d.poli([(W / 2 + l * (.16 + .30 * t), alto - .13 - .10 * t + .03 * math.sin(t * 7)) for t in np.linspace(0, 1, 14)], .012, .012, False)) for l in (-1, 1)]
        d.poli([(0, alto - .30), (W, alto - .30), (W, alto - .275), (0, alto - .275)], .012)
        for l, prof in ((nor, .028), (-nor, .028)): relieve(O, "roble", (X + l * prof, .20, z0 + .05), (0, 0, 1), (l, 0, 0), d, .0085, .0028, OSC, contorno=lambda a, b: b + .20 > cr(a) + .2 - .005 if False else b > cr(a) - .0, dens=1.4 if l == nor else .5)
        a = np.linspace(0, W, 41); O.tubo("roble", np.stack([np.full(41, X), .20 + cr(a), z0 + .05 + a], 1), .036, 10, 0, tinte=MED, dens=1.3); O.caja("roble", .075, .05, W, X, .22, cz, canto=.012, tinte=OSC)
        if nor < 0: O.torno("roble", [[.03, 0], [.045, .02], [.025, .05], [.045, .085], [.036, .12], [.010, .16], [0, .19]], X, .20 + float(cr(np.array(W / 2))), cz, 18, tinte=OSC, dens=1.4)
    # colchón vencido, sábana que cae, almohadas, cobertor
    t = time.time(); col = [cx - .02, .485, cz, CL / 2 - .07, .115, CW / 2 - .035, .05]; ns = (86, 128); a, b = np.meshgrid(np.linspace(-(CL / 2 - (.06 if cuerpo else .115)), 1.20, ns[1]), np.linspace(-.80 if cuerpo else -.99, 1.04 if cuerpo else .80, ns[0])); y = .68 + .030 * np.sin(a * 5 + 2.4 * b) + .025 * np.sin(b * 9 - a * 3.1) + .02 * fbm(np.stack([a, b, a * 0], -1), 2.4, 4)
    lar = [cx, .33, z0, CL / 2, .15, .045, .02]; fren = [x0, .30, cz, .06, .34, CW / 2, .02]; cab = [x1, .7, cz, .05, .7, CW / 2, .02]
    P = tela(np.stack([cx + a, y, cz + b], -1), [col, [cx, .33, z1, CL / 2, .15, .045, .02] if cuerpo else lar, fren, cab], pasos=330, encoge=1.035, roce=.55, it=9); P = refina(P, 2); hun = .022 * np.exp(-((P[..., 0] - 10.42) / .34) ** 2 - ((P[..., 2] - 1.16) / .26) ** 2); P[..., 1] -= hun * (P[..., 1] > .5); G = np.stack(np.meshgrid(np.linspace(0, 2.5, P.shape[1]), np.linspace(0, 1.8, P.shape[0])), -1)
    O.caja("lino", CL - (.13 if cuerpo else .29), .18, CW - .06, cx - .02 + (0 if cuerpo else .08), .445, cz, canto=.05, bulto=.008, tinte=(.8, .74, .62)); su = 1 - .22 * np.clip(fbm(G @ A_([[1, 0, 0], [0, 1, 0]]), 1.6, 8) + .1, 0, 1)[..., None] * A_([.6, .9, 1.3]); saba = lambda Q, G=G, su=su: O.parche("lino", Q, G, fuera=(0, 1, -.3), tinte=su * [1.0, .97, .90], dens=1.7, doble=True); Ps = P; None if cuerpo else saba(P); print("sábana", round(time.time() - t, 1), "s", flush=True)
    al = []; inc_ = .5 if cuerpo else 1
    for i, (dx, z, ry, inc, w, d_) in enumerate(((-.30, cz - .34, .10, .20, .44, .66), (-.31, cz + .34, -.12, .17, .43, .64), (-.50, cz - .06, .28, .20, .40, .58))):
        for j, q in enumerate(almohada(w, d_, .20, 46, .035, i + 2)): V = q @ giro(ry, 0, inc * inc_).T + [x1 + dx, (.715 if i == 2 else .665) - (.022 if cuerpo else 0), z * 1.0]; Vb = V if j == 0 else Vb; O.parche("lino", V, np.stack([q[..., 0], q[..., 2]], -1) + i, fuera=(0, 1 - 2 * j, 0), tinte=[(.98, .93, .84), (.92, .88, .80), (.86, .78, .64)][i], dens=1.7)
        c = np.linspace(0, 2 * PI, 60); e = lambda v: np.sign(v) * np.abs(v) ** .42; B = np.stack([w / 2 * e(np.cos(c)) * (1 - .1 * np.abs(np.cos(c)) ** 3 * (1 - np.abs(np.sin(c)))), 0 * c, d_ / 2 * e(np.sin(c)) * (1 - .1 * np.abs(np.sin(c)) ** 3 * (1 - np.abs(np.cos(c))))], 1) @ giro(ry, 0, inc).T + [x1 + dx, .77, z]; B = np.concatenate([Vb[0, :-1], Vb[:-1, -1], Vb[-1, :0:-1], Vb[::-1, 0]]); O.tubo("lino", B, .006, 6, 0, tinte=(.8, .7, .52), dens=1.5); al.append([x1 + dx, .77, z, w / 2, .11, d_ / 2])
    if cuerpo:      # la forma de alguien debajo de la manta (iglesia): cabeza al este, pies al oeste, junto al larguero norte
        z = cz - .30; el = [[cx + .86, .72, z, .12, .12, .10], [cx + .40, .68, z, .34, .17, .23], [cx - .04, .66, z, .30, .14, .19], [cx - .48, .64, z - .10, .46, .10, .085], [cx - .48, .64, z + .10, .46, .10, .085], [cx - .97, .68, z - .09, .07, .15, .06], [cx - .97, .68, z + .10, .07, .15, .06], [cx + .06, .74, z, .17, .055, .13]]
        el.append([cx + .88, .735, z, .125, .125, .10]); el.append([x1 - .30, .645, cz - .34, .21, .085, .32])      # la manta le tapa también la cabeza y cae sobre la almohada
        n = (84, 146); a, b = np.meshgrid(np.linspace(-1.30, 1.06, n[1]), np.linspace(-.98, .42, n[0])); P = tela(np.stack([cx + a, .95 + .03 * np.sin(a * 9 + b * 3), cz + b], -1), [[col[0], col[1] + .012, col[2], col[3], col[4], col[5], .05], [cx, .335, z0, CL / 2, .155, .055, .02], fren], el, pasos=380, encoge=1.05, roce=.6, it=9, rad=.012, semilla=4); P = refina(P, 2); u, v = np.meshgrid(np.linspace(0, 1, P.shape[1]), np.linspace(0, 1, P.shape[0])); bor = np.minimum(np.minimum(u, 1 - u) * 1.68, np.minimum(v, 1 - v)); T = np.where((np.abs(bor - .06) < .012)[..., None] | (np.abs(bor - .09) < .005)[..., None], A_([.95, .72, .40]), A_([.62, .60, .50])) * (1 + .25 * fbm(np.stack([u * 2, v * 1.4, u * 0], -1), 2.2, 6))[..., None]
        # la sábana nunca asoma por encima de la manta: donde la manta la tapa, se hunde bajo ella
        from scipy.spatial import cKDTree; dd, k = cKDTree(P[..., [0, 2]].reshape(-1, 2)).query(Ps[..., [0, 2]].reshape(-1, 2)); yy = P[..., 1].reshape(-1)[k].reshape(Ps.shape[:2]); Ps = Ps.copy(); m = (dd.reshape(Ps.shape[:2]) < .02) & (yy > .5) & (Ps[..., 1] > .5); Ps[..., 1] = np.where(m, np.minimum(Ps[..., 1], yy - .010), Ps[..., 1]); saba(Ps)
        O.parche("lana", P, np.stack([u * 2.36, v * 1.4], -1), fuera=(0, 1, -.3), tinte=T, dens=1.7, doble=True); O.abierto(cx - .72, .64, cz + .48, .4); return
    n = (74, 62); a, b = np.meshgrid(np.linspace(-.31, .31, n[1]), np.linspace(-1.12, .72, n[0])); an = .10; X = cx - .86 + a * math.cos(an) - b * math.sin(an) * .5; Z = cz + b; y = .74 + .022 * np.sin(a * 15 + b * 2) + .016 * np.sin(b * 8 + a * 4); P = tela(np.stack([X, y, Z], -1), [[col[0], col[1] + .012, col[2], col[3], col[4], col[5], .05], [lar[0], .335, z0, lar[3], .155, .055, .02], fren], pasos=360, encoge=1.0, roce=.7, it=9, rad=.014, semilla=4); P = refina(P, 2); P = np.stack([cv2.GaussianBlur(P[..., k].astype(np.float32), (0, 0), 2.2, borderType=cv2.BORDER_REPLICATE) for k in range(3)], -1); s_ = np.stack(np.meshgrid(np.linspace(0, 1, P.shape[1]), np.linspace(0, 1, P.shape[0])), -1)
    u, v = s_[..., 0], s_[..., 1]; bor = np.minimum(np.minimum(u, 1 - u) * 1.0, np.minimum(v, 1 - v) * 2.1); gre = (np.abs(bor - .085) < .012) | (np.abs(bor - .13) < .006) | ((np.abs(bor - .107) < .012) & (np.sin((u * 1.0 + v * 2.1) * 95) > .2)); ro = (np.abs(np.mod(u * 5 + .5, 1) - .5) + np.abs(np.mod(v * 10 + .5, 1) - .5) < .16) & (bor > .16); T = np.where((gre | ro)[..., None], A_([1.25, .92, .42]), A_([.30, .40, .30])); N0 = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0)); N0 /= np.linalg.norm(N0, axis=-1, keepdims=True) + 1e-9; N0 *= np.sign(N0[..., 1].mean()); P = P + N0 * (.009 + .0035 * (gre | ro))[..., None]      # bordado con bulto
    O.parche("lana", P, np.stack([u * 1.0, v * 2.0], -1), fuera=(0, 1, -.3), tinte=T, dens=1.7, doble=True)
    for i in range(46): q = P[0, int((i + .5) / 46 * (P.shape[1] - 1))]; O.tubo("lana", [q, q + [O.r.uniform(-.01, .01), -.03, -.004], q + [O.r.uniform(-.015, .015), -.065, -.002]], [.0035, .003, .002], 5, 2, tinte=(.9, .7, .36))
    print("cobertor", round(time.time() - t, 1), "s", flush=True); O.abierto(cx + .52, .625, cz + .02, .6); O.libro(cx + .30, .650, cz + .34, .16, .23, .045, .5, 0, -PI / 2)


def alcoba(O):
    X0, X1, XF, Z, HC, zc = 5.9, 7.4, 13.6, 2.75, 3.3, .6; W = XF - X1; r = O.r
    # suelo de tabla, alfombra con peso, techo de vigas
    nx, ny = 210, 186; a, b = np.meshgrid(np.linspace(0, W, nx), np.linspace(0, 2 * Z, ny)); from malla import _alto; H = _alto("duela"); al = H[((-(a + X1) / 2.4 * 2048).astype(int)) % 2048, ((b / 2.4 * 2048).astype(int)) % 2048]; pis = np.exp(-(((a + X1 - 9.6) / 2.6) ** 2 + ((b - Z + .3) / 1.0) ** 2))
    t = A_([1, .96, .92]) * (1 + .22 * pis[..., None] + .16 * fbm(np.stack([a, b, a * 0], -1), .8, 2)[..., None]) * (1 - .45 * np.exp(-np.minimum(b, 2 * Z - b) / .22))[..., None]; O.parche("duela", np.stack([X1 + a, al - .006, -Z + b], -1), np.stack([b, a + X1], -1), np.stack([a, b], -1), np.broadcast_to([0., 1, 0], a.shape + (3,)), tinte=t, dens=1.15)
    n = (90, 122); a, b = np.meshgrid(np.linspace(-1, 1, n[1]), np.linspace(-1, 1, n[0])); P = np.stack([10.35 + a * 2.0 + .012 * np.sin(b * 6), .013 + .007 * fbm(np.stack([a * 2, b * 1.45, a * 0], -1), 1.6, 5) + .020 * np.exp(-((a * .8 + b * .5 - .55 + .05 * np.sin(b * 5)) / .035) ** 2) + .016 * np.exp(-((a - .3 * b + .66) / .03) ** 2) + .03 * np.maximum(0, np.abs(a) - .985) * 20 * (r.random(n) * .3 + .3), -.42 + b * 1.45 + .010 * np.sin(a * 7)], -1); uv = np.stack([.055 + (a + 1) / 2 * .89, (1 - b) / 2], -1); O.parche("alfombra", P, uv, np.stack([a * 2, b * 1.45], -1), fuera=(0, 1, 0), tinte=1 - .25 * np.clip(fbm(P, 1.3, 7), 0, 1)[..., None] * [1, 1, 1], dens=1.2)
    for l in (-1, 1):
        for i in range(150): z = -.42 + (i / 149 * 2 - 1) * 1.44; x = 10.35 + l * 2.0; O.tubo("lana", [[x, .014, z], [x + l * .03, .013, z + r.uniform(-.006, .006)], [x + l * r.uniform(.055, .085), .011, z + r.uniform(-.018, .018)]], [.0035, .003, .0022], 5, 2, tinte=(1.0, .85, .62))
    for i in range(22): O.caja("roble", W / 22 - .008, .04, 2 * Z + .1, X1 + (i + .5) * W / 22, HC + .02 + r.uniform(-.006, .006), 0, canto=.008, paso=.25, tinte=A_(OSC) * r.uniform(.8, 1.2), dens=.55, caras="yxX")
    for i in range(5): x = X1 + .5 + i * 1.32; O.caja("roble", .20, .24, 2 * Z, x, HC - .11, 0, canto=.022, bulto=.012, f=2.5, tinte=OSC, dens=.8); [O.caja("roble", .15, .30, .26, x, HC - .36, l * (Z - .13), canto=.03, bulto=.006, tinte=OSC, fn=lambda p, l=l: p * [1, 1, 1] + np.stack([p[..., 0] * 0, p[..., 0] * 0, l * np.clip(HC - .24 - p[..., 1], 0, 1) * .55], -1)) for l in (-1, 1)]
    O.caja("roble", W, .22, .22, (X1 + XF) / 2, HC - .13, 0, canto=.022, bulto=.01, f=2.5, tinte=OSC, dens=.8)
    # muros con relieve
    O.muro("sillar", (X1, 0, Z), (1, 0, 0), W, HC, (0, 0, -1), h0=.95, paso=.022, uv0=(.3, 0), dens=1.25); O.muro("sillar", (X1, 0, -Z), (1, 0, 0), W, HC, (0, 0, 1), h0=.95, paso=.03, uv0=(1.1, .2)); O.muro("sillar", (XF, 0, -Z), (0, 0, 1), 2 * Z, HC, (-1, 0, 0), [(zc + Z, 0, 2.3, 1.55)], paso=.026, uv0=(.5, .1), dens=1.1); O.muro("sillar", (X1, 0, -Z), (0, 0, 1), 2 * Z, HC, (1, 0, 0), [(Z, 0, 1.4, 2.4)], paso=.03, uv0=(1.6, .1))
    O.dovelas("talla", (X1, 0, -Z), (0, 0, 1), (1, 0, 0), (Z, 0, 1.4, 2.4), .25, .40, 13, doble=True)
    for z, nor in ((Z, -1), (-Z, 1)): zocalo(O, X1 + .02, XF - .05, z, (0, 0, nor))
    # pasillo abovedado
    O.muro("sillar", (X0 - .1, 0, .75), (1, 0, 0), 1.6, 1.75, (0, 0, -1), paso=.03, uv0=(.2, 0)); O.muro("sillar", (X0 - .1, 0, -.75), (1, 0, 0), 1.6, 1.75, (0, 0, 1), paso=.03, uv0=(.9, 0)); a, b = np.meshgrid(np.linspace(0, 1.6, 52), np.linspace(0, PI, 78)); H = _alto("sillar"); h = H[((-(b * .75) / 2.4 * 2048).astype(int)) % 2048, ((a / 2.4 * 2048).astype(int)) % 2048]; O.parche("sillar", np.stack([X0 - .1 + a, 1.75 + (.75 - h) * np.sin(b), (.75 - h) * np.cos(b)], -1), np.stack([a, b * .75], -1), None, np.stack([a * 0, -np.sin(b), -np.cos(b)], -1))
    a, b = np.meshgrid(np.linspace(0, 1.65, 50), np.linspace(-.8, .8, 50)); H = _alto("losa"); O.parche("losa", np.stack([X0 - .1 + a, H[((-b / 2.4 * 2048).astype(int)) % 2048, ((a / 2.4 * 2048).astype(int)) % 2048] - .01, b], -1), np.stack([a, b], -1), None, np.broadcast_to([0., 1, 0], a.shape + (3,)))
    # ---- chimenea: hogar tiznado, arco de dovelas, columnas, repisa tallada y campana
    ne = (.16, .13, .11); O.muro("sillar", (XF + .92, 0, zc - 1.3), (0, 0, 1), 2.6, 2.0, (-1, 0, 0), paso=.03, tinte=ne, sucio=False); [O.muro("sillar", (XF - .02, 0, zc + l * 1.17), (1, 0, 0), .96, 2.0, (0, 0, -l), paso=.03, tinte=A_(ne) * 1.3, sucio=False) for l in (-1, 1)]; O.caja("losa", .98, .06, 2.5, XF + .46, .03, zc, canto=.01, tinte=ne); O.caja("sillar", 1.0, .1, 2.5, XF + .46, 1.72, zc, canto=.01, tinte=ne)
    for i in range(5): O.caja("losa", .66, .10, .60, XF - .33, .045, zc - 1.24 + i * .62, canto=.016, bulto=.006, tinte=(1.1, 1.0, .9), dens=1.2)
    O.dovelas("talla", (XF, 0, -Z), (0, 0, 1), (-1, 0, 0), (zc + Z, 0, 2.3, 1.55), .24, .36, 17, sale=.06, tinte=(.85, .78, .7))
    for l in (-1, 1): O.columna(XF - .22, zc + l * 1.45, 1.78, .105)
    O.caja("talla", .46, .13, 3.35, XF - .20, 1.845, zc, canto=.02, bulto=.004); d = Dibujo(3.2, .26, 400); [(d.disco(.16 + i * .32, .13, .10, .012, .012), d.flor(.16 + i * .32, .13, .085, .020, 5 + i % 3)) for i in range(10)]; d.caja(0, .0, 3.2, .02, .012); d.caja(0, .24, 3.2, .02, .012); relieve(O, "talla", (XF - .39, 1.90, zc - 1.6), (0, 0, 1), (-1, 0, 0), d, .009, .003, dens=1.4); [O.caja("talla", .38, .26, .02, XF - .20, 2.03, zc + l * 1.60, canto=.004) for l in (-1, 1)]
    O.caja("talla", .60, .075, 3.55, XF - .25, 2.20, zc, canto=.026, bulto=.004); O.caja("talla", .52, .04, 3.4, XF - .22, 2.145, zc, canto=.016)
    inc = A_([.27, 1.06, 0]); inc = inc / np.linalg.norm(inc); O.muro("sillar", (XF - .40, 2.235, zc - 1.25), (0, 0, 1), 2.5, 1.10, (-inc[1], inc[0], 0), paso=.026, ev=tuple(inc), uv0=(.1, .9), sucio=False, tinte=(.82, .76, .7))
    for l in (-1, 1): a, b = np.meshgrid(np.linspace(0, 1, 8), np.linspace(0, 1, 20)); O.parche("sillar", np.stack([XF - .40 * (1 - a) + b * .27 * (1 - a), 2.235 + b * 1.06, zc + l * 1.25 + 0 * a], -1), np.stack([a * .4, b * 1.06], -1), fuera=(0, 0, l), tinte=(.8, .74, .68))
    for i, (x, y, q, l, rr, ry) in enumerate(((.44, .17, .0, 1.0, .062, .08), (.60, .16, .05, .95, .058, -.12), (.52, .27, -.04, .9, .055, .30), (.50, .36, .10, .62, .042, -.55), (.40, .12, .32, .5, .036, .9))): lena(O, XF + x, y, zc + q, l, rr, ry)
    for i in range(70): s_ = r.uniform(.012, .034); O.caja("carbon", s_ * 1.4, s_, s_ * 1.2, XF + r.uniform(.26, .78), .065 + s_ * .4, zc + r.normal(0, .30), r.uniform(0, 3), r.uniform(-.5, .5), 0, canto=s_ * .3, paso=.1)
    for l in (-1, 1): O.tubo("metal", [[XF + .18, .06, zc + l * .46], [XF + .18, .20, zc + l * .46], [XF + .16, .42, zc + l * .46], [XF + .16, .50, zc + l * .46]], [.022, .018, .018, .02], 10, tinte=HIE); O.bola("metal", .045, XF + .16, .54, zc + l * .46, tinte=LAT); O.tubo("metal", [[XF + .18, .13, zc + l * .46], [XF + .8, .13, zc + l * .46]], .014, 8, 0, tinte=HIE)
    xr = XF - .62; [O.tubo("metal", [[xr, .05, zc - 1.1 + i * 2.2 / 14], [xr, .56, zc - 1.1 + i * 2.2 / 14]], .0075, 7, 0, tinte=HIE) for i in range(15)]; [O.caja("metal", .022, .022, 2.24, xr, y, zc, canto=.005, tinte=HIE) for y in (.06, .56)]; [O.tubo("metal", [[xr, .645 + .075 * math.sin(a), zc - .94 + i * 2.2 / 7 + .075 * math.cos(a)] for a in np.linspace(0, 2 * PI, 25)], .006, 6, 0, tinte=HIE) for i in range(7)]
    for l in (-1, 1): O.torno("metal", [[.03, .01], [.028, .03], [.014, .06], [.014, .72], [.03, .76], [.018, .80], [.03, .84], [0, .90]], xr, 0, zc + l * 1.12, 12, tinte=HIE)
    for z, h in ((-1.55, .16), (-1.42, .09), (-1.30, .12), (1.35, .15), (1.50, .08), (.05, .07)): O.vela(XF - .30 + r.uniform(-.05, .05), 2.238, zc + z, h, r.uniform(.013, .02))
    O.jarro(XF - .28, zc + 1.02, .40, 2.238, tinte=(.8, .8, .8)); O.pila(XF - .30, zc - .85, 3, 2.238, .20); O.torno("metal", [[0, .004], [.06, 0], [.065, .015], [.02, .04], [.018, .16], [.05, .19], [.075, .25], [.07, .30], [.06, .30], [.045, .22], [0, .20]], XF - .28, 2.238, zc - .35, 22, tinte=LAT)
    # ---- cama, columnas, muebles
    cama(O, 10.85, 1.80, 2.5, 1.45); [O.columna(x, l * 2.43, HC - .24, .135) for x in (8.40, 8.80) for l in (-1, 1)]
    mx, mz = 11.85, .555; O.torno("roble", [[0, .655], [.10, .655], [.265, .665], [.285, .672], [.300, .684], [.300, .696], [.288, .702], [0, .702]], mx, 0, mz, 44, liso=3, tinte=MED, dens=1.6); O.torno("roble", [[.030, .16], [.050, .19], [.034, .23], [.026, .27], [.046, .38], [.050, .44], [.028, .52], [.045, .56], [.030, .60], [.075, .655]], mx, 0, mz, 20, tinte=OSC, dens=1.3)
    for i in range(3): a = i * 2 * PI / 3 + .5; c, s_ = math.cos(a), math.sin(a); O.tubo("roble", [[mx + c * q, y, mz + s_ * q] for q, y in ((.02, .24), (.08, .22), (.15, .10), (.21, .03), (.25, .025), (.265, .055), (.25, .075))], [.028, .028, .024, .020, .018, .014, .008], 10, tinte=OSC)
    O.torno("metal", [[0, .0], [.062, .0], [.066, .006], [.05, .012], [.014, .018], [.012, .05], [.024, .062], [.012, .075], [.012, .105], [.036, .115], [.038, .124], [.02, .122]], mx - .03, .702, mz - .02, 24, liso=3, tinte=LAT, dens=1.5); O.vela(mx - .03, .82, mz - .02, .115, .014, plato=False); O.torno("metal", [[0, .003], [.05, 0], [.055, .01], [.075, .05], [.070, .09], [.045, .12], [.040, .135], [.050, .145], [.046, .15], [.02, .165], [.012, .185], [.018, .20], [0, .215]], mx + .15, .702, mz + .08, 26, tinte=LAT, dens=1.5); O.tubo("metal", [[mx + .20, .73, mz + .12], [mx + .25, .77, mz + .16], [mx + .25, .82, mz + .16], [mx + .19, .83, mz + .11]], .007, 7, tinte=LAT); O.libro(mx - .13, .727, mz + .15, .13, .19, .045, .7, 0, -PI / 2); O.hoja(mx + .05, .703, mz - .20, .5, .12, .16, .02)
    candelabro(O, XF - .45, 2.25, 1.75); candelabro(O, XF - .50, -1.15, 1.6, ang=.5); candelabro(O, X1 + .52, -1.86, 1.5, ang=1.1)
    w, h = 1.5, 2.2; x, z = X1 + 2.7, -Z + .36; O.caja("roble", w, h - .18, .50, x, h / 2 + .07, z - .02, canto=.012, tinte=OSC, bulto=.004); O.caja("roble", w + .10, .14, .60, x, .07, z, canto=.02, tinte=OSC); O.caja("roble", w + .14, .07, .64, x, h + .05, z, canto=.026, tinte=MED); O.caja("roble", w + .06, .05, .58, x, h - .01, z, canto=.02, tinte=OSC); d = Dibujo(w - .06, h - .30, 400)
    for i in range(2):
        q = .02 + i * (w - .06) / 2; ww = (w - .06) / 2 - .04; d.caja(q, .02, ww, h - .34, .012)
        for y, hh in ((.08, .52), (.68, 1.12)): d.caja(q + .07, y, ww - .14, hh, -.012); d.ojiva(q + ww / 2, y + .03, ww - .22, hh - .06, .004, .012); d.flor(q + ww / 2, y + hh * .52, .085, .012, 8); d.poli([(q + ww / 2 + .10 * math.sin(t * 6), y + .08 + t * (hh - .2)) for t in np.linspace(0, 1, 30)], .008, .012, False)
    relieve(O, "roble", (x - w / 2 + .03, .16, z + .235), (1, 0, 0), (0, 0, 1), d, .010, .003, OSC); [O.bola("metal", .022, x + l * .05, 1.12, z + .275, tinte=LAT) for l in (-1, 1)]; O.pila(x - .35, z, 4, h + .085, .26); O.jarro(x + .30, z, .42, h + .085)
    x, z = X1 + 4.75, -Z + .24; [O.caja("roble", .05, 2.28, .36, x + l * .72, 1.14, z, canto=.010, tinte=OSC, bulto=.004) for l in (-1, 1)]; O.caja("roble", 1.44, 2.2, .02, x, 1.12, z - .16, canto=.004, tinte=OSC); O.caja("roble", 1.60, .08, .42, x, 2.30, z, canto=.024, tinte=MED)
    for i in range(5): y = .12 + i * .50; O.caja("roble", 1.40, .034, .33, x, y, z, canto=.007, tinte=MED, bulto=.003); libros(O, x - .69, x + .69, y + .018, z + .03, .21, 1, .46, .74)
    for q, zz, k, t in ((9.20, 2.32, 1.18, (.95, .9, .85)), (9.02, 1.80, .92, (1.15, 1.0, .85)), (8.84, 2.28, .62, (.8, .8, .8))): O.jarro(q, zz, k, tinte=t, boca=1.15 if k > 1 else .95, asas=k < 1)
    O.pila(9.32, 1.33, 6, 0, .27, .02); O.libro(9.74, .025, 1.00, .19, .26, .05, .9, 0, -PI / 2); O.abierto(9.16, .004, 1.20, 2.2)
    P_ = (10.40, 2.31, Z - .045); O.parche("pintura", np.stack(np.meshgrid(np.linspace(P_[0] + 1.0, P_[0] - 1.0, 24), np.linspace(P_[1] - .71, P_[1] + .71, 18), [P_[2] - .012]), -1).reshape(18, 24, 3) if False else np.stack([np.linspace(P_[0] + 1.0, P_[0] - 1.0, 24)[None] * np.ones((18, 1)), np.linspace(P_[1] - .71, P_[1] + .71, 18)[:, None] * np.ones(24), np.full((18, 24), P_[2] - .012)], -1), np.stack(np.meshgrid(np.linspace(.08, .92, 24), np.linspace(.08, .92, 18)), -1), (2, 1.42), fuera=(0, 0, -1), tinte=(1.9, 1.8, 1.7), dens=1.2); marco(O, "metal", P_[0], P_[1], Z - .03, 2.0, 1.42, -1)
    for a_, b_, c_ in ((X1 + 2.5, -1.15, .5), (XF - 1.75, -.35, -.3)): taburete(O, a_, b_, c_)
    O.en(7.66, 0, -.74, .10); H1 = 2.3      # hoja de la puerta: tablones, herrajes y clavos
    for i in range(5): O.caja("roble", .055, H1 - .10 * abs(i - 2) ** 1.4 * .5, .138, 0, H1 / 2 - .02, -.08 - i * .142, canto=.008, bulto=.004, tinte=A_(OSC) * r.uniform(.85, 1.25))
    for y in (.38, 1.15, 1.92): O.caja("metal", .012, .07, .66, .034, y, -.37, canto=.004, tinte=HIE); [O.bola("metal", .013, .043, y + dy, -.10 - i * .115, n=8, tinte=HIE) for i in range(6) for dy in (-.018, .018)]
    O.tubo("metal", [[.05 + .03 * math.sin(a), 1.02 + .055 * math.cos(a), -.66 + .055 * math.sin(a)] for a in np.linspace(0, 2 * PI, 25)], .008, 7, 0, tinte=HIE); O.en()
    # cortina pesada recogida junto a la puerta y tapiz en el muro norte
    def pano(org, eu, w, h, nor, col, col2, ond=9, hondo=.05, cae=0.0, recoge=0.0):
        a, b = np.meshgrid(np.linspace(0, 1, 110), np.linspace(0, 1, 90)); k = 1 - recoge * np.exp(-((b - .42) / .16) ** 2) - recoge * .55 * (b < .42) * (1 - np.exp(-((b - .42) / .16) ** 2)); fase = a * ond * 2 * PI + .8 * np.sin(a * 5) + .5 * fbm(np.stack([a * 3, b * 1.2, a * 0], -1), 1, 6); q = hondo * (np.sin(fase) * (.7 + .3 * (1 - b)) + .35 * np.sin(fase * 2.1 + 3 * (1 - b))) / np.maximum(k, .4) ** .3; V = A_(org, float) + ((a - .5) * k * w + w / 2)[..., None] * A_(eu, float) + ((b * h) - .012 * np.sin(a * 17) * (1 - b))[..., None] * A_([0, 1., 0]) + (q + .06)[..., None] * A_(nor, float); m = (np.abs(b - .06) < .010) | (np.abs(b - .10) < .004) | ((np.abs(b - .08) < .010) & (np.sin(a * 120) > 0)); t = np.where(m[..., None], A_(col2), A_(col)) * (1 - .25 * np.clip(fbm(np.stack([a * 4, b * 4, a * 0], -1), 1, 3), 0, 1))[..., None]; O.parche("lana", V, np.stack([a * w * 1.6, b * h], -1), fuera=nor, tinte=t, dens=1.0, doble=True)
    pano((X1 + .06, .03, .95), (0, 0, 1), 1.15, 2.55, (1, 0, 0), (.62, .13, .10), (1.2, .85, .35), 8, .045, recoge=.45); O.tubo("roble", [[X1 + .13, 2.62, -1.3], [X1 + .13, 2.62, 2.2]], .022, 10, 0, tinte=OSC); pano((X1 + 3.62, 1.12, -Z), (1, 0, 0), .36, 1.7, (0, 0, 1), (.20, .24, .34), (1.1, .8, .35), 2.2, .012)
    # rueda de hierro con velas (la del juego)
    cx, cz, y, R = 9.75, -.55, 2.42, .46; [O.tubo("metal", [[cx + math.cos(a) * q, y + dy, cz + math.sin(a) * q] for a in np.linspace(0, 2 * PI, 41)], .013, 8, 0, tinte=HIE) for q, dy in ((R, 0), (R, .06), (.10, .03))]
    for i in range(8): a = i * PI / 4; c, s_ = math.cos(a), math.sin(a); O.tubo("metal", [[cx + c * .10, y + .03, cz + s_ * .10], [cx + c * R, y + .03, cz + s_ * R]], .009, 7, 0, tinte=HIE); O.torno("metal", [[.006, -.05], [.016, -.02], [.040, .0], [.042, .008], [.016, .006], [.016, .03]], cx + c * R, y + .07, cz + s_ * R, 12, liso=2, tinte=HIE); O.vela(cx + c * R, y + .078, cz + s_ * R, r.uniform(.07, .13), .013, plato=False)
    [O.tubo("metal", [[cx + math.cos(a) * R, y + .06, cz + math.sin(a) * R], [cx, HC - .20, cz]], .006, 6, 0, tinte=HIE) for a in (0.4, 0.4 + 2 * PI / 3, .4 + 4 * PI / 3)]
    papeles(O, 9.05, 1.62, .42, 8); tiestos(O, 8.75, .72, .30, 10); O.abierto(9.02, .02, .55, .8); O.torno("metal", [[0, .0], [.045, .0], [.048, .006], [.012, .02], [.010, .07], [.034, .09], [.045, .13], [.043, .17], [.038, .17], [.036, .12], [0, .10]], 10.05, .044, .62, 22, liso=3, tinte=LAT, rx=1.52, ry=.7); papeles(O, 11.4, .55, .45, 5)
    suelo_suelto(O, X1 + .1, XF - .8, -Z + .7, Z - .2, 330, [(8.4, 12.3, -1.7, .95), (9.6, 12.2, 1.0, 2.6)]); suelo_suelto(O, 8.5, 12.2, -1.8, .9, 16)
    return dict(grupos=dict(chimenea=[dict(t="area", p=[XF + .50, .42, zc], n=[-1, .25, 0], s=[1.1, .55], e=150, c="#ff8a3c"), dict(t="punto", p=[XF - .05, .60, zc], r=.16, e=26, c="#ff9a4c")], velas="velas",
                            frio=[dict(t="area", p=[X1 + .10, 1.5, 0], n=[1, .05, 0], s=[1.3, 2.2], e=26, c="#7fa4d8"), dict(t="area", p=[10.4, HC - .32, -1.9], n=[0, -1, .55], s=[4.5, 1.0], e=30, c="#86a6d6")],
                            cama=[dict(t="area", p=[9.35, 2.35, -.75], n=[.45, -.55, .75], s=[1.0, .7], e=30, c="#ffd9ae")]), vela_e=1.15)


# ==================================================================================== CUARTO DE D (detrás del portón oeste)
def cuarto_d(O):
    W0, W1, Z, HC = -5.7, -11.1, 2.4, 3.3; W = W0 - W1; r = O.r; from malla import _alto
    a, b = np.meshgrid(np.linspace(0, W + .3, 200), np.linspace(0, 2 * Z, 172)); H = _alto("duela"); al = H[((-(b / 2.4) * 2048).astype(int)) % 2048, ((a / 2.4 * 2048).astype(int)) % 2048]; O.parche("duela", np.stack([W1 + a, al - .006, -Z + b], -1), np.stack([a, b], -1), np.stack([a, b], -1), np.broadcast_to([0., 1, 0], a.shape + (3,)), tinte=A_([.86, .84, .82]) * (1 + .25 * fbm(np.stack([a, b, a * 0], -1), .9, 2)[..., None]) * (1 - .5 * np.exp(-np.minimum(np.minimum(b, 2 * Z - b), a) / .25))[..., None], dens=1.35)
    for l in (-1, 1): O.muro("sillar", (W1, 0, l * Z), (1, 0, 0), W, HC, (0, 0, -l), paso=.024, uv0=(.2 + l * .3, 0), dens=1.1); [O.columna(W0 - .7 - i * 2, l * (Z - .13), HC - .24, .14) for i in range(3)]
    O.muro("sillar", (W1, 0, -Z), (0, 0, 1), 2 * Z, HC, (1, 0, 0), paso=.022, uv0=(.7, .1), dens=1.25); O.muro("sillar", (W0, 0, -Z), (0, 0, 1), 2 * Z, HC, (-1, 0, 0), [(Z, 0, 2.06, 3.08)], paso=.03, uv0=(.1, .3)); O.dovelas("talla", (W0, 0, -Z), (0, 0, 1), (-1, 0, 0), (Z, 0, 2.06, 3.08), .22, .3, 15)      # 8 cm más ancho que el arco del salón: si coinciden, las dos caras se pelean y salen parches blancos al cruzar
    for i in range(20): O.caja("roble", W / 20 - .008, .04, 2 * Z + .1, W1 + (i + .5) * W / 20, HC + .02, 0, canto=.008, paso=.25, tinte=A_(OSC) * r.uniform(.8, 1.2), dens=.5, caras="yxX")
    for i in range(3): O.caja("roble", .22, .26, 2 * Z, W0 - .7 - i * 2, HC - .12, 0, canto=.024, bulto=.012, f=2.5, tinte=OSC, dens=.8)
    # estantería del fondo, llena de verdad (cinco baldas; los largueros donde estaban)
    x = W1 + .24; O.en(x, 0, .45, PI / 2)      # local: x' = -z, z' = +x (mira al este)
    for q in (-1.66, 0, 1.66): O.caja("roble", .075, 2.86, .44, q, 1.43, 0, canto=.012, bulto=.005, tinte=OSC); O.torno("roble", [[.03, 0], [.045, .02], [.02, .05], [.04, .09], [.012, .14], [0, .16]], q, 2.86, .12, 16, tinte=OSC)
    O.caja("roble", 3.55, .10, .50, 0, 2.84, .01, canto=.026, tinte=MED); d = Dibujo(3.3, .15, 400); [d.ojiva(.075 + i * .15, .0, .12, .12, -.012) for i in range(22)]; relieve(O, "roble", (-1.65, 2.66, .215), (1, 0, 0), (0, 0, 1), d, .010, .003, OSC)
    for i in range(5):
        y = .16 + i * .53; O.caja("roble", 3.30, .042, .42, 0, y, 0, canto=.009, tinte=MED, bulto=.004)
        for q0, q1 in ((-1.61, -.05), (.05, 1.61)): libros(O, q0, q1, y + .022, .06, .24, 1, .49, .76, tam=(.23, .36))
    O.en(); O.jarro(W1 + .26, 1.5, .55, 2.90); O.pila(W1 + .26, .1, 4, 2.90, .28); O.jarro(W1 + .26, -.6, .42, 2.90)
    barril(O, W1 + .75, -1.80, 1.0, .3); barril(O, W1 + 1.52, -1.95, .92, 1.1); O.vela(W1 + .72, .765, -1.72, .10, .02); O.vela(W1 + .82, .765, -1.86, .05, .018); O.jarro(W1 + 1.52, -1.95, .28, .705); barril(O, W1 + .52, -1.02 - .12, .72, 2.0) if False else None
    cofre(O, W1 + .95, 1.98, PI / 2 + .25); O.pila(W1 + 1.02, 1.36, 3, .0, .26); O.jarro(W1 + .50, 1.35, .60, tinte=(.8, .75, .7)); O.jarro(W1 + 1.62, 2.12, .55, asas=True)
    # panoplia: escudos de verdad y lanzas en su percha
    for l in (-1, 1):
        for i in range(5):
            x = W0 - 1.15 - i * .92
            if abs((x - W0 + .7) % 2) < .2: continue
            w, h = .24 + (i % 3) * .04, .36 + (i % 2) * .08; a, b = np.meshgrid(np.linspace(-1, 1, 34), np.linspace(-1, 1, 40)); an = np.where(b > -.1, 1, np.sqrt(np.clip(1 - ((b + .1) / .9) ** 2, 0, 1)) * .98 + .02); dx = a * w * an; pr = .05 * (1 - a * a) + .012 * np.exp(-((np.abs(a) - .93) / .05) ** 2) + .012 * np.exp(-(a / .07) ** 2) + .010 * np.exp(-((b - .15) / .05) ** 2) + .03 * np.exp(-((dx) ** 2 + ((b - .15) * h) ** 2) / .0022); T = np.where((np.abs(a) > .88)[..., None] | (np.abs(a) < .08)[..., None], A_(LAT), A_([(.30, .09, .07), (.16, .20, .26), (.24, .22, .18)][i % 3])); O.parche("metal", np.stack([x + dx * -l, 2.08 + b * h, l * (Z - .06 - pr)], -1), np.stack([dx, b * h], -1), fuera=(0, 0, -l), tinte=T, dens=1.3)
    for i in range(6): x = -8.55 + i * .13; z = -(Z - .10); O.tubo("roble", [[x, .04, z + .22], [x + r.uniform(-.02, .02), 2.05 + r.uniform(-.1, .1), z + .04]], .013, 9, 0, tinte=MED); h = 2.05; O.caja("metal", .035, .24, .009, x, h + .16, z + .035, 0, -.09, 0, canto=.004, tinte=(.45, .44, .42))
    for y in (.45, 1.5): O.caja("roble", .95, .06, .05, -8.22, y, -(Z - .10) + (.13 if y < 1 else .02), canto=.01, tinte=OSC)
    for i in range(3):
        for l in (-1, 1): x, z = W0 - .7 - i * 2, l * (Z - .30); O.tubo("metal", [[x, 1.55, z + l * .02], [x, 1.60, z - l * .05], [x, 1.68, z - l * .10], [x, 1.74, z - l * .10]], [.012, .011, .010, .010], 8, tinte=HIE); O.torno("metal", [[.006, -.02], [.05, .0], [.056, .012], [.050, .012], [.018, .004], [.018, .03]], x, 1.745, z - l * .10, 16, liso=2, tinte=HIE); O.vela(x, 1.752, z - l * .10, .11, .017, plato=False)
    # mesa de trabajo, cuerda, paja, papeles
    x, z = W0 - 1.7, -1.95; O.caja("roble", 1.35, .055, .62, x, .78, z, canto=.012, bulto=.006, tinte=MED, dens=1.2); [O.caja("roble", .075, .75, .075, x + q * .56, .375, z + k * .22, canto=.012, tinte=OSC) for q in (-1, 1) for k in (-1, 1)]; O.abierto(x - .25, .812, z, .3); O.pila(x + .35, z - .1, 3, .81, .24); O.vela(W0 - 1.4, .81, -1.80, .13, .018); O.vela(W0 - 1.52, .81, -2.05, .07, .016)
    T_ = np.linspace(0, 7 * PI, 420); ce = np.stack([W1 + 1.9 + (.17 + .022 * np.sin(1.7 * T_) + .012 * np.sin(4.1 * T_ + 1)) * np.cos(T_) + .02 * np.sin(T_ * .31), .016 + .0085 * T_ / PI + .006 * np.sin(T_ * 2.3), 1.55 + (.16 + .020 * np.cos(1.3 * T_)) * np.sin(T_)], 1); ce = np.concatenate([ce, np.stack([ce[-1, 0] + np.linspace(.01, .30, 50), np.linspace(ce[-1, 1], .014, 50), ce[-1, 2] + .22 * np.sin(np.linspace(.05, 2.6, 50))], 1)])
    for q in range(3): f = np.arange(len(ce)) * .62 + q * 2 * PI / 3; ra = np.stack([np.cos(T_), T_ * 0, np.sin(T_)], 1); ra = np.concatenate([ra, np.repeat(A_([[0., 0, 1]]), 50, 0)]); O.tubo("lana", ce + .0065 * (np.cos(f)[:, None] * ra + np.sin(f)[:, None] * A_([0, 1., 0])), .0062, 6, 0, tinte=A_((1.0, .85, .6)) * (.9 + .1 * q))
    for i in range(170): x, z = W1 + r.uniform(.5, 4.8), r.choice([-1, 1]) * r.uniform(.4, 2.2); O.tubo("lana", [[x, .012, z], [x + r.uniform(-.09, .09), .014, z + r.uniform(-.09, .09)]], .0018, 4, 0, tinte=(1.4, 1.15, .6))
    for i in range(9): O.libro(-10.55 + O.r.uniform(0, .75), .03, -1.25 + i * .30 + O.r.uniform(-.08, .08), O.r.uniform(.15, .20), O.r.uniform(.21, .28), O.r.uniform(.03, .055), O.r.uniform(0, 6), O.r.uniform(-.06, .06), -PI / 2)      # lo que cayó de los estantes
    [O.caja('losa', .46, .07, .62, W0 + .30, -.012, (i - 1) * .625, canto=.014, bulto=.006, tinte=(.95, .92, .86), dens=1.2) for i in range(3)]
    O.abierto(-9.72, .004, -.72, 1.1); O.abierto(-9.98, .004, .62, 2.6); papeles(O, -9.7, -1.1, .55, 9); papeles(O, -9.55, 1.25, .50, 8); tiestos(O, -10.1, -1.75, .34, 12); papeles(O, -6.6, 1.35, .5, 6)
    suelo_suelto(O, W1 + .5, W0 - .2, -Z + .2, Z - .2, 300, [(-8.9, -7.6, -1.5, 1.2)]); O.libro(-9.75, .025, 1.55, .19, .26, .05, .6, 0, -PI / 2); O.libro(-9.55, .06, 1.62, .18, .25, .045, 1.4, .25, -PI / 2)
    return dict(grupos=dict(velas="velas", frio=[dict(t="area", p=[W0 + .05, 1.6, 0], n=[-1, -.10, 0], s=[1.7, 2.6], e=60, c="#8fb0e0"), dict(t="area", p=[-8.4, HC - .3, 1.0], n=[-.2, -1, -.2], s=[3.5, 1.6], e=22, c="#86a6d6")]), vela_e=2.6)


# ==================================================================================== IGLESIA INFERIOR DE LEYNDELL (+ el patio de la capital detrás del arco)
PAL, PAB = (1.0, .98, .86), (.86, .85, .74)      # piedra pálida verdosa de la sala
def tablero(O, x, y, w, h, z=0, tinte=(.34, .42, .44), sem=3):
    """tablero ciego de metal con tallos y flores en relieve, el de la sala del juego"""
    r = np.random.default_rng(sem); d = Dibujo(w, h, 420); d.ojiva(w / 2, .05, w - .08, h - .08, .010, .012)
    for i in range(9):
        l = 1 if i % 2 else -1; y0 = h * (.06 + r.random() * .1); x1 = w * (.5 + l * (.06 + r.random() * .28)); y1 = h * (.45 + r.random() * .42); t = np.linspace(0, 1, 30); X = (1 - t) ** 3 * w * .5 + 3 * (1 - t) ** 2 * t * w * (.5 - l * .16) + 3 * (1 - t) * t * t * (x1 - l * w * .1) + t ** 3 * x1; Y = (1 - t) ** 3 * y0 + 3 * (1 - t) ** 2 * t * h * .28 + 3 * (1 - t) * t * t * (y1 - h * .2) + t ** 3 * y1; d.poli(list(zip(X, Y)), .016, .020, False)
        for k in (8, 13, 18, 23): s_ = 1 if k % 2 else -1; a = np.linspace(0, 2 * PI, 14); q = math.atan2(Y[k + 1] - Y[k], X[k + 1] - X[k]) + s_ * .8; cx, cy = X[k] + math.cos(q) * .05, Y[k] + math.sin(q) * .05; d.poli([(cx + .050 * math.cos(v) * math.cos(q) - .017 * math.sin(v) * math.sin(q), cy + .050 * math.cos(v) * math.sin(q) + .017 * math.sin(v) * math.cos(q)) for v in a], .013)
        d.flor(x1, y1, .075, .024, 6)
    yb = h - w / 2; relieve(O, "talla", (x - w / 2, y, z), (1, 0, 0), (0, 0, 1), d, .009, .0035, tinte, piel=.0002, contorno=lambda a, b: (b > yb) & (np.hypot(a - w / 2, b - yb) > w / 2), dens=1.2)


def colcha(O, x, z, y0, y1, r=.055, tinte=PAB):
    """columnita adosada con su basa y su capitel"""
    O.torno("talla", [[r * 1.7, y0], [r * 1.8, y0 + .025], [r * 1.3, y0 + .055], [r * 1.5, y0 + .085], [r, y0 + .12], [r, y0 + .12], [r, y1 - .20], [r, y1 - .20], [r * 1.35, y1 - .185], [r, y1 - .165], [r * 1.1, y1 - .11], [r * 1.8, y1 - .03]], x, 0, z, 18, tinte=tinte); O.caja("talla", r * 4, .05, r * 4, x, y1 - .005, z, canto=.01, tinte=tinte); O.caja("talla", r * 4, .06, r * 4, x, y0 - .02, z, canto=.01, tinte=tinte)
    for q in range(6): a = q * PI / 3; c, s_ = math.cos(a), math.sin(a); O.tubo("talla", [[x + c * r * k, y1 - .15 + dy, z + s_ * r * k] for k, dy in ((1.05, 0), (1.3, .05), (1.75, .095), (1.9, .08))], [r * .3, r * .34, r * .2, r * .08], 7, 3, tinte=tinte, plano=.5)


def biombo(O, x, z, ry):
    w, h = .62, 1.86; O.en(x, 0, z, ry); d = Dibujo(w - .10, h - .16, 420); W = w - .10
    for y, hh in ((.05, .46), (.58, .68)):
        d.caja(.03, y, W - .06, hh, .008, .012); [d.poli([(W / 2 + (.05 + .032 * k) * math.cos(a) * (1 + .22 * math.cos(4 * a)), y + hh / 2 + (.05 + .032 * k) * math.sin(a) * hh / .5 * (1 + .22 * math.cos(4 * a))) for a in np.linspace(0, 2 * PI, 60)], .010 - k * .001, .009) for k in range(4)]; d.flor(W / 2, y + hh / 2, .055, .014, 8)
        for q in range(4): d.flor(W * (.2 if q % 2 else .8), y + hh * (.14 if q < 2 else .86), .032, .010, 5)
    d.ojiva(W / 2, 1.32, W - .08, .34, .010, .012); d.flor(W / 2, 1.48, .06, .014, 8); cr = lambda a: h - .30 + .20 * np.sqrt(np.clip(1 - ((a - W / 2) / (W / 2)) ** 2, 0, 1))
    for l in (-1, 1): relieve(O, "roble", (-W / 2, .10, l * .012), (1, 0, 0), (0, 0, l), d, .009, .003, (2.0, 1.55, .72), contorno=lambda a, b: b > cr(a) - .10, dens=1.1 if l > 0 else .6); O.caja("roble", .05, h - .22, .05, l * (w / 2 - .025), (h - .22) / 2 + .02, 0, canto=.010, tinte=(1.9, 1.45, .7))
    O.caja("roble", W, .06, .045, 0, .08, 0, canto=.01, tinte=(1.9, 1.45, .7)); a = np.linspace(0, W, 24); O.tubo("roble", np.stack([a - W / 2, cr(a), a * 0], 1), .024, 9, 0, tinte=(1.3, 1.0, .5)); [O.bola("metal", .012, l * (w / 2 - .02), y, 0, n=8, tinte=LAT) for l in (-1, 1) for y in (.4, 1.2)]; O.en()


def banca(O, x, z, w=1.5):
    O.caja("roble", w - .06, .05, .40, x, .45, z, canto=.012, bulto=.005, tinte=MED); d = Dibujo(w - .10, .40, 360); n = 5; pw = (w - .10) / n; [(d.caja(i * pw + .03, .05, pw - .06, .28, -.012), d.ojiva((i + .5) * pw, .07, pw - .11, .23, .004, .012)) for i in range(n)]
    for l in (-1, 1): relieve(O, "roble", (x - w / 2 + .05, .52, z + .20 + l * .020), (1, 0, 0), (0, 0, l), d, .010, .003, OSC, dens=1.0)
    O.caja("roble", w, .05, .08, x, .945, z + .20, canto=.018, tinte=MED); O.caja("roble", w - .1, .10, .03, x, .37, z - .15, canto=.01, tinte=OSC)
    for l in (-1, 1): O.caja("roble", .06, .98, .10, x + l * (w / 2 - .02), .49, z + .20, canto=.014, bulto=.004, tinte=OSC); O.caja("roble", .06, .62, .40, x + l * (w / 2 - .02), .31, z, canto=.014, bulto=.004, tinte=OSC); O.torno("roble", [[.03, .97], [.045, .99], [.022, 1.02], [.045, 1.06], [.02, 1.10], [0, 1.12]], x + l * (w / 2 - .02), 0, z + .20, 14, tinte=OSC)


def fachada(O, x, z, ry, w, pisos, techo=True, y=0, tinte=(1.1, 1.0, .82), dens=.16, lejos=False):
    """casa de la capital: pisos = [(alto, vanos, ancho del vano, alto del vano), …]"""
    O.en(x, y, z, ry); Y = 0; H = sum(p[0] for p in pisos); ar = []; O.caja("sillar_claro", w, .35, .20, 0, .17, .06, canto=.03, paso=.8, tinte=tinte, dens=dens)
    for alto, n, an, al in pisos:
        for i in range(n): c = (i + .5) * w / n; ar.append((c, Y + (alto - al) * .42, an, al))
        Y += alto
    O.muro("sillar_claro", (-w / 2, 0, 0), (1, 0, 0), w, H, (0, 0, 1), ar, paso=.34 if lejos else .12, k=1.6, tinte=tinte, dens=dens); O.caja("carbon", w, H, .02, 0, H / 2, -.55, canto=0, paso=3, tinte=(2, 2, 2), dens=dens * .5)
    for a in ar if lejos else []: q = a[0] - w / 2; e = a[2] / 2; O.tubo("talla", [[q - e, a[1], .05], [q - e, a[1] + a[3] - e, .05]] + [[q - e * math.cos(t), a[1] + a[3] - e + e * math.sin(t), .05] for t in np.linspace(.3, PI - .3, 7)] + [[q + e, a[1] + a[3] - e, .05], [q + e, a[1], .05]], .14, 6, 0, tinte=tinte, dens=dens)
    for a in [] if lejos else ar: O.dovelas("talla", (-w / 2, 0, 0), (1, 0, 0), (0, 0, 1), a, .17, .42, 9, sale=.07, tinte=tinte, dens=dens * 1.2); q = a[0] - w / 2; O.caja("talla", a[2] + .42, .09, .22, q, a[1] - .03, .06, canto=.02, paso=.5, tinte=tinte, dens=dens); [O.torno("talla", [[.075, a[1]], [.05, a[1] + .06], [.05, a[1] + a[3] * .62], [.09, a[1] + a[3] * .70]], q + l * (a[2] / 2 + .09), 0, .16, 10, tinte=tinte, dens=dens) for l in (-1, 1)]
    Y = 0
    for alto, *_ in pisos: Y += alto; O.caja("talla", w + .16, .17, .30, 0, Y - .06, .08, canto=.04, paso=.8, tinte=tinte, dens=dens); [O.caja("talla", .12, .14, .14, -w / 2 + (i + .5) * w / int(w / .45), Y - .21, .10, canto=.02, tinte=tinte, dens=dens) for i in range(0 if lejos else int(w / .45))]
    if techo:
        nx, ny = int(w / (.22 if lejos else .055)), 30 if lejos else 90; a, b = np.meshgrid(np.linspace(-w / 2 - .2, w / 2 + .2, nx), np.linspace(0, 1, ny)); te = (b * 15) % 1; O.parche("barro", np.stack([a, H + b * 1.5 + .045 * np.abs(np.cos(a * PI / .22)) - .05 * te, .42 - b * 2.3], -1), np.stack([a, b * 2.8], -1), fuera=(0, 1, .6), tinte=A_([.95, .72, .52]) * (1 - .35 * te[..., None]) * (1 + .3 * fbm(np.stack([a, b * 3, a * 0], -1), 1.1, 3)[..., None]), dens=dens)
    O.en()


def iglesia(O):
    X, Zn, Zs, H = 3.6, -5.4, 5.4, 4.6; L = Zs - Zn; paso = L / 4; r = O.r; from malla import _alto
    a, b = np.meshgrid(np.linspace(0, 2 * X, 220), np.linspace(0, L, 330)); hl = _alto("losa"); al = hl[((-(b / 2.4) * 2048).astype(int)) % 2048, ((a / 2.4 * 2048).astype(int)) % 2048]; O.parche("losa", np.stack([-X + a, al - .008, Zn + b], -1), np.stack([a, b], -1), np.stack([a, b], -1), np.broadcast_to([0., 1, 0], a.shape + (3,)), tinte=A_([.96, .95, .86]) * (1 + .18 * fbm(np.stack([a, b, a * 0], -1), .7, 2)[..., None]) * (1 - .4 * np.exp(-np.minimum(a, 2 * X - a) / .25))[..., None], dens=1.1)
    # ---- muros largos: arcadas ciegas con tableros de flores, zócalo de madera, apliques
    for l in (-1, 1):
        O.en(l * X, 0, 0, -l * PI / 2); ar = [((i + .5) * paso + .0, 1.30, 1.16, 2.62) for i in range(4)]; O.muro("sillar_claro", (-L / 2, 0, 0), (1, 0, 0), L, H + .1, (0, 0, 1), ar, h0=1.0, paso=.034, tinte=PAL, uv0=(.3 + l, 0), dens=1.0)
        for i, q in enumerate(ar):
            x = q[0] - L / 2; tablero(O, x, 1.30, 1.16, 2.62, -.10, sem=3 + i + l * 7 + 7); O.caja("carbon", 1.7, 3.1, .03, x, 2.62, -.23, canto=0, paso=1, dens=.1); O.dovelas("talla", (-L / 2, 0, 0), (1, 0, 0), (0, 0, 1), q, .15, .20, 15, sale=.035, tinte=PAB, doble=True); O.caja("talla", 1.62, .10, .26, x, 1.27, .06, canto=.02, bulto=.004, tinte=PAB); [colcha(O, x + d * .68, .10, 1.36, 3.42) for d in (-1, 1)]
        zocalo(O, -L / 2, L / 2, 0, (0, 0, 1), 1.12)
        for i in range(5):      # haces de columnas entre tramos
            x = -L / 2 + i * paso
            if 0 < i < 4: [O.torno("talla", [[.15, .0], [.16, .05], [.12, .12], [.14, .18], [.09, .24], [.09, .24], [.09, H - .55], [.09, H - .55], [.13, H - .53], [.10, H - .48], [.13, H - .36], [.20, H - .22]], x + d * .10, 0, .13, 18, liso=3, tinte=PAB) for d in (-1, 1)]; O.caja("talla", .56, .10, .44, x, H - .17, .13, canto=.02, bulto=.004, tinte=PAB)
            if i in (1, 2, 3): O.tubo("metal", [[x, 2.20, .24], [x, 2.16, .32], [x, 2.22, .40], [x, 2.30, .40]], [.012, .011, .010, .010], 8, tinte=LAT); O.torno("metal", [[.006, 2.28], [.045, 2.30], [.050, 2.312], [.018, 2.306], [.018, 2.33]], x, 0, .40, 16, liso=2, tinte=LAT); O.vela(x, 2.312, .40, .13, .016, plato=False)
        O.caja("talla", L, .15, .24, 0, H - .06, .05, canto=.03, paso=.3, bulto=.006, tinte=PAB); O.en()
    # ---- bóveda, fajones y ménsulas de madera
    a, b = np.meshgrid(np.linspace(0, PI, 190), np.linspace(0, L, 200)); hh = _alto("sillar_claro"); R = X + .02; al = hh[((-(a * 2.9) / 2.4 * 2048).astype(int)) % 2048, ((b / 2.4 * 2048).astype(int)) % 2048]; O.parche("sillar_claro", np.stack([np.cos(a) * (R - al), H + np.sin(a) * (R - al) * .62, Zn + b], -1), np.stack([b, a * 2.9], -1), None, np.stack([-np.cos(a) * .62, -np.sin(a), a * 0], -1) / np.sqrt((np.cos(a) * .62) ** 2 + np.sin(a) ** 2)[..., None], tinte=A_(PAL) * .92, dens=.7)
    for i in range(1, 4):
        z = Zn + i * paso
        for k in range(17): w = PI / 17; a0 = (k + .5) * w; O.caja("talla", w * X * .84, .24, .34, 0, 0, 0, canto=.016, paso=.09, bulto=.006, tinte=PAB, dens=.7, fn=lambda p, a0=a0, z=z: np.stack([np.cos(a0 + p[..., 0] / X) * (X - .08 + p[..., 1]), H + np.sin(a0 + p[..., 0] / X) * (X - .08 + p[..., 1]) * .62, z + p[..., 2]], -1))
        for l in (-1, 1): O.tubo("roble", [[l * (X - .10), H - .75, z + .0], [l * (X - .45), H - .20, z], [l * (X - 1.05), H + .45, z], [l * (X - 1.75), H + .92, z]], .10, 8, 6, tinte=OSC, dens=.8); O.caja("roble", 1.5, .20, .20, l * (X - .72), H - .12, z, canto=.02, bulto=.01, tinte=OSC, dens=.8)
    # ---- testeros
    sup = lambda a: H + .62 * np.sqrt(np.clip((X + .02) ** 2 - (a - X) ** 2, 0, None)) + .10
    ar = [(X + q, .55 if q == 0 else 1.30, 1.16, 2.7 if q == 0 else 2.2) for q in (-2.2, 0, 2.2)]; O.muro("sillar_claro", (-X, 0, Zn), (1, 0, 0), 2 * X, 6.95, (0, 0, 1), ar + [(X, 4.0, .9, 1.5)], paso=.032, tinte=PAL, techo=sup, dens=.8); O.en(0, 0, Zn, 0)
    for i, q in enumerate(ar): tablero(O, q[0] - X, q[1], 1.16, q[3], -.10, sem=31 + i); O.dovelas("talla", (-X, 0, 0), (1, 0, 0), (0, 0, 1), q, .15, .20, 15, sale=.035, tinte=PAB, doble=True); [colcha(O, q[0] - X + d * .68, .10, q[1] + .06, q[1] + q[3] - .5) for d in (-1, 1)]
    tablero(O, 0, 4.0, .9, 1.5, -.10, (.10, .13, .16), 40); O.dovelas("talla", (-X, 0, 0), (1, 0, 0), (0, 0, 1), (X, 4.0, .9, 1.5), .14, .2, 13, sale=.03, tinte=PAB); O.en()
    S_ = (X, 0, 1.8, 2.9); O.en(0, 0, Zs, PI); O.muro("sillar_claro", (-X, 0, 0), (1, 0, 0), 2 * X, 6.95, (0, 0, 1), [S_], paso=.022, tinte=PAL, techo=sup, dens=1.15, uv0=(.7, .4)); O.dovelas("talla", (-X, 0, 0), (1, 0, 0), (0, 0, 1), S_, .24, .50, 17, sale=.05, tinte=PAB, doble=True, dens=1.2)
    for d in (-1, 1): colcha(O, d * 1.24, .17, .10, 2.05, .075); colcha(O, d * 1.46, .14, .10, 2.05, .055)
    for R, q, y in ((1.24, .075, .17), (1.46, .055, .14)): O.tubo("talla", [[math.cos(t) * R, 2.05 + math.sin(t) * R, y] for t in np.linspace(0, PI, 49)], q, 14, 0, tinte=PAB, dens=1.2)
    for d in (-1, 1): O.caja("talla", 1.95, .16, .20, d * 2.62, .08, .08, canto=.02, bulto=.004, tinte=PAB); O.caja("talla", 1.95, .09, .16, d * 2.62, 2.10, .06, canto=.02, bulto=.004, tinte=PAB)
    for d in (-1, 1):      # paños colgados con el árbol bordado, y un aplique a cada lado
        a, b = np.meshgrid(np.linspace(-1, 1, 230), np.linspace(0, 1, 560)); w = .40; pu = np.where(b < .12, 1, 1); V = np.stack([d * 2.72 + a * w, 1.02 + b * 2.35 - .13 * (1 - np.abs(a)) * (b < .001) - .16 * np.clip(1 - b / .10, 0, 1) * (1 - np.abs(a)), .205 + .030 * np.sin(a * 7.5 + .6 * np.sin(b * 4)) * (1.1 - .5 * b) + .008 * fbm(np.stack([a, b * 3, a * 0], -1), 2, 4)], -1); ab = np.abs(a); q = (b - .30) / .5; oro = ((ab < .035 + .05 * np.clip(.12 - q, 0, 1)) & (q > 0) & (q < .75)) | ((np.abs(np.hypot(a * .9, (q - .72) * 1.5) - .36) < .025) & (q > .45)) | ((np.abs(ab - (q - .35) * .9) < .025) & (q > .35) & (q < .92)) | ((np.abs(ab - (q - .5) * .8) < .02) & (q > .5) & (q < 1.0)) | (np.abs(ab - .90) < .035) | (np.abs(b - .06) < .010) | (np.abs(b - .955) < .010); T = np.where(oro[..., None], A_([1.5, 1.08, .42]), A_([.34, .30, .16])) * (1 + .22 * fbm(np.stack([a * 2, b * 4, a * 0], -1), 1.4, 7))[..., None]; O.parche("lana", V, np.stack([a * w, b * 2.35], -1), fuera=(0, 0, 1), tinte=T, dens=1.4, doble=True); O.tubo("roble", [[d * 2.72 - .48, 3.39, .10], [d * 2.72 + .48, 3.39, .10]], .020, 10, 0, tinte=OSC); [O.bola("metal", .032, d * 2.72 + s_ * .49, 3.39, .10, n=12, tinte=LAT) for s_ in (-1, 1)]
        x = d * 1.88; O.tubo("metal", [[x, 1.72, .04], [x, 1.66, .13], [x, 1.72, .21], [x, 1.80, .21]], [.013, .012, .010, .010], 8, tinte=LAT); O.torno("metal", [[.006, 1.78], [.050, 1.80], [.055, 1.812], [.018, 1.806], [.018, 1.83]], x, 0, .21, 16, liso=2, tinte=LAT); O.vela(x, 1.812, .21, .14, .017, plato=False)
    O.en()
    # ---- tarima, altar con Marika, cama, biombo, candelabros, bancas
    O.caja("losa", 2 * X, .14, 2.1, 0, .07, Zn + 1.05, canto=.018, paso=.12, bulto=.006, tinte=PAL); O.caja("losa", 2 * X - .5, .12, 1.6, 0, .19, Zn + .80, canto=.018, paso=.12, bulto=.006, tinte=PAL)
    z = Zn + .85; O.caja("talla", 1.38, .62, .54, 0, .56, z, canto=.02, bulto=.004, tinte=PAB); [O.caja("talla", .09, .62, .10, l * .715, .56, z + .285, canto=.016, bulto=.003, tinte=PAB) for l in (-1, 1)]; [O.caja("talla", 1.40, .07, .09, 0, yy, z + .285, canto=.014, bulto=.003, tinte=PAB) for yy in (.29, .83)]; O.caja("talla", 1.66, .08, .74, 0, .91, z, canto=.022, bulto=.005, tinte=PAB); d = Dibujo(1.4, .5, 400); [d.ojiva(.14 + i * .28, .04, .22, .42, -.022) for i in range(5)]; [d.flor(.14 + i * .28, .26, .06, .012, 6) for i in range(5)]; relieve(O, "talla", (-.70, .31, z + .312), (1, 0, 0), (0, 0, 1), d, .009, .003, PAB)
    O.torno("talla", [[.20, .95], [.21, 1.0], [.16, 1.05], [.17, 1.10], [.15, 1.45], [.10, 1.78], [.085, 1.90], [.12, 2.05], [.13, 2.18], [.06, 2.30], [.04, 2.34]], 0, 0, z, 44, liso=6, gajos=(18, .10), bulto=.006, tinte=(1.15, 1.1, .98), dens=1.3); O.bola("talla", .07, 0, 2.42, z + .01, (.85, 1.15, .95), 20, tinte=(1.15, 1.1, .98)); O.tubo("talla", [[0, 2.47, z - .04], [-.02, 2.36, z - .09], [.02, 2.10, z - .12], [0, 1.80, z - .11]], [.05, .06, .05, .02], 10, tinte=(1.1, 1.05, .92))
    for l in (-1, 1): O.tubo("talla", [[l * .08, 2.22, z], [l * .20, 2.27, z + .01], [l * .38, 2.40, z + .02], [l * .54, 2.56, z + .02], [l * .60, 2.60, z + .02]], [.042, .040, .032, .024, .010], 10, tinte=(1.15, 1.1, .98), dens=1.3)
    bx, bz = 1.75, -.9; cama(O, bx, bz, 2.9, 1.7, cuerpo=True)
    for i in range(0): biombo(O, bx + 1.68 + (.05 if i % 2 else -.05), bz - 1.0 + i * .57, -PI / 2 + (.40 if i % 2 else -.40))
    for i, (x, z, h) in enumerate(((bx - 1.80, bz - 1.25, 1.95), (bx + 1.2, bz + 1.40, 1.95), (-2.6, -3.0, 1.9), (-2.6, 2.4, 1.9), (2.75, 4.35, 1.8))): candelabro(O, x, z, h, True, .016, ((.44, 8, -.42), (.28, 6, -.06), (0, 1, .16)), ang=i * .5)
    for z in (.7, 1.75, 2.8, 3.85):
        for l in ((-1,) if z < 1 else (-1, 1)):
            if not (l > 0 and z > 3.5): banca(O, l * 2.15, z)
    [O.vela((1 if i % 2 else -1) * (.95 + r.random() * .6), .25, Zn + .9 + r.random() * .6, r.uniform(.08, .2), .02) for i in range(10)]; O.pila(-2.4, 2.75, 3, .475, .24); O.abierto(2.0, .475, 1.70, .3); O.jarro(-3.15, 4.75, .8, tinte=(.9, .85, .75)); O.jarro(-2.72, 5.0, .5, tinte=(1.1, .95, .8), asas=True); O.jarro(3.2, 4.95, .7, tinte=(.8, .8, .75))
    hojarasca(O, -X + .3, X - .3, -1.6, Zs - .1, 620, lambda x, z: np.exp(-(Zs - z) / 3.4) * (.45 + .55 * min(1, abs(x) / 1.6))); hojarasca(O, -X + .15, -X + .9, -3, Zs - .3, 130); hojarasca(O, X - .9, X - .15, 1.2, Zs - .3, 90); hojarasca(O, -2.6, 2.6, Zs + .4, Zs + 4, 260)
    tiestos(O, -2.45, 4.55, .34, 13, (.95, .85, .72)); papeles(O, -1.05, 2.5, .45, 7); papeles(O, .55, -.35, .40, 6); O.abierto(-1.15, .004, 1.35, .5); O.libro(-1.0, .03, 1.05, .18, .25, .05, 2.2, 0, -PI / 2)
    suelo_suelto(O, -X + .2, X - .2, Zn + 2.4, Zs - .2, 420, [(-.7, 1.2, 3.1, 4.4)])
    for i in range(60): x = r.choice([-1, 1]) * r.uniform(2.9, 3.45); z = r.uniform(Zn + 2.3, Zs - .5); s_ = r.uniform(.03, .11); O.caja("sillar_claro", s_ * 1.4, s_, s_ * 1.1, x, s_ * .42, z, r.uniform(0, 3), r.uniform(-.4, .4), 0, canto=s_ * .22, paso=.04, bulto=s_ * .15, f=9, tinte=PAL)
    # ==================== AFUERA: patio de la capital
    a, b = np.meshgrid(np.linspace(-9, 9, 240), np.linspace(Zs - .5, 32, 330)); al = hl[((-(b / 2.4) * 2048).astype(int)) % 2048, ((a / 2.4 * 2048).astype(int)) % 2048]; bj = -np.clip((b - 7.2) / 1.2, 0, 1) * .5; bj = np.round(bj / .125) * .125; O.parche("losa", np.stack([a, al * 1.6 - .015 + bj, b], -1), np.stack([a, b], -1), None, np.broadcast_to([0., 1, 0], a.shape + (3,)), tinte=A_([1.15, 1.05, .86]) * (1 + .3 * fbm(np.stack([a, b, a * 0], -1), .35, 2)[..., None]), dens=.32)
    for d in (-1, 1):
        O.columna(d * 1.55, Zs + .95, 3.2, .15, tinte=(1.1, 1.02, .84), dens=.6); fachada(O, d * 6.4, 14.5, -d * PI / 2, 13, [(3.4, 5, 1.3, 2.6), (2.6, 7, .75, 1.7)], y=-.5); O.torno("talla", [[.34, -.5], [.36, -.4], [.22, -.3], [.16, .1], [.20, .3], [.46, .55], [.52, .66], [.44, .66], [.36, .58], [0, .56]], d * 2.7, 0, 10.2, 26, tinte=(1.1, 1.0, .82), dens=.5)
    fachada(O, -3.4, 29, PI, 10, [(3.0, 5, 1.2, 2.2), (2.2, 7, .7, 1.4)], y=-.5); fachada(O, 5.6, 27, PI, 7, [(3.4, 3, 1.3, 2.4), (2.6, 4, .8, 1.7)], y=-.5); fachada(O, 4.6, 33, PI, 4.2, [(5, 1, 1.4, 3), (3.4, 2, .8, 2), (3.2, 2, .8, 2)], y=-.5)
    for x, z, w, h in ((-17, 52, 6, 15), (-10.5, 60, 5, 13), (7.2, 46, 5, 18), (9.5, 55, 7, 25), (-15, 58, 8, 20), (15, 48, 7, 15)): fachada(O, x, z, PI, w, [(h / 5, max(2, int(w / 1.6)), .8, h / 5 * .62)] * 5, y=-1, dens=.05, lejos=True); O.torno("talla", [[w * .30, h - 1], [w * .32, h - .6], [w * .22, h + .4], [w * .05, h + 5], [0, h + 6.5]], x, 0, z + 1.6, 8, liso=0, tinte=(.85, .85, .80), dens=.08)
    H_ = []
    for x, z, h in ((-3.9, 12.6, 3.6), (3.7, 15.5, 4.0), (-3.6, 19.5, 4.4), (3.0, 21.5, 3.6)):
        O.tubo("roble", [[x, -.55, z], [x + .06, h * .25, z], [x - .08, h * .55, z + .08], [x + .05, h * .8, z]], [.17, .12, .10, .06], 12, tinte=(.8, .75, .7), dens=.4)
        for k in range(9): a_ = k * 2.4; q = [x + math.cos(a_) * h * .26, h * (.68 + .10 * (k % 4)), z + math.sin(a_) * h * .26]; O.tubo("roble", [[x, h * (.40 + .04 * k), z], [(x + q[0]) / 2, (h * (.45 + .04 * k) + q[1]) / 2 + .1, (z + q[2]) / 2], q], [.05, .035, .015], 7, tinte=(.8, .75, .7), dens=.3); H_.append([*q, h * .22])
    for i in range(90): x, z = r.uniform(-5.6, 5.6), r.uniform(8.6, 24); s_ = r.uniform(.05, .32) * (1 if abs(x) > 1.4 else .35); O.caja("sillar_claro", s_ * 1.4, s_, s_ * 1.1, x, -.5 + s_ * .4, z, r.uniform(0, 3), r.uniform(-.4, .4), r.uniform(-.3, .3), canto=s_ * .2, paso=.08, bulto=s_ * .12, f=5, tinte=(1.1, 1.0, .82), dens=.4)
    return dict(ao=[.24, .9], grupos=dict(sol=[dict(t="foco", p=[-1.2, 4.2, Zs + 9], n=[2.1, -3.9, -15.0], ang=.72, r=.05, e=16000, c="#ffcf8a")], velas="velas", cielo=[dict(t="area", p=[0, 13, 15], n=[0, -1, -.12], s=[16, 20], e=5200, c="#ffe0ac"), dict(t="sol", p=[0, 0, 0], n=[.80, -.62, .22], r=.02, e=11.0, c="#ffc474")],
                            frio=[dict(t="area", p=[0, H + 1.2, 0], n=[0, -1, 0], s=[4.5, 9], e=150, c="#a9b592")]), vela_e=1.6, indirecto=["sol"], hojas=H_)


# ==================================================================================== SALÓN DE LA MESA REDONDA (octágono) y hoja del portón
def dolorosa(O, x, z, ry, y0=.68, k=1.0, tinte=(1.0, .95, .84)):
    """la estatua velada del salón: manto con pliegues, manos juntas sobre una rama"""
    O.en(x, y0, z, ry); a, b = np.meshgrid(np.linspace(0, 2 * PI, 90), np.linspace(0, 1, 90)); p = np.interp(b, [0, .05, .25, .5, .66, .74, .80, .84, .88, .94, .98, 1], [.27, .25, .21, .185, .20, .215, .165, .085, .10, .105, .07, .0]) * k; pl = (np.sin(a * 11 + 2.2 * np.sin(b * 5) + 3 * fbm(np.stack([np.cos(a), b * 2, np.sin(a)], -1), 1.4, 5)) * .5 + .5) * np.clip((.82 - b) / .3, 0, 1) * .040 * k; R = p - pl; V = np.stack([R * np.cos(a) * (1 + .12 * (b > .5) * (b < .82)), b * 1.72 * k, R * np.sin(a) * .82 + .03 * k * np.exp(-((b - .91) / .05) ** 2)], -1); O.parche("talla", V, np.stack([a * .2, b * 1.7], -1), fuera=("p", (0, .8, 0)), tinte=tinte, dens=1.2)
    for l in (-1, 1): O.tubo("talla", [[l * .20 * k, 1.36 * k, .0], [l * .235 * k, 1.16 * k, .07 * k], [l * .15 * k, 1.06 * k, .185 * k], [l * .02 * k, 1.08 * k, .215 * k]], [.062 * k, .070 * k, .055 * k, .026 * k], 12, tinte=tinte, dens=1.2)
    O.tubo("talla", [[0, .45 * k, .22 * k], [.02, .8 * k, .235 * k], [-.01, 1.12 * k, .24 * k], [.05, 1.30 * k, .22 * k]], [.022, .018, .015, .006], 8, tinte=tinte); [O.tubo("talla", [[.0, (.6 + i * .13) * k, .235 * k], [s_ * .07, (.68 + i * .13) * k, .25 * k], [s_ * .09, (.78 + i * .13) * k, .25 * k]], [.012, .009, .003], 6, tinte=tinte) for i, s_ in enumerate((1, -1, 1, -1))]
    O.bola("talla", .062 * k, 0, 1.545 * k, .045 * k, (.82, 1.15, .75), 18, tinte=A_(tinte) * 1.06); O.en()


def espada(O, x, y, z, dx, dz, inc, l, w, tinte, gema=0):
    """arma clavada en la mesa: hoja con nervio, guarda, puño y pomo (el origen es la punta)"""
    m0, t0 = s_ = O.M, O.T; c, s1 = math.cos(inc), math.sin(inc); up = A_([dx * s1, c, dz * s1]); u = np.cross(up, [dx * .3 + .2, 0, dz + .4]); u /= np.linalg.norm(u); v = np.cross(up, u); O.M, O.T = np.stack([u, up, v], 1), A_([x, y, z], float); O.M = O.M if np.linalg.det(O.M) > 0 else np.stack([-u, up, v], 1)
    b, a = np.meshgrid(np.linspace(-1, 1, 9), np.linspace(0, 1, 26), indexing="ij"); W = w * (1 - .25 * a) * np.clip((1 - 0 * a), 0, 1); G = np.stack([b * W, a * l * .78, .010 * (1 - np.abs(b)) + .002 * np.sin(a * 40) * 0], -1)
    for sg in (1, -1): O.parche("metal", (G * [1, 1, sg]).transpose(1, 0, 2), np.stack([b * W, a * l], -1).transpose(1, 0, 2), fuera=(0, 0, sg), tinte=tinte, dens=1.3)
    q = l * .78; O.tubo("metal", [[-w * 3.2, q + .03, 0], [-w * 1.4, q + .005, 0], [0, q, 0], [w * 1.4, q + .005, 0], [w * 3.2, q + .03, 0]], [.018, .015, .022, .015, .018], 10, tinte=LAT, dens=1.3); O.torno("cuero", [[.016, q], [.018, q + .02], [.014, q + l * .09], [.017, q + l * .17]], 0, 0, 0, 12, gajos=(6, .1), tinte=(.6, .4, .3), dens=1.3); O.torno("metal", [[0, q + l * .165], [.022, q + l * .17], [.034, q + l * .19], [.022, q + l * .21], [0, q + l * .22]], 0, 0, 0, 14, tinte=LAT, dens=1.3); O.M, O.T = m0, t0


def silla(O, x, z, ry):
    """sillón de tijera con respaldo tallado"""
    O.en(x, 0, z, ry); O.caja("roble", .62, .06, .54, 0, .50, 0, canto=.014, bulto=.004, tinte=OSC)
    for i, q in enumerate(almohada(.54, .48, .10, 26, .012, 5)): O.parche("cuero", q + [0, .565, 0], np.stack([q[..., 0], q[..., 2]], -1), fuera=(0, 1 - 2 * i, 0), tinte=(.62, .30, .24))
    for d in (-.23, .23):
        for l in (-1, 1): O.tubo("roble", [[l * .31, .03, d], [l * .27, .08, d], [l * .10, .20, d], [-l * .08, .33, d], [-l * .27, .47, d]], [.042, .034, .036, .036, .034], 10, tinte=OSC); O.bola("roble", .040, l * .33, .035, d, (1.2, .85, 1), 12, tinte=OSC)
        O.bola("roble", .046, 0, .27, d, (1, 1, .9), 14, gajos=(8, .2), tinte=MED)
    d = Dibujo(.60, .86, 420); d.ojiva(.30, .06, .48, .72, -.012); d.ojiva(.30, .10, .40, .62, .006, .012); d.flor(.30, .44, .10, .014, 8); [d.flor(.30 + i * .15, .44 + j * .22, .035, .010, 5) for i in (-1, 1) for j in (-1, 1)]; m0, t0 = O.M, O.T; O.T = t0 + m0 @ A_([0, .55, -.25]); O.M = m0 @ giro(0, -.08); [relieve(O, "roble", (-.30, 0, l * .025), (1, 0, 0), (0, 0, l), d, .010, .003, OSC, contorno=lambda a, b: b > .72 + .13 * np.exp(-((a - .3) / .12) ** 2), dens=1.2) for l in (-1, 1)]; a = np.linspace(0, .6, 25); O.tubo("roble", np.stack([a - .3, .72 + .13 * np.exp(-((a - .3) / .12) ** 2), a * 0], 1), .030, 9, 0, tinte=MED)
    for l in (-1, 1): O.caja("roble", .055, .76, .07, l * .30, .36, 0, canto=.012, tinte=OSC); O.torno("roble", [[.03, .74], [.042, .76], [.02, .80], [.036, .84], [.012, .90], [0, .92]], l * .30, 0, 0, 12, tinte=OSC)
    O.M, O.T = m0, t0
    for l in (-1, 1): O.tubo("roble", [[l * .30, .84, -.24], [l * .31, .82, -.05], [l * .31, .79, .15], [l * .31, .74, .27], [l * .31, .70, .25]], [.028, .030, .034, .036, .020], 10, tinte=MED); O.torno("roble", [[.018, .52], [.028, .56], [.018, .62], [.026, .70], [.020, .78]], l * .30, 0, .20, 12, tinte=OSC)
    O.en()


def salon(O):
    A, H = 5.4, 4.9; L = 2 * A * math.tan(PI / 8); r = O.r; from malla import _alto; D = A / math.cos(PI / 8)
    a, b = np.meshgrid(np.linspace(-5.9, 5.9, 400), np.linspace(-5.9, 5.9, 400)); hl = _alto("losa"); al = hl[((-(b / 2.4) * 2048).astype(int)) % 2048, ((a / 2.4 * 2048).astype(int)) % 2048]; ca, cb = (a[1:, 1:] + a[:-1, :-1]) / 2, (b[1:, 1:] + b[:-1, :-1]) / 2; fu = np.max([ca * math.cos(k * PI / 4) + cb * math.sin(k * PI / 4) for k in range(8)], 0); R = np.hypot(a, b); O.parche("losa", np.stack([a, al - .008, b], -1), np.stack([a, b], -1), np.stack([a, b], -1), np.broadcast_to([0., 1, 0], a.shape + (3,)), tinte=A_([.92, .86, .78]) * (1 + .18 * fbm(np.stack([a, b, a * 0], -1), .7, 2)[..., None]) * (1 - .35 * np.clip((R - 4.4) / 1.2, 0, 1))[..., None], hueco=(fu > A + .15) & ~((np.abs(cb) < 1.0) & (ca < 5.85) & (ca > -5.68)), dens=1.0)
    for k in range(8):
        an = k * PI / 4; ry = math.atan2(-math.cos(an), -math.sin(an)); O.en(math.cos(an) * A, 0, math.sin(an) * A, ry); hw = L / 2
        ar = {0: [(hw, 0, 1.5, 2.5)], 4: [(hw, 0, 1.9, 3.0)]}.get(k, []); ni = [] if ar else [(hw, .62 + j * .60, 1.24, .46) for j in range(4)]
        O.muro("sillar", (-hw - .05, 0, 0), (1, 0, 0), L + .1, H, (0, 0, 1), [(c + .05, y, w, h) for c, y, w, h in ar], paso=.032, uv0=(k * .7, k * .3), dens=.95) if ar else None
        if ar: O.dovelas("talla", (-hw, 0, 0), (1, 0, 0), (0, 0, 1), ar[0], .26, .55, 15, sale=.05, doble=True, tinte=(.95, .86, .74)); [O.columna(l * (ar[0][2] / 2 + .30), .16, ar[0][3] - ar[0][2] / 2 + .05, .10) for l in (-1, 1)]
        else:      # columbario: cuatro nichos rebajados con velas y calaveras
            def medio(a, b, e=0): return np.any([(np.abs(a - hw) < .62 + e) & (b > y - e) & (b < y + .14) | (((a - hw) / (.62 + e)) ** 2 + ((b - y - .14) / (.30 + e)) ** 2 < 1) & (b >= y + .14) for _, y, _, _ in ni], 0)
            nx, ny = int(L / .032), int(H / .032); a, b = np.meshgrid(np.linspace(-.05, L + .05, nx), np.linspace(0, H, ny)); hs = _alto("sillar"); q = hs[((-(b + .2 * k) / 2.4 * 2048).astype(int)) % 2048, (((a + .7 * k) / 2.4 * 2048).astype(int)) % 2048]; sm = np.clip(np.exp(-b / .5), 0, 1)[..., None]; O.parche("sillar", np.stack([a - hw, b, q], -1), np.stack([a + .7 * k, b + .2 * k], -1), np.stack([a, b], -1), np.broadcast_to([0., 0, 1], a.shape + (3,)), tinte=(1 + .16 * fbm(np.stack([a, b, a * 0 + k], -1), .9, 3)[..., None]) * (1 - .35 * sm), hueco=medio((a[1:, 1:] + a[:-1, :-1]) / 2, (b[1:, 1:] + b[:-1, :-1]) / 2), dens=.95)
            for _, y, _, _ in ni:
                t = np.linspace(0, PI, 40); con = np.concatenate([[[-.62, 0], [-.62, .14]], np.stack([-.62 * np.cos(t), .14 + .30 * np.sin(t)], 1), [[.62, .14], [.62, 0]]]); O.tubo("talla", [[u, y + v, .02] for u, v in con], .045, 9, 0, tinte=(.95, .87, .76)); O.caja("talla", 1.42, .075, .20, 0, y - .03, .03, canto=.016, bulto=.005, tinte=(.95, .87, .76)); z_ = np.array([.03, -.12, -.27, -.42]); O.parche("sillar", np.stack([np.broadcast_to(con[:, 0], (4, len(con))), np.broadcast_to(con[:, 1] + y, (4, len(con))), np.broadcast_to(z_[:, None], (4, len(con)))], -1), np.stack([np.broadcast_to(np.arange(len(con)) * .05, (4, len(con))), np.broadcast_to(z_[:, None], (4, len(con)))], -1), fuera=("p", (0, y + .2, -.2)) if False else None, N=np.stack([np.broadcast_to(-con[:, 0], (4, len(con))), np.broadcast_to(.2 - con[:, 1], (4, len(con))), np.zeros((4, len(con)))], -1) / .5, tinte=(.55, .5, .46)); O.caja("sillar", 1.24, .02, .44, 0, y - .004, -.20, canto=.004, tinte=(.6, .55, .5)); O.caja("sillar", 1.3, .5, .02, 0, y + .22, -.43, canto=.002, tinte=(.4, .36, .33))
                for i in range(5):
                    u = -.46 + i * .23 + r.uniform(-.05, .05); q = r.random()
                    if q < .55: O.vela(u, y + .006, -.10 - r.uniform(0, .15), r.uniform(.05, .13), r.uniform(.013, .019))
                    elif q < .85: O.bola("papel", .052, u, y + .055, -.14, (.85, .95, 1.1), 14, bulto=.006, f=22, tinte=(.82, .72, .55)); O.caja("papel", .055, .03, .05, u, y + .02, -.10, canto=.010, tinte=(.75, .66, .5)); [O.bola("carbon", .012, u + e * .019, y + .058, -.090, n=8) for e in (-1, 1)]
                    else: O.libro(u, y + .02, -.18, .15, .22, .045, r.uniform(-.4, .4), 0, -PI / 2)
            for l in (-1, 1): O.torno("talla", [[.11, 0], [.12, .06], [.08, .14], [.10, .20], [.065, .27], [.065, 2.95], [.09, 2.98], [.07, 3.03], [.10, 3.12], [.14, 3.20]], l * .86, 0, .06, 16, liso=3, tinte=(.95, .87, .76))
            [O.vela(r.uniform(-.95, .95), .24, .10 + r.uniform(-.03, .05), r.uniform(.05, .17), r.uniform(.013, .02)) for _ in range(9)]; [O.vela(r.uniform(-1.0, 1.0), .0, .30 + r.uniform(0, .25), r.uniform(.04, .14), r.uniform(.014, .022)) for _ in range(6)]
        for l in (-1, 1):
            w = (hw - 1.15) if ar else 0
            if ar: O.caja("talla", w, .24, .22, l * (hw - w / 2), .12, .08, canto=.02, bulto=.005, tinte=(.95, .87, .76))
        if not ar: O.caja("talla", L, .24, .24, 0, .12, .09, canto=.02, bulto=.005, tinte=(.95, .87, .76))
        O.caja("talla", L, .13, .18, 0, 3.29, .06, canto=.02, paso=.2, bulto=.005, tinte=(.95, .87, .76))
        # galería de roble: arquillos, balaustres y crestería con velas
        O.caja("roble", L - .30, .09, .70, 0, 3.43, .42, canto=.016, paso=.2, bulto=.004, tinte=OSC); w = L - .62; d = Dibujo(w, .46, 300); n = 13; pw = w / n; [d.ojiva((i + .5) * pw, -.02, pw - .06, .40, -.030) for i in range(n)]; [d.ojiva((i + .5) * pw, -.02, pw - .03, .43, .008, .012) for i in range(n)]; [relieve(O, "roble", (-w / 2, 2.98, .80 + e * .02), (1, 0, 0), (0, 0, e), d, .013, .003, (1.0, .66, .50), contorno=lambda a, b, pw=pw: ((np.abs((a % pw) - pw / 2) < pw / 2 - .035) & (b < .22)) | ((((a % pw) - pw / 2) / (pw / 2 - .035)) ** 2 + ((b - .22) / .13) ** 2 < 1) & (b >= .22)) for e in (1, -1)]
        O.caja("roble", w, .06, .10, 0, 3.51, .80, canto=.014, paso=.2, tinte=MED); O.caja("roble", w, .07, .11, 0, 4.0, .80, canto=.018, paso=.2, tinte=MED); [O.torno("roble", [[.030, 3.54], [.020, 3.58], [.032, 3.66], [.018, 3.74], [.028, 3.84], [.030, 3.96]], (i / 17 - .5) * (w - .08), 0, .80, 10, liso=3, tinte=(1.0, .66, .50)) for i in range(18)]
        for i in range(9):
            u = (i / 8 - .5) * (w - .15); hh = .16 + .10 * (i % 2); O.torno("roble", [[.03, 4.03], [.016, 4.07], [.030, 4.07 + hh * .5], [.012, 4.07 + hh * .7], [.034, 4.07 + hh * .85], [.010, 4.07 + hh * 1.15], [0, 4.07 + hh * 1.3]], u, 0, .80, 10, tinte=(1.0, .62, .45))
            if i < 8: u2 = u + (w - .15) / 16; O.tubo("roble", [[u, 4.05, .80], [u + (w - .15) / 32, 4.13, .80], [u2, 4.20, .80], [u2 + (w - .15) / 32, 4.13, .80], [u + (w - .15) / 8, 4.05, .80]], .014, 7, tinte=(1.0, .62, .45)); O.tubo("metal", [[u2, 4.18, .80], [u2, 4.30, .80]], .007, 6, 0, tinte=HIE); O.torno("metal", [[.006, 4.28], [.036, 4.30], [.040, 4.31], [.016, 4.306]], u2, 0, .80, 12, liso=2, tinte=HIE); O.vela(u2, 4.306, .80, r.uniform(.06, .12), .013, plato=False)
        O.en(); an2 = an + PI / 8; cx, cz = math.cos(an2), math.sin(an2); ry = math.atan2(-cx, -cz)      # esquina: haz de columnas, ménsula y dolorosa en su pedestal
        [O.columna(cx * (D - .16) - cz * e, cz * (D - .16) + cx * e, 3.42, .13) for e in (-.17, .17)]; O.en(cx * (D - .80), 0, cz * (D - .80), ry); O.caja("talla", .70, .10, .70, 0, .05, 0, canto=.02, bulto=.005, tinte=(.95, .87, .76)); O.caja("talla", .60, .46, .60, 0, .32, 0, canto=.016, bulto=.006, tinte=(.95, .87, .76)); O.caja("talla", .74, .09, .74, 0, .60, 0, canto=.024, bulto=.005, tinte=(.95, .87, .76)); d = Dibujo(.5, .36, 360); d.caja(.03, .03, .44, .30, -.012); d.flor(.25, .18, .11, .014, 8); relieve(O, "talla", (-.25, .14, .302), (1, 0, 0), (0, 0, 1), d, .010, .003, (.95, .87, .76))
        [O.vela(r.uniform(-.30, .30), .645, r.uniform(.22, .32), r.uniform(.05, .12), .015) for _ in range(4)]; [O.vela(r.uniform(-.55, .55), 0, .52 + r.uniform(0, .3), r.uniform(.05, .18), r.uniform(.014, .022)) for _ in range(6)]; O.en(); dolorosa(O, cx * (D - .82), cz * (D - .82), ry, .645, 1.08)
        O.en(cx * (D - .70), 3.42, cz * (D - .70), ry); O.torno("talla", [[0, -.80], [.035, -.78], [.06, -.68], [.045, -.62], [.10, -.52], [.11, -.40], [.19, -.24], [.26, -.12], [.30, -.05], [.30, 0], [0, 0]], 0, 0, 0, 24, gajos=(8, .10), tinte=(.95, .87, .76)); O.en()
        R1 = D + .2; an0 = an - PI / 8; p0, p1, p2, p3 = (A_([math.cos(q) * R_, Y, math.sin(q) * R_]) for q, R_, Y in ((an0, R1, H), (an2, R1, H), (an2, .5, 6.1), (an0, .5, 6.1)))
        for i in range(9): f0, f1 = i / 9 + .002, (i + 1) / 9 - .002; q = np.stack([p0 + (p1 - p0) * f0, p0 + (p1 - p0) * f1, p3 + (p2 - p3) * f1, p3 + (p2 - p3) * f0]).reshape(2, 2, 3); q = np.stack([np.stack([q[0, 0], q[0, 1]]), np.stack([q[1, 1], q[1, 0]])]); O.parche("roble", q, np.stack([[[0, 0], [.3, 0]], [[0, 5], [.3, 5]]]).astype(float) + r.uniform(0, 3, 2), fuera=(0, -1, 0), tinte=A_(OSC) * r.uniform(.8, 1.3), dens=.45)
        O.tubo("roble", [p1 - [0, .10, 0], (p1 + p2) / 2 - [0, .10, 0], p2 - [0, .10, 0]], .13, 8, 4, tinte=OSC, dens=.5); O.tubo("roble", [[cx * (D - .30), 3.5, cz * (D - .30)], [cx * (D - .75), 4.35, cz * (D - .75)], [cx * (D - 1.7), 5.05, cz * (D - 1.7)], [cx * (D - 2.7), 5.45, cz * (D - 2.7)]], .10, 8, 6, tinte=OSC, dens=.6)
        for f in (.33, .62): O.tubo("roble", [p0 + (p3 - p0) * f - [0, .08, 0], p1 + (p2 - p1) * f - [0, .08, 0]], .085, 8, 0, tinte=OSC, dens=.5)
    # ---- mesa: tablero del juego, canto de cadena, patas de piedra; armas clavadas; sillones
    a, b = np.meshgrid(np.linspace(0, 2 * PI, 97), np.linspace(.0, 1.95, 30)); O.parche("mesa", np.stack([b * np.cos(a), .748 + 0 * a, b * np.sin(a)], -1), np.stack([.5 + b / 1.95 * .497 * np.cos(a), .5 - b / 1.95 * .497 * np.sin(a)], -1), np.stack([b * np.cos(a), b * np.sin(a)], -1), np.broadcast_to([0., 1, 0], a.shape + (3,)), dens=1.6)
    O.torno("roble", [[1.0, .60], [1.0, .56], [1.0, .56], [1.90, .56], [1.90, .56], [1.95, .58], [1.97, .62], [1.97, .70], [1.955, .735], [1.93, .749], [1.90, .751]], 0, 0, 0, 96, liso=3, bulto=.003, tinte=MED, dens=1.3); [O.bola("metal", .017, 1.972 * math.cos(i * 2 * PI / 120), .66, 1.972 * math.sin(i * 2 * PI / 120), (1, .75, 1), 8, tinte=LAT) for i in range(120)]
    for i in range(9): q = i / 9 * 2 * PI + .2; O.caja("talla", .22, .57, .46, math.cos(q) * 1.58, .285, math.sin(q) * 1.58, -q, canto=.024, bulto=.008, tinte=(.72, .66, .6)); O.caja("talla", .30, .09, .54, math.cos(q) * 1.58, .045, math.sin(q) * 1.58, -q, canto=.02, bulto=.006, tinte=(.72, .66, .6))
    O.torno("talla", [[1.12, 0], [1.10, .08], [1.02, .12], [1.0, .50], [1.08, .56]], 0, 0, 0, 60, liso=2, bulto=.008, tinte=(.7, .64, .58))
    for q, d_ in ((.62, 2.75), (1.6, 2.65), (2.5, 2.8), (3.75, 2.7), (4.7, 2.75), (5.6, 2.9)): O.sillas = getattr(O, "sillas", []) + [(q, d_)]
    suelo_suelto(O, -4, 4, -4, 4, 150)
    for i in range(26): q = r.uniform(0, 6.28); d_ = r.uniform(2.4, 4.3); O.hoja(math.cos(q) * d_, .010, math.sin(q) * d_, r.uniform(0, 6), .17, .24, .02)
    return dict(grupos=dict(gracia=[dict(t="punto", p=[0, 2.0, 0], r=.22, e=330, c="#ffc566"), dict(t="punto", p=[0, 1.15, 0], r=.14, e=60, c="#ffd98a")], velas="velas", frio=[dict(t="area", p=[0, 5.3, 0], n=[0, -1, 0], s=[6, 6], e=130, c="#6f8db8")]), vela_e=.62)


def armas(O):
    """las armas clavadas en el centro de la mesa (aparte: hay tomas sin ellas) y los sillones van por su cuenta"""
    r = O.r
    for i in range(19): a = i * 2.39996; q = .10 + r.random() * .46; espada(O, math.cos(a) * q, .735, math.sin(a) * q, math.cos(a), math.sin(a), .10 + r.random() * .46, r.uniform(.95, 1.45), r.uniform(.020, .038), [(.50, .47, .42), (.55, .42, .24), (.34, .33, .33)][i % 3])
    return dict(grupos=dict(gracia=[dict(t="punto", p=[0, 2.0, 0], r=.22, e=330, c="#ffc566"), dict(t="punto", p=[0, 1.15, 0], r=.14, e=60, c="#ffd98a")], velas=[dict(t="punto", p=[4.2 * math.cos(k * PI / 4), 1.6, 4.2 * math.sin(k * PI / 4)], r=.4, e=22, c="#ffb468") for k in range(8)], frio=[dict(t="area", p=[0, 5.3, 0], n=[0, -1, 0], s=[6, 6], e=130, c="#6f8db8")]))


def sillon(O): silla(O, 0, 0, 0); return dict(grupos=dict(gracia=[dict(t="punto", p=[0, 2.0, 2.75], r=.22, e=330, c="#ffc566")], velas=[dict(t="punto", p=[x, 1.4, z], r=.4, e=20, c="#ffb468") for x, z in ((-1.8, -1.6), (1.8, -1.6), (3, 1))], frio=[dict(t="area", p=[0, 5.3, 2.7], n=[0, -1, 0], s=[6, 6], e=130, c="#6f8db8")]))


def porton(O):
    """una hoja del portón oeste (gozne en x = 0, se extiende hacia +x; la cara +z da al salón)"""
    w, h = .95, 3.0; cr = lambda a: h - w + np.sqrt(np.clip(w * w - (w - a) ** 2, 0, None)); d = Dibujo(w, h, 380); [d.caja(w * i / 5 - .004, 0, .008, h, -.008) for i in range(1, 5)]; [(d.disco(w * .52, y, .26, .012, .02), d.flor(w * .52, y, .20, .014, 8)) for y in (.75, 1.75)]
    for l in (1, -1): relieve(O, "roble", (0, .01, l * .035), (1, 0, 0), (0, 0, l), d, .010, .003, OSC, contorno=lambda a, b: b > cr(a), dens=1.2)
    a = np.linspace(0, w, 30); O.tubo("roble", np.stack([a, .01 + cr(a), a * 0], 1), .038, 10, 0, tinte=OSC); [O.caja("roble", .045, y1, .08, x, y1 / 2, 0, canto=.012, tinte=OSC) for x, y1 in ((.0, h - w), (w - .02, h - .02))]
    for y in (.30, 1.25, 2.15):
        for l in (1, -1): O.caja("metal", w * .90, .085, .014, w * .46, y, l * .044, canto=.005, tinte=HIE); [O.bola("metal", .018, .06 + i * .11, y + e * .022, l * .054, n=8, tinte=HIE) for i in range(8) for e in (-1, 1)]
    for l in (1, -1): O.tubo("metal", [[w - .13 + .085 * math.sin(q), 1.30 + .085 * math.cos(q) - .08, l * .075] for q in np.linspace(0, 2 * PI, 31)], .012, 9, 0, tinte=LAT)
    return dict(grupos=dict(gracia=[dict(t="punto", p=[.95, 2.0, 5.4], r=.22, e=330, c="#ffc566")], velas=[dict(t="punto", p=[x, 1.5, z], r=.3, e=14, c="#ffb468") for x, z in ((-.9, 1.4), (2.8, 1.4), (.9, -2.4))], frio=[dict(t="area", p=[.9, 2.2, -2.5], n=[0, -.1, 1], s=[3, 3], e=60, c="#8fb0e0")]))


ESC = dict(alcoba=(alcoba, 7, 4096), cuarto_d=(cuarto_d, 11, 4096), iglesia=(iglesia, 23, 4096), salon=(salon, 5, 4096), armas=(armas, 9, 1024), sillon=(sillon, 9, 1024), porton=(porton, 9, 1024))
if __name__ == "__main__":
    n = sys.argv[1]; f, s, px = ESC[n]; px = int(sys.argv[2]) if len(sys.argv) > 2 else px; t = time.time(); O = Obra(s); L = f(O); car = os.path.join(KIT, n); O.guarda(car, px); L["velas"] = [[float(q) for q in v[:3]] for v in O.velas]; json.dump(L, open(os.path.join(car, "luces.json"), "w")); print(n, round(time.time() - t, 1), "s")
