# -*- coding: utf-8 -*-
"""EL TALLER DEL ARMERO (Expediente 141, 31-dic-2026, `cod_armas_secretas`, R48). Mismo cristal, escuadras y letra que `mg_cod.py`.
    import mg_cod_armas as AR
  forja(entra, salen, foto, maquina)      EL PACK-A-PUNCH RENOMBRA: el nombre viejo entra por la izquierda a la máquina real, arde, y en la
                                          marca 1 salen el/los nombre(s) nuevo(s) en letra encendida; con dos nombres, el arma se parte en dos
  banco(foto, puntos, titulo)             EL BANCO DEL ARMERO: foto REAL del arma sobre el tapete cuadriculado, barrido de luz, y una LUPA por marca
                                          que se abre sobre el punto exacto con lo que dice ahí y su traducción
  leet(codigo, claro, titulo, tapa)       EL NÚMERO QUE INSULTA: placa de acero grabada; en cada marca los números giran y se vuelven letras
  coordenadas(partes, lat, lon, ...)      EL NOMBRE ES UN LUGAR: las letras caen a su número, se arma la coordenada y el mapa se clava en el punto
  microondas(etiqueta, segundos)          EL HORNO: tablero de microondas con cuenta atrás, plato que gira; la marca 1 = 0:00 y «LISTO»
Todas: fn(dt, dur, marcas) → BGRA. Probar con `python nucleo/mg_cod_armas.py` (hoja en nucleo/previews/).
"""
import json
import math
import os

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

import mg_cod as C

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLANCO, HUESO, AMBAR, VERDE, ROJO, GRIS, OSCURO = C.BLANCO, C.HUESO, C.AMBAR, C.VERDE, C.ROJO, C.GRIS, C.OSCURO
AZUL = (120, 205, 255)
_eo, _reb, _txt, fuente, ajustar = C._eo, C._reb, C._txt, C.fuente, C.ajustar


def _fcjk(tam):
    """Japonés o chino: Bahnschrift no lo trae."""
    return ImageFont.truetype("C:/Windows/Fonts/YuGothB.ttc", tam)


def _cubre(ruta, w, h, foco=(.5, .5), luz=1.0):
    im = Image.open(ruta).convert("RGBA") if isinstance(ruta, str) else ruta.convert("RGBA")
    k = max(w / im.width, h / im.height)
    im = im.resize((max(w, round(im.width * k)), max(h, round(im.height * k))), Image.LANCZOS)
    x, y = round((im.width - w) * foco[0]), round((im.height - h) * foco[1])
    im = im.crop((x, y, x + w, y + h))
    return im if luz == 1 else im.point(lambda v: min(255, int(v * luz)))


def _cabe(im, w, h):
    k = min(w / im.width, h / im.height)
    return im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)


def _recorta(ruta):
    im = Image.open(ruta).convert("RGBA")
    c = im.getchannel("A").point(lambda v: 255 if v > 24 else 0).getbbox()
    return im.crop(c) if c else im


def _halo(im, r, col, k=1.0):
    """Resplandor de color detrás de lo que tenga alfa en `im`."""
    a = im.getchannel("A").filter(ImageFilter.GaussianBlur(r)).point(lambda v: min(255, int(v * k)))
    h = Image.new("RGBA", im.size, col + (0,))
    h.putalpha(a)
    h.alpha_composite(im)
    return h


def _chispas(d, x, y, t, n=26, semilla=3, col=(255, 214, 130), fuerza=520, vida=.9):
    if not 0 <= t < vida:
        return
    rs = np.random.RandomState(semilla)
    for i in range(n):
        an, v = rs.uniform(-math.pi, math.pi), rs.uniform(.35, 1) * fuerza
        q = t / vida
        px, py = x + math.cos(an) * v * t, y + math.sin(an) * v * t + 620 * t * t
        lx, ly = px - math.cos(an) * v * .03, py - (math.sin(an) * v + 1240 * t) * .03
        d.line([(lx, ly), (px, py)], fill=col + (int(255 * (1 - q)),), width=4 if i % 3 else 6)


