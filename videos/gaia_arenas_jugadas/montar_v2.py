# -*- coding: utf-8 -*-
"""Montaje HORIZONTAL (V2) de «mejores jugadas de arena» de Gaia. Dibujo en `motor_v2.py`; aquí, el guion visual y el sonido.

  python montar_v2.py --tiempos            línea de tiempo + atlas/duraciones_v2.json
  python montar_v2.py --hoja t1 t2 …       cuadros sueltos → previews/v2/hoja.jpg
  python montar_v2.py --hoja-clave [k n]   un cuadro cada ~2,5 s y en cada pausa
  python montar_v2.py --tramo f0 f1 out    (interno) un pedazo del video, sin sonido
  python montar_v2.py [--n 4]              MASTER (dentro de turno.py)

Tiempos: s = segundo del clip · u = segundo dentro del bloque. Anclas:
  s (número) · ("P",k,off) pausa k · ("R",k,off) repetición k · ("V",i,off) frase i · ("W",i,"palabra",off) palabra · ("FIN",off)
"""
import json, os, re, subprocess, sys, unicodedata

import cv2
import numpy as np

from motor_v2 import *  # noqa: F401,F403
import motor_v2 as M

FPS, SR = 30, 48000
CLIPS = os.path.join(AQUI, "segmentos", "clips")
ATL = os.path.join(AQUI, "atlas", "render", "v2")
GAP, PRE, CONV = 0.35, 0.25, 0.7
PREV = any(a.startswith(("--hoja", "--tiempos")) for a in sys.argv) or bool(os.environ.get("FAB_PRUEBA"))

# marcos de los rivales en el cuadro 1920×1080 (medidos): fila completa y botón (trinket)
FILA = lambda n: (1300, 285 + 108 * (n - 1), 1592, 355 + 108 * (n - 1))
BOTON = lambda n: (1558, 321 + 108 * (n - 1))

# ------------------------------------------------ VIDA REAL (en miles) leída de los marcos, por segundo de clip
JW_R1 = [(7, 879), (8.2, 806), (9, 617), (10, 546), (11, 497), (12, 461), (13, 447), (14, 491), (15, 460), (16, 402), (17, 373), (18, 267),
         (18.4, 256), (18.6, 211), (18.8, 185), (19.0, 34), (19.2, 23), (19.4, 8), (19.55, 0)]
JW_R2 = [(6, 594), (7, 413), (7.75, 304), (8.6, 294), (8.8, 209), (9.2, 193), (9.6, 207), (9.8, 190), (10.0, 147), (10.2, 134), (10.4, 107),
         (10.6, 181), (10.8, 141), (11.0, 71), (11.15, 0)]
MAGA = [(6.4, 516), (7.1, 524), (7.7, 538), (8.4, 554), (9.0, 469), (9.7, 339), (10.3, 246), (11.0, 168), (11.5, 159), (11.88, 816),
        (12.2, 763), (12.9, 724), (13.6, 700)]
CHONN = [(4, 1099), (4.9, 1090), (5.8, 985), (6.7, 908), (7.6, 848), (8.2, 750), (8.5, 699), (9.2, 658), (9.6, 652), (9.8, 647), (10.0, 638),
         (10.2, 784), (10.4, 753), (10.6, 690), (10.8, 660), (11.0, 432), (11.2, 379), (11.4, 350), (11.6, 347), (11.8, 58), (11.97, 0)]
# compañeros y resultado de las 6 rondas de Ruinas de Lordaeron (analisis/rotaciones.md, archivo C)
RONDAS = [("viajero", "viajero", 0), ("destro", "furia", 1), ("viajero", "furia", 1), ("destro", "viajero", 0), ("viajero", "destro", 1), ("viajero", "furia", 0)]

