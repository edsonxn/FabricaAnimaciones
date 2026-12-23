# -*- coding: utf-8 -*-
"""Capa 2D sobre las tomas Atlas (22-dic-2026): letreros, íconos reales y contadores que siguen un ancla del 3D.
CAPA[toma] = [(segundo en la toma, dur, función(img, t, Q))]; Q(ancla) = (x, y) en pantalla o None si no se ve.
Lo que ya se lee en 3D no se repite aquí. La esquina inferior izquierda es de la ficha del puesto (5,4 s) en P6D, P4E, P3E y P2D.
Prueba sin render:  python capa2d.py [toma …]  → previews/capa2d_NN.jpg sobre los últimos cuadros de cada toma."""
import glob
import json
import os
import sys

_D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_D, "..", "..", "nucleo"))
from PIL import Image  # noqa: E402

import mg_atlas as A  # noqa: E402
import mg_viaje as VJ  # noqa: E402
from fx_comun import pil  # noqa: E402

ICO = json.load(open(os.path.join(_D, "_iconos.json"), encoding="utf-8")); ICO["vara"] = ICO.pop("vara?")
ORO, ROJO, AZUL, VERDE = A.ORO, (206, 52, 40), (70, 130, 230), (90, 190, 80)


def I(k):
    return pil(ICO.get(k, k)) if k else None


def E(t, dur, ancla, texto, sub="", ico=None, lado="arriba", color=ORO, linea=70, tam=40):
    """etiqueta; ancla = nombre del 3D (sigue el objeto) o (x, y) fijo"""
    def f(im, dt, Q, fijo=None):
        an_ = fijo or ancla
        xy = an_ if isinstance(an_, tuple) else Q(an_)
        if texto == "20" and (fijo or xy is None or xy[1] < 40):      # las cuatro terrazas: la que no se ve no lleva número
            return
        VJ.etiqueta(im, dt, xy, texto, sub, I(ico), dur, "fijo" if isinstance(an_, tuple) else lado, color, linea, tam)
    f.ancla = None if isinstance(ancla, tuple) else ancla
    return t, dur, f, texto


def Z(t, texto, sub="", dur=3.0, y=150, x=960):
    return t, dur, lambda im, dt, Q: VJ.zona(im, dt, texto, sub, dur, y, x), texto


def C(t, dur, xy, sumas, texto, ico=None, total=None):
    return t, dur, lambda im, dt, Q: VJ.cuenta(im, dt, xy, [s - t for s in sumas], texto, I(ico), total, dur), "cuenta " + texto