# ------------------------------------------------------------------ 1. la máquina que renombra
def forja(entra, salen, foto=None, maquina=None, titulo="PACK-A-PUNCH", nota=None, w=1560, h=560):
    """marca 0 = el nombre viejo entra; marca 1 = sale el nuevo (salen = texto o lista de dos); marca 2 = nota."""
    salen = [salen] if isinstance(salen, str) else list(salen)
    base, M = C._cristal(w, h, alfa=.95)
    lado = h - 60
    maq = _cubre(maquina, lado, lado, (.5, .45)) if maquina else Image.new("RGBA", (lado, lado), (30, 60, 80, 255))
    masc = Image.new("L", (lado * 2, lado * 2), 0)
    ImageDraw.Draw(masc).rounded_rectangle((0, 0, lado * 2 - 1, lado * 2 - 1), 52, fill=255)
    maq.putalpha(masc.resize((lado, lado), Image.LANCZOS))
    mx, my = M + (w - lado) // 2, M + 30
    lat = (w - lado) // 2 - 50                                             # ancho libre a cada lado
    fV = ajustar(entra, "b", 150, lat, peso="Bold Condensed")
    fN = min((ajustar(s, "b", 150, lat - 30, peso="Bold Condensed") for s in salen), key=lambda f: f.size)
    fT, fS = fuente("mb", 30), ajustar(nota or " ", "b", 40, lat, peso="SemiBold Condensed")
    arma = _cabe(_recorta(foto), lat, 170) if foto else None

    def fn(dt, dur, marcas):
        mk = C._llena(marcas, 2 + (1 if nota else 0), t0=.5, paso=1.2)
        im = base.copy()
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        a = _eo(dt / .3)
        t0, t1 = dt - mk[0], dt - mk[1]
        traga, sale = _eo(t0 / .55), max(0.0, t1)
        C._escuadras(d, M, M, M + w, M + h, 235 * a, color=AMBAR if t1 < 0 else AZUL)
        carga = max(0, min(1, (dt - mk[0]) / max(.2, mk[1] - mk[0]))) if t0 > 0 else 0
        sac = 5 * carga * math.sin(dt * 55) if t1 < 0 else 14 * math.sin(dt * 70) * max(0, 1 - sale / .3)
        m2 = maq.copy()
        br = 1 + .35 * carga * (1 if t1 < 0 else 0) + .9 * max(0, 1 - sale / .35) * (t1 >= 0)
        if br > 1.01:
            al = m2.getchannel("A")
            m2 = m2.point(lambda v: min(255, int(v * br)))
            m2.putalpha(al)
        capa.alpha_composite(_halo(m2, 5, AZUL, 0) if False else m2, (int(mx + sac), my))
        d.rounded_rectangle((mx + sac, my, mx + lado + sac, my + lado), 26, outline=(AMBAR if t1 < 0 else AZUL) + (int(255 * a),), width=5)
        cy = M + h * .46
        # nombre viejo: viaja a la máquina, se quema a naranja y desaparece
        xv = M + 34 + max(0, t0) ** 2 * 900 if t0 < 1 else 9999
        q = max(0, min(1, t0 / .5))
        if q < 1:
            col = tuple(int(HUESO[i] + ((255, 130, 40)[i] - HUESO[i]) * q) for i in range(3))
            _txt(d, (M + 34 + q * q * (lat * .9), cy), entra, fV, col, "lm", 255 * a * (1 - q * .85))
            if arma:
                g = arma.copy()
                g.putalpha(g.getchannel("A").point(lambda v: int(v * a * (1 - q))))
                capa.alpha_composite(g, (int(M + 34 + q * q * lat * .9), int(cy + 64)))
        elif t1 < 0:
            pt = "·" * (1 + int(dt * 5) % 3)
            _txt(d, (M + 34, cy), "MEJORANDO " + pt, fT, AMBAR, "lm", 255)
        else:
            _txt(d, (M + 34, cy), entra, fV, GRIS, "lm", 200)
            an = C._ancho(entra, fV)
            d.line([(M + 28, cy + 4), (M + 40 + an * _eo(sale / .25), cy + 4)], fill=ROJO + (255,), width=8)
        if t1 >= 0:
            xs = mx + lado + 26
            paso = fN.size * 1.12
            y0 = cy - paso * (len(salen) - 1) / 2
            for i, s in enumerate(salen):
                u = _reb((sale - i * .12) / .42) if sale > i * .12 else 0
                if u <= 0:
                    continue
                cal = max(0, 1 - (sale - i * .12) / 1.4)                  # sale al rojo vivo y se enfría a azul hielo
                col = tuple(int(BLANCO[k] * (1 - cal) + (255, 176, 70)[k] * cal) for k in range(3))
                tx = Image.new("RGBA", (lat + 60, int(paso * 1.3)), (0, 0, 0, 0))
                _txt(ImageDraw.Draw(tx), (20, tx.height / 2), s, fN, col, "lm", 255)
                tx = _halo(tx, 12, (255, 130, 40) if cal > .3 else AZUL, 1.1)
                capa.alpha_composite(tx, (int(xs - 20 - (1 - min(1, u)) * 160), int(y0 + i * paso - tx.height / 2)))
            _chispas(d, mx + lado, cy, sale, 40, 5)
            if nota and dt >= mk[2]:
                _txt(d, (xs, M + h - 66), nota, fS, AMBAR, "lm", 255 * _eo((dt - mk[2]) / .25))
        _txt(d, (M + 34, M + 50), titulo, fT, AMBAR, "lm", 255 * a)
        im.alpha_composite(capa)
        return C._salida(im, dt, dur)
    return fn