B = [
    dict(id="v2_gancho", tipo="cortes",
         cortes=[("j5", 6.3, ("V", 0, 0), 640, 480), ("sueno", 1.6, ("W", 0, "durmieron", -.35), 900, 520), ("j3", 6.6, ("W", 0, "convirtieron", -.2), 900, 520),
                 ("j1", 10.9, ("V", 1, -.1), 960, 470)]),
    dict(id="v2_arena", tipo="toma", toma="T0"),
    dict(id="v2_reglas", clip="intro", a=6.6, titulo=("", "SOLO SHUFFLE", "3 CONTRA 3 · 6 RONDAS"), voz={},
         pausas=[(8.0, ("HASTA_V", 1, 0.0))],
         capas=[dict(k="lupa", de=("V", 0, .35), a=("V", 1, -.1), src=(1300, 285, 1592, 575), dst=(700, 455), ancho=800, color=ROJO, roles={1: "GUERRERO", 2: "MONJE", 3: "BRUJO"}),
                dict(k="flechas_lupa", de=("W", 0, "vida", -.3), a=("V", 1, -.1), a_pts=[(1395, 318), (1395, 426), (1395, 534)], color=ROJO, texto="VIDA DE CADA RIVAL"),
                dict(k="rondas", de=("V", 1, .1), a=("FIN", 0), res=False)]),
    dict(id="v2_j5", clip="j5", a=4.9, titulo=("#4", "TRES SEGUNDOS", "COLISEO DE MALDRAXXUS · RONDA 1"), voz={1: ("P", 0, .15), 2: ("P", 1, .15), 3: 9.5},
         pausas=[(7.0, ("HASTA_V", 1, .25)), (8.7, ("W", 2, "aprieta", -.25))], lento=[(8.7, 9.45, 0.45)],
         cam=[(5.6, ("P", 0, .2), 905, 470, 1.45)],
         capas=[dict(k="foco", de=("P", 0, .1), a=("W", 1, "trinket", -.15), en=(890, 500), r=230, color=ROJO, texto="YO: ATURDIDA", tcol=VERDE),
                dict(k="tarjeta", de=("W", 1, "trinket", -.1), a=("P", 0, "FIN"), ico="w_inv_jewelry_trinketpvp_01", tit="EL TRINKET", lin=["Te libera de un control.", "Si lo usas: 2 min sin él."], color=ORO, en=(960, 440), z=1.35),
                dict(k="lupa", de=("P", 1, .25), a=11.8, src=FILA(1), dst=(860, 610), ancho=1150, color=ROJO, roles={1: "GUERRERO"}),
                dict(k="nota_lupa", de=("W", 2, "vida", -.2), a=("P", 1, "FIN"), pto=(1450, 303), off=(-60, -190), color=ROJO, texto="VIDA LLENA"),
                dict(k="nota_lupa", de=("W", 2, "tres", -.2), a=("P", 1, "FIN"), pto=(1331, 320), off=(-190, 215), color=ORO, texto="3 s DE CONTROL"),
                dict(k="nota_lupa", de=9.0, a=11.8, pto=(1558, 320), off=(-90, 215), color=ROJO, texto="LO GASTÓ: 2 MINUTOS SIN BOTÓN")],
         remate=(12.0, "TRES SEGUNDOS, AMIGO", "🤡")),
    dict(id="v2_j3", clip="j3", a=7.2, titulo=("#3", "LA RANA GANA", "MISMA RONDA · 2 MIN 30 DESPUÉS"), voz={1: ("R", 0, CONV + .1), 2: 11.0, 3: 15.6},
         pausas=[(8.2, ("HASTA_V", 0, .35)), (13.9, 1.6)], repes=[(9.5, "R3")], lento=[(18.3, 19.8, 0.45)],
         cam=[(7.9, ("P", 0, "FIN"), 905, 540, 1.5)],
         capas=[dict(k="foco", de=("W", 0, "ranita", -.4), a=("P", 0, "FIN"), en=(905, 560), r=150, color=VERDE, texto="YO (RANA)", tcol=VERDE),
                dict(k="lupa", de=("P", 1, .05), a=("P", 1, "FIN"), src=FILA(3), dst=(900, 610), ancho=1150, color=ROJO, roles={3: "CHAMÁN"}),
                dict(k="nota_lupa", de=("P", 1, .35), a=("P", 1, "FIN"), pto=(1331, 536), off=(120, -210), color=ORO, texto="SU SANADOR: FUERA 5 SEGUNDOS"),
                dict(k="barra", de=15.2, a=21.0, nombre="GUERRERO RIVAL", ico="furia", color=ROJO, datos=JW_R1, tope=1175.58, boton=lambda s: (False, "GASTADO"))],
         remate=(19.75, "ADIÓS", "🐸")),
    dict(id="v2_error", clip="error", a=1.2, titulo=("", "MI ERROR (SÍ, YO)", "COLISEO DE MALDRAXXUS · RONDA 2"), tcolor=ROJO,
         voz={1: ("P", 0, .1), 2: ("R", 0, CONV + .1), 3: 8.02, 4: 8.78},
         pausas=[(7.95, ("HASTA_V", 1, .35)), (8.7, ("HASTA_V", 3, .2))], repes=[(8.0, "R2")], lento=[(8.0, 8.7, 0.35), (8.7, 11.4, 0.5)],
         cam=[(("P", 1, 0), ("P", 1, "FIN"), 930, 230, 1.7)],
         capas=[dict(k="barra", de=6.4, a=("R", 0, -.05), nombre="MI GUERRERO", ico="furia", color=VERDE, datos=JW_R2, tope=1175.58),
                dict(k="foco", de=("P", 0, .5), a=("P", 0, "FIN"), en=(400, 640), r=210, color=VERDE, texto="MI GUERRERO", tcol=VERDE),
                dict(k="anillo", de=("W", 3, "rojo", -.3), a=("P", 1, "FIN"), caja=(745, 18, 1120, 52), color=ROJO, texto="«NO PUEDES HACER ESO EN MOVIMIENTO»"),
                dict(k="barra", de=("P", 1, "FIN"), a=("FIN", 0), nombre="MI GUERRERO", ico="furia", color=VERDE, datos=JW_R2, tope=1175.58),
                dict(k="curas", de=8.72, a=("FIN", 0), hitos=[(8.75, 9.55, 1), (9.6, 10.45, 1), (10.5, 11.15, 0)])],
         remate=(11.35, "POR UN SUSPIRO", "😬", 800)),
    dict(id="v2_j2", clip="j2", a=5.6, titulo=("#2", "PENITENCIA DEFINITIVA", "COLISEO DE MALDRAXXUS · RONDA 3"), voz={1: ("P", 0, "FIN"), 2: ("P", 1, .1), 3: ("P", 1, "FIN")},
         pausas=[(8.0, ("HASTA_V", 0, .2)), (11.55, ("HASTA_V", 2, .05))], lento=[(8.0, 11.55, 0.62), (11.55, 12.3, 0.35)],
         cam=[(("P", 0, "FIN"), 10.6, 960, 420, 1.25)],
         capas=[dict(k="foco", de=("P", 0, .1), a=("P", 0, "FIN"), en=(900, 520), r=190, color=VERDE, texto="YO, VOLANDO", tcol=VERDE),
                dict(k="tarjeta", de=("W", 0, "metralleta", -1.9), a=("P", 0, "FIN"), ico="w_ultimate_penitence", tit="PENITENCIA DEFINITIVA", lin=["6 segundos volando", "y disparando luz sagrada."], color=ORO, en=(480, 250), z=1.1),
                dict(k="foco", de=("W", 1, "maga", -.3), a=8.9, en=(1035, 400), r=120, color=ROJO, texto="LA MAGA", tcol=ROJO, suave=True),
                dict(k="barra", de=("V", 1, .1), a=("FIN", 0), nombre="MAGA RIVAL", ico="mago_escarcha", color=ROJO, datos=MAGA, tope=1096.7),
                dict(k="foco", de=("P", 1, .15), a=("W", 2, "chamán", -.3), en=(1395, 905), r=105, color=ROJO, texto="LA MAGA: A UN GOLPE", tcol=ROJO, suave=True),
                dict(k="lupa", de=("W", 2, "chamán", -.2), a=12.9, src=FILA(2), dst=(860, 640), ancho=1100, color=ROJO, roles={2: "CHAMÁN"}),
                dict(k="nota_lupa", de=("W", 2, "controlado", -.3), a=("P", 1, "FIN"), pto=(1331, 428), off=(110, -170), color=ORO, texto="SU SANADOR: CONTROLADO"),
                dict(k="nota_lupa", de=11.75, a=12.9, pto=(1558, 428), off=(-90, 200), color=ORO, texto="APRIETA SU BOTÓN")],
         remate=(12.95, "ASÍ SÍ SE USA", "👏")),
    dict(id="v2_j1", clip="j1", a=3.7, titulo=("#1", "REMATE EN EL AIRE", "RUINAS DE LORDAERON · RONDA 5"), voz={1: ("R", 0, CONV + .1), 2: 10.45, 3: ("P", 1, .1), 4: ("P", 1, "FIN")},
         pausas=[(8.2, ("HASTA_V", 0, .3)), (14.0, ("HASTA_V", 3, .1))], repes=[(9.2, "R1")], lento=[(10.5, 12.15, 0.4)],
         cam=[(("P", 0, 0), ("P", 0, "FIN"), 1080, 420, 1.35)],
         capas=[dict(k="foco", de=("P", 0, .05), a=("P", 0, "FIN"), en=(1165, 395), r=95, color=ROJO, texto="EL OBJETIVO", tcol=ROJO),
                dict(k="barra", de=9.75, a=13.7, nombre="MONJE RIVAL", ico="viajero", color=ROJO, datos=CHONN, tope=1102.23, boton=lambda s: (True, "LISTO")),
                dict(k="lupa", de=("P", 1, .35), a=("P", 1, "FIN"), src=FILA(3), dst=(900, 600), ancho=1150, color=ROJO, roles={3: "MONJE"}, rx=1422),
                dict(k="nota_lupa", de=("W", 3, "botón", -.2), a=("P", 1, "FIN"), pto=(1558, 536), off=(-120, -240), color=ORO, texto="SU BOTÓN: SIN ESTRENAR")],
         remate=(("V", 4, .3), "RONDA GANADA EN 37 s", "🏆")),
    dict(id="v2_cierre", tipo="cierre", clip="j1", s=13.6),
]