CAPA = {
    "G": [C(.15, 6.2, (1560, 930), [.5, .92, 1.42, 1.98, 2.28, 2.58, 2.86, 3.36, 3.62, 4.06, 4.34, 4.62, 4.92, 5.2], "ZONAS")],
    "P10A": [Z(.2, "Pantano de las Penas", "Reinos del Este", 2.9), E(1.7, 3.6, (480, 900), "AMARYLLIS WEBB", "No-muerta · colecciona bichos"),
             E(10.4, 2.2, (1250, 1000), "EQUIPO DE ENTOMOLOGÍA"), E(13.9, 2.1, "caja1", "TARÁNTULA", "Vega de Tuercespina"),
             E(16.3, 2.1, "caja2", "GORGOJO", "Tierras Altas de Arathi")],
    "P10B": [Z(.1, "Desolace", "Kalimdor · el otro continente", 2.8), E(9.6, 1.0, "bicho", "0 DAÑO", color=ROJO), E(10.7, 1.6, "bicho", "0 CURACIÓN", color=ROJO)],
    "P9A": [E(4.0, 1.9, "bolsa", "12 CASILLAS", ico="faltriquera"), Z(6.1, "Mulgore", "", 2.6), E(9.05, 2.2, "tauren", "NIVEL 1", color=VERDE),
            E(18.0, 1.8, "arana1", "NIVEL 28", color=ROJO)],
    "P9B": [E(1.75, 1.8, "tejedora2", "CAE EN 1 DE CADA 2"), E(8.2, 1.5, "bolsa12", "12 CASILLAS", "Para todo", "faltriquera"),
            E(9.95, 2.9, "bolsa10", "10 CASILLAS", "Solo componentes")],
    "P8A": [Z(.9, "Refugio Brisa de Plata", "Vallefresno", 2.8), E(7.75, 1.7, "brazal3", "5 BRAZALES INTACTOS", linea=150)],
    "P8B": [E(1.0, 2.0, "estandarte2", "TERRITORIO DE LA HORDA", color=ROJO), E(5.0, 2.1, "sarilus", "SARILUS FUENTEVICIOSA", "Brujo", color=ROJO),
            E(12.45, 1.5, "tu", "VE AL NIVEL 25")],
    "P8C": [E(4.15, 2.0, "tuya", "NIVEL 60 Y SIN USAR", ico="luz")],
    "P7C": [E(2.0, 1.7, (960, 130), "DESDE EL NIVEL 35", "Las dos facciones"), E(4.0, 2.4, "guardia", "CRONÓMETRO INGENIOSO", ico="crono"),
            E(7.25, 1.9, (1440, 860), "+40 % DE VELOCIDAD", "10 segundos", color=VERDE)],
    "P7A": [Z(3.2, "Tierras Inhóspitas", "", 1.9), C(5.0, 1.75, (1560, 930), [5.2 + .115 * i for i in range(8)], "MISIONES"),
            E(6.9, 2.3, "lotwil", "LOTWIL VERIATUS", "Quiere estudiar los elementales"), E(12.5, 1.0, "tu", "TÚ", lado="arriba", tam=52)],
    "P7B": [E(.4, 2.5, "mision4", "ACEITE DE ESCARCHA", "Alquimia", "aceite"), E(3.1, 2.9, "mision5", "GIROCRONÁTOMO", "Ingeniería", "giro"),
            E(12.8, 1.9, "guardian", "NIVEL 45", color=ROJO, tam=48)],
    "P6D": [(8.7, 2.55, lambda im, dt, Q: VJ.reloj(im, dt, (1560, 200), 180, 0, 2.4, "de fúrbolg", 2.55), "reloj 3:00")],
    "P6A": [C(.3, 3.4, (1560, 930), [.55 + .12 * i for i in range(11)], "PASOS"), E(7.1, 1.6, "raene", "RAENE CORRELOBO", "Astranaar", lado="izq"),
            E(8.55, 1.0, "vara", "LA VARA ORIGINAL", ico="vara", lado="izq")],
    "P6B": [E(2.0, 2.6, "krolg", "KROLG", "Se lo cree")],
    "P6C": [E(5.95, 1.9, "puerta", "VENTORMENTA", color=AZUL)],
    "P5C": [E(2.0, 1.4, (400, 130), "SOLO AL AIRE LIBRE"), E(6.9, 1.4, (310, 965), "CADA 3 MINUTOS", ico="brujula")],
    "P5A": [E(5.5, 1.7, (700, 210), "MOK'RASH", "Gigante de élite · nivel 50", color=ROJO), E(7.3, 1.9, (960, 130), "COSTA OESTE", "Vega de Tuercespina"),
            E(9.8, 1.8, "fajin", "FAJÍN CON MONOGRAMAS", "Es del capitán Smotts", "fajin"), E(12.3, 1.7, (1290, 320), "BAHÍA DEL BOTÍN", "Aquí espera Smotts")],
    "P5B": [C(5.9, 2.6, (1560, 930), [6.22, 6.44, 6.67, 6.89, 7.12, 7.34, 7.57, 7.79, 8.02, 8.25], "ALAS DE ÁGUILA", "ala"),
            C(8.55, 2.3, (1560, 930), [8.82, 9.12, 9.42, 9.72, 10.02], "BOTELLAS DE VINO"),
            E(12.3, 1.6, "negolash", "NEGOLASH", "Gigante de élite · nivel 52", color=ROJO, lado="der", linea=150)],
    "P4E": [E(3.2, 2.3, (1440, 220), "RUNA DEL CAPITÁN", "de la guardia", "runa"), E(5.75, 3.5, (1440, 220), "HORDA", color=ROJO, tam=52),
            E(7.35, 1.9, (500, 200), "ALIANZA", "Tiene su gemela", color=AZUL, tam=52)],
    "P4C": [E(.15, 1.6, "orco", "+GOLPE  +ATAQUE", ico="runa"), E(3.05, .95, (960, 130), "BOSQUE", color=VERDE, tam=48),
            E(4.1, 1.5, (960, 130), "PRADERA", color=VERDE, tam=48), E(6.85, 1.4, "trol1", "×3", tam=72)],
    "P4A": [Z(.2, "Poblado Sañadiente", "Tierras del Interior", 2.3)],
    "P4B": [E(2.35, 2.4, "cima", "JINTHA'ALOR", "Trols Vilrama"), E(6.4, 2.8, (1640, 140), "80 TROLS", tam=56),
            E(7.65, 1.55, "terraza1", "20", linea=40, lado="izq"), E(7.8, 1.4, "terraza2", "20", linea=40, lado="izq"), E(7.95, 1.25, "terraza3", "20", linea=40, lado="izq"),
            E(8.1, 1.1, "terraza4", "20", linea=40, lado="izq"), E(10.6, 1.4, "grupo", "GRUPO DE 5", color=VERDE)],
    "P4D": [E(2.5, 1.5, (960, 985), "MISMOS NÚMEROS"), E(4.15, 1.6, (960, 130), "DESDE EL NIVEL 40"), E(7.35, 1.6, (960, 130), "ZUL'FARRAK", "Mazmorra", color=ROJO)],
    "P3E": [E(5.35, 2.0, (1440, 110), "14 CASILLAS", ico="morral", tam=52)],
    "P3A": [E(.15, 2.0, "barco1", "PIRATAS VELASANGRE", color=ROJO), Z(9.5, "Pantano de las Penas", "Pista 1", 2.8)],
    "P3B": [Z(.1, "Marjal Revolcafango", "Pista 2", 2.4), E(5.6, 1.8, (960, 130), "REINOS DEL ESTE"), Z(7.7, "Tierras del Interior", "Pista 3", 2.4)],
    "P3C": [E(1.1, 2.2, "tu", "NO SALTES", color=ROJO, tam=52, lado="izq")],
    "P3D": [E(.35, 2.4, (960, 130), "DEL NIVEL 35 AL 51", "Todo el mapa del tesoro")],
    "P2D": [E(5.4, 2.0, "bolsa", "16 CASILLAS", ico="bolsaroja", tam=48, lado="der", linea=120)],
    "P2A": [E(5.4, 1.9, (600, 262), "PLATAFORMA PETROLÍFERA"), E(8.0, 1.9, "nadador", "NADAS MÁS RÁPIDO", color=VERDE),
            E(10.6, 1.8, "desviado", "SIN DESVÍOS", color=ROJO),
            (12.75, 3.4, lambda im, dt, Q: VJ.barra(im, dt, (960, 150), "Cansancio", (.5, 2.7), 3.4), "barra cansancio")],
    "P2B": [Z(.1, "Cuna del Invierno", "", 1.9), E(4.3, 1.6, "bolsa", "LA BOLSA ROJA", ico="bolsaroja"), Z(8.5, "Estepas Ardientes", "En el otro continente", 3.0, x=480),
            E(13.8, 1.7, "roca2", "ORCOS ROCA NEGRA", color=ROJO)],
    "P2C": [E(1.9, 1.9, "bolsa", "¡AHÍ ESTÁ!", ico="bolsaroja"), E(5.3, 1.8, "bolsa", "NO SE DEVUELVE", color=VERDE)],
    "P1A": [E(.2, 2.6, (960, 130), "MONTE HYJAL", "Se entra por el sur"), E(5.3, 2.6, "demonio4", "ÉLITE · NIVEL 60", color=ROJO),
            E(9.7, 2.6, "pocion", "POCIÓN DE EVIE WHIRLBREW", "Cuna del Invierno"), E(16.25, 1.35, "quimera", "5 PIELES DE QUIMERA", ico="inv_misc_pelt_wolf_01"),
            E(17.4, 1.5, "pluma2", "5 PLUMAS DE BÚHO", ico="inv_feather_04")],
}