# ------------------------------------------------------------------ 2. el banco del armero
def banco(foto, puntos, titulo="BANCO DEL ARMERO", w=1560, h=760, luz=1.15, claro=False, foco=(.5, .5), lleno=False, radio=150, aumento=2.4):
    """`puntos` = [(x, y, original, traducción)] con x, y 0-1 sobre la FOTO; una lupa por marca. `lleno` = la foto cubre el tapete."""
    M = 40
    fh = h - 250
    if lleno:
        ph = _cubre(foto, w - 40, fh, foco, luz)
        full = ph
        fx, fy = M + 20, M + 80
    else:
        full = _recorta(foto).point(lambda v: min(255, int(v)))
        ph = _cabe(full, w - 160, fh - 50)
        al = ph.getchannel("A")
        ph = ph.point(lambda v: min(255, int(v * luz)))
        ph.putalpha(al)
        fx, fy = M + (w - ph.width) // 2, M + 80 + (fh - ph.height) // 2
    tap = Image.new("RGBA", (w + 2 * M, h + 2 * M), (0, 0, 0, 0))
    dt_ = ImageDraw.Draw(tap)
    dt_.rounded_rectangle((M, M, M + w, M + h), 20, fill=(18, 40, 38, 250) if not claro else (196, 200, 190, 250))
    for i, g in enumerate(range(0, w, 40)):
        dt_.line([(M + g, M), (M + g, M + h)], fill=(255, 255, 255, 34 if i % 5 == 0 else 13), width=1)
    for i, g in enumerate(range(0, h, 40)):
        dt_.line([(M, M + g), (M + w, M + g)], fill=(255, 255, 255, 34 if i % 5 == 0 else 13), width=1)
    for g in range(0, w, 20):                                              # regla del borde
        dt_.line([(M + g, M + 66), (M + g, M + 66 - (16 if g % 100 == 0 else 8))], fill=(255, 255, 255, 120), width=2)
    if not lleno:
        s = Image.new("RGBA", tap.size, (0, 0, 0, 0))
        so = Image.new("RGBA", ph.size, (0, 0, 0, 0))
        so.putalpha(ph.getchannel("A").point(lambda v: int(v * .7)))
        s.alpha_composite(so, (fx + 14, fy + 20))
        tap.alpha_composite(s.filter(ImageFilter.GaussianBlur(12)))
    tap.alpha_composite(ph, (fx, fy))
    fT = fuente("mb", 32)
    KZ = aumento
    lentes = []
    src = Image.open(foto).convert("RGBA") if not lleno else ph
    if not lleno:
        src = full
    for (px, py, *_r) in puntos:                                           # la lupa toma los píxeles de la foto ORIGINAL
        R = radio
        k = (ph.width / src.width) * KZ
        c = int(R / k)
        cx, cy = int(px * src.width), int(py * src.height)
        fondo = Image.new("RGBA", (2 * c, 2 * c), (24, 52, 50, 255))
        fondo.alpha_composite(src.crop((cx - c, cy - c, cx + c, cy + c)))
        L = fondo.resize((2 * R, 2 * R), Image.LANCZOS).point(lambda v: min(255, int(v * 1.25)))
        m = Image.new("L", (4 * R, 4 * R), 0)
        ImageDraw.Draw(m).ellipse((4, 4, 4 * R - 5, 4 * R - 5), fill=255)
        L.putalpha(m.resize((2 * R, 2 * R), Image.LANCZOS))
        lentes.append(L)

    def fn(dt, dur, marcas):
        mk = C._llena(marcas, len(puntos), t0=.8, paso=1.6)
        im = tap.copy()
        d = ImageDraw.Draw(im)
        bx = M + (dt * 620) % (w * 1.5)                                    # barrido de luz de la lámpara
        if bx < M + w - 80:
            l = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(l).polygon([(bx, M + 70), (bx + 60, M + 70), (bx + 20, M + h - 170), (bx - 40, M + h - 170)], fill=(255, 255, 255, 46))
            im.alpha_composite(l.filter(ImageFilter.GaussianBlur(8)))
            d = ImageDraw.Draw(im)
        C._escuadras(d, M, M, M + w, M + h, 240, color=AMBAR)
        _txt(d, (M + 26, M + 34), titulo, fT, AMBAR, "lm", 255)
        idx = sum(1 for m in mk if dt >= m) - 1
        if idx >= 0:
            px, py, orig, trad = (list(puntos[idx]) + [None, None])[:4]
            t = dt - mk[idx]
            u = max(.02, min(1.12, _reb(t / .4)))
            X, Y = fx + px * ph.width, fy + py * ph.height
            R = int(radio * u)
            LX = min(max(X + (radio * .9 if X < M + w / 2 else -radio * .9), M + radio + 20), M + w - radio - 20)
            LY = min(max(Y, M + 90 + radio), M + h - 180 - radio + 40)
            d.ellipse((X - 16, Y - 16, X + 16, Y + 16), outline=AMBAR + (255,), width=5)
            d.line([(X, Y), (LX, LY)], fill=AMBAR + (255,), width=4)
            L = lentes[idx].resize((2 * R, 2 * R), Image.BILINEAR)
            im.alpha_composite(L, (int(LX - R), int(LY - R)))
            d = ImageDraw.Draw(im)
            d.ellipse((LX - R, LY - R, LX + R, LY + R), outline=(20, 20, 20, 255), width=16)
            d.ellipse((LX - R + 3, LY - R + 3, LX + R - 3, LY + R - 3), outline=AMBAR + (255,), width=6)
            by = M + h - 158
            d.rectangle((M, by, M + w, M + h), fill=OSCURO + (250,))
            d.rectangle((M, by, M + 10, M + h), fill=AMBAR + (255,))
            fo = _fcjk(60) if any(ord(c) > 0x2E7F for c in orig) else ajustar(orig, "b", 60 if trad else 84, w - 80, peso="Bold Condensed")
            n = int(len(orig) * min(1, t / .45))
            if trad:
                _txt(d, (M + 40, by + 44), orig[:n], fo, HUESO, "lm", 255)
                ft = ajustar(trad, "b", 78, w - 80, peso="Bold Condensed")
                _txt(d, (M + 40, by + 112), trad, ft, AMBAR, "lm", 255 * _eo((t - .45) / .25))
            else:
                _txt(d, (M + 40, by + 80), orig[:n], fo, AMBAR, "lm", 255)
        return C._salida(im, dt, dur)
    return fn