# ---------------------------------------------------------------- voz y palabras
def decodificar(ruta, mono=False):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", ruta, "-f", "f32le", "-ac", "1" if mono else "2", "-ar", str(SR), "-"], capture_output=True, check=True)
    x = np.frombuffer(r.stdout, np.float32)
    return x.copy() if mono else x.reshape(-1, 2).copy()


sys.path.insert(0, AQUI)
import guion as G  # noqa: E402

try:
    PAL = json.load(open(os.path.join(AQUI, "voz", "palabras.json"), encoding="utf-8"))
except FileNotFoundError:
    PAL = {}
plano = lambda w: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", w.lower()))
VOZ = {}
for e in G.ESCENAS:
    VOZ[e["id"]] = []
    for i, txt in enumerate(e["frases"]):
        k = "%s_%d" % (e["id"], i)
        limpio = re.sub(r"\[[^\]]+\]\s*", "", txt).strip()
        p = os.path.join(AQUI, "voz", "final", k + ".wav")
        if os.path.exists(p) and (k in PAL or PREV):
            pal = None if k not in PAL else [(plano(w["w"]), w["s"]) for w in PAL[k]["words"]]
        elif PREV:
            p, pal = os.path.join(AQUI, "voz", "cands", k + "_s1.wav"), None
        else:
            raise SystemExit("falta la voz seleccionada de " + k)
        x = decodificar(p, mono=True)
        if pal is None:   # provisional: reparto por letras (solo hojas)
            ws = limpio.split()
            ac = np.cumsum([0] + [len(w) + 1 for w in ws])
            pal = [(plano(w), ac[j] / ac[-1] * len(x) / SR) for j, w in enumerate(ws)]
        VOZ[e["id"]].append(dict(k=k, x=x, d=len(x) / SR, txt=limpio, pal=pal))


def dur_toma(toma):
    p = os.path.join(ATL, toma + ".mp4")
    if not os.path.exists(p):
        return None
    c = cv2.VideoCapture(p)
    return c.get(cv2.CAP_PROP_FRAME_COUNT) / max(1, c.get(cv2.CAP_PROP_FPS))


def palabra(fr, w):
    for q, s in fr["pal"]:
        if q == plano(w):
            return s
    raise SystemExit("palabra «%s» no está en %s: %s" % (w, fr["k"], [q for q, _ in fr["pal"]]))