def pinta(im, toma, t, Q):
    for ev in CAPA.get(toma, ()):
        if ev[0] <= t < ev[0] + ev[1]:
            ev[2](im, t - ev[0], Q)


def fx(toma, t0, t1, ruta):
    """efectos de secuencia_fx (uno por letrero) para la toma ya renderizada; ruta = .anclas.json del render"""
    import cv2
    import numpy as np
    cache, sal = {}, []
    for en, dur, dib, nom in CAPA.get(toma, ()):
        dur = round(min(dur, t1 - t0 - en), 2)
        if dur < .5:
            continue

        def fn(dt, du, m, en=en, dib=dib):
            if not cache:
                a = json.load(open(ruta, encoding="utf-8")); cache.update(a=a["anclas"], f=a["fps"])
            k = min(max(int(round((en + dt) * cache["f"])), 0), len(cache["a"]) - 1)
            im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
            dib(im, dt, lambda n: _q(cache["a"][k].get(n)))
            return cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
        an_ = getattr(dib, "ancla", None)
        if an_:                                    # si el objeto casi no se ve mientras dura su letrero, va fijo arriba al centro
            a = json.load(open(ruta, encoding="utf-8")); n0, n1 = int(en * a["fps"]), int((en + dur) * a["fps"])
            v = [_q(x.get(an_)) is not None for x in a["anclas"][n0:n1]]
            if sum(v) < .6 * max(1, len(v)):
                print(f"capa2d: {toma} «{nom}» sin ancla a la vista ({sum(v)}/{len(v)}): va fijo arriba")
                fn.__defaults__ = (en, lambda im, t, Q, dib=dib: dib(im, t, Q, (960, 130)))
        sal.append(dict(tipo="mg", fn=fn, en=round(t0 + en, 2), dur=dur, x=.5, y=.5, sale=.01, nombre=f"capa {toma} {nom}", ver=1.0, sobre_toma=True))
    return sal