# ------------------------------------------------------------------ 3. el número que insulta
def leet(codigo, claro, cambios, titulo="NÚMERO DE SERIE", tapa="CENSURADO", w=1500, h=520):
    """Placa de acero grabada. `cambios` = [(índice, letra)] uno por marca: el carácter gira y se vuelve letra roja; la marca final
    (len(cambios)) baja la tira `tapa` sobre la palabra: la grosería nunca se lee entera."""
    base = Image.new("RGBA", (w + 80, h + 80), (0, 0, 0, 0))
    M = 40
    rs = np.random.RandomState(8)
    cep = np.repeat(rs.normal(0, 9, (h, 1)), w, 1) + rs.normal(0, 5, (h, w))
    gr = np.clip(np.linspace(150, 96, h)[:, None] + cep, 0, 255)
    ac = np.dstack([gr * .93, gr * .98, gr * 1.02, np.full((h, w), 255)]).clip(0, 255).astype(np.uint8)
    pl = Image.fromarray(ac, "RGBA").filter(ImageFilter.GaussianBlur(.8))
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 34, fill=255)
    pl.putalpha(m)
    base.alpha_composite(pl, (M, M))
    d0 = ImageDraw.Draw(base)
    d0.rounded_rectangle((M + 12, M + 12, M + w - 12, M + h - 12), 26, outline=(40, 44, 48, 255), width=4)
    for x, y in ((M + 44, M + 44), (M + w - 44, M + 44), (M + 44, M + h - 44), (M + w - 44, M + h - 44)):
        d0.ellipse((x - 17, y - 17, x + 17, y + 17), fill=(70, 74, 78, 255), outline=(30, 32, 34, 255), width=3)
        d0.line([(x - 10, y - 10), (x + 10, y + 10)], fill=(26, 28, 30, 255), width=5)
    f = ajustar(codigo, "mb", 170, w - 170)
    an = C._ancho("0", f)
    x0 = M + (w - an * len(codigo)) / 2
    fT = fuente("b", 46, "Bold Condensed")
    d0.rectangle((M + 90, M + 38, M + w - 90, M + 104), fill=(16, 18, 20, 255))
    _txt(d0, (M + w / 2, M + 71), titulo, fT, AMBAR, "mm", 255)
    cam = dict((i, (k, l)) for k, (i, l) in enumerate(cambios))
    ini = min(cam) if cam else 0

    def fn(dt, dur, marcas):
        mk = C._llena(marcas, len(cambios) + 1, t0=1.0, paso=.6)
        im = base.copy()
        d = ImageDraw.Draw(im)
        cy = M + h * .56
        for i, ch in enumerate(codigo):
            x = x0 + an * (i + .5)
            t = dt - mk[cam[i][0]] if i in cam else -1
            v = max(0, min(1, t / .3))
            letra, col = (ch, (28, 30, 34)) if v < .5 else (cam[i][1], (190, 20, 16))
            esc = abs(math.cos(v * math.pi)) if 0 < v < 1 else 1
            c = Image.new("RGBA", (int(an * 1.3), int(f.size * 1.4)), (0, 0, 0, 0))
            dc = ImageDraw.Draw(c)
            p = (c.width / 2, c.height / 2)
            dc.text((p[0] + 3, p[1] + 3), letra, font=f, fill=(236, 240, 244, 210), anchor="mm")   # canto del grabado
            dc.text(p, letra, font=f, fill=col + (255,), anchor="mm")
            if esc < 1:
                c = c.resize((c.width, max(1, int(c.height * esc))), Image.BILINEAR)
            im.alpha_composite(c, (int(x - c.width / 2), int(cy - c.height / 2)))
            if 0 <= t < .5:
                _chispas(d, x, cy, t, 12, i, fuerza=300, vida=.5)
        t = dt - mk[-1]
        if t >= 0:
            u = _eo(t / .22)
            xa, xb = x0 + an * ini + an * .9, x0 + an * len(codigo) - an * .9
            tira = Image.new("RGBA", (int((xb - xa) * u) + 4, int(f.size * .92)), (10, 10, 10, 255))
            if u > .9:
                ft = ajustar(tapa, "b", 84, tira.width - 30, peso="Bold Condensed")
                _txt(ImageDraw.Draw(tira), (tira.width / 2, tira.height / 2), tapa, ft, ROJO, "mm", 255)
            tira = tira.rotate(-2, expand=True, resample=Image.BICUBIC)
            im.alpha_composite(tira, (int(xa), int(cy - tira.height / 2)))
        return C._salida(im, dt, dur)
    return fn