# ---------------------------------------------------------------- línea de tiempo
class Bloque:
    def __init__(self, b):
        self.b, self.fr, self.id = b, VOZ[b["id"]], b["id"]
        self.vu = [None] * len(self.fr)
        self.piezas, self.pu, self.ru = [], {}, {}
        t = b.get("tipo")
        if t:
            u = PRE
            for i, f in enumerate(self.fr):
                self.vu[i] = u
                u += f["d"] + GAP
            self.largo = u - GAP + (0.35 if t != "cierre" else 1.4)
            if t == "toma":
                self.largo = max(self.largo, 0) if not dur_toma(b["toma"]) else max(self.largo, min(dur_toma(b["toma"]), self.largo + .6))
        else:
            self._armar()

    def _armar(self):
        """Recorre el clip evento por evento y coloca cada frase en su ancla (nunca encima de la anterior)."""
        b = self.b
        evs = sorted([(s, 0, "r", (k, n)) for k, (s, n) in enumerate(b.get("repes", []))] + [(p[0], 1, "p", (k, p[1])) for k, p in enumerate(b.get("pausas", []))]
                     + [(l[0], 2, "l", l) for l in b.get("lento", [])], key=lambda e: (e[0], e[1]))
        if b["id"] == "v2_error" or b["id"] == "v2_j2" or b["id"] == "v2_j5":   # la pausa va antes que la cámara lenta del mismo segundo
            pass
        self.anc = dict(b.get("voz", {}))
        self.s, self.u, self.vel, self.velfin = b["a"], 0.0, 1.0, None
        self.libre = 0.0
        self.sig = 0
        self._voz_libre()
        for s, _, k, d in evs:
            self._corre(s)
            if k == "l":
                self.vel, self.velfin = d[2], d[1]
            elif k == "p":
                n, dur = d
                self.pu[n] = [self.u, None]
                self._voz_en(("P", n))
                if isinstance(dur, tuple):
                    if dur[0] == "HASTA_V":
                        fin = self.vu[dur[1]] + self.fr[dur[1]]["d"] + dur[2] if self.vu[dur[1]] is not None else None
                        if fin is None:   # hasta que EMPIECE la frase siguiente (reglas)
                            fin = self.libre + dur[2]
                    else:
                        fin = self.vu[dur[1]] + palabra(self.fr[dur[1]], dur[2]) + dur[3]
                    du = max(0.5, fin - self.u)
                else:
                    du = dur
                self.piezas.append((self.u, self.u + du, self.s, 0.0))
                self.u += du
                self.pu[n][1] = self.u
                self._voz_en(("P", n), fin=True)
            else:
                n, toma = d
                self.ru[n] = [self.u, None]
                self._voz_en(("R", n))
                vz = [i for i, a in self.anc.items() if isinstance(a, tuple) and a[0] == "R" and a[1] == n]
                nec = max([self.vu[i] + self.fr[i]["d"] for i in vz] + [self.u + 6]) - self.u + 0.35   # lo que dura la explicación
                self.nec = getattr(self, "nec", {})
                self.nec[toma] = round(nec - CONV, 2)
                d3 = dur_toma(toma) or (nec - CONV)
                du = max(2 * CONV + d3, nec + CONV)
                self.piezas.append((self.u, self.u + du, self.s, -1.0))
                self.u += du
                self.ru[n][1] = self.u
                self._voz_en(("R", n), fin=True)
        for i in range(len(self.fr)):   # lo que quede de voz después del último evento
            if self.vu[i] is None:
                a = self.anc.get(i)
                if isinstance(a, (int, float)):
                    self._corre(a)
                if self.vu[i] is not None:
                    continue
                self.vu[i] = max(self.u if isinstance(a, (int, float)) else 0, self.libre)
                self.libre = self.vu[i] + self.fr[i]["d"] + GAP
        fin = self.vu[-1] + self.fr[-1]["d"] + 0.6
        rem = self.b.get("remate")
        self._fin = fin
        if rem and isinstance(rem[0], (int, float)):
            self._corre(rem[0])
            fin = max(fin, self.u + 1.3)
        if fin > self.u:
            r = self.vel
            if self.velfin and self.s < self.velfin:
                self._corre(min(self.velfin, self.s + (fin - self.u) * r))
            if fin > self.u:
                self.piezas.append((self.u, fin, self.s, self.vel if not self.velfin else 1.0))
        self.largo = fin

    def _voz_libre(self):
        """Frases sin ancla al principio del bloque."""
        u = self.b.get("pre", PRE)
        for i, f in enumerate(self.fr):
            if i in self.anc:
                break
            self.vu[i] = u
            u += f["d"] + GAP
            self.libre = u
            if self.b["id"] == "v2_reglas" and i == 0:
                self.libre0 = u
        if self.b["id"] == "v2_reglas":
            pass

    def _voz_en(self, cual, fin=False):
        for i, a in self.anc.items():
            if self.vu[i] is None and isinstance(a, tuple) and a[:2] == cual and (a[2] == "FIN") == fin:
                self.vu[i] = max(self.u + (0 if fin else a[2]), self.libre)
                self.libre = self.vu[i] + self.fr[i]["d"] + GAP

    def _corre(self, hasta):
        """Avanza el clip hasta el segundo `hasta`, colocando por el camino las frases ancladas a un segundo."""
        while self.s < hasta - 1e-6:
            prox = hasta
            for i, a in self.anc.items():
                if self.vu[i] is None and isinstance(a, (int, float)):
                    if a <= self.s + 1e-6:
                        self.vu[i] = max(self.u, self.libre)
                        self.libre = self.vu[i] + self.fr[i]["d"] + GAP
                    else:
                        prox = min(prox, a)
            if self.velfin is not None:
                if self.s >= self.velfin - 1e-6:
                    self.vel, self.velfin = 1.0, None
                else:
                    prox = min(prox, self.velfin)
            du = (prox - self.s) / self.vel
            self.piezas.append((self.u, self.u + du, self.s, self.vel))
            self.u += du
            self.s = prox
        if self.velfin is not None and self.s >= self.velfin - 1e-6:
            self.vel, self.velfin = 1.0, None
        for i, a in self.anc.items():
            if self.vu[i] is None and isinstance(a, (int, float)) and a <= self.s + 1e-6:
                self.vu[i] = max(self.u, self.libre)
                self.libre = self.vu[i] + self.fr[i]["d"] + GAP

    def ua(self, a):
        if isinstance(a, (int, float)):
            for u0, u1, s0, r in self.piezas:
                if r > 0 and s0 - 1e-6 <= a <= s0 + (u1 - u0) * r + 1e-6:
                    return u0 + (a - s0) / r
            return self.piezas[-1][1]
        if a[0] in "PR":
            q = (self.pu if a[0] == "P" else self.ru)[a[1]]
            return q[1] if a[2] == "FIN" else q[0] + a[2]
        if a[0] == "V":
            return self.vu[a[1]] + a[2]
        if a[0] == "W":
            return self.vu[a[1]] + palabra(self.fr[a[1]], a[2]) + a[3]
        return self.largo + a[1]

    def en(self, u):
        """(s, ritmo, k de pausa/repetición, segundos dentro de ella)"""
        for u0, u1, s0, r in self.piezas:
            if u0 <= u < u1:
                if r == 0:
                    k = [n for n, q in self.pu.items() if abs(q[0] - u0) < 1e-6][0]
                    return s0, 0.0, k, u - u0
                if r < 0:
                    k = [n for n, q in self.ru.items() if abs(q[0] - u0) < 1e-6][0]
                    return s0, -1.0, k, u - u0
                return s0 + (u - u0) * r, r, None, 0.0
        u0, u1, s0, r = self.piezas[-1]
        return s0 + (u1 - u0) * max(r, 0), 1.0, None, 0.0


TL, t = [], 0.0
for b in B:
    q = Bloque(b)
    q.t0, q.t1 = t, t + q.largo
    t = q.t1
    if not b.get("tipo"):
        q.capas = [dict(c, u0=q.ua(c["de"]), u1=q.ua(c["a"])) for c in b.get("capas", [])]
        q.cam = [(q.ua(c[0]), q.ua(c[1])) + tuple(c[2:]) for c in b.get("cam", [])]
        q.rem = (q.ua(b["remate"][0]),) + tuple(b["remate"][1:]) if b.get("remate") else None
    TL.append(q)
TOTAL = t


# ---------------------------------------------------------------- lectura
class Lector:
    def __init__(self):
        self.d = {}

    def leer(self, ruta, s):
        if ruta not in self.d:
            c = cv2.VideoCapture(ruta)
            self.d[ruta] = [c, c.get(cv2.CAP_PROP_FPS), int(c.get(cv2.CAP_PROP_FRAME_COUNT)), -1, None]
        q = self.d[ruta]
        n = int(round(min(max(0, s * q[1]), q[2] - 2)))
        if n == q[3]:
            return q[4]
        if not (q[3] < n <= q[3] + 45):
            q[0].set(cv2.CAP_PROP_POS_FRAMES, n)
            q[3] = n - 1
        while q[3] < n:
            ok, f = q[0].read()
            if not ok:
                return q[4]
            q[3], q[4] = q[3] + 1, f
        return q[4]


def clip(lec, c, s):
    return lec.leer(os.path.join(CLIPS, c + ".mp4"), s)