def _q(v):
    return (v[0], v[1]) if v and -60 <= v[0] < 1980 and -260 <= v[1] < 1120 else None      # margen: la etiqueta se queda pegada al borde


if __name__ == "__main__":
    from PIL import ImageDraw
    celdas, faltan = [], []
    for toma in sys.argv[1:] or list(CAPA):
        us = [u for u in glob.glob(os.path.join(_D, "atlas", "previews", "tomas", toma, "c*", "")) if glob.glob(u + "*.jpg")]
        if not us:
            continue
        u = max(us, key=os.path.getmtime); an = json.load(open(u + "cuadros.anclas.json", encoding="utf-8"))
        nombres = set().union(*[set(v) for v in an.values()]); vistos = set()
        fs = {float(os.path.basename(f)[-9:-4]): f for f in glob.glob(u + "*.jpg")}
        for ev in CAPA[toma]:                      # el cuadro que ya existe más cercano al centro del letrero
            t = min(fs, key=lambda x: abs(x - (ev[0] + ev[1] * .55))); vistos.add((t, abs(t - ev[0] - ev[1] * .55) > ev[1] * .5))
        for t, lejos in sorted(vistos):
            im = Image.open(fs[t]).convert("RGBA").resize((1920, 1080)); q = an.get(f"{t:05.2f}", {})
            for ev in CAPA[toma]:
                if ev[0] <= t < ev[0] + ev[1] or (lejos and min(fs, key=lambda x: abs(x - (ev[0] + ev[1] * .55))) == t):
                    an_ = getattr(ev[2], "ancla", None); dt = min(max(t - ev[0], ev[1] * .5), ev[1] - .35)
                    ev[2](im, dt, lambda n: _q(q.get(n)), (960, 130)) if an_ and _q(q.get(an_)) is None else ev[2](im, dt, lambda n: _q(q.get(n)))
            im = im.convert("RGB").resize((640, 360)); ImageDraw.Draw(im).text((6, 344), f"{toma} {t:.2f}{' (cuadro lejano)' if lejos else ''}", fill=(255, 255, 0)); celdas.append(im)
        src = open(os.path.abspath(__file__), encoding="utf-8").read()
        import re
        blq = src[src.index(f'"{toma}": ['):]; blq = blq[:blq.index("\n    \"") if "\n    \"" in blq else None]
        for a in re.findall(r'E\([\d.]+, [\d.]+, "(\w+)"', blq):
            if a not in nombres:
                faltan.append((toma, a, sorted(nombres)))
    for i in range(0, len(celdas), 15):
        h = Image.new("RGB", (1920, 1800))
        for j, c in enumerate(celdas[i:i + 15]):
            h.paste(c, (j % 3 * 640, j // 3 * 360))
        h.save(os.path.join(_D, "previews", f"capa2d_{i // 15 + 1:02d}.jpg"), quality=86)
    print(len(celdas), "cuadros ·", sum(len(v) for v in CAPA.values()), "letreros · anclas que no existen:", faltan or "ninguna")