# ------------------------------------------------------------------ 4. el nombre es un lugar
_PAIS = None


def _paises():
    global _PAIS
    if _PAIS is None:
        gj = json.load(open(os.path.join(RAIZ, "videos", "historia_china", "datos", "ne_50m_admin_0_countries.geojson"), encoding="utf-8"))
        _PAIS = []
        for ft in gj["features"]:
            g = ft["geometry"]
            for p in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
                _PAIS.append(p[0])
    return _PAIS


def _mapa(lat, lon, grados, w, h):
    """Países de Natural Earth en verde de radar, `grados` de ancho, centrado en el punto."""
    S = 2
    im = Image.new("RGB", (w * S, h * S), (6, 20, 24))
    d = ImageDraw.Draw(im)
    k = w * S / grados
    c = math.cos(math.radians(lat))
    P = lambda o, a: ((o - lon) * k + w * S / 2, h * S / 2 - (a - lat) * k / c)
    paso = 30 if grados > 100 else 10 if grados > 30 else 1
    for ring in _paises():
        q = [P(*p[:2]) for p in ring]
        xs, ys = [p[0] for p in q], [p[1] for p in q]
        if max(xs) < 0 or min(xs) > w * S or max(ys) < 0 or min(ys) > h * S:
            continue
        d.polygon(q, fill=(22, 62, 54))
        d.line(q + q[:1], fill=(96, 190, 150), width=3)
    for g in range(-180, 181, paso):
        x = P(g, 0)[0]
        d.line([(x, 0), (x, h * S)], fill=(38, 84, 80), width=1)
        if abs(g) <= 90:
            y = P(0, g)[1]
            d.line([(0, y), (w * S, y)], fill=(38, 84, 80), width=1)
    return im.resize((w, h), Image.LANCZOS)