def toma3d(lec, toma, s, resp):
    ruta = os.path.join(ATL, toma + ".mp4")
    if os.path.exists(ruta):
        return recorta(lec.leer(ruta, s), vista(960, 493, 1.0))
    g = cv2.applyColorMap(cv2.equalizeHist(cv2.cvtColor(resp, cv2.COLOR_BGR2GRAY)), cv2.COLORMAP_OCEAN)
    g = (g * 0.4).astype(np.uint8)
    pega(g, pildora("TOMA %s PENDIENTE" % toma, ORO, 64), W / 2, H / 2)
    return g


# ---------------------------------------------------------------- cuadro
def cuadro(t, lec):
    q = next((x for x in TL if x.t0 <= t < x.t1), TL[-1])
    b, u = q.b, t - q.t0
    tipo = b.get("tipo")
    base = vista(960, 493, 1.0)
    if tipo == "cortes":
        us = [q.vu[c[2][1]] + (c[2][2] if c[2][0] == "V" else palabra(q.fr[c[2][1]], c[2][2]) + c[2][3]) for c in b["cortes"]]
        us[0] = 0.0
        k = max(i for i, x in enumerate(us) if u >= x)
        c, s0, _, cx, cy = b["cortes"][k]
        dt = u - us[k]
        v = vista(cx, cy, 1.0 + 0.62 * suave(dt / 0.5) + 0.03 * dt) if k < 3 else vista(cx, cy, 1.15 + 0.03 * dt)
        img = recorta(clip(lec, c, s0 + dt * (1.0 if k < 3 else 0.55)), v)
        tx = [("ATURDIDA", ROJO), ("DORMIDA", ROJO), ("RANA", VERDE), ("Y AUN ASÍ GANÉ", ORO)][k]
        if k == 3 and u > q.ua(("W", 1, "explico", -.3)):
            tx, dt = ("EXPLICADO DESDE CERO", BLANCO), u - q.ua(("W", 1, "explico", -.3))
        pega(img, grande(tx[0], 190 if k < 3 else 170, tx[1]), W / 2, 850, escala=pop(dt - .05))
        if k == 2:
            pega(img, emoji("🐸", 190), 1330, 840, escala=pop(dt - .2))
        if k == 3 and dt > 1.0 and tx[1] == ORO:
            pega(img, emoji("💀", 170), 1560, 720, escala=pop(dt - 1.0))
        if dt < 0.09:
            img = cv2.addWeighted(img, .45, np.full_like(img, 255), .55, 0)
        return img
    if tipo == "toma":
        return _entrada(toma3d(lec, b["toma"], u, recorta(clip(lec, "intro", 9), base)), u, q)
    if tipo == "cierre":
        img = recorta(clip(lec, b["clip"], b["s"]), vista(960, 480, 1.12 + .004 * u))
        img = (cv2.GaussianBlur(img, (0, 0), 14) * 0.42).astype(np.uint8)
        u1, u2 = q.vu[1], q.vu[2]
        if u < u1 - .1:
            rondas(img, RONDAS, u - .35, True, y=520, paso=.33)
            pega(img, grande("3 GANADAS · 3 PERDIDAS", 110, BLANCO, 0), W / 2, 150, escala=pop(u - .25))
            pega(img, pildora("RUINAS DE LORDAERON", ORO, 48), W / 2, 275, escala=pop(u - .4))   # las jugadas 4-2 son de la otra partida
            pega(img, grande("+4 PUNTOS", 130, VERDE, -2), W / 2, 850, escala=pop(u - q.vu[0] - palabra(q.fr[0], "cuatro") + .1))
        elif u < u2 - .1:
            pega(img, tarjeta("w_inv_jewelry_trinketpvp_01", "EL BOTÓN", ["No se tira:", "se guarda para lo grave."], ORO), 490, 500, escala=1.18 * pop(u - u1 - .3))
            pega(img, tarjeta("w_spell_holy_flashheal", "LAS CURAS LENTAS", ["No salen caminando:", "primero te paras."], VERDE), 1430, 500, escala=1.18 * pop(u - u1 - palabra(q.fr[1], "curas") + .15))
        else:
            pega(img, grande("¿CUÁL TE GUSTÓ MÁS?", 130, BLANCO, -2), W / 2, 330, escala=pop(u - u2 - .1))
            for i, (a, c_) in enumerate((("#4 TRES SEGUNDOS", BLANCO), ("#3 LA RANA", BLANCO), ("#2 PENITENCIA", BLANCO), ("#1 EL REMATE", ORO))):
                pega(img, pildora(a, c_ if c_ == ORO else VERDE, 46), 320 + i * 427, 530, escala=pop(u - u2 - .35 - .12 * i))
            us = u - u2 - palabra(q.fr[2], "suscribete") + .15
            pega(img, pildora("SUSCRÍBETE", ROJO, 92), W / 2, 760, escala=pop(us))
            pega(img, emoji("🐸", 190), 1390, 750, escala=pop(us - .3))
        return _entrada(img, u, q)

    s, ritmo, k, dtk = q.en(u)
    fr = clip(lec, b["clip"], s)
    # cámara: base + acercamientos con entrada y salida suaves
    cx, cy, z = 960.0, 493.0, 1.0
    for u0, u1, x, y, zz in q.cam:
        w = suave((u - u0) / 0.45) * suave((u1 - u) / 0.35)
        if w > 0:
            cx, cy, z = cx + (x - cx) * w, cy + (y - cy) * w, z + (zz - z) * w
    v = base if ritmo < 0 else vista(cx, cy, z)
    img = recorta(fr, v)
    if ritmo < 0:
        D = q.ru[k][1] - q.ru[k][0]
        d3 = D - 2 * CONV
        toma = b["repes"][k][1]
        real = dur_toma(toma) or d3
        p, t3 = (suave(dtk / CONV), 0.0) if dtk < CONV else ((suave((D - dtk) / CONV), real - .04) if dtk > D - CONV else (1.0, (dtk - CONV) * min(1.0, real / d3) if real < d3 else dtk - CONV))
        img = convertir(img, toma3d(lec, toma, t3, img), p)
        pega(img, pildora("REPETICIÓN EN 3D", ORO, 44), 1690 if toma == "R1" else 230, 62, alfa=min(1, dtk / .3, max(0, (D - dtk) / .3)))
        return img
    pausa = ritmo == 0
    if pausa:
        g = min(1, dtk / .15) * min(1, max(0, (q.pu[k][1] - u) / .12))
        gr = cv2.cvtColor(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
        img = cv2.addWeighted(img, 1 - .35 * g, gr, .35 * g, 0)
    lup = None
    for c in q.capas:      # primero los focos (oscurecen), luego lo demás
        if c["k"] == "foco" and c["u0"] <= u < c["u1"]:
            X, Y = pt(v, *c["en"])
            R = c["r"] * W / v[2]
            dt, fin = u - c["u0"], c["u1"] - u
            foco(img, X, Y, R, suave(dt / .25) * suave(fin / .2) * (.55 if c.get("suave") else 1))
            if fin > .12:
                anillo(img, X, Y, R, c["color"], dt, t)
                arr = Y > 420
                pega(img, pildora(c["texto"], c["tcol"], 54), np.clip(X + (R + 210) * (1 if X < 1150 else -1), 250, W - 250), Y + (-R * .85 if arr else R * .85), escala=pop(dt - .12))
    for c in q.capas:
        if not (c["u0"] <= u < c["u1"]) or c["k"] == "foco":
            continue
        dt, fin, k_ = u - c["u0"], c["u1"] - u, c["k"]
        if k_ == "lupa":
            lup = lupa(img, fr, v, c["src"], c["dst"], c["ancho"], c["color"], dt, fin)
            for n, rol in (c.get("roles") or {}).items() if lup else ():   # la clase en vez del nombre del jugador
                (xa, ya), (xb, yb) = lup(1357, 304 + 108 * (n - 1)), lup(c.get("rx", 1462), 330 + 108 * (n - 1))
                cv2.rectangle(img, (int(xa), int(ya)), (int(xb), int(yb)), FONDO[::-1], -1, cv2.LINE_AA)
                pega(img, cc(("rol", rol, int(yb - ya)), lambda: M._np(M._linea(rol, int((yb - ya) * .74), BLANCO))), (xa + xb) / 2, (ya + yb) / 2 - 2)
        elif k_ == "nota_lupa" and lup and fin > .2:
            X, Y = lup(*c["pto"])
            px, py = X + c["off"][0], Y + c["off"][1]
            sg = 1 if c["off"][1] > 0 else -1
            flecha(img, (px, py - sg * 30), (X, Y + sg * 46), c["color"], dt, curva=.12 * sg)
            pega(img, pildora(c["texto"], c["color"], 52), np.clip(px, 330, W - 330), py, escala=pop(dt))
        elif k_ == "flechas_lupa" and lup and fin > .2:
            for i, a in enumerate(c["a_pts"]):
                X, Y = lup(*a)
                flecha(img, (1500, 240 + 14 * i), (X + 215, Y), c["color"], dt - .15 * i, curva=.16, grosor=12)
            pega(img, pildora(c["texto"], c["color"], 58), 1500, 190, escala=pop(dt))
        elif k_ == "tarjeta":
            pega(img, tarjeta(c["ico"], c["tit"], c["lin"], c["color"]), *c["en"], escala=c.get("z", 1) * pop(dt) * suave(fin / .15))
        elif k_ == "barra":
            M.barra(img, c["nombre"], c["ico"], c["color"], c["datos"], c["tope"], s, dt, fin, t, boton=c["boton"](s) if c.get("boton") else None)
        elif k_ == "rondas":
            img = (img * (1 - .55 * suave(dt / .3))).astype(np.uint8)
            rondas(img, RONDAS, dt, c["res"], y=520, paso=.28)
        elif k_ == "anillo":
            (X0, Y0), (X1, Y1) = pt(v, c["caja"][0], c["caja"][1]), pt(v, c["caja"][2], c["caja"][3])
            m = 14 + 30 * (1 - suave(dt / .25))
            cv2.rectangle(img, (int(X0 - m), int(max(8, Y0 - m))), (int(X1 + m), int(Y1 + m)), (0, 0, 0), 13, cv2.LINE_AA)
            cv2.rectangle(img, (int(X0 - m), int(max(8, Y0 - m))), (int(X1 + m), int(Y1 + m)), bgr(c["color"]), 7, cv2.LINE_AA)
            flecha(img, ((X0 + X1) / 2 + 160, Y1 + 215), ((X0 + X1) / 2 + 40, Y1 + 34), c["color"], dt - .1)
            pega(img, pildora(c["texto"], c["color"], 66), W / 2, Y1 + 260, escala=pop(dt - .1))
        elif k_ == "curas":
            for i, (a, z_, ok) in enumerate(c["hitos"]):
                if s < a:
                    continue
                fin_ = s >= z_
                tx = "CURA %d" % (i + 1) + ((" ✔" if ok else " ✖") if fin_ else "…")
                col = ORO if not fin_ else (VERDE if ok else ROJO)
                pega(img, _cura(i + 1, fin_, ok, col), 1610, 700 + 92 * i, escala=pop((s - a) / .5) if not fin_ else 1 + .25 * max(0, 1 - (s - z_) / .15))
    if pausa and u < q.pu[k][1] - .1:
        pega(img, _pausa(), 128, 62, alfa=min(1, dtk / .15))
    ti = b.get("titulo")
    if ti:
        pl = placa_titulo(*ti, b.get("tcolor", VERDE))
        e = suave((u - 1.15) / .45)      # entra grande al centro y se guarda abajo a la izquierda
        if u < 1.7:
            esc = pop(u, .28) * 1.55 if u < 1.15 else 1.55 - .55 * e
            pega(img, pl, W / 2 + (344 - W / 2) * e, 560 + (980 - 560) * e, escala=esc)
        else:
            pega(img, pl, 344, 980)
    if q.rem and u >= q.rem[0]:
        dt = u - q.rem[0]
        gr, xr = grande(q.rem[1], 128, ORO, -2), (q.rem[3] if len(q.rem) > 3 else W / 2 + 120)
        pega(img, gr, xr, 790, escala=pop(dt))
        pega(img, emoji(q.rem[2], 150), min(W - 100, xr + gr[1].shape[1] / 2 + 95), 780, escala=pop(dt - .12))
    if pausa and dtk < .07:
        img = cv2.addWeighted(img, .7, np.full_like(img, 255), .3, 0)
    return _entrada(img, u, q)


def _pausa():
    def f():
        im = Image.new("RGBA", (210, 78), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, 209, 77], 16, fill=FONDO + (245,), outline=ORO + (255,), width=4)
        d.rectangle([24, 20, 34, 57], fill=ORO + (255,))
        d.rectangle([43, 20, 53, 57], fill=ORO + (255,))
        d.text((132, 39), "PAUSA", font=fnt(46), fill=ORO + (255,), anchor="mm")
        return M._np(im)
    return cc("pausa", f)


def _cura(n, fin, ok, col):
    def f():
        im = Image.new("RGBA", (430, 82), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, 429, 81], 16, fill=FONDO + (248,), outline=col + (255,), width=5)
        c, a = icono("w_spell_holy_flashheal", 50, col)
        im.alpha_composite(Image.fromarray(np.dstack([c[:, :, ::-1], a]), "RGBA"), (12, 10))
        d.text((92, 41), "CURA %d" % n, font=fnt(50), fill=BLANCO + (255,), anchor="lm")
        d.text((410, 41), ("ENTRÓ" if ok else "TARDE") if fin else "…", font=fnt(50), fill=col + (255,), anchor="rm")
        return M._np(im)
    return cc(("cura", n, fin, ok), f)


def _entrada(img, u, q):
    """Corte entre bloques: acercón corto con destello."""
    if q is TL[0]:
        return img
    if u < 0.22:
        k = 1 - suave(u / 0.22)
        z = 1 + .16 * k
        img = cv2.warpAffine(img, np.array([[z, 0, W / 2 * (1 - z)], [0, z, H / 2 * (1 - z)]], np.float32), (W, H), flags=cv2.INTER_LINEAR)
        img = cv2.addWeighted(img, 1 - .55 * k, np.full_like(img, 255), .55 * k, 0)
    return img