def coordenadas(piezas, resultado, lat, lon, lugar, sello="TEORÍA DE LOS FANS", titulo="¿Y SI ES UNA DIRECCIÓN?", w=1700, h=880, rotulos=(("INDIA", 30.45, 77.0), ("CHINA", 31.95, 81.6))):
    """`piezas` = [(arriba, abajo)]: p. ej. ("J", "10"); las que no cambian llevan abajo None. marca 0 = caen los números;
    marca 1 = se arma `resultado`; marca 2 = el mapa viaja al punto; marca 3 = `sello`."""
    base, M = C._cristal(w, h, alfa=.95)
    mw, mh = w - 40, h - 330
    niveles = [150, 60, 24, 9]
    mapas = [_mapa(lat, lon, g, mw, mh) for g in niveles]
    tot = sum(max(1, len(a)) for a, _ in piezas)
    f = fuente("b", 120, "Bold Condensed")
    fT, fR, fL = fuente("mb", 32), ajustar(resultado, "b", 96, w - 100, peso="Bold Condensed"), fuente("b", 70, "Bold Condensed")
    fs = ajustar(sello, "b", 60, 700, peso="Bold Condensed")

    def fn(dt, dur, marcas):
        mk = C._llena(marcas, 4, t0=.8, paso=1.4)
        im = base.copy()
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        a = _eo(dt / .3)
        C._escuadras(d, M, M, M + w, M + h, 235 * a, color=AMBAR)
        _txt(d, (M + 30, M + 40), titulo, fT, AMBAR, "lm", 255 * a)
        # el mapa: zoom continuo entre niveles
        z = max(0, min(1, (dt - mk[2]) / 1.5))
        z = z * z * (3 - 2 * z)
        g = niveles[0] * (niveles[-1] / niveles[0]) ** z
        n = max(i for i, v in enumerate(niveles) if v >= g - 1e-6)
        c = g / niveles[n]
        cw, ch = int(mw * c), int(mh * c)
        mp = mapas[n].crop(((mw - cw) // 2, (mh - ch) // 2, (mw + cw) // 2, (mh + ch) // 2)).resize((mw, mh), Image.BILINEAR).convert("RGBA")
        mp.putalpha(int(255 * a))
        X0, Y0 = M + 20, M + h - mh - 20
        capa.alpha_composite(mp, (X0, Y0))
        cx, cy = X0 + mw / 2, Y0 + mh / 2
        if dt >= mk[2]:
            q = 1 - _eo((dt - mk[2]) / 1.3)
            xx, yy = cx + q * 620, cy - q * 180
            d.line([(X0, yy), (X0 + mw, yy)], fill=ROJO + (190,), width=3)
            d.line([(xx, Y0), (xx, Y0 + mh)], fill=ROJO + (190,), width=3)
            r = 30 + 200 * q
            d.ellipse((xx - r, yy - r, xx + r, yy + r), outline=ROJO + (255,), width=6)
            if z >= .85:
                k = mw / g
                for (nom, la, lo) in rotulos:
                    X, Y = cx + (lo - lon) * k, cy - (la - lat) * k / math.cos(math.radians(lat))
                    if X0 + 60 < X < X0 + mw - 60 and Y0 + 30 < Y < Y0 + mh - 30:
                        _txt(d, (X, Y), nom, fuente("b", 46, "Bold Condensed"), (150, 226, 190), "mm", 255 * min(1, (z - .85) / .15), track=8)
            if z >= 1:
                p = ((dt - mk[2]) * .9) % 1
                d.ellipse((cx - 30 - 120 * p, cy - 30 - 120 * p, cx + 30 + 120 * p, cy + 30 + 120 * p), outline=ROJO + (int(230 * (1 - p)),), width=5)
                d.ellipse((cx - 11, cy - 11, cx + 11, cy + 11), fill=ROJO + (255,))
                an = C._ancho(lugar, fL)
                d.rectangle((cx + 60, cy - 130, cx + 96 + an, cy - 46), fill=ROJO + (255,))
                _txt(d, (cx + 78, cy - 88), lugar, fL, BLANCO, "lm", 255)
        # el nombre arriba
        y = M + 150
        t1 = dt - mk[1]
        if t1 < 0:
            anchos = [max(C._ancho(p, f), C._ancho(q or "", f)) + 34 for p, q in piezas]
            x = M + (w - sum(anchos)) / 2
            for i, ((p, q), aw) in enumerate(zip(piezas, anchos)):
                t = dt - mk[0] - i * .06
                cxp = x + aw / 2
                if q and t > 0:
                    v = min(1, t / .35)
                    _txt(d, (cxp, y - v * 90), p, f, GRIS, "mm", 255 * (1 - v))
                    _txt(d, (cxp, y + (1 - _eo(v)) * 80), q, f, AMBAR, "mm", 255 * v)
                else:
                    _txt(d, (cxp, y), p, f, BLANCO, "mm", 255 * a)
                    if q:
                        d.rectangle((cxp - aw / 2 + 8, y - 68, cxp + aw / 2 - 8, y + 68), outline=AMBAR + (int(255 * a),), width=4)
                x += aw
        else:
            _txt(d, (M + w / 2, y), resultado, fR, AMBAR, "mm", 255 * _eo(t1 / .25))
            if t1 < .15:
                d.rectangle((M, y - 80, M + w, y + 80), fill=(255, 255, 255, int(150 * (1 - t1 / .15))))
        t3 = dt - mk[3]
        if t3 >= 0:
            u = _reb(t3 / .35)
            an = C._ancho(sello, fs)
            s = Image.new("RGBA", (int(an) + 80, 110), (0, 0, 0, 0))
            ds = ImageDraw.Draw(s)
            ds.rectangle((4, 4, s.width - 5, 105), fill=(12, 8, 8, 235), outline=AMBAR + (255,), width=7)
            _txt(ds, (s.width / 2, 55), sello, fs, AMBAR, "mm", 255)
            s = s.resize((max(1, int(s.width * u)), max(1, int(s.height * u)))).rotate(4, expand=True, resample=Image.BICUBIC)
            capa.alpha_composite(s, (int(M + w - 60 - s.width), int(M + h - 60 - s.height)))
        im.alpha_composite(capa)
        return C._salida(im, dt, dur)
    return fn


# ------------------------------------------------------------------ 5. el horno
def microondas(etiqueta="microwavegun_zm", segundos=5, listo="LISTO", foto=None, w=1240, h=640):
    """Microondas de cocina: por la ventana se ve `foto` girando en el plato; cuenta atrás en verde; marca 0 = arranca; marca 1 = 0:00, timbre y `listo`."""
    M = 40
    base = Image.new("RGBA", (w + 80, h + 80), (0, 0, 0, 0))
    d0 = ImageDraw.Draw(base)
    d0.rounded_rectangle((M, M, M + w, M + h), 34, fill=(196, 198, 194, 255), outline=(60, 62, 62, 255), width=6)
    d0.rounded_rectangle((M + 14, M + 14, M + w - 14, M + h - 14), 26, outline=(236, 238, 234, 255), width=4)
    vx0, vy0, vx1, vy1 = M + 46, M + 50, M + w - 380, M + h - 60
    d0.rounded_rectangle((vx0 - 12, vy0 - 12, vx1 + 12, vy1 + 12), 26, fill=(34, 36, 38, 255))
    d0.rectangle((vx1 + 34, vy0 - 6, vx1 + 62, vy1 + 6), fill=(120, 122, 120, 255), outline=(60, 60, 60, 255), width=3)     # manija
    px = vx1 + 96
    pw = M + w - 40 - px
    d0.rounded_rectangle((px, vy0, px + pw, vy0 + 118), 12, fill=(6, 16, 10, 255), outline=(40, 44, 40, 255), width=4)
    fb = fuente("b", 34, "Bold Condensed")
    bw = (pw - 24) / 3
    for i, s in enumerate(["1", "2", "3", "4", "5", "6", "7", "8", "9"]):
        x, y = px + (i % 3) * (bw + 12), vy0 + 142 + (i // 3) * 74
        d0.rounded_rectangle((x, y, x + bw, y + 60), 10, fill=(226, 228, 224, 255), outline=(120, 122, 120, 255), width=3)
        d0.text((x + bw / 2, y + 30), s, font=fb, fill=(50, 52, 52, 255), anchor="mm")
    d0.rounded_rectangle((px, vy0 + 370, px + pw, vy0 + 436), 10, fill=(60, 150, 80, 255), outline=(30, 80, 44, 255), width=4)
    _txt(d0, (px + pw / 2, vy0 + 403), "INICIO", fuente("b", 42, "Bold Condensed"), BLANCO, "mm", 255)
    fR = fuente("mb", 84)
    fE = ajustar(etiqueta, "mb", 46, vx1 - vx0 - 60)
    fi = _recorta(foto) if foto else None
    W, H = vx1 - vx0, vy1 - vy0
    lisa = bool(fi) and fi.getextrema()[3][0] > 200                        # foto sin recortar: llena la ventana en vez de girar en el plato
    if lisa:
        fi = _cubre(fi, int(W * 1.2), int(H * 1.2))
    elif fi:
        fi = _cabe(fi, int(W * .62), int(H * .72))
    mv = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mv).rounded_rectangle((0, 0, W - 1, H - 1), 16, fill=255)
    malla = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dm = ImageDraw.Draw(malla)
    for yy in range(4, H, 12):
        for xx in range(4 + (yy // 12 % 2) * 6, W, 12):
            dm.ellipse((xx - 2, yy - 2, xx + 2, yy + 2), fill=(0, 0, 0, 80))

    def fn(dt, dur, marcas):
        mk = C._llena(marcas, 2, t0=.6, paso=2.4)
        im = base.copy()
        prend = mk[0] <= dt < mk[1]
        fin = dt >= mk[1]
        v = Image.new("RGBA", (W, H), (20, 18, 14, 255))
        dv = ImageDraw.Draw(v)
        if prend or fin:
            k = 1 if prend else .5
            g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(g).ellipse((W * .02, -H * .1, W * .98, H * 1.1), fill=(255, 196, 90, int(150 * k)))
            v.alpha_composite(g.filter(ImageFilter.GaussianBlur(60)))
            dv = ImageDraw.Draw(v)
        if lisa:
            t = max(0, min(dt, mk[1]) - mk[0])
            q = min(1, t / max(.3, mk[1] - mk[0]))
            z = 1.2 - .2 * q                                               # se acerca y tiembla mientras calienta
            cw, ch = int(W * z), int(H * z)
            tx = int((fi.width - cw) / 2 + (4 * q * math.sin(dt * 47) if prend else 0))
            p = fi.crop((max(0, tx), (fi.height - ch) // 2, max(0, tx) + cw, (fi.height - ch) // 2 + ch)).resize((W, H), Image.BILINEAR)
            luz = .45 if dt < mk[0] else 1 + .15 * math.sin(dt * 9) if prend else .9
            p = p.point(lambda c: min(255, int(c * luz)))
            p.putalpha(255)
            v.alpha_composite(p)
            if prend or fin:
                v.alpha_composite(Image.new("RGBA", (W, H), (255, 176, 60, int(90 * (q if prend else .4)))))
            dv = ImageDraw.Draw(v)
        else:
            dv.ellipse((W * .14, H * .74, W * .86, H * .94), fill=(110, 116, 112, 255), outline=(200, 206, 200, 255), width=4)
        if fi and not lisa:
            t = max(0, min(dt, mk[1]) - mk[0])
            gi = math.cos(t * 2.4)
            inf = 1 + .22 * min(1, t / max(.3, mk[1] - mk[0]))             # se va inflando
            p = fi.resize((max(6, int(fi.width * max(.25, abs(gi)) * inf)), int(fi.height * inf)), Image.BILINEAR)
            if gi < 0:
                p = p.transpose(Image.FLIP_LEFT_RIGHT)
            v.alpha_composite(p, (max(0, int(W / 2 - p.width / 2)), max(0, int(H * .84 - p.height))))
        v.alpha_composite(malla)
        dv = ImageDraw.Draw(v)
        dv.rectangle((0, H - 74, W, H), fill=(6, 8, 8, 235))
        n = int(len(etiqueta) * min(1, max(0, dt - .15) / .5))
        _txt(dv, (W / 2, H - 37), etiqueta[:n], fE, VERDE, "mm", 255)
        v.putalpha(mv)
        im.alpha_composite(v, (vx0, vy0))
        d = ImageDraw.Draw(im)
        q = segundos * (1 - max(0, min(1, (dt - mk[0]) / max(.3, mk[1] - mk[0]))))
        tx = listo if fin and (dt * 3) % 1 < .6 else "0:00" if fin else f"0:{math.ceil(q):02d}"
        ft = fR if tx != listo else ajustar(listo, "mb", 84, pw - 30)
        _txt(d, (px + pw / 2, vy0 + 60), tx, ft, VERDE if not fin else AMBAR, "mm", 255)
        if fin:                                                            # timbre: ondas que salen del tablero
            t = dt - mk[1]
            for i in range(3):
                r = 150 + (t - i * .14) * 420
                if 150 < r < 300:
                    d.arc((px + pw / 2 - r, vy0 + 60 - r, px + pw / 2 + r, vy0 + 60 + r), -60, 60, fill=AMBAR + (int(255 * (1 - (r - 150) / 150)),), width=8)
            if t < .4:
                im = ImageChops.offset(im, int(7 * math.sin(t * 80) * (1 - t / .4)), 0)
        return C._salida(im, dt, dur)
    return fn


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    V = os.path.join(RAIZ, "videos", "cod_armas_secretas", "pegatinas", "_orig") + os.sep
    PAP = os.path.join(RAIZ, "videos", "cod_prohibidos", "pegatinas", "packapunch.png")
    P = [("forja", forja("HS-10", ["TYPHOID", "& MARY"], None, PAP, nota="LA ESCOPETA SE PARTE EN DOS"), (1.0, 2.0, 3.0), 5, (.7, 1.3, 2.1, 4)),
         ("banco", banco(V + "Thundergun__Thunder_Gun.png", [(.385, .47, "«Остережение: большой плохой волк»", "PRECAUCIÓN: LOBO FEROZ")], lleno=True, radio=225, aumento=1.6), (1.0,), 5, (.6, 1.15, 1.5, 3)),
         ("banco2", banco(V + "KT-4__KT-4_ConceptArt_BO3.jpg", [(.735, .36, "解毒薬", "ANTÍDOTO")], lleno=True), (1.0,), 5, (3,)),
         ("leet", leet("C-3000 b1at-ch35", "", [(8, "i"), (14, "e"), (15, "s")]), (1, 1.6, 2.2, 2.6), 5, (.6, 1.12, 2.3, 4)),
         ("coord", coordenadas([("31", None), ("-", None), ("79", None), ("J", "10"), ("G", "7"), ("b", "2"), ("215", None)], "31° 10.72' N   ·   79° 2.15' E", 31.179, 79.036, "HIMALAYA"), (1, 2, 3, 5), 7, (.6, 1.3, 2.6, 3.7, 6)),
         ("micro", microondas(foto=V + "Wave_Gun__Max_Wave_Gun_firing_third_person_BO3.jpg"), (.6, 3), 5, (.4, 1.5, 2.6, 3.2))]
    filas = []
    for n, fn, mk, dur, ts in P:
        for t in ts:
            a = np.asarray(fn(t, dur, list(mk)))
            im = Image.fromarray(a[..., [2, 1, 0, 3]].copy(), "RGBA")
            f = Image.new("RGBA", im.size, (92, 104, 88, 255))
            f.alpha_composite(im)
            f.thumbnail((600, 340))
            filas.append((f"{n} {t}", f.convert("RGB")))
    H = Image.new("RGB", (1840, 360 * math.ceil(len(filas) / 3)))
    d = ImageDraw.Draw(H)
    for i, (n, f) in enumerate(filas):
        H.paste(f, (i % 3 * 613, i // 3 * 360 + 16))
        d.text((i % 3 * 613 + 4, i // 3 * 360 + 2), n, fill="yellow")
    s = os.path.join(RAIZ, "nucleo", "previews", "mg_cod_armas.jpg")
    H.save(s, quality=86)
    print(s, H.size)