# ---------------------------------------------------------------- audio
def poner(buf, x, t, g=1.0):
    i = int(t * SR)
    if i < 0:
        x, i = x[-i:], 0
    n = min(len(x), len(buf) - i)
    if n > 0:
        buf[i:i + n] += (x[:n] if x.ndim == 2 else np.repeat(x[:n, None], 2, 1)) * g


def audio():
    n = int(TOTAL * SR) + SR
    voz, juego, fx = (np.zeros((n, 2), np.float32) for _ in range(3))
    for q in TL:
        for i, f in enumerate(q.fr):
            poner(voz, f["x"], q.t0 + q.vu[i])
    cache = {}
    for q in TL:
        pzs = [(q.t0 + u0, q.t0 + u1, q.b["clip"], s0, r) for u0, u1, s0, r in q.piezas if r > 0]
        if q.b.get("tipo") == "cortes":
            us = [0.0] + [q.ua(c[2]) for c in q.b["cortes"][1:]] + [q.largo]
            pzs = [(q.t0 + us[i], q.t0 + us[i + 1], c[0], c[1], 1.0 if i < 3 else .55) for i, c in enumerate(q.b["cortes"])]
        for a, z, c, s0, r in pzs:
            if c not in cache:
                cache[c] = decodificar(os.path.join(CLIPS, c + ".mp4"))
            x = cache[c]
            ix = (s0 * SR + np.arange(int((z - a) * SR)) * r).astype(int)
            y = x[ix[ix < len(x)]].copy()
            m = min(int(.012 * SR), len(y) // 2)
            if m:
                y[:m] *= np.linspace(0, 1, m)[:, None]
                y[-m:] *= np.linspace(1, 0, m)[:, None]
            poner(juego, y, a)
    juego *= 10 ** (-21 / 20) / (np.sqrt(np.mean(juego[np.abs(juego[:, 0]) > 1e-5] ** 2)) + 1e-6)
    vm = np.abs(voz[:, 0]).reshape(1, -1)
    env = (cv2.blur(vm, (int(.25 * SR), 1)).ravel() > .01).astype(np.float32)
    env = cv2.blur(env.reshape(1, -1), (int(.15 * SR), 1)).ravel()
    juego *= (1 - .74 * env)[:, None]
    g = np.ones(n, np.float32)      # y frase por frase: el juego nunca a menos de 15 dB por debajo de la voz
    rms = lambda y: np.sqrt(np.mean(y ** 2)) + 1e-6
    for q in TL:
        for i, f in enumerate(q.fr):
            a = int((q.t0 + q.vu[i]) * SR)
            z = a + len(f["x"])
            g[max(0, a - int(.1 * SR)):z + int(.1 * SR)] = min(1, rms(voz[a:z]) * 10 ** (-15 / 20) / rms(juego[a:z]))
    juego *= cv2.blur(g.reshape(1, -1), (int(.2 * SR), 1)).ravel()[:, None]
    sx = {}
    for p in os.listdir(os.path.join(AQUI, "sfx")):
        y = decodificar(os.path.join(AQUI, "sfx", p))
        sx[os.path.splitext(p)[0]] = y / (np.abs(y).max() + 1e-6)
    for j, q in enumerate(TL):
        if j:
            poner(fx, sx["whoosh_%d" % (j % 3 + 1)], q.t0 - .12, .28)
        for k, (u0, u1) in q.pu.items():
            poner(fx, sx["scratch" if q.id == "v2_error" and k else "ding"], q.t0 + u0, .26)
        for k, (u0, u1) in q.ru.items():
            poner(fx, sx["whoosh_1"], q.t0 + u0 - .05, .36)
            poner(fx, sx["boom_2"], q.t0 + u0 + CONV - .1, .22)
            poner(fx, sx["whoosh_2"], q.t0 + u1 - CONV - .05, .36)
        if not q.b.get("tipo"):
            for c in q.capas:
                if c["k"] in ("lupa", "tarjeta"):
                    poner(fx, sx["whoosh_3"], q.t0 + c["u0"] - .05, .16)
                if c["k"] == "barra" and min(d[1] for d in c["datos"]) == 0:
                    um = q.ua([d[0] for d in c["datos"] if d[1] == 0][0])
                    if c["u0"] <= um < c["u1"]:
                        poner(fx, sx["boom_1"], q.t0 + um, .27)
            if q.rem:
                poner(fx, sx["bruh" if q.id == "v2_error" else ("risas" if q.id == "v2_j5" else "ding")], q.t0 + q.rem[0], .3 if q.id != "v2_j5" else .16)
        if q.b.get("tipo") == "cortes":
            for c in q.b["cortes"][1:]:
                poner(fx, sx["boom_2"], q.t0 + q.ua(c[2]), .3)
    mus = decodificar(os.path.join(AQUI, "audio", "ost", "death_is_a_battlefield.mp3"))[int(20 * SR):]
    mus = mus / (np.sqrt(np.mean(mus ** 2)) + 1e-6) * 10 ** (-19 / 20)
    mus = np.tile(mus, (int(np.ceil(n / len(mus))), 1))[:n]
    e = .20 - .08 * env
    i_c = int(TL[-1].t0 * SR)
    e[i_c:] *= np.linspace(1, 1.35, n - i_c)
    f = int(1.2 * SR)
    fin = int(TOTAL * SR)
    e[fin - f:fin] *= np.linspace(1, 0, f)
    mz = np.clip((voz + juego + fx * .9 + mus * e[:, None])[:fin], -.98, .98)
    import soundfile as sf
    ruta = os.path.join(AQUI, "audio", "mezcla_v2.wav")
    sf.write(ruta, mz, SR, subtype="FLOAT")
    return ruta


def srt():
    def ts(x):
        h, r = divmod(x, 3600)
        return ("%02d:%02d:%06.3f" % (h, r // 60, r % 60)).replace(".", ",")
    fs = [(q.t0 + q.vu[i], f) for q in TL for i, f in enumerate(q.fr)]
    return "\n".join("%d\n%s --> %s\n%s\n" % (k + 1, ts(a), ts(a + f["d"]), f["txt"]) for k, (a, f) in enumerate(fs))


def tramo(f0, f1, out):
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-threads", "4", out], stdin=subprocess.PIPE)
    lec = Lector()
    for f in range(f0, f1):
        p.stdin.write(cuadro(f / FPS, lec).tobytes())
        if (f - f0) % 300 == 0:
            print("tramo %d: %d/%d" % (f0, f - f0, f1 - f0), flush=True)
    p.stdin.close()
    if p.wait():
        raise SystemExit("ffmpeg falló en " + out)


def render(n=4, solo=None):
    """solo=[6, 7] rehace nada más esos tramos (de los 2n) y vuelve a unir."""
    falta = [x for x in ("T0", "R1", "R2", "R3") if not dur_toma(x)]
    if falta:
        raise SystemExit("faltan tomas 3D: %s" % falta)
    a = audio()
    nf = int(TOTAL * FPS)
    lim = [round(nf * i / (n * 2)) for i in range(n * 2 + 1)]
    outs = [os.path.join(AQUI, "segmentos", "v2_%02d.mp4" % i) for i in range(n * 2)]
    if solo and (max(solo) >= n * 2 or not all(os.path.exists(o) for o in outs)):
        raise SystemExit("--solo: usa el mismo --n del render completo (tramos 0-%d)" % (n * 2 - 1))
    cola, vivos = list(solo or range(n * 2)), []
    while cola or vivos:
        while cola and len(vivos) < n:
            i = cola.pop(0)
            vivos.append((i, subprocess.Popen([sys.executable, os.path.abspath(__file__), "--tramo", str(lim[i]), str(lim[i + 1]), outs[i]])))
        i, p = vivos.pop(0)
        if p.wait():
            raise SystemExit("falló el tramo %d" % i)
    lst = os.path.join(AQUI, "segmentos", "v2_lista.txt")
    open(lst, "w").write("".join("file '%s'\n" % os.path.realpath(o).replace("\\", "/").replace("//?/", "") for o in outs))
    ms = os.path.join(AQUI, "salida", "gaia_arenas_jugadas_v2_MASTER.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", a, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af",
                    "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", ms], check=True)
    open(ms.replace(".mp4", ".srt"), "w", encoding="utf-8").write(srt())
    print("MASTER:", ms, "%.1f s" % TOTAL)


def hoja(ts, nombre="hoja", cols=4, an=640):
    lec, cs = Lector(), []
    d = os.path.join(AQUI, "previews", "v2")
    os.makedirs(d, exist_ok=True)
    for t in ts:
        c = cv2.resize(cuadro(t, lec), (an, an * 9 // 16), interpolation=cv2.INTER_AREA)
        cv2.putText(c, "%.1f" % t, (6, an * 9 // 16 - 8), 0, .6, (0, 0, 0), 4)
        cv2.putText(c, "%.1f" % t, (6, an * 9 // 16 - 8), 0, .6, (0, 255, 255), 2)
        cs.append(c)
    while len(cs) % cols:
        cs.append(np.zeros_like(cs[0]))
    p = os.path.join(d, nombre + ".jpg")
    cv2.imwrite(p, np.vstack([np.hstack(cs[i:i + cols]) for i in range(0, len(cs), cols)]), [1, 86])
    print(p, len(ts))


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--tiempos" in a:
        d3 = {}
        for q in TL:
            print("%-10s %6.2f-%6.2f (%5.2f s)  voz %s" % (q.id, q.t0, q.t1, q.largo, " ".join("%.1f+%.1f" % (x, f["d"]) for x, f in zip(q.vu, q.fr))))
            print("           " + " ".join("[%.1f-%.1f s%.2f r%.2f]" % p for p in q.piezas))
            if q.b.get("tipo") == "toma":
                d3[q.b["toma"]] = dict(dur=round(q.largo, 2), frases=[dict(t=round(x, 2), dur=round(f["d"], 2), texto=f["txt"], palabras=f["pal"]) for x, f in zip(q.vu, q.fr)])
            for k, (s, toma) in enumerate(q.b.get("repes", [])):
                i = [j for j, an in q.anc.items() if isinstance(an, tuple) and an[:2] == ("R", k)][0]
                d3[toma] = dict(dur=q.nec[toma], frases=[dict(t=round(q.vu[i] - q.ru[k][0] - CONV, 2), dur=round(q.fr[i]["d"], 2), texto=q.fr[i]["txt"], palabras=q.fr[i]["pal"])])
        print("TOTAL %.1f s · 3D %.0f %%" % (TOTAL, 100 * sum(x["dur"] for x in d3.values()) / TOTAL))
        final = all(os.path.exists(os.path.join(AQUI, "voz", "final", f["k"] + ".wav")) for q in TL for f in q.fr)
        d3 = dict(estado="FINAL" if final else "PROVISIONAL (voz sin seleccionar; cambia menos de 0,5 s)", **d3)
        json.dump(d3, open(os.path.join(AQUI, "atlas", "duraciones_v2.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    elif "--hoja" in a:
        hoja([float(x) for x in a[a.index("--hoja") + 1:]])
    elif "--hoja-clave" in a:
        ts = []
        for q in TL:
            ts += [q.t0 + x for x in np.arange(.6, q.largo - .2, 2.4)]
        k, n = (int(a[1]), int(a[2])) if len(a) > 2 else (0, 1)
        L = np.array_split(np.array(ts), n)[k]
        hoja(list(L), "clave_%d" % k)
    elif "--audio" in a:
        print(audio())
    elif "--tramo" in a:
        tramo(int(a[1]), int(a[2]), a[3])
    else:
        render(int(a[a.index("--n") + 1]) if "--n" in a else 4, [int(x) for x in a[a.index("--solo") + 1].split(",")] if "--solo" in a else None)
