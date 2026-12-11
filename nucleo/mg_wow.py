# -*- coding: utf-8 -*-
"""MOTION GRAPHICS «interfaz de WoW» por código (Crónicas de Warcraft). Sustituye a los de Remotion del sistema viejo
(`C:\\googleimagenes\\holavideo\\src\\Composition_mg_wow.tsx`, aprobados por el usuario el 11-oct-2026): panel azul noche con
borde dorado, título serif oro, casillas con íconos reales de WoW, números que corren y el remate en verde; entra con rebote
y sale fundido. Regla de canal: 3 por video, en momentos con una cifra o comparación que se entienda mejor animada.
CERO cifras inventadas: el MG solo muestra números que el guion ya dice.

Uso desde videos/<v>/efectos.py (FX `mg` de nucleo/secuencia_fx.py):
    import mg_wow as M
    FX = [dict(tipo="mg", fn=M.filas("FOGATAS", [("Básica", 3, ["spell_fire_fire"]), ...]),
               de="La fogata básica", a=("experto diez|fin", 2.0), marcas=["tres muebles", "oficial cinco", "experto diez"],
               y=.80, sale=.4)]
`marcas` son anclas de la voz; cada fábrica dice qué hace en cada una. Íconos = nombres de Wowhead (wow.zamimg.com), se
guardan en nucleo/datos/iconos_wow/.
  filas(titulo, [(etiqueta, n, íconos), ...])       casillas que se llenan, una fila por marca (cuántos caben en cada cosa)
  grupos(titulo, [(n, ícono, rótulo, color), ...])  una fila de íconos partida en grupos que se encienden con cada marca;
                                                     un grupo con rótulo None se queda apagado con «?» (lo que falta)
  contadores(titulo, [(ícono, etiqueta, valor, i_ini, i_fin), ...], remate=(texto, i))   números que corren de 0 al valor
                                                     entre dos marcas; el remate sale en verde en su marca
  (más abajo, por video: runas/linaje/cadena/consola · ruta/forja/sorteo · paradero/simon/franquicia · altares/apariciones)
"""
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ORO, ORO_T, VERDE, BLANCO, GRIS = (201, 162, 39), (255, 209, 0), (30, 255, 0), (255, 255, 255), (140, 140, 150)
_FD = [os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "Windows", "Fonts"), "C:/Windows/Fonts"]
_FUENTES = dict(serif=("georgiab.ttf",), sans=("Poppins-SemiBold.ttf", "segoeuib.ttf"), negra=("Poppins-Black.ttf", "seguibl.ttf"))
_fc, _ic, _bc = {}, {}, {}


def fuente(nombre, tam):
    if (nombre, tam) not in _fc:
        r = next((os.path.join(c, n) for n in _FUENTES[nombre] for c in _FD if os.path.exists(os.path.join(c, n))),
                 "C:/Windows/Fonts/segoeuib.ttf")
        _fc[(nombre, tam)] = ImageFont.truetype(r, tam)
    return _fc[(nombre, tam)]


def icono(nombre, tam, apagado=False):
    k = (nombre, tam, apagado)
    if k not in _ic:
        d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "datos", "iconos_wow")
        r = os.path.join(d, nombre.lower() + ".jpg")
        if not os.path.exists(r):
            import requests
            os.makedirs(d, exist_ok=True)
            x = requests.get(f"https://wow.zamimg.com/images/wow/icons/large/{nombre.lower()}.jpg", timeout=30)
            x.raise_for_status()
            open(r, "wb").write(x.content)
        im = Image.open(r).convert("RGBA").resize((tam, tam), Image.LANCZOS)
        if apagado:                                   # gris y medio transparente: lo que aún no se consigue
            g = im.convert("L").convert("RGBA")
            g.putalpha(110)
            im = g
        _ic[k] = im
    return _ic[k]


def _pop(dt, dur=0.35):
    if dt <= 0:
        return 0.0
    u = dt / dur
    return 1.0 if u >= 1.6 else 1 - math.exp(-6 * u) * math.cos(9 * u)


def _eo(u):
    u = max(0.0, min(1.0, u))
    return 1 - (1 - u) ** 3


def _texto(d, xy, s, f, color, ancla="la", alfa=255):
    a = int(max(0, min(255, alfa)))
    if a <= 0:
        return
    d.text((xy[0] + 2, xy[1] + 3), s, font=f, fill=(0, 0, 0, int(a * .8)), anchor=ancla)
    d.text(xy, s, font=f, fill=tuple(color) + (a,), anchor=ancla)


def _base(w, h, titulo):
    """Panel con sombra, degradado azul noche, doble borde dorado y título con adornos (se calcula una vez)."""
    k = (w, h, titulo)
    if k not in _bc:
        M = 26
        im = Image.new("RGBA", (w + 2 * M, h + 2 * M), (0, 0, 0, 0))
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((M + 6, M + 14, M + w - 6, M + h + 8), 18, fill=(0, 0, 0, 200))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
        g = Image.new("RGBA", (w, h))
        gd = ImageDraw.Draw(g)
        for y in range(h):
            q = y / h
            gd.line([(0, y), (w, y)], fill=(int(20 - 9 * q), int(27 - 12 * q), int(68 - 26 * q), 240))
        mask = Image.new("L", (w, h), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), 16, fill=255)
        im.paste(g, (M, M), mask)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((M, M, M + w - 1, M + h - 1), 16, outline=ORO + (255,), width=4)
        d.rounded_rectangle((M + 8, M + 8, M + w - 9, M + h - 9), 11, outline=ORO + (70,), width=1)
        if titulo:
            f = fuente("serif", 40)
            cx, cy = M + w / 2, M + 46
            _texto(d, (cx, cy), titulo, f, ORO_T, "mm")
            mitad = d.textlength(titulo, font=f) / 2
            for s in (-1, 1):                         # adornos: línea y rombo a cada lado del título
                x0, x1 = cx + s * (mitad + 22), cx + s * (mitad + 150)
                d.line([(x0, cy), (x1, cy)], fill=ORO + (200,), width=2)
                d.polygon([(x0, cy - 6), (x0 + s * 6, cy), (x0, cy + 6), (x0 - s * 6, cy)], fill=ORO_T + (255,))
        _bc[k] = (im, M)
    im, M = _bc[k]
    return im.copy(), M


def _casilla(im, d, x, y, t, ico, u, apagado=False):
    """Casilla de inventario; u = s desde que se llenó (None = vacía)."""
    d.rounded_rectangle((x, y, x + t, y + t), 7, fill=(4, 6, 18, 235), outline=(95, 82, 45, 255), width=2)
    if u is None or u <= 0:
        return
    s = _pop(u, .3)
    tt = max(2, int((t - 8) * s))
    ic = icono(ico, t - 8, apagado)
    if tt != t - 8:
        ic = ic.resize((tt, tt), Image.BILINEAR)
    im.alpha_composite(ic, (int(x + t / 2 - tt / 2), int(y + t / 2 - tt / 2)))
    if not apagado:
        d.rounded_rectangle((x, y, x + t, y + t), 7, outline=ORO + (255,), width=2)


def _salida(im, dt):
    s = _pop(dt, .45)
    if s <= 0.02:
        return np.zeros((2, 2, 4), np.uint8)
    if abs(s - 1) > .004:
        im = im.resize((max(2, int(im.width * s)), max(2, int(im.height * s))), Image.BILINEAR)
    return np.array(im)[..., [2, 1, 0, 3]].copy()


def filas(titulo, filas_, ancho=1240):
    """filas_ = [(etiqueta, n, [íconos]), ...]: todas las casillas se ven vacías desde el inicio; la fila k se llena en la
    marca k (una casilla cada 0,06 s) y su número corre hasta n; el número de la última fila sale en verde."""
    T, G = 64, 12
    alto_fila = T + 18
    h = 96 + len(filas_) * alto_fila + 20
    # 11-nov-2026 (el usuario: «está mal acomodado»): la columna de casillas empieza DESPUÉS de la etiqueta más larga
    # (antes iba fija en x=320 y las etiquetas largas quedaban debajo de las casillas). Si no cabe, se achica la letra.
    n_max = max(n for _, n, _ in filas_)
    ancho_cas = n_max * (T + G) - G
    libre = ancho - 40 - 36 - ancho_cas - 150          # margen izq · hueco · casillas · columna del número
    _d0 = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    tam_et = 34
    while tam_et > 20 and max(_d0.textlength(et, font=fuente("sans", tam_et)) for et, _, _ in filas_) > libre:
        tam_et -= 2
    x_cas = 40 + max(_d0.textlength(et, font=fuente("sans", tam_et)) for et, _, _ in filas_) + 36

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        for k, (et, n, icos) in enumerate(filas_):
            tk = marcas[k] if k < len(marcas) else 0.6 + k * 0.8
            y = M + 92 + k * alto_fila
            lleno = dt >= tk
            _texto(d, (M + 40, y + T / 2), et, fuente("sans", tam_et), BLANCO if lleno else GRIS, "lm")
            for i in range(n):
                _casilla(im, d, int(M + x_cas + i * (T + G)), y, T, icos[i % len(icos)], dt - tk - i * .06 if lleno else None)
            if lleno:
                v = min(n, 1 + int((dt - tk) / .06))
                ult = k == len(filas_) - 1
                _texto(d, (M + ancho - 44, y + T / 2), str(v), fuente("serif", 58), VERDE if ult and v == n else ORO_T, "rm")
        return _salida(im, dt)
    return fn


def grupos(titulo, grupos_, ancho=1560):
    """grupos_ = [(n, ícono, rótulo, color), ...] en una sola fila de íconos de 60 px; el grupo k se enciende en la marca k
    (uno cada 0,07 s) y pone su rótulo debajo. rótulo None = se queda apagado con «?»."""
    T, G, GG = 60, 10, 40
    total = sum(g[0] for g in grupos_)
    w_ico = total * T + (total - len(grupos_)) * G + (len(grupos_) - 1) * GG
    h = 96 + T + 74

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        x, y, km = M + (ancho - w_ico) / 2, M + 92, 0
        for n, ico, rot, color in grupos_:
            x0 = x
            if rot is None:
                for i in range(n):
                    _casilla(im, d, int(x), y, T, ico, 1.0, apagado=True)
                    _texto(d, (x + T / 2, y + T / 2), "?", fuente("serif", 40), ORO_T, "mm", 140 + 115 * (.5 + .5 * math.sin(dt * 4)))
                    x += T + G
                x += GG - G
                continue
            tk = marcas[km] if km < len(marcas) else 0.6 + km
            km += 1
            for i in range(n):
                u = dt - tk - i * .07
                _casilla(im, d, int(x), y, T, ico, 1.0, apagado=True)
                if u > 0:
                    _casilla(im, d, int(x), y, T, ico, u)
                x += T + G
            x -= G
            if dt >= tk + n * .07:
                a = 255 * _eo((dt - tk - n * .07) / .3)
                _texto(d, ((x0 + x) / 2, y + T + 36), rot, fuente("sans", 30), color, "mm", a)
                d.line([(x0 + 6, y + T + 12), (x - 6, y + T + 12)], fill=tuple(color) + (int(a * .7),), width=3)
            x += GG
        return _salida(im, dt)
    return fn


def contadores(titulo, filas_, remate=None, ancho=1180):
    """filas_ = [(ícono, etiqueta, valor, i_ini, i_fin), ...]: la fila aparece en la marca i_ini (None = desde el inicio) y su
    número corre de 0 a `valor`, frenando, hasta la marca i_fin. remate = (texto, i_marca): en verde, con destello."""
    T = 72
    alto_fila = T + 22
    h = 96 + len(filas_) * alto_fila + (70 if remate else 10)

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        for k, (ico, et, valor, i0, i1) in enumerate(filas_):
            t0 = marcas[i0] if i0 is not None else 0.0
            t1 = marcas[i1] if i1 is not None else t0 + 2.5
            if dt < t0:
                continue
            y = M + 92 + k * alto_fila
            a = 255 * _eo((dt - t0) / .3)
            _casilla(im, d, M + 40, y, T, ico, dt - t0)
            _texto(d, (M + 40 + T + 26, y + T / 2), et, fuente("sans", 34), BLANCO, "lm", a)
            u = (dt - t0) / max(.3, t1 - t0)
            v = valor if u >= 1 else int(round(valor * (1 - (1 - max(0.0, u)) ** 2.2)))
            listo = u >= 1
            f = fuente("serif", 70 if listo else 64)
            _texto(d, (M + ancho - 46, y + T / 2), str(max(v, 0)), f, ORO_T if not listo else BLANCO, "rm", a)
        if remate and len(marcas) > remate[1] and dt >= marcas[remate[1]]:
            u = dt - marcas[remate[1]]
            s = _pop(u, .35)
            f = fuente("negra", max(8, int(46 * s)))
            _texto(d, (M + ancho / 2, M + h - 44), remate[0], f, VERDE, "mm")
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ pantalla completa (18-oct-2026, petición del usuario)
def pantalla(ruta, zoom=(1.0, 1.10), pan=(0.0, 0.0, 0.0, 0.0), W=1920, H=1080, oscuro=0.0):
    """Imagen REAL a cuadro entero con movimiento lento (zoom de zoom[0] a zoom[1] y paneo de (x0, y0) a (x1, y1), -1..1 del
    margen que deja el zoom) para el FX `pantalla`: cuando el clip de fondo no enseña lo que la curiosidad necesita ver
    (el Portal Oscuro apagado, la Muralla de Cringris...). Si la imagen no es apaisada (arte vertical, carta), va entera al
    centro sobre ella misma desenfocada y oscurecida. `oscuro` (0..1) apaga un poco la imagen para que lean las pegatinas.
    Fundidos: `entra=`/`sale=` del FX."""
    import cv2
    zm = max(zoom)
    bw, bh = int(W * zm), int(H * zm)
    im = Image.open(ruta).convert("RGB")

    def cubrir(img, w, h):
        e = max(w / img.width, h / img.height)
        r = img.resize((max(w, int(img.width * e + .5)), max(h, int(img.height * e + .5))), Image.LANCZOS)
        return r.crop(((r.width - w) // 2, (r.height - h) // 2, (r.width - w) // 2 + w, (r.height - h) // 2 + h))

    if im.width / im.height < 1.45:                    # vertical o casi cuadrada: entera, sobre su propio fondo desenfocado
        base = cubrir(im, bw, bh).filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * .42))
        e = bh * .92 / im.height
        fg = im.resize((int(im.width * e), int(im.height * e)), Image.LANCZOS)
        x, y = (bw - fg.width) // 2, (bh - fg.height) // 2
        sombra = Image.new("L", base.size, 0)
        ImageDraw.Draw(sombra).rectangle((x + 14, y + 20, x + fg.width + 14, y + fg.height + 20), fill=170)
        base.paste((0, 0, 0), (0, 0), sombra.filter(ImageFilter.GaussianBlur(22)))
        base.paste(fg, (x, y))
    else:
        base = cubrir(im, bw, bh)
    arr = np.array(base)[..., ::-1].copy()
    if oscuro:
        arr = (arr * (1 - oscuro)).astype(np.uint8)

    def fn(dt, dur, marcas):
        u = min(1.0, max(0.0, dt / max(dur, .1)))
        u = u * u * (3 - 2 * u)
        z = zoom[0] + (zoom[1] - zoom[0]) * u
        px, py = pan[0] + (pan[2] - pan[0]) * u, pan[1] + (pan[3] - pan[1]) * u
        s = z / zm                                     # píxeles de salida por píxel de la base
        hx, hy = (bw - W / s) / 2, (bh - H / s) / 2    # margen que deja el zoom a cada lado
        cx, cy = bw / 2 + px * hx, bh / 2 + py * hy
        M = np.float32([[s, 0, W / 2 - s * cx], [0, s, H / 2 - s * cy]])
        f = cv2.warpAffine(arr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        return np.dstack([f, np.full((H, W), 255, np.uint8)])
    return fn


# ------------------------------------------------------------------ MG nuevos de `wow_curiosidades_kalimdor` (21-oct-2026)
# Regla del 19-oct (MG NUEVOS por guion): diseñados para ESE guion, pero genéricos para que otro video los use si de verdad
# cuentan mejor su escena. Retratos = imágenes reales (pegatinas de Wowpedia) en medallón dorado.
#   runas(titulo, n, ico_runa, ico_agua, origen, rotulo_medio, remate)   cadena de suministro: n runas que se apagan
#   linaje(madre, padre, hijos, titulo, rotulo_final)                    pareja -> hijos que se vuelven contra el padre
#   cadena(titulo, [(img, l1, l2, rojo), ...], remate)                    causa -> efecto en medallones con flechas
#   consola(titulo, [(etiqueta, estado, color, i), ...], sellos)          terminal titán que teclea su veredicto + sellos
ROJO, CIAN = (235, 45, 40), (120, 205, 255)
_mc = {}


def _medallon(ruta, r, gris=False):
    """Retrato real recortado en círculo (cuadrado de arriba si es vertical: ahí suele estar la cara) con aro dorado."""
    k = (ruta, r, gris)
    if k not in _mc:
        im = Image.open(ruta).convert("RGBA")
        lado = min(im.size)
        x0 = (im.width - lado) // 2
        y0 = 0 if im.height > im.width else (im.height - lado) // 2
        im = im.crop((x0, y0, x0 + lado, y0 + lado)).resize((2 * r, 2 * r), Image.LANCZOS)
        fondo = Image.new("RGBA", im.size, (10, 14, 34, 255))
        fondo.alpha_composite(im)
        im = fondo.convert("L").convert("RGBA") if gris else fondo
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
        out = Image.new("RGBA", (2 * r + 12, 2 * r + 12), (0, 0, 0, 0))
        out.paste(im, (6, 6), m)
        d = ImageDraw.Draw(out)
        d.ellipse((2, 2, 2 * r + 9, 2 * r + 9), outline=ORO + (255,), width=5)
        d.ellipse((10, 10, 2 * r + 1, 2 * r + 1), outline=ORO + (90,), width=1)
        _mc[k] = out
    return _mc[k]


def _pegar(im, sub, cx, cy, s=1.0, alfa=1.0):
    """Pega `sub` centrado en (cx, cy), escalado s y con opacidad alfa."""
    if s <= 0.02 or alfa <= 0.01:
        return
    if abs(s - 1) > .004:
        sub = sub.resize((max(2, int(sub.width * s)), max(2, int(sub.height * s))), Image.BILINEAR)
    if alfa < .99:
        sub = sub.copy()
        sub.putalpha(sub.getchannel("A").point(lambda v: int(v * alfa)))
    im.alpha_composite(sub, (int(cx - sub.width / 2), int(cy - sub.height / 2)))


def _mk(marcas, i, defecto):
    return marcas[i] if i < len(marcas) else defecto


def _sello(im, texto, cx, cy, u, color, tam=40, ang=-6, ancho_max=None):
    """Sello de goma que cae girado y rebota (u = s desde su marca). ancho_max: se achica hasta caber (2-dic-2026)."""
    if u <= 0:
        return
    f = fuente("negra", tam)
    tw = int(ImageDraw.Draw(im).textlength(texto, font=f))
    while ancho_max and tw + 60 > ancho_max and tam > 16:
        tam -= 2
        f = fuente("negra", tam)
        tw = int(ImageDraw.Draw(im).textlength(texto, font=f))
    capa = Image.new("RGBA", (tw + 60, tam + 44), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    d.rounded_rectangle((4, 4, capa.width - 5, capa.height - 5), 10, outline=color + (255,), width=5)
    d.text((capa.width / 2, capa.height / 2), texto, font=f, fill=color + (255,), anchor="mm")
    capa = capa.rotate(ang, expand=True, resample=Image.BICUBIC)
    s = 1.6 - .6 * _pop(u, .3)                         # cae desde grande
    _pegar(im, capa, cx, cy, s, _eo(u / .15))


def runas(titulo, n, ico_runa, ico_agua, origen, rotulo_medio, remate, ancho=1500):
    """Cadena de suministro hasta un jefe (c22: las 7 runas del Núcleo de Magma y el agua de Azshara).
    marca 0: aparecen las n runas ardiendo (halo que late) · 1: entra el agua por la izquierda con `origen` debajo y una línea
    punteada avanza hasta las runas · 2: `rotulo_medio` (p. ej. «CADA SEMANA») late sobre la línea · 3: las runas se apagan
    una a una (gris azulado + vapor) con el contador k/n y al final sale `remate` en verde."""
    T, G = 92, 20
    w_r = n * T + (n - 1) * G
    h = 96 + T + 170

    def fn(dt, dur, marcas):
        t0, t1, t2, t3 = _mk(marcas, 0, .3), _mk(marcas, 1, 2.5), _mk(marcas, 2, 4.5), _mk(marcas, 3, 6.5)
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        y = M + 124
        x0 = M + ancho - 50 - w_r
        halo = Image.new("RGBA", im.size, (0, 0, 0, 0))
        vapor = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dh, dv = ImageDraw.Draw(halo), ImageDraw.Draw(vapor)
        if dt >= t1:                                   # el agua y su camino
            u = dt - t1
            _pegar(im, icono(ico_agua, T), M + 56 + T / 2, y + T / 2, _pop(u))
            _texto(d, (M + 56 + T / 2, y + T + 34), origen, fuente("sans", 30), CIAN, "mm", 255 * _eo(u / .3))
            xa, xb = M + 56 + T + 18, x0 - 18
            xe = xa + (xb - xa) * _eo(u / 1.2)
            for xx in np.arange(xa, xe, 26):
                d.line([(xx, y + T / 2), (min(xx + 14, xe), y + T / 2)], fill=CIAN + (255,), width=5)
            if xe >= xb - 1:
                d.polygon([(xb, y + T / 2 - 11), (xb + 14, y + T / 2), (xb, y + T / 2 + 11)], fill=CIAN + (255,))
        if dt >= t2:
            u = dt - t2
            a = 255 * _eo(u / .3) * (.75 + .25 * math.sin(u * 5))
            _texto(d, ((M + 56 + T + x0) / 2, y + T / 2 - 34), rotulo_medio, fuente("negra", 30), ORO_T, "mm", a)
        apagadas = 0
        for i in range(n):                             # halos de las que arden (capa aparte, detrás)
            x = x0 + i * (T + G)
            if t0 + i * .08 <= dt < t3 + .3 + i * .32:
                lat = .55 + .45 * math.sin(dt * 7 + i * 1.3)
                for k in range(4, 0, -1):
                    rr = T * (.5 + k * .05)
                    dh.ellipse((x + T / 2 - rr, y + T / 2 - rr, x + T / 2 + rr, y + T / 2 + rr),
                               fill=(255, 110 + 25 * k, 20, int(40 * lat)))
        im.alpha_composite(halo.filter(ImageFilter.GaussianBlur(6)))
        for i in range(n):
            x = x0 + i * (T + G)
            ta, tz = t0 + i * .08, t3 + .3 + i * .32
            if dt < ta:
                d.rounded_rectangle((x, y, x + T, y + T), 9, fill=(4, 6, 18, 235), outline=(95, 82, 45, 255), width=2)
                continue
            if dt < tz:                                # ardiendo
                _casilla(im, d, x, y, T, ico_runa, dt - ta)
            else:                                      # apagada: gris azulado y vapor que sube
                apagadas += 1
                u = dt - tz
                _casilla(im, d, x, y, T, ico_runa, 1.0, apagado=True)
                d.rounded_rectangle((x, y, x + T, y + T), 9, outline=CIAN + (255,), width=3)
                for k in range(3):
                    v = (u * 1.4 + k * .33) % 1.0
                    rr = 7 + 10 * v
                    cx, cy = x + T / 2 + (k - 1) * 18, y - 4 - 26 * v
                    dv.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(230, 240, 255, int(120 * (1 - v) * _eo(u / .3))))
        im.alpha_composite(vapor)
        if dt >= t3:
            _texto(d, (x0 + w_r / 2, y + T + 34), f"{apagadas} / {n}", fuente("serif", 40),
                   VERDE if apagadas == n else BLANCO, "mm")
        tf = t3 + .3 + (n - 1) * .32 + .4
        if dt >= tf:
            s = _pop(dt - tf, .35)
            _texto(d, (x0 + w_r / 2, M + h - 34), remate, fuente("negra", max(8, int(40 * s))), VERDE, "mm")
        return _salida(im, dt)
    return fn


def linaje(madre, padre, hijos, titulo, rotulo_final, ancho=1500):
    """Pareja -> descendencia -> la descendencia se vuelve contra el padre (c18: Theradras + Zaetar = los centauros).
    madre/padre/hijos = (ruta_imagen, nombre, subtítulo). marca 0 madre · 1 padre · 2 lazo dorado entre ambos y línea que baja
    a los hijos · 3 flecha ROJA de los hijos al padre, el padre se vuelve gris y una cruz roja lo tacha · 4 `rotulo_final`."""
    R, h = 112, 700

    def fn(dt, dur, marcas):
        t = [_mk(marcas, i, .4 + i * 1.6) for i in range(5)]
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        pm, pp, ph = (M + 290, M + 250), (M + ancho - 290, M + 250), (M + ancho / 2, M + 500)
        mid = ((pm[0] + pp[0]) / 2, pm[1])
        if dt >= t[2]:                                 # lazo y descendencia
            u = _eo((dt - t[2]) / .6)
            for s in (-1, 1):
                xa = mid[0] + s * (mid[0] - pm[0] - R - 14)
                d.line([(xa, mid[1]), (xa + (mid[0] - xa) * u, mid[1])], fill=ORO_T + (255,), width=5)
            if u >= 1:
                d.ellipse((mid[0] - 14, mid[1] - 14, mid[0] + 14, mid[1] + 14), fill=ORO_T + (255,))
                u2 = _eo((dt - t[2] - .6) / .5)
                d.line([(mid[0], mid[1] + 14), (mid[0], mid[1] + 14 + (ph[1] - R - 30 - mid[1]) * u2)],
                       fill=ORO_T + (255,), width=5)
        roto = dt >= t[3]
        for (ruta, nom, sub), p, tk, gris in ((madre, pm, t[0], False), (padre, pp, t[1], roto), (hijos, ph, t[2] + 1.0, False)):
            if dt < tk:
                continue
            u = dt - tk
            _pegar(im, _medallon(ruta, R, gris), p[0], p[1], _pop(u))
            a = 255 * _eo(u / .3)
            if p is ph:                                # los hijos: nombre a la derecha del medallón
                _texto(d, (p[0] + R + 30, p[1] - 18), nom, fuente("sans", 34), BLANCO, "lm", a)
                _texto(d, (p[0] + R + 30, p[1] + 22), sub, fuente("sans", 25), ORO_T, "lm", a)
            else:
                _texto(d, (p[0], p[1] + R + 34), nom, fuente("sans", 34), BLANCO, "mm", a)
                _texto(d, (p[0], p[1] + R + 72), sub, fuente("sans", 25), ORO_T, "mm", a)
        if roto:                                       # traición: flecha roja hijos -> padre y cruz
            u = _eo((dt - t[3]) / .5)
            xa, ya = ph[0] + R * .75, ph[1] - R * .65
            xb, yb = pp[0] - R * .7, pp[1] + R * .75
            xe, ye = xa + (xb - xa) * u, ya + (yb - ya) * u
            d.line([(xa, ya), (xe, ye)], fill=ROJO + (255,), width=8)
            if u >= 1:
                ang = math.atan2(yb - ya, xb - xa)
                d.polygon([(xb + 18 * math.cos(ang), yb + 18 * math.sin(ang)),
                           (xb + 16 * math.cos(ang + 2.3), yb + 16 * math.sin(ang + 2.3)),
                           (xb + 16 * math.cos(ang - 2.3), yb + 16 * math.sin(ang - 2.3))], fill=ROJO + (255,))
                k = R * .8 * _eo((dt - t[3] - .5) / .35)
                d.line([(pp[0] - k, pp[1] - k), (pp[0] + k, pp[1] + k)], fill=ROJO + (255,), width=12)
                d.line([(pp[0] + k, pp[1] - k), (pp[0] - k, pp[1] + k)], fill=ROJO + (255,), width=12)
        if dt >= t[4]:
            _sello(im, rotulo_final, M + 270, M + 560, dt - t[4], ROJO, 44)
        return _salida(im, dt)
    return fn


def cadena(titulo, eslabones, remate=None, ancho=1640):
    """Causa -> efecto en medallones unidos por flechas (c02: Valstann -> Fandral -> Ragnaros).
    eslabones = [(ruta_imagen, línea1, línea2, rojo), ...]: el eslabón k aparece en la marca k y su flecha avanza desde el
    anterior; rojo=True = aro y texto en rojo. remate = (texto, i_marca): toda la cadena se tiñe de rojo y sale el texto."""
    R, n = 100, len(eslabones)
    h = 96 + 2 * R + 150 + (60 if remate else 0)

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        paso = (ancho - 2 * 215) / max(1, n - 1)
        cy = M + 100 + R
        tr = marcas[remate[1]] if remate and len(marcas) > remate[1] else None
        tinte = _eo((dt - tr) / .6) if tr is not None and dt >= tr else 0.0
        for k, (ruta, l1, l2, rojo) in enumerate(eslabones):
            tk = _mk(marcas, k, .4 + k * 1.5)
            if dt < tk:
                continue
            cx = M + 215 + k * paso
            u = dt - tk
            if k:                                      # flecha desde el anterior
                xa, xb = cx - paso + R + 22, cx - R - 30
                xe = xa + (xb - xa) * _eo(u / .45)
                q = max(tinte, 1.0 if rojo else 0.0)
                col = tuple(int(ORO_T[i] + (ROJO[i] - ORO_T[i]) * q) for i in range(3))
                d.line([(xa, cy), (xe, cy)], fill=col + (255,), width=6)
                if xe >= xb - 1:
                    d.polygon([(xb, cy - 14), (xb + 20, cy), (xb, cy + 14)], fill=col + (255,))
            ut = u - (.45 if k else 0)
            if ut <= 0:
                continue
            _pegar(im, _medallon(ruta, R), cx, cy, _pop(ut))
            if rojo or tinte > 0:
                q = 1.0 if rojo else tinte
                aro = tuple(int(ORO[i] + (ROJO[i] - ORO[i]) * q) for i in range(3))
                d.ellipse((cx - R - 9, cy - R - 9, cx + R + 9, cy + R + 9), outline=aro + (255,), width=6)
            a = 255 * _eo(ut / .3)
            _texto(d, (cx, cy + R + 40), l1, fuente("sans", 30), ROJO if rojo else BLANCO, "mm", a)
            _texto(d, (cx, cy + R + 76), l2, fuente("sans", 24), ORO_T, "mm", a)
        if tinte > 0:
            s = _pop(dt - tr, .35)
            _texto(d, (M + ancho / 2, M + h - 40), remate[0], fuente("negra", max(8, int(40 * s))), ROJO, "mm")
        return _salida(im, dt)
    return fn


def consola(titulo, lineas, sellos=(), ancho=1640):
    """Terminal de los titanes que teclea su veredicto (c01: el Vigía de Piedra de Norgannon ante la puerta de Uldum).
    lineas = [(etiqueta, estado, color, i_marca), ...]: la etiqueta se teclea (0,03 s por letra), puntos guía y el estado a
    la derecha en su color. sellos = [(texto, color, i_marca), ...]: caen como sellos de goma en fila abajo."""
    h = 96 + 30 + len(lineas) * 64 + (140 if sellos else 20)

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        f, fe = fuente("sans", 36), fuente("negra", 36)
        for k, (et, est, col, i) in enumerate(lineas):
            tk = _mk(marcas, i, .4 + k * 1.2)
            if dt < tk:
                continue
            y = M + 130 + k * 64
            nch = int((dt - tk) / .03)
            cursor = "_" if nch < len(et) + 8 and int(dt * 3) % 2 == 0 else ""
            _texto(d, (M + 60, y), "> " + et[:nch] + cursor, f, CIAN, "lm")
            if nch >= len(et):
                x0 = M + 60 + d.textlength("> " + et, font=f) + 16
                x1 = M + ancho - 60 - d.textlength(est, font=fe) - 16
                u = _eo((dt - tk - len(et) * .03) / .4)
                xx = x0
                while xx < x0 + (x1 - x0) * u:
                    d.ellipse((xx, y + 4, xx + 5, y + 9), fill=CIAN + (150,))
                    xx += 16
                if u >= 1:
                    _texto(d, (M + ancho - 60, y), est, fe, col, "rm", 255 * _eo((dt - tk - len(et) * .03 - .4) / .2))
        for k, (txt, col, i) in enumerate(sellos):
            if len(marcas) <= i:
                continue
            cx = M + ancho * (k + .5) / len(sellos)
            _sello(im, txt, cx, M + h - 76, dt - marcas[i], col, 28, ang=-5 + 4 * k)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ MG nuevos de `wow_objetos_raros` (22-oct-2026)
#   ruta(mapa, puntos, titulo, ...)   MAPA REAL del juego a cuadro entero (zona o continente de Wowhead Classic) con la ruta de
#                                     una cadena de misiones: pines numerados que salen en su marca, línea punteada dorada que se
#                                     dibuja de un paso al siguiente con un marcador que viaja, y una cámara que encuadra lo ya
#                                     visto. El último paso puede ser el objeto (ícono en medallón grande que late).
_mapc = {}


def _mapa(ruta, W, H, zmax):
    """Mapa escalado para cubrir W x H con resolución de sobra para el zoom máximo (se calcula una vez)."""
    k = (ruta, W, H, zmax)
    if k not in _mapc:
        im = Image.open(ruta).convert("RGB")
        e = max(W / im.width, H / im.height) * min(zmax, 2.0)
        im = im.resize((int(im.width * e), int(im.height * e)), Image.LANCZOS)
        _mapc[k] = np.array(im)[..., ::-1].copy()
    return _mapc[k]


def _bezier(a, b, curva):
    """Curva suave de a a b, arqueada `curva` veces la distancia hacia un lado; 40 puntos."""
    (x0, y0), (x1, y1) = a, b
    cx, cy = (x0 + x1) / 2 - (y1 - y0) * curva, (y0 + y1) / 2 + (x1 - x0) * curva
    t = np.linspace(0, 1, 40)[:, None]
    return (1 - t) ** 2 * np.array(a, float) + 2 * (1 - t) * t * np.array((cx, cy)) + t ** 2 * np.array(b, float)


def _panel_rotulo(l1, l2=None, color=ORO_T):
    """Rotulito de un paso: panel azul con borde dorado, línea 1 serif oro, línea 2 sans blanca."""
    f1, f2 = fuente("serif", 34), fuente("sans", 25)
    dd = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    w = int(max(dd.textlength(l1, font=f1), dd.textlength(l2 or "", font=f2))) + 44
    h = 58 + (34 if l2 else 0)
    im = Image.new("RGBA", (w + 16, h + 18), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((8, 12, w + 6, h + 12), 10, fill=(0, 0, 0, 170))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, w + 4, h + 4), 10, fill=(14, 19, 50, 238), outline=ORO + (255,), width=3)
    _texto(d, (26, 32), l1, f1, color, "lm")
    if l2:
        _texto(d, (26, 70), l2, f2, BLANCO, "lm")
    return im


def _mini_icono(fuente_img, lado=80):
    """Ícono cuadrado de lo que nombra un paso del mapa: «ico:<Wowhead>» entero; foto (pegatina o cara) recortada desde
    arriba (se le ve la cara). None si no hay."""
    if not fuente_img:
        return None
    try:
        if str(fuente_img).startswith("ico:"):
            return icono(fuente_img[4:], lado).convert("RGBA").resize((lado, lado), Image.LANCZOS)
        if str(fuente_img).startswith("ficha:"):
            fuente_img = fuente_img[6:]
        im = Image.open(fuente_img).convert("RGBA")
    except Exception:
        return None
    q = min(im.width, im.height)
    x0 = (im.width - q) // 2
    y0 = int((im.height - q) * .12)
    im = im.crop((x0, y0, x0 + q, y0 + q)).resize((lado, lado), Image.LANCZOS)
    fondo = Image.new("RGBA", (lado, lado), (8, 10, 26, 255))
    fondo.alpha_composite(im)
    return fondo


def _con_icono(panel, ico, variante=0):
    """REGLA DEL USUARIO (25-nov-2026): «siempre que hables de items, personajes, etc. en un mapa pon su ícono para
    identificar mejor las cosas, como flores, menas, personajes». El ícono va pegado a la izquierda del rótulo, con marco
    del color de la variante, y se queda mientras se vea el rótulo (la foto grande sigue saliendo y yéndose como antes)."""
    if ico is None:
        return panel
    borde = {0: ORO, 1: ORO_T, 2: (92, 58, 28)}.get(variante, ORO)
    L = ico.width
    f = Image.new("RGBA", (L + 10, L + 10), (0, 0, 0, 0))
    sh = Image.new("RGBA", (L + 18, L + 22), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((6, 10, L + 12, L + 16), 6, fill=(0, 0, 0, 170))
    d = ImageDraw.Draw(f)
    f.paste(ico, (5, 5))
    d.rounded_rectangle((1, 1, L + 8, L + 8), 6, outline=borde + (255,), width=4)
    W_ = f.width + panel.width - 6
    H_ = max(f.height + 8, panel.height)
    out = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)), (0, (H_ - f.height) // 2 - 2))
    out.alpha_composite(panel, (f.width - 6, (H_ - panel.height) // 2))
    out.alpha_composite(f, (0, (H_ - f.height) // 2 - 2))
    return out


def _panel_rotulo_v(l1, l2=None, variante=0):
    """Rótulo de un paso del mapa ORIGINAL en sus variantes (regla del usuario, 25-nov-2026: «me gusta el original pero
    podemos variar el tipo de trazo de ruta y cuadros de texto un poco pero que conserve el mapa original»).
    0 = panel azul con borde dorado (el de siempre) · 1 = placa negra translúcida con barra dorada a la izquierda, línea 1
    blanca gruesa y línea 2 dorada · 2 = etiqueta de pergamino claro con borde café, texto tinta."""
    if not variante:
        return _panel_rotulo(l1, l2)
    dd = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    if variante == 1:
        f1, f2 = fuente("negra", 32), fuente("sans", 25)
        w = int(max(dd.textlength(l1, font=f1), dd.textlength(l2 or "", font=f2))) + 52
        h = 56 + (32 if l2 else 0)
        im = Image.new("RGBA", (w + 16, h + 18), (0, 0, 0, 0))
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle((8, 12, w + 6, h + 12), fill=(0, 0, 0, 150))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
        d = ImageDraw.Draw(im)
        d.rectangle((4, 4, w + 4, h + 4), fill=(6, 8, 14, 205))
        d.rectangle((4, 4, 13, h + 4), fill=ORO_T + (255,))
        d.line((14, h + 4, w + 4, h + 4), fill=ORO + (200,), width=2)
        _texto(d, (32, 31), l1, f1, BLANCO, "lm")
        if l2:
            _texto(d, (32, 67), l2, f2, ORO_T, "lm")
        return im
    f1, f2 = fuente("serif", 33), fuente("sans", 24)
    w = int(max(dd.textlength(l1, font=f1), dd.textlength(l2 or "", font=f2))) + 44
    h = 56 + (32 if l2 else 0)
    im = Image.new("RGBA", (w + 16, h + 18), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((8, 12, w + 6, h + 12), 4, fill=(0, 0, 0, 160))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, w + 4, h + 4), 4, fill=(238, 224, 190, 248), outline=(92, 58, 28, 255), width=3)
    d.rounded_rectangle((10, 10, w - 2, h - 2), 2, outline=(150, 110, 60, 200), width=1)
    _texto(d, (24, 31), l1, f1, (62, 34, 14), "lm")
    if l2:
        _texto(d, (24, 67), l2, f2, (96, 62, 30), "lm")
    return im


def _foto(fuente_img, alto=280, giro=0.0):
    """Foto de lo que nombra la voz en ese paso del mapa (regla del 23-oct-2026): personaje/lugar = imagen real (pegatina de
    Wowpedia, ruta a .png/.jpg) recortada a 4:5 desde arriba; objeto = 'ico:<ícono de Wowhead>' ampliado. Marco dorado, sombra
    y un giro leve, como una foto clavada en el mapa."""
    if str(fuente_img).startswith("ico:"):
        im = icono(fuente_img[4:], alto - 24).convert("RGBA")
        lienzo = Image.new("RGBA", (alto, alto), (8, 10, 26, 255))
        lienzo.alpha_composite(im, (12, 12))
        im = lienzo
    elif str(fuente_img).startswith("ficha:"):   # ficha de objeto (apoyos wowhead/tarjeta) ENTERA, sin recortar: para objetos
        im = Image.open(fuente_img[6:]).convert("RGBA")   # cuyo ícono no se entiende solo (Página quemada, 2-nov-2026)
        e = min(440 / im.width, alto / im.height)
        im = im.resize((max(2, int(im.width * e)), max(2, int(im.height * e))), Image.LANCZOS)
        fondo = Image.new("RGBA", (im.width + 20, im.height + 20), (8, 10, 26, 255))
        fondo.alpha_composite(im, (10, 10))
        im = fondo
    else:
        im = Image.open(fuente_img).convert("RGBA")
        w0 = int(alto * .8)
        e = max(w0 / im.width, alto / im.height)
        im = im.resize((max(w0, int(im.width * e + .5)), max(alto, int(im.height * e + .5))), Image.LANCZOS)
        x0 = (im.width - w0) // 2
        im = im.crop((x0, 0, x0 + w0, alto))
        fondo = Image.new("RGBA", im.size, (8, 10, 26, 255))
        fondo.alpha_composite(im)
        im = fondo
    w, h = im.size
    M = 22
    out = Image.new("RGBA", (w + 2 * M, h + 2 * M), (0, 0, 0, 0))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((M + 4, M + 10, M + w + 6, M + h + 12), 12, fill=(0, 0, 0, 200))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9)))
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 12, fill=255)
    out.paste(im, (M, M), m)
    d = ImageDraw.Draw(out)
    d.rounded_rectangle((M - 2, M - 2, M + w + 1, M + h + 1), 13, outline=ORO + (255,), width=5)
    d.rounded_rectangle((M + 6, M + 6, M + w - 7, M + h - 7), 8, outline=ORO + (80,), width=1)
    return out.rotate(giro, expand=True, resample=Image.BICUBIC) if giro else out


def ruta(mapa, puntos, titulo=None, sub=None, zmax=1.7, zmin=1.0, curva=.12, objeto=None, W=1920, H=1080, variante=0):
    """Ruta de una cadena de misiones (o dónde cae un objeto) sobre el MAPA REAL de la zona, a cuadro entero (FX `pantalla`).
    mapa = ruta local del mapa de Wowhead Classic (zona o continente; coordenadas 0-100 como las del juego).
    puntos = [(x, y, rótulo, subrótulo|None, foto|None), ...]; el paso k aparece en la marca k y la línea punteada va del paso
    k-1 al k en los 0,9 s que siguen (un marcador brillante la recorre). La cámara encuadra los pasos ya vistos (zoom
    zmin..zmax) y se mueve suave en 1,1 s. objeto = ícono de Wowhead del premio: el ÚLTIMO paso es un medallón grande con ese
    ícono y halo que late, que se vuelve verde en la marca extra len(puntos). titulo/sub = cartela arriba a la izquierda.
    foto (regla del 23-oct-2026, TODO mapa de cualquier canal): la imagen de lo que la voz nombra en ese paso (personaje,
    lugar u objeto; `_foto`) sale junto al pin con rebote y se va cuando entra el paso siguiente (la del último se queda).
    variante (25-nov-2026, mismo mapa real): 0 = trazos dorados + pin rojo + panel azul · 1 = línea continua dorada con
    brillo + pin rombo dorado + placa negra con barra · 2 = huellas de puntos claros + pin de tinta + etiqueta de pergamino."""
    import cv2
    base = _mapa(mapa, W, H, zmax)
    bh, bw = base.shape[:2]
    P = [(p[0] / 100 * bw, p[1] / 100 * bh) for p in puntos]
    rot = [_con_icono(_panel_rotulo_v(p[2], p[3] if len(p) > 3 else None, variante),
                      _mini_icono(p[4] if len(p) > 4 else None) if p[2] else None, variante) for p in puntos]
    fotos = [_foto(p[4], giro=(-4 if k % 2 else 4)) if len(p) > 4 and p[4] else None for k, p in enumerate(puntos)]
    cart = _panel_rotulo_v(titulo, sub, variante) if titulo else None
    tramos = [_bezier(P[k - 1], P[k], curva * (1 if k % 2 else -1)) for k in range(1, len(P))]
    ico = icono(objeto, 112) if objeto else None
    s_min = max(W / bw, H / bh)                        # píxeles de salida por píxel de la base con el mapa entero
    yy, xx = np.mgrid[0:H, 0:W]
    r_ = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2)
    vin = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8),
                                     (np.clip(r_ - .55, 0, 1) * 330).clip(0, 175).astype(np.uint8)]), "RGBA")

    def camara(vistos):
        """(cx, cy, s): centro en la base y escala que encuadra los pasos vistos sin salirse del mapa."""
        if not vistos:
            s, cx, cy = s_min * zmin, bw / 2, bh / 2
        else:
            xs, ys = [P[i][0] for i in vistos], [P[i][1] for i in vistos]
            mw, mh = (max(xs) - min(xs)) + bw * .30, (max(ys) - min(ys)) + bh * .34   # margen para rótulos
            s = max(s_min * zmin, min(s_min * zmax, W / mw, H / mh))
            cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        hw, hh = W / s / 2, H / s / 2
        return min(max(cx, hw), bw - hw), min(max(cy, hh), bh - hh), s

    n_obj0 = len(P) - 1 if ico is not None else -1

    def _cands_rot(x, y, rl, off):
        return [(x + off, y - rl.height / 2), (x - off - rl.width, y - rl.height / 2),
                (x - rl.width / 2, y + off * .9), (x - rl.width / 2, y - off * .9 - rl.height)]

    def _cands_foto(x, y, fw, fh, off):
        return [(x - fw / 2, y - off - fh), (x + off, y - fh / 2), (x - off - fw, y - fh / 2), (x - fw / 2, y + off),
                (x + off, y - fh - 20), (x - off - fw, y - fh - 20), (x + off, y + 20), (x - off - fw, y + 20)]

    def _clamp(rx, ry, w, h, m):
        return min(max(rx, m), W - w - m), min(max(ry, m), H - h - m)

    def _choque(caja, ocup):
        return sum(max(0, min(caja[2], o[2]) - max(caja[0], o[0])) * max(0, min(caja[3], o[3]) - max(caja[1], o[1])) for o in ocup)

    def _mejor(cands, w, h, m, ocup):
        mejor = None
        for k, (rx, ry) in enumerate(cands):
            rx, ry = _clamp(rx, ry, w, h, m)
            c = _choque((rx, ry, rx + w, ry + h), ocup)
            if mejor is None or c < mejor[0]:
                mejor = (c, k)
            if c == 0:
                break
        return mejor[1]

    # REGLA 11-nov-2026 (el usuario: «la imagen primero estaba del lado izquierdo del punto y ahora está arriba… con el zoom
    # se desacomodan los elementos»): antes el hueco de cada rótulo y foto se elegía EN CADA CUADRO y, al moverse la cámara,
    # saltaba de lado. Ahora se elige UNA vez, con la cámara ya asentada en su paso, y se queda en ese lado todo el mapa.
    # Es determinista (no depende del cuadro anterior), así que vale igual con el render en varios procesos.
    LADO_ROT, LADO_FOTO = {}, {}
    for i in range(len(P)):
        cx_, cy_, s_ = camara(list(range(i + 1)))

        def pt(p, cx_=cx_, cy_=cy_, s_=s_):
            return W / 2 + s_ * (p[0] - cx_), H / 2 + s_ * (p[1] - cy_)
        ocup = [(x - r, y - r, x + r, y + r) for j in range(i + 1) for x, y in [pt(P[j])] for r in [(80 if j == n_obj0 else 34)]]
        if cart is not None:
            ocup.append((40, 36, 60 + cart.width, 56 + cart.height))
        for j in sorted(range(i + 1), key=lambda j: (j != n_obj0, -j)):
            x, y = pt(P[j])
            rl, off = rot[j], (96 if j == n_obj0 else 44)
            cands = _cands_rot(x, y, rl, off)
            if j not in LADO_ROT:
                LADO_ROT[j] = _mejor(cands, rl.width, rl.height, 24, ocup)
            rx, ry = _clamp(*cands[LADO_ROT[j]], rl.width, rl.height, 24)
            ocup.append((rx, ry, rx + rl.width, ry + rl.height))
        if fotos[i] is not None:
            x, y = pt(P[i])
            fw, fh = fotos[i].size
            LADO_FOTO[i] = _mejor(_cands_foto(x, y, fw, fh, 110 if i == n_obj0 else 60), fw, fh, 20, ocup)

    def fn(dt, dur, marcas):
        tk = [_mk(marcas, i, .5 + i * 2.2) for i in range(len(P) + 1)]
        vistos = [i for i in range(len(P)) if dt >= tk[i]]
        cam = camara(vistos)
        if vistos:
            u = _eo((dt - tk[vistos[-1]]) / 1.1)
            cam = tuple(a + (b - a) * u for a, b in zip(camara(vistos[:-1]), cam))
        cx, cy, s = cam
        s *= 1 + .03 * dt / max(dur, 1)                # empuje lento: nada se queda quieto
        Mt = np.float32([[s, 0, W / 2 - s * cx], [0, s, H / 2 - s * cy]])
        f = cv2.warpAffine(base, Mt, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        im = Image.fromarray(np.dstack([f[..., ::-1], np.full((H, W), 255, np.uint8)]), "RGBA")
        im.alpha_composite(vin)

        def pant(p):
            return W / 2 + s * (p[0] - cx), H / 2 + s * (p[1] - cy)

        d = ImageDraw.Draw(im)
        capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))   # halos y marcador en capa aparte (ImageDraw no mezcla alfa)
        cd = ImageDraw.Draw(capa)
        for k, tr in enumerate(tramos, 1):
            if dt < tk[k]:
                continue
            u = _eo((dt - tk[k]) / .9)
            q = np.array([pant(p) for p in tr])
            L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))])
            lim, pos = L[-1] * u, 0.0
            if variante == 1:                          # línea continua con brillo
                n_ = max(2, int(lim / 6) + 1)
                pts = [(float(np.interp(v, L, q[:, 0])), float(np.interp(v, L, q[:, 1]))) for v in np.linspace(0, lim, n_)]
                cd.line(pts, fill=(255, 200, 60, 150), width=22, joint="curve")
                d.line([(x + 2, y + 3) for x, y in pts], fill=(0, 0, 0, 255), width=10, joint="curve")
                d.line(pts, fill=ORO_T + (255,), width=7, joint="curve")
                d.line(pts, fill=(255, 246, 200, 255), width=2, joint="curve")
            elif variante == 2:                        # huellas: puntos claros cada 22 px
                while pos < lim:
                    px, py = np.interp(pos, L, q[:, 0]), np.interp(pos, L, q[:, 1])
                    d.ellipse((px - 5, py - 4, px + 9, py + 10), fill=(0, 0, 0, 255))
                    d.ellipse((px - 7, py - 7, px + 7, py + 7), fill=(246, 236, 210, 255), outline=(70, 40, 18, 255), width=2)
                    pos += 22
            else:
                while pos < lim:                       # trazos de 15 px cada 26 px
                    b_ = min(pos + 15, lim)
                    pa = (np.interp(pos, L, q[:, 0]), np.interp(pos, L, q[:, 1]))
                    pb = (np.interp(b_, L, q[:, 0]), np.interp(b_, L, q[:, 1]))
                    d.line([(pa[0] + 2, pa[1] + 3), (pb[0] + 2, pb[1] + 3)], fill=(0, 0, 0, 255), width=8)
                    d.line([pa, pb], fill=ORO_T + (255,), width=6)
                    pos += 26
            if u < 1:
                mx, my = np.interp(lim, L, q[:, 0]), np.interp(lim, L, q[:, 1])
                for rr, aa in ((30, 50), (20, 90), (11, 220)):
                    cd.ellipse((mx - rr, my - rr, mx + rr, my + rr), fill=(255, 230, 120, aa))
        n_obj = len(P) - 1 if ico is not None else -1
        if n_obj in vistos:                            # halo del premio
            x, y = pant(P[n_obj])
            lat = .5 + .5 * math.sin(dt * 5)
            col = VERDE if dt >= tk[len(P)] else ORO_T
            for rr, aa in ((122 + 16 * lat, 70), (98 + 8 * lat, 120)):
                cd.ellipse((x - rr, y - rr, x + rr, y + rr), fill=col + (aa,))
        im.alpha_composite(capa.filter(ImageFilter.GaussianBlur(10)))
        d = ImageDraw.Draw(im)
        rotulos = []
        for i in vistos:
            x, y = pant(P[i])
            uu = dt - tk[i]
            sp = _pop(uu, .35)
            a = _eo((uu - .15) / .3)
            if i != n_obj and i + 2 < len(P) and dt > tk[i + 2]:   # quedan los 2 últimos rótulos y el del premio
                a *= 1 - _eo((dt - tk[i + 2]) / .4)
            if a > 0:
                rotulos.append((i, x, y, a))
            if i == n_obj:
                col = VERDE if dt >= tk[len(P)] else ORO
                r = 72 * sp
                d.ellipse((x - r, y - r, x + r, y + r), fill=(8, 10, 26, 255))
                _pegar(im, ico, x, y, sp)
                d = ImageDraw.Draw(im)
                d.ellipse((x - r, y - r, x + r, y + r), outline=col + (255,), width=6)
            elif variante == 1:                        # rombo dorado con número oscuro
                r = 34 * sp
                d.polygon([(x + 3, y - r + 5), (x + r + 3, y + 5), (x + 3, y + r + 5), (x - r + 3, y + 5)], fill=(0, 0, 0, 255))
                d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=ORO_T + (255,), outline=(60, 40, 6, 255), width=4)
                if sp > .6:
                    _texto(d, (x, y + 1), str(i + 1), fuente("negra", 28), (20, 14, 4), "mm")
            elif variante == 2:                        # sello de tinta con número claro
                r = 28 * sp
                d.ellipse((x - r + 3, y - r + 5, x + r + 3, y + r + 5), fill=(0, 0, 0, 255))
                d.ellipse((x - r, y - r, x + r, y + r), fill=(52, 30, 16, 255), outline=(246, 236, 210, 255), width=4)
                if sp > .6:
                    _texto(d, (x, y + 1), str(i + 1), fuente("serif", 30), (246, 236, 210), "mm")
            else:
                r = 30 * sp
                d.ellipse((x - r + 3, y - r + 5, x + r + 3, y + r + 5), fill=(0, 0, 0, 255))
                d.ellipse((x - r, y - r, x + r, y + r), fill=(150, 22, 18, 255), outline=ORO_T + (255,), width=4)
                if sp > .6:
                    _texto(d, (x, y + 1), str(i + 1), fuente("negra", 30), BLANCO, "mm")
        # rótulos: del más nuevo al más viejo, cada uno en el primer hueco libre (derecha, izquierda, abajo, arriba)
        ocup = [(x - r, y - r, x + r, y + r) for i, x, y, _ in rotulos for r in [(80 if i == n_obj else 34)]]
        if cart is not None:
            ocup.append((40, 36, 60 + cart.width, 56 + cart.height))
        for i, x, y, a in sorted(rotulos, key=lambda r: (r[0] != n_obj, -r[0])):
            rl, off = rot[i], (96 if i == n_obj else 44)
            rx, ry = _clamp(*_cands_rot(x, y, rl, off)[LADO_ROT.get(i, 0)], rl.width, rl.height, 24)   # lado fijo (11-nov)
            caja = (rx, ry, rx + rl.width, ry + rl.height)
            ocup.append(caja)
            _pegar(im, rl, (caja[0] + caja[2]) / 2, (caja[1] + caja[3]) / 2, 1.0, a)
        # fotos: la del paso más nuevo (y la del premio), en el hueco libre más cercano al pin; rebotan al entrar
        for i in sorted(vistos, reverse=True):
            ft = fotos[i]
            if ft is None:
                continue
            uu = dt - tk[i]
            sig = tk[i + 1] if i + 1 < len(P) else None
            a = _eo((uu - .25) / .3)
            if sig is not None and dt > sig:
                a *= 1 - _eo((dt - sig) / .35)
            if a <= 0:
                continue
            x, y = pant(P[i])
            fw, fh = ft.size
            off = 110 if i == n_obj else 60
            rx, ry = _clamp(*_cands_foto(x, y, fw, fh, off)[LADO_FOTO.get(i, 0)], fw, fh, 20)   # lado fijo (11-nov)
            caja = (rx, ry, rx + fw, ry + fh)
            ocup.append(caja)
            _pegar(im, ft, (caja[0] + caja[2]) / 2, (caja[1] + caja[3]) / 2, .55 + .45 * _pop(uu - .25, .35), a)
        if cart is not None:
            _pegar(im, cart, 50 + cart.width / 2, 46 + cart.height / 2, 1.0, _eo(dt / .4))
        return np.array(im)[..., [2, 1, 0, 3]].copy()
    return fn


#   forja(titulo, [(ícono, etiqueta, cantidad), ...], (ícono, nombre), remate)   receta de un legendario: cada ingrediente
#                                     entra en su marca y una flecha punteada lo lleva al medallón del arma, que se enciende
#                                     en naranja legendario en la marca len(ingredientes); el remate sale en verde después
#   sorteo(titulo, n, ícono_premio, etiqueta, remate)  probabilidad: n casillas que se llenan de intentos fallidos (gris) con
#                                     un contador que corre; en la marca 1 se enciende UNA en dorado y sale el premio
NARANJA = (255, 128, 0)


def forja(titulo, ingredientes, premio, remate=None, ancho=1600):
    """Receta de un legendario. marca k (k < len): entra el ingrediente k (casilla con ícono, etiqueta y «×N») y su flecha
    punteada viaja hasta el medallón · marca len: el medallón del premio estalla en naranja legendario con su nombre ·
    marca len+1: `remate` en verde debajo del nombre."""
    n = len(ingredientes)
    T, FIL = 78, 96
    h = 110 + max(n * FIL, 380) + 40
    f_et, f_n, f_nom, f_rem = fuente("sans", 30), fuente("negra", 34), fuente("serif", 40), fuente("negra", 32)

    def fn(dt, dur, marcas):
        tk = [_mk(marcas, i, .4 + i * 1.0) for i in range(n + 2)]
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        cx, cy = M + ancho - 280, M + 90 + (h - 200) / 2
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        cd = ImageDraw.Draw(capa)
        y0 = M + 100 + (h - 140 - n * FIL) / 2
        for k, (ico, et, cant) in enumerate(ingredientes):
            u = dt - tk[k]
            x, y = M + 60, y0 + k * FIL
            _casilla(im, d, x, y, T, ico, u if u > 0 else None)
            if u <= 0:
                continue
            a = 255 * _eo(u / .3)
            _texto(d, (x + T + 22, y + T / 2), et, f_et, BLANCO, "lm", a)
            if cant:
                _texto(d, (x + T + 34 + d.textlength(et, font=f_et), y + T / 2), f"×{cant}", f_n, ORO_T, "lm", a)
            ax, ay = M + ancho * .60, y + T / 2       # flecha punteada que viaja hasta el medallón
            v = _eo((u - .2) / .7)
            if v > 0:
                bx, by = ax + (cx - 112 - ax) * v, ay + (cy - ay) * v
                L = math.hypot(bx - ax, by - ay)
                p = 0.0
                while p < L:
                    q0, q1 = p / max(L, 1), min(p + 12, L) / max(L, 1)
                    d.line([(ax + (bx - ax) * q0, ay + (by - ay) * q0), (ax + (bx - ax) * q1, ay + (by - ay) * q1)],
                           fill=ORO + (255,), width=4)
                    p += 22
                if v < 1:
                    cd.ellipse((bx - 12, by - 12, bx + 12, by + 12), fill=(255, 220, 120, 200))
        hecho = dt >= tk[n]
        lat = .5 + .5 * math.sin(dt * 5)
        if hecho:                                      # estallido naranja: halo y rayos que giran
            u = dt - tk[n]
            for r_, a_ in ((150 + 18 * lat, 70), (120 + 10 * lat, 120)):
                cd.ellipse((cx - r_, cy - r_, cx + r_, cy + r_), fill=NARANJA + (int(a_ * min(1, u / .3)),))
            for j in range(12):
                ang = j * math.pi / 6 + dt * .4
                r0, r1 = 118, 118 + 80 * _eo(u / .5)
                cd.line([(cx + r0 * math.cos(ang), cy + r0 * math.sin(ang)), (cx + r1 * math.cos(ang), cy + r1 * math.sin(ang))],
                        fill=NARANJA + (150,), width=6)
        im.alpha_composite(capa.filter(ImageFilter.GaussianBlur(8)))
        d = ImageDraw.Draw(im)
        d.ellipse((cx - 100, cy - 100, cx + 100, cy + 100), fill=(6, 8, 22, 255))
        if hecho:
            _pegar(im, icono(premio[0], 160), cx, cy, 1.0 + .06 * _pop(dt - tk[n], .4) * lat)
        else:
            _pegar(im, icono(premio[0], 160, True), cx, cy)
        d = ImageDraw.Draw(im)
        d.ellipse((cx - 100, cy - 100, cx + 100, cy + 100), outline=(NARANJA if hecho else GRIS) + (255,), width=7)
        if hecho:
            _texto(d, (cx, cy + 142), premio[1], f_nom, NARANJA, "mm", 255 * _eo((dt - tk[n]) / .3))
        if remate and dt >= tk[n + 1]:
            _texto(d, (cx, cy + 190), remate, f_rem, VERDE, "mm", 255 * _eo((dt - tk[n + 1]) / .3))
        return _salida(im, dt)
    return fn


def sorteo(titulo, n, ico_premio, etiqueta, remate=None, ancho=1400):
    """n casillas (rejilla ~2:1) que se llenan de gris entre la marca 0 y la 1 con el contador «etiqueta: k»; en la marca 1
    la ÚLTIMA casilla se enciende en oro y el ícono del premio sale grande encima con «1 de n»; marca 2: `remate` en verde."""
    cols = max(10, int(round(math.sqrt(n * 2))))
    filas_ = math.ceil(n / cols)
    s = max(3, min(int((ancho - 120) / cols), int(380 / filas_)))
    gw, gh = cols * s, filas_ * s
    h = 110 + gh + 120
    f_c, f_g = fuente("negra", 40), fuente("negra", 64)
    ico = icono(ico_premio, 150)
    idx = np.arange(n)
    rr, cc = idx // cols, idx % cols
    m = 1 if s > 3 else 0
    ys, xs = np.meshgrid(np.arange(gh), np.arange(gw), indexing="ij")
    vacia = ((ys % s) >= m) & ((ys % s) < s - m) & ((xs % s) >= m) & ((xs % s) < s - m) & ((ys // s) * cols + xs // s < n)
    ys, xs = np.nonzero(vacia)

    def fn(dt, dur, marcas):
        t0, t1, t2 = _mk(marcas, 0, .4), _mk(marcas, 1, 4.0), _mk(marcas, 2, 6.0)
        im, M = _base(ancho, h, titulo)
        x0, y0 = M + (ancho - gw) / 2, M + 100
        u = max(0.0, min(1.0, (dt - t0) / max(t1 - t0 - .2, .5)))
        k = int((n - 1) * u ** 1.6)                   # acelera
        g = np.zeros((gh, gw, 4), np.uint8)
        g[..., :3] = (10, 13, 34)
        g[..., 3] = 255
        g[ys, xs, :3] = (44, 54, 104)                  # casillas vacías visibles (intentos por venir)
        for i_, j_ in zip(rr[:k], cc[:k]):
            g[i_ * s + m:(i_ + 1) * s - m, j_ * s + m:(j_ + 1) * s - m, :3] = (118, 118, 132)
        if dt >= t1:
            g[rr[-1] * s:(rr[-1] + 1) * s, cc[-1] * s:(cc[-1] + 1) * s, :3] = ORO_T
        im.alpha_composite(Image.fromarray(g, "RGBA"), (int(x0), int(y0)))
        d = ImageDraw.Draw(im)
        cuenta = n if dt >= t1 else k
        if not (remate and dt >= t2):
            _texto(d, (M + ancho / 2, y0 + gh + 52), f"{etiqueta}: {cuenta:,}".replace(",", " "), f_c, BLANCO, "mm")
        if dt >= t1:                                  # el premio sale grande sobre la rejilla
            v = dt - t1
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            cx, cy = M + ancho / 2, y0 + gh / 2 - 30
            ImageDraw.Draw(capa).ellipse((cx - 150, cy - 150, cx + 150, cy + 150), fill=ORO_T + (int(110 * min(1, v / .3)),))
            im.alpha_composite(capa.filter(ImageFilter.GaussianBlur(20)))
            sp = _pop(v, .4)
            d = ImageDraw.Draw(im)
            r = 92 * sp
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(6, 8, 22, 255), outline=ORO_T + (255,), width=6)
            _pegar(im, ico, cx, cy, sp)
            d = ImageDraw.Draw(im)
            _texto(d, (cx, cy + 140), f"1 de {n:,}".replace(",", " "), f_g, ORO_T, "mm", 255 * _eo(v / .3))
        if remate and dt >= t2:
            _texto(d, (M + ancho / 2, y0 + gh + 52), remate, f_c, VERDE, "mm", 255 * _eo((dt - t2) / .3))
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ MG nuevos de `wow_100_curiosidades_tbc_wotlk` (24-oct-2026)
#   paradero(titulo, [(img, nombre, lugar|None), ...], sello)   ¿dónde está cada uno? medallones en fila; los que no están, en
#                                                               gris con un «?» que late y «sin rastro», y un sello rojo encima
#   simon(titulo, sello)                                        el juego de 4 luces de colores (las reliquias apexis de Ogri'la):
#                                                               secuencias que crecen en bucle y el fallo con rayos
#   franquicia(retrato, titulo, [(lugar, sub), ...], sello)     un personaje con «sucursales»: letreros de neón que prenden
#                                                               parpadeando, unidos a su retrato, y el contador que sube
def paradero(titulo, personas, sello=None, ancho=1640):
    """¿Dónde está cada uno? (c100: los 5 héroes de la expedición de los Hijos de Lothar). personas = [(img, nombre, lugar),
    ...]: la persona k sale en la marca k (medallón con rebote; antes, su hueco vacío) con el nombre y debajo DÓNDE está, en oro;
    lugar None = medallón gris, «?» que late encima y «sin rastro» en rojo. sello = (texto, i_marca): sello rojo sobre los que
    faltan."""
    R, n = 88, len(personas)
    h = 96 + 2 * R + 150

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        paso = (ancho - 2 * 175) / max(1, n - 1)
        cy = M + 100 + R
        faltan = []
        for k, (ruta, nom, lugar) in enumerate(personas):
            tk = _mk(marcas, k, .4 + k * 1.0)
            cx = M + 175 + k * paso
            if dt < tk:                                # hueco que espera a su héroe
                lat = .5 + .5 * math.sin(dt * 3 + k)
                d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(4, 6, 18, 200), outline=ORO + (int(60 + 60 * lat),), width=3)
                continue
            u = dt - tk
            gris = lugar is None
            _pegar(im, _medallon(ruta, R, gris), cx, cy, _pop(u))
            d = ImageDraw.Draw(im)
            a = 255 * _eo(u / .3)
            _texto(d, (cx, cy + R + 36), nom, fuente("sans", 28), BLANCO, "mm", a)
            if gris:
                faltan.append(cx)
                _texto(d, (cx, cy + 4), "?", fuente("serif", 120), ORO_T, "mm", a * (.55 + .45 * math.sin(dt * 4 + k)))
                _texto(d, (cx, cy + R + 74), "sin rastro", fuente("sans", 25), ROJO, "mm", a)
            else:
                d.ellipse((cx - 7, cy + R + 66, cx + 7, cy + R + 80), fill=ORO_T + (int(a),))
                _texto(d, (cx + 16, cy + R + 74), lugar, fuente("sans", 25), ORO_T, "lm", a)
        if sello and len(marcas) > sello[1] and faltan:
            _sello(im, sello[0], sum(faltan) / len(faltan), cy - 6, dt - marcas[sello[1]], ROJO, 40)
        return _salida(im, dt)
    return fn


_SIMON = [(40, 200, 70), (225, 40, 40), (240, 200, 30), (40, 110, 235)]   # verde, rojo, amarillo, azul (como el juego)
_SEC = [1, 3, 0, 2, 3, 1, 2, 0]


def simon(titulo, sello="TE ELECTROCUTA", ancho=980):
    """El juego de luces de colores (c073: las reliquias apexis de Ogri'la, «exactamente un Simon»). Disco partido en 4 luces
    (verde, rojo, amarillo, azul) con un núcleo de cristal apexis. marca 0: las luces aparecen apagadas, una a una · 1: la
    secuencia: se encienden en orden con halo, cada ronda una más larga (1, 2, 3, 4...), en bucle · 2: el fallo: la luz
    equivocada parpadea en blanco, rayos que saltan del núcleo al borde y cae el sello rojo."""
    Ro, Ri, gap = 236, 84, 14
    h = 96 + 2 * Ro + 70

    def _lit(dt, t1, t2):
        """Índice de la luz encendida ahora en la secuencia (None = ninguna)."""
        if dt < t1 or dt >= t2:
            return None
        u, ronda = dt - t1, 1
        while True:
            largo = ronda * .55 + .55
            if u < largo:
                i = int(u / .55)
                return _SEC[i % len(_SEC)] if i < ronda and (u - i * .55) < .42 else None
            u -= largo
            ronda = ronda % 4 + 1

    def fn(dt, dur, marcas):
        t0, t1, t2 = _mk(marcas, 0, .3), _mk(marcas, 1, 1.6), _mk(marcas, 2, 99.0)
        im, M = _base(ancho, h, titulo)
        cx, cy = M + ancho / 2, M + 96 + Ro + 6
        lit, fallo = _lit(dt, t1, t2), dt >= t2
        mal = 2                                       # la luz que el jugador toca mal
        halo = Image.new("RGBA", im.size, (0, 0, 0, 0))
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dh, dc = ImageDraw.Draw(halo), ImageDraw.Draw(capa)
        for q, col in enumerate(_SIMON):
            tq = t0 + q * .14
            if dt < tq:
                continue
            s = _pop(dt - tq, .3)
            r = Ro * s
            on = lit == q or (fallo and q == mal and int((dt - t2) * 10) % 2 == 0)
            c = (255, 255, 255) if (fallo and q == mal and on) else (col if on else tuple(int(v * .32) for v in col))
            a0 = {0: 180, 1: 270, 2: 90, 3: 0}[q]    # 0 arriba-izq, 1 arriba-der, 2 abajo-izq, 3 abajo-der
            dc.pieslice((cx - r, cy - r, cx + r, cy + r), a0, a0 + 90, fill=c + (255,))
            if on:
                for k in range(3, 0, -1):
                    rr = Ro + 18 * k
                    dh.pieslice((cx - rr, cy - rr, cx + rr, cy + rr), a0, a0 + 90, fill=c + (int(50 + 20 * (3 - k)),))
        im.alpha_composite(halo.filter(ImageFilter.GaussianBlur(16)))
        dc.rectangle((cx - gap / 2, cy - Ro - 4, cx + gap / 2, cy + Ro + 4), fill=(0, 0, 0, 0))   # cruz que separa las luces
        dc.rectangle((cx - Ro - 4, cy - gap / 2, cx + Ro + 4, cy + gap / 2), fill=(0, 0, 0, 0))
        im.alpha_composite(capa)
        d = ImageDraw.Draw(im)
        if dt >= t0:                                   # núcleo de cristal apexis
            s = _pop(dt - t0, .35)
            r = Ri * s
            lat = .5 + .5 * math.sin(dt * 5)
            d.ellipse((cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8), fill=(4, 6, 18, 255), outline=ORO + (255,), width=5)
            d.ellipse((cx - r * .62, cy - r * .62, cx + r * .62, cy + r * .62), fill=(int(70 + 60 * lat), int(150 + 60 * lat), 255, 255))
            d.polygon([(cx, cy - r * .5), (cx + r * .3, cy), (cx, cy + r * .5), (cx - r * .3, cy)], fill=(235, 250, 255, 255))
        if fallo:                                      # rayos que saltan del núcleo al borde
            rng = np.random.default_rng(int(dt * 14))
            ray = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dr = ImageDraw.Draw(ray)
            for _ in range(5):
                ang = rng.uniform(0, 2 * math.pi)
                pts = [(cx + Ri * math.cos(ang), cy + Ri * math.sin(ang))]
                for j in range(1, 7):
                    rr = Ri + (Ro + 30 - Ri) * j / 6
                    aj = ang + rng.uniform(-.18, .18)
                    pts.append((cx + rr * math.cos(aj), cy + rr * math.sin(aj)))
                dr.line(pts, fill=(150, 210, 255, 200), width=12)
                dr.line(pts, fill=(255, 255, 255, 255), width=4)
            im.alpha_composite(ray.filter(ImageFilter.GaussianBlur(1)))
            _sello(im, sello, cx, cy + Ro - 30, dt - t2 - .25, ROJO, 46, ang=-7)
        return _salida(im, dt)
    return fn


def franquicia(retrato, titulo, sedes, sello=None, ancho=1500):
    """Un personaje que vuelve con negocio propio en otras zonas (c079: Gurgthock, del pozo de Nagrand al Anfiteatro de la
    Angustia y más allá). retrato = ruta de su imagen real (medallón a la izquierda); sedes = [(lugar, sub), ...]: la sede k
    se enciende en la marca k como un letrero de neón que parpadea al prender, unido al retrato por una línea dorada; la 1.ª
    es la MATRIZ (oro) y las demás sucursales (cian), con el contador de sucursales bajo el retrato. sello = (texto, i_marca)
    en verde."""
    R, AL, G = 124, 78, 16
    n = len(sedes)
    h = 96 + n * (AL + G) + 30 + (70 if sello else 0)

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        mx, my = M + 200, M + 96 + n * (AL + G) / 2
        t0 = _mk(marcas, 0, .3)
        if dt >= t0 - .25:
            _pegar(im, _medallon(retrato, R), mx, my - 20, _pop(dt - t0 + .25))
        halo = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dh = ImageDraw.Draw(halo)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 420, M + ancho - 50
        encendidas = 0
        for k, (lugar, sub) in enumerate(sedes):
            tk = _mk(marcas, k, .4 + k * 1.3)
            y = M + 96 + k * (AL + G)
            if dt < tk:
                d.rounded_rectangle((x0, y, x1, y + AL), 12, fill=(4, 6, 18, 160), outline=(60, 60, 80, 200), width=2)
                continue
            u = dt - tk
            encendidas += 1
            on = u > .55 or int(u * 18) % 3 != 1        # parpadeo del neón al prender
            col = ORO_T if k == 0 else CIAN
            ya = y + AL / 2                            # línea retrato -> letrero
            xe = mx + R + 14 + (x0 - 18 - mx - R - 14) * _eo(u / .35)
            d.line([(mx + R + 14, my - 20), ((mx + R + x0) / 2, my - 20), ((mx + R + x0) / 2, ya), (xe, ya)],
                   fill=col + (200,), width=4)
            d.rounded_rectangle((x0, y, x1, y + AL), 12, fill=(8, 10, 28, 245),
                                outline=col + ((255,) if on else (70,)), width=4)
            if on:
                dh.rounded_rectangle((x0 - 6, y - 6, x1 + 6, y + AL + 6), 16, outline=col + (150,), width=10)
            a = 255 if on else 90
            _texto(d, (x0 + 28, ya), lugar, fuente("serif", 36), col, "lm", a)
            tag = "MATRIZ" if k == 0 else f"SUCURSAL {k}"
            _texto(d, (x1 - 26, ya - 14), tag, fuente("negra", 22), BLANCO, "rm", a)
            _texto(d, (x1 - 26, ya + 16), sub, fuente("sans", 22), GRIS if not on else BLANCO, "rm", a)
        im.alpha_composite(halo.filter(ImageFilter.GaussianBlur(9)))
        d = ImageDraw.Draw(im)
        if dt >= t0:
            suc = max(0, encendidas - 1)
            _texto(d, (mx, my + R + 10), "SUCURSALES", fuente("sans", 24), GRIS, "mm")
            _texto(d, (mx, my + R + 52), str(suc), fuente("serif", 58), VERDE if suc == n - 1 and n > 1 else ORO_T, "mm")
        if sello and len(marcas) > sello[1]:
            _sello(im, sello[0], (x0 + x1) / 2, M + h - 52, dt - marcas[sello[1]], VERDE, 34, ang=-4)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ MG nuevos de Rasganorte (26-oct-2026, mismo video)
#   altares(titulo, [(img, nombre, sub, viva), ...], sello)     dioses sobre sus altares-zigurat: los sacrificados reciben un
#                                                               tajo rojo y se vuelven grises; la que sigue viva, encadenada
#   apariciones(retrato, titulo, [(lugar, sub), ...], actual, sello)   un personaje que sale en cada expansión: su medallón
#                                                               viaja por una vía de paradas que se encienden; «ESTÁS AQUÍ»
def _zigurat(d, cx, y0):
    """Altar escalonado de piedra trol (3 escalones): arriba en y0, base en y0 + 78."""
    for k, w in enumerate((140, 180, 220)):
        y = y0 + k * 26
        d.rectangle((cx - w / 2, y, cx + w / 2, y + 26), fill=(70, 104, 112, 255), outline=(28, 40, 46, 255), width=2)
        d.line([(cx - w / 2 + 4, y + 3), (cx + w / 2 - 4, y + 3)], fill=(150, 185, 190, 120), width=2)


def _eslabones(d, a, b, t=1.0):
    """Cadena de eslabones de hierro de a a b (t = fracción ya dibujada)."""
    n = 11
    for i in range(int(n * max(0.0, min(1.0, t)))):
        q = (i + .5) / n
        x, y = a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q
        rx, ry = (6, 11) if i % 2 else (11, 6)
        d.ellipse((x - rx, y - ry, x + rx, y + ry), outline=(30, 30, 34, 255), width=6)
        d.ellipse((x - rx, y - ry, x + rx, y + ry), outline=(185, 190, 200, 255), width=3)


def altares(titulo, dioses, sello=None, ancho=1640):
    """Los dioses que un pueblo sacrificó (c030: los Drakkari de Zul'Drak se bebieron a sus dioses). dioses = [(img, nombre,
    sub, viva), ...]: el dios k aparece sobre su altar en la marca k; si no está vivo, 0,45 s después un tajo rojo lo cruza,
    se vuelve gris y sale «SACRIFICADO»; viva=True = cadenas que lo atan al altar, halo verde que late y «VIVA · ENCADENADA».
    sello = (texto, i_marca) rojo sobre la fila."""
    R, n = 80, len(dioses)
    h = 96 + 2 * R + 24 + 78 + 112 + (70 if sello else 0)

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        paso = (ancho - 2 * 170) / max(1, n - 1)
        cy = M + 96 + R + 6
        ya = cy + R + 18                              # cima del altar
        halo = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dh = ImageDraw.Draw(halo)
        for k, (_r, _n, _s, viva) in enumerate(dioses):   # halo verde DETRÁS del medallón de la que sigue viva
            tk = _mk(marcas, k, .4 + k * 1.1)
            if viva and dt >= tk:
                lat = .5 + .5 * math.sin(dt * 4)
                cx = M + 170 + k * paso
                dh.ellipse((cx - R - 24, cy - R - 24, cx + R + 24, cy + R + 24),
                           fill=VERDE + (int((70 + 80 * lat) * min(1, dt - tk)),))
        im.alpha_composite(halo.filter(ImageFilter.GaussianBlur(14)))
        d = ImageDraw.Draw(im)
        for k in range(n):
            _zigurat(d, M + 170 + k * paso, ya)
        tajos = []
        for k, (ruta, nom, sub, viva) in enumerate(dioses):
            tk = _mk(marcas, k, .4 + k * 1.1)
            cx = M + 170 + k * paso
            if dt < tk:                                # altar vacío que espera
                lat = .5 + .5 * math.sin(dt * 3 + k)
                d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(4, 6, 18, 180), outline=ORO + (int(50 + 50 * lat),), width=3)
                continue
            u = dt - tk
            s = _pop(u)
            if viva:
                _pegar(im, _medallon(ruta, R), cx, cy, s)
            else:
                q = _eo((u - .55) / .4)                # de color a gris tras el tajo
                _pegar(im, _medallon(ruta, R), cx, cy, s)
                if q > 0:
                    _pegar(im, _medallon(ruta, R, gris=True), cx, cy, s, q)
                if u > .45:
                    tajos.append((cx, cy, _eo((u - .45) / .22)))
            d = ImageDraw.Draw(im)
            a = 255 * _eo(u / .3)
            _texto(d, (cx, ya + 78 + 28), nom, fuente("sans", 28), BLANCO, "mm", a)
            if sub:
                _texto(d, (cx, ya + 78 + 60), sub, fuente("sans", 21), ORO_T, "mm", a)
            if viva and u > .35:
                tc = _eo((u - .35) / .5)
                _eslabones(d, (cx - 110, ya + 40), (cx - R * .55, cy + R * .2), tc)
                _eslabones(d, (cx + 110, ya + 40), (cx + R * .55, cy + R * .2), tc)
                _texto(d, (cx, ya + 78 + 92), "VIVA · ENCADENADA", fuente("negra", 21), VERDE, "mm", 255 * tc)
            elif not viva and u > .6:
                _texto(d, (cx, ya + 78 + 92), "SACRIFICADO", fuente("negra", 21), ROJO, "mm", 255 * _eo((u - .6) / .3))
        if tajos:                                      # tajo rojo en diagonal, con brillo
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            lineas = []
            for cx, cy_, t in tajos:
                a, b = (cx - R * .9, cy_ - R * .9), (cx + R * .9, cy_ + R * .9)
                lineas.append((a, (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)))
            for a, e in lineas:
                dc.line([a, e], fill=ROJO + (170,), width=22)
            im.alpha_composite(capa.filter(ImageFilter.GaussianBlur(6)))
            d = ImageDraw.Draw(im)
            for a, e in lineas:
                d.line([a, e], fill=(255, 235, 230, 255), width=5)
        if sello and len(marcas) > sello[1]:
            _sello(im, sello[0], M + ancho / 2, M + h - 34, dt - marcas[sello[1]], ROJO, 38, ang=-2)
        return _salida(im, dt)
    return fn


def apariciones(retrato, titulo, paradas, actual=None, sello=None, ancho=1640):
    """Un personaje que reaparece en cada expansión (c031: Harrison Jones, de Zul'Aman a Draenor). paradas = [(lugar, sub),
    ...] sobre una vía horizontal: la parada k se enciende en la marca k y el medallón (retrato) viaja hasta ella con una
    estela; la parada `actual` va en cian con «ESTÁS AQUÍ» que late. sello = (texto, i_marca) en verde."""
    R, n = 74, len(paradas)
    h = 96 + 2 * R + 40 + 150 + (90 if sello else 0)

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        x0, x1 = M + 190, M + ancho - 190
        paso = (x1 - x0) / max(1, n - 1)
        yv = M + 96 + 2 * R + 40                       # la vía
        d = ImageDraw.Draw(im)
        d.line([(x0 - 60, yv), (x1 + 60, yv)], fill=(60, 64, 90, 255), width=6)
        prendidas = [k for k in range(n) if dt >= _mk(marcas, k, .4 + k * 1.4)]
        if prendidas:                                  # tramo de vía ya recorrido, en oro
            d.line([(x0, yv), (x0 + prendidas[-1] * paso, yv)], fill=ORO_T + (255,), width=6)
        for k, (lugar, sub) in enumerate(paradas):
            tk = _mk(marcas, k, .4 + k * 1.4)
            cx = x0 + k * paso
            if dt < tk:
                d.ellipse((cx - 16, yv - 16, cx + 16, yv + 16), fill=(4, 6, 18, 255), outline=(90, 90, 110, 255), width=3)
                continue
            u = dt - tk
            r = 18 * max(.2, _pop(u))
            col = CIAN if k == actual else ORO_T
            d.ellipse((cx - r, yv - r, cx + r, yv + r), fill=col + (255,), outline=(20, 20, 30, 255), width=3)
            a = 255 * _eo(u / .3)
            _texto(d, (cx, yv + 50), lugar, fuente("serif", 30), col, "mm", a)
            if sub:
                _texto(d, (cx, yv + 88), sub, fuente("sans", 22), BLANCO, "mm", a)
            if k == actual:
                lat = .55 + .45 * math.sin(dt * 5)
                _texto(d, (cx, yv + 124), "ESTÁS AQUÍ", fuente("negra", 22), CIAN, "mm", a * lat)
        if prendidas:                                  # el medallón viaja de la parada anterior a la última encendida
            k = prendidas[-1]
            tk = _mk(marcas, k, .4 + k * 1.4)
            q = _eo((dt - tk) / .8) if k else 1.0
            xa = x0 + (k - 1) * paso if k else x0
            mx = xa + (x0 + k * paso - xa) * q
            my = M + 96 + R
            if 0 < q < 1:                              # estela
                for j in range(1, 6):
                    _pegar(im, _medallon(retrato, R), mx - j * 26, my, .9, .14 * (6 - j) / 5)
            _pegar(im, _medallon(retrato, R), mx, my, _pop(dt - _mk(marcas, 0, .4)))
            d = ImageDraw.Draw(im)
            d.line([(mx, my + R + 8), (mx, yv - 20)], fill=ORO + (180,), width=3)
        if sello and len(marcas) > sello[1]:
            _sello(im, sello[0], M + ancho / 2, M + h - 46, dt - marcas[sello[1]], VERDE, 34, ang=-3)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ 27-oct-2026, `wow_jugadores_rompieron` (jugadores reales)
def _barra_vida(d, x, y, w, h, q, color=(40, 200, 60)):
    """Barra de vida de placa de nombre del juego: marco negro, relleno q (0..1) con brillo arriba."""
    d.rounded_rectangle((x - 3, y - 3, x + w + 3, y + h + 3), 6, fill=(0, 0, 0, 255), outline=ORO + (255,), width=2)
    d.rounded_rectangle((x, y, x + w, y + h), 4, fill=(30, 8, 8, 255))
    q = max(0.0, min(1.0, q))
    if w * q >= 10:                                    # más angosta no cabe el redondeo (PIL exige x1 >= x0)
        d.rounded_rectangle((x, y, x + w * q, y + h), 4, fill=color + (255,))
        d.rectangle((x + 3, y + 3, x + w * q - 3, y + h * .38), fill=tuple(min(255, c + 70) for c in color) + (255,))


def reckoning(titulo, ico_buff, rotulo_buff, cargas, retrato, jefe, sub_jefe, sello, tope=4, ancho=1560):
    """Un talento sin tope que revienta a un jefe (c02: la bomba de Reckoning de Karmerr contra Lord Kazzak).
    marca 0: el ícono del beneficio y su contador empiezan a subir · 1: el contador llega a `cargas` (blanco, late) ·
    2: entra el jefe (medallón + nombre + barra llena) · 3: una lluvia de íconos del beneficio cruza al jefe, la barra cae a
    cero, el medallón se apaga y se tacha · 4: `sello` rojo y el contador se desploma a `tope` en rojo (el parche)."""
    T, R, h = 132, 92, 420

    def fn(dt, dur, marcas):
        t = [_mk(marcas, i, .4 + i * 1.8) for i in range(5)]
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        bx, by = M + 70, M + 120
        if dt >= t[0]:                                  # beneficio y contador
            u = dt - t[0]
            _casilla(im, d, bx, by, T, ico_buff, u)
            _texto(d, (bx + T / 2, by + T + 36), rotulo_buff, fuente("sans", 28), BLANCO, "mm", 255 * _eo(u / .3))
            if dt < t[4]:
                q = min(1.0, (dt - t[0]) / max(.3, t[1] - t[0]))
                v = int(round(cargas * (q ** 1.8)))
                lleno = q >= 1
                lat = (.85 + .15 * math.sin(dt * 9)) if lleno else 1.0
                f = fuente("serif", int(96 * lat) if lleno else 84)
                _texto(d, (bx + T + 50, by + T / 2), f"{v:,}".replace(",", " "), f, BLANCO if lleno else ORO_T, "lm")
            else:
                u4 = dt - t[4]
                v = tope if u4 > .45 else int(cargas - (cargas - tope) * _eo(u4 / .45))
                _texto(d, (bx + T + 50, by + T / 2), f"{v:,}".replace(",", " "), fuente("serif", 96), ROJO, "lm")
        jx, jy = M + ancho - 460, M + 120 + T / 2
        q_vida = 1.0
        if dt >= t[3]:
            q_vida = 1 - _eo((dt - t[3] - .35) / .8)
        if dt >= t[2]:                                  # el jefe
            u = dt - t[2]
            muerto = dt >= t[3] + 1.15
            _pegar(im, _medallon(retrato, R, gris=muerto), jx, jy, _pop(u))
            d = ImageDraw.Draw(im)
            a = 255 * _eo(u / .3)
            _texto(d, (jx + R + 30, jy - 52), jefe, fuente("serif", 40), ROJO if not muerto else GRIS, "lm", a)
            _texto(d, (jx + R + 30, jy - 12), sub_jefe, fuente("sans", 24), ORO_T, "lm", a)
            if a > 0:
                _barra_vida(d, jx + R + 30, jy + 22, 300, 30, q_vida)
            if muerto:
                k = R * .8 * _eo((dt - t[3] - 1.15) / .3)
                d.line([(jx - k, jy - k), (jx + k, jy + k)], fill=ROJO + (255,), width=12)
                d.line([(jx + k, jy - k), (jx - k, jy + k)], fill=ROJO + (255,), width=12)
        if t[3] <= dt < t[3] + 1.4:                     # la descarga: íconos que vuelan del beneficio al jefe
            mini = icono(ico_buff, 40)
            for i in range(36):
                s0 = t[3] + i * .028
                u = (dt - s0) / .45
                if 0 <= u <= 1:
                    x = bx + T + (jx - R - bx - T) * _eo(u)
                    y = by + T / 2 + math.sin(i * 2.7) * 70 * (1 - u)
                    _pegar(im, mini, x, y, 1.0, 1 - .4 * u)
            d = ImageDraw.Draw(im)
            fl = max(0.0, 1 - abs(dt - t[3] - .6) / .5)
            if fl > 0:                                  # destello en el jefe (capa aparte: ImageDraw no mezcla alfa)
                capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
                ImageDraw.Draw(capa).ellipse((jx - R * 1.6, jy - R * 1.6, jx + R * 1.6, jy + R * 1.6),
                                             fill=(255, 230, 150, int(170 * fl)))
                im.alpha_composite(capa.filter(ImageFilter.GaussianBlur(18)))
        if dt >= t[4]:
            _sello(im, sello, M + ancho / 2, M + h - 52, dt - t[4], ROJO, 40, ang=-3)
        return _salida(im, dt)
    return fn


def inmortal(retrato, jefe, sub_jefe, titulo, sello, retiro=None, ancho=1400):
    """Un jefe que se cura con cada muerte (c04: Lord Kazzak arrastrado a Ventormenta).
    marca 0: placa del jefe con la barra llena · 1: empieza la pelea: la barra baja a golpes y cada calavera que cae debajo
    (un jugador muerto) la rellena con un destello verde; nunca baja de ~60 % · 2: `sello` rojo · 3 (si hay `retiro` =
    (ruta_imagen, texto)): entra el maestro de juego y el jefe se desvanece."""
    R, h = 96, 400
    calav = "inv_misc_bone_humanskull_01"

    def fn(dt, dur, marcas):
        t = [_mk(marcas, i, .4 + i * 2.0) for i in range(4)]
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        jx, jy = M + 170, M + 110 + R
        sale = _eo((dt - t[3] - .6) / .8) if retiro and dt >= t[3] else 0.0
        if dt >= t[0]:
            u = dt - t[0]
            _pegar(im, _medallon(retrato, R), jx, jy, _pop(u), 1 - sale)
            d = ImageDraw.Draw(im)
            a = 255 * _eo(u / .3) * (1 - sale)
            _texto(d, (jx + R + 34, jy - 64), jefe, fuente("serif", 42), ROJO, "lm", a)
            _texto(d, (jx + R + 34, jy - 22), sub_jefe, fuente("sans", 25), ORO_T, "lm", a)
            q, curas = 1.0, []
            if dt >= t[1]:                              # pelea: baja 0,22/s y cada calavera (cada 0,55 s) devuelve 0,14
                v = dt - t[1]
                n = int(v / .55)
                q = max(.6, min(1.0, 1.0 - .22 * v + .14 * n))
                curas = [t[1] + (k + 1) * .55 for k in range(n)]
            if a > 0:
                _barra_vida(d, jx + R + 34, jy + 14, 560, 34, q)
            for k, tc in enumerate(curas[-14:]):        # fila de calaveras que crece (se queda con las 14 últimas)
                _pegar(im, icono(calav, 34), jx + R + 56 + k * 40, jy + 90, _pop(dt - tc, .25), 1 - sale)
            d = ImageDraw.Draw(im)
            if curas and dt - curas[-1] < .35 and sale < 1:   # destello verde de la cura
                fl = 1 - (dt - curas[-1]) / .35
                d.rounded_rectangle((jx + R + 31, jy + 11, jx + R + 597, jy + 51), 6, outline=VERDE + (int(255 * fl),), width=4)
                _texto(d, (jx + R + 614, jy + 31), "+", fuente("negra", 44), VERDE, "lm", 255 * fl)
        if dt >= t[2]:
            _sello(im, sello, M + ancho - 230, M + 92, dt - t[2], ROJO, 42, ang=-7)
        if retiro and dt >= t[3]:
            u = dt - t[3]
            _pegar(im, _medallon(retiro[0], 70), M + ancho - 170, M + h - 120, _pop(u))
            d = ImageDraw.Draw(im)
            _texto(d, (M + ancho - 270, M + h - 120), retiro[1], fuente("sans", 28), CIAN, "rm", 255 * _eo(u / .3))
        return _salida(im, dt)
    return fn


def expediente(titulo, entradas, veredicto, ancho=1500):
    """Un caso judicial que se va escribiendo (c01: Blizzard contra Glider). entradas = [(año, texto, color|None), ...]: la
    entrada k entra en la marca k (el año cae con un golpe de mazo dorado y el texto se teclea a 0,025 s por letra);
    ROJO para las sanciones. veredicto = (texto, i_marca): sello rojo grande cruzado sobre el expediente."""
    fila = 64
    h = 110 + len(entradas) * fila + 40

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        x0, y0 = M + 60, M + 104
        d.line([(x0 + 150, y0 - 10), (x0 + 150, y0 + len(entradas) * fila - 14)], fill=ORO + (120,), width=3)
        for k, (anio, texto, color) in enumerate(entradas):
            tk = _mk(marcas, k, .4 + k * 1.2)
            if dt < tk:
                continue
            u = dt - tk
            y = y0 + k * fila + fila / 2 - 14
            s = 1.5 - .5 * _pop(u, .25)
            _texto(d, (x0 + 120, y), anio, fuente("serif", max(8, int(40 * s))), ORO_T, "rm")
            d.ellipse((x0 + 141, y - 9, x0 + 159, y + 9), fill=(color or ORO_T) + (255,))
            _texto(d, (x0 + 186, y), texto[:int(u / .025)], fuente("sans", 32), color or BLANCO, "lm")
            if u < .3:                                  # golpe del mazo: destello dorado en la línea
                capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
                rr = 20 + 60 * u
                ImageDraw.Draw(capa).ellipse((x0 + 150 - rr, y - rr, x0 + 150 + rr, y + rr), fill=ORO_T + (int(200 * (1 - u / .3)),))
                im.alpha_composite(capa.filter(ImageFilter.GaussianBlur(8)))
                d = ImageDraw.Draw(im)
        if veredicto and len(marcas) > veredicto[1]:
            _sello(im, veredicto[0], M + ancho / 2 + 60, M + h / 2 + 30, dt - marcas[veredicto[1]], ROJO, 46, ang=-8)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ 28-oct-2026, `wow_primera_semana` (la semana de Forever)
_DIAS = ["DOM", "LUN", "MAR", "MIÉ", "JUE", "VIE", "SÁB"]


def calendario(titulo, dia0, sem0, n, eventos, hoy=None, ancho=1640):
    """La semana del lanzamiento como calendario (c10/c09/c01). Casillas de día desde `dia0` (número del mes) y `sem0`
    (0 = DOM) durante `n` días; `hoy` = índice con la etiqueta «HOY» que late. eventos = [(i0, i1, texto, color), ...]: el
    evento k entra en la marca k; un día suelto (i0 == i1) se ilumina con aro y un ícono que cae; un rango (i0 < i1) se pinta
    como franja que se extiende de i0 a i1. El texto sale debajo de su franja/día."""
    T, G = 118, 10
    w_cal = n * T + (n - 1) * G
    h = 96 + 30 + T + 40 + len(eventos) * 46 + 30

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        x0, y0 = M + (ancho - w_cal) / 2, M + 120
        for i in range(n):                             # las casillas entran en cascada
            u = dt - .1 - i * .04
            if u <= 0:
                continue
            a = 255 * _eo(u / .25)
            x = x0 + i * (T + G)
            d.rounded_rectangle((x, y0, x + T, y0 + T), 10, fill=(6, 9, 26, int(a * .92)), outline=(95, 82, 45, int(a)), width=2)
            _texto(d, (x + T / 2, y0 + 26), _DIAS[(sem0 + i) % 7], fuente("sans", 24), GRIS, "mm", a)
            _texto(d, (x + T / 2, y0 + 72), str(dia0 + i), fuente("serif", 50), BLANCO, "mm", a)
        if hoy is not None and dt > .4:
            x = x0 + hoy * (T + G) + T / 2
            lat = .85 + .15 * math.sin(dt * 6)
            _texto(d, (x, y0 - 22), "HOY", fuente("negra", int(28 * lat)), CIAN, "mm")
        for k, (i0, i1, texto, color) in enumerate(eventos):
            tk = _mk(marcas, k, .6 + k * 1.4)
            if dt < tk:
                continue
            u = dt - tk
            xa = x0 + i0 * (T + G)
            if i1 > i0:                                # franja que crece de i0 a i1
                xb = xa + ((i1 - i0) * (T + G) + T) * _eo(u / .6)
                capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
                ImageDraw.Draw(capa).rounded_rectangle((xa, y0 + T - 18, xb, y0 + T - 4), 6, fill=tuple(color) + (230,))
                im.alpha_composite(capa)
                d = ImageDraw.Draw(im)
                cx = xa + ((i1 - i0) * (T + G) + T) / 2
            else:                                      # día suelto: aro que late y destello
                cx = xa + T / 2
                g = 4 + 2 * (.5 + .5 * math.sin(dt * 5))
                d.rounded_rectangle((xa - 4, y0 - 4, xa + T + 4, y0 + T + 4), 13, outline=tuple(color) + (255,), width=int(g))
                if u < .4:
                    capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
                    ImageDraw.Draw(capa).ellipse((cx - 90, y0 - 30, cx + 90, y0 + T + 30), fill=tuple(color) + (int(160 * (1 - u / .4)),))
                    im.alpha_composite(capa.filter(ImageFilter.GaussianBlur(16)))
                    d = ImageDraw.Draw(im)
            yt = y0 + T + 40 + k * 46
            cx = min(max(cx, M + 300), M + ancho - 300)
            _texto(d, (cx, yt), texto[:int(u / .022)], fuente("sans", 32), color, "mm")
        return _salida(im, dt)
    return fn


def experiencia(titulo, bonos, remate=None, ancho=1500):
    """Dos barras de experiencia del juego (c06: comida + hoguera + bolsa de dormir). Arriba «sin nada» avanza a paso fijo;
    abajo «con todo», cuyo ritmo sube con cada bono. bonos = [(ícono, texto), ...]: el bono k entra en la marca k (casilla +
    texto) y acelera la barra de abajo; remate = (texto, i_marca) en verde cuando la de abajo se adelanta."""
    W, H = 900, 34
    h = 96 + 2 * 92 + 40 + 96 + (60 if remate else 10)

    def barra(d, x, y, q, color):
        d.rounded_rectangle((x - 3, y - 3, x + W + 3, y + H + 3), 6, fill=(0, 0, 0, 255), outline=ORO + (255,), width=2)
        d.rounded_rectangle((x, y, x + W, y + H), 4, fill=(18, 10, 30, 255))
        q = min(1.0, q)
        if W * q >= 10:
            d.rounded_rectangle((x, y, x + W * q, y + H), 4, fill=color + (255,))
            d.rectangle((x + 3, y + 3, x + W * q - 3, y + H * .38), fill=tuple(min(255, c + 70) for c in color) + (255,))
        for k in range(1, 20):                         # las 20 divisiones de la barra de experiencia
            d.line([(x + W * k / 20, y), (x + W * k / 20, y + H)], fill=(0, 0, 0, 160), width=2)

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        bx = M + 400
        t = [_mk(marcas, i, .6 + i * 1.2) for i in range(len(bonos))]
        _texto(d, (M + 50, M + 132), "Sin nada", fuente("sans", 32), GRIS, "lm")
        _texto(d, (M + 50, M + 224), "Con todo", fuente("sans", 32), BLANCO, "lm")
        v0 = .07
        q0 = v0 * max(0.0, dt - .3)
        q1, ritmo = 0.0, v0                            # integra a trozos: cada bono sube el ritmo
        tt = .3
        cortes = sorted(x for x in t if x > .3)
        for k, c in enumerate(cortes + [None]):
            fin = dt if c is None or c > dt else c
            if fin > tt:
                q1 += ritmo * (fin - tt)
                tt = fin
            if c is None or c > dt:
                break
            ritmo *= 1.6
        barra(d, bx, M + 116, q0, (140, 60, 200))
        barra(d, bx, M + 208, q1, (160, 80, 230))
        if q1 >= 1:                                    # la de abajo llega primero: ¡nivel!
            _texto(d, (bx + W + 24, M + 224), "¡NIVEL!", fuente("negra", 34), VERDE, "lm", 155 + 100 * math.sin(dt * 7))
        T = 72
        xb = M + (ancho - (len(bonos) * (T + 300))) / 2 + 40
        for k, (ico, txt) in enumerate(bonos):
            if dt < t[k]:
                continue
            u = dt - t[k]
            x = xb + k * (T + 300)
            _casilla(im, d, int(x), M + 290, T, ico, u)
            _texto(d, (x + T + 16, M + 290 + T / 2), txt, fuente("sans", 30), VERDE, "lm", 255 * _eo(u / .3))
        if remate and len(marcas) > remate[1] and dt >= marcas[remate[1]]:
            s = _pop(dt - marcas[remate[1]], .35)
            _texto(d, (M + ancho / 2, M + h - 40), remate[0], fuente("negra", max(8, int(44 * s))), VERDE, "mm")
        return _salida(im, dt)
    return fn


def reglas(titulo, tipos, elegido, candado, faccion=None, ancho=1640):
    """Los tipos de servidor como puertas (c02). tipos = [(ícono, nombre), ...] entran en las marcas 0..n-1; marca n: se
    elige `elegido` (índice), los demás se apagan y cae un candado con el sello `candado`; marca n+1 (si hay `faccion` =
    (ícono_sí, ícono_no, texto)): en el elegido aparecen las dos facciones y la segunda se tacha en rojo con `texto`."""
    T, G = 220, 40
    n = len(tipos)
    w_p = n * T + (n - 1) * G
    h = 96 + T + 150 + (90 if faccion else 20)

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        t = [_mk(marcas, i, .5 + i * .9) for i in range(n + 2)]
        x0, y0 = M + (ancho - w_p) / 2, M + 104
        elegida = dt >= t[n]
        for k, (ico, nombre) in enumerate(tipos):
            if dt < t[k]:
                continue
            u = dt - t[k]
            x = x0 + k * (T + G)
            apag = elegida and k != elegido
            s = _pop(u, .3)
            if s <= .02:
                continue
            capa = Image.new("RGBA", (T + 20, T + 70), (0, 0, 0, 0))
            cd = ImageDraw.Draw(capa)               # la puerta: arco con marco dorado y el ícono del tipo dentro
            col = (60, 60, 70) if apag else ORO
            cd.rounded_rectangle((10, 40, T + 10, T + 60), 14, fill=(6, 9, 26, 235), outline=col + (255,), width=4)
            cd.pieslice((10, 0, T + 10, 90), 180, 360, fill=(6, 9, 26, 235), outline=col + (255,), width=4)
            ic = icono(ico, 110, apag)
            capa.alpha_composite(ic, (int(10 + T / 2 - 55), 70))
            cd.text((10 + T / 2, T + 30), nombre, font=fuente("sans", 26), fill=(GRIS if apag else BLANCO) + (255,), anchor="mm")
            _pegar(im, capa, x + T / 2, y0 + T / 2 + 30, s, .55 if apag else 1.0)
            d = ImageDraw.Draw(im)
        if elegida:                                    # aro en la elegida y candado que cae
            u = dt - t[n]
            x = x0 + elegido * (T + G)
            g = 5 + 2 * (.5 + .5 * math.sin(dt * 5))
            d.rounded_rectangle((x - 6, y0 + 34, x + T + 26, y0 + T + 96), 16, outline=VERDE + (255,), width=int(g))
            _sello(im, candado, M + 300, M + h - 64, u - .35, ROJO, 38, ang=-3)
        if faccion and dt >= t[n + 1]:
            u = dt - t[n + 1]
            si, no, texto = faccion
            x = M + ancho / 2 + 60
            yf = M + h - 64
            _pegar(im, icono(si, 70), x - 70, yf, _pop(u, .3))
            _pegar(im, icono(no, 70, apagado=u > .6), x + 70, yf, _pop(u, .3))
            d = ImageDraw.Draw(im)
            if u > .6:
                k = 40 * _eo((u - .6) / .25)
                d.line([(x + 70 - k, yf - k), (x + 70 + k, yf + k)], fill=ROJO + (255,), width=9)
                d.line([(x + 70 + k, yf - k), (x + 70 - k, yf + k)], fill=ROJO + (255,), width=9)
                _texto(d, (x + 130, yf), texto, fuente("sans", 30), ROJO, "lm", 255 * _eo((u - .6) / .3))
        return _salida(im, dt)
    return fn


def nombre(titulo, pruebas, ancho=1360):
    """El campo de nombre y apellido de la creación de personaje (c01). pruebas = [(nombre, apellido, ok, motivo), ...]: la
    prueba k se teclea en la marca k (0,05 s por letra, con cursor) y al terminar sale ✔ verde u ✖ rojo con `motivo`."""
    fila = 92
    h = 96 + len(pruebas) * fila + 36
    ancho = max(ancho, 1400)

    def campo(d, x, y, w, txt, activo, color):
        d.rounded_rectangle((x, y, x + w, y + 60), 8, fill=(0, 0, 0, 235), outline=(color if activo else (95, 82, 45)) + (255,), width=3)
        _texto(d, (x + 18, y + 30), txt, fuente("serif", 34), BLANCO, "lm")

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        for k, (nom, ape, ok, motivo) in enumerate(pruebas):
            tk = _mk(marcas, k, .5 + k * 1.6)
            if dt < tk:
                continue
            u = dt - tk
            y = M + 96 + k * fila
            a = 255 * _eo(u / .25)
            _texto(d, (M + 34, y + 30), "Nombre", fuente("sans", 22), GRIS, "lm", a)
            _texto(d, (M + 424, y + 30), "Apellido", fuente("sans", 22), GRIS, "lm", a)
            ln = int(u / .05)
            tn, ta = nom[:ln], ape[:max(0, ln - len(nom))]
            escribiendo = ln < len(nom) + len(ape)
            cur = "|" if escribiendo and int(dt * 4) % 2 == 0 else ""
            col = VERDE if ok else ROJO
            campo(d, M + 140, y, 260, tn + (cur if ln < len(nom) else ""), not escribiendo, col)
            campo(d, M + 540, y, 300, ta + (cur if ln >= len(nom) else ""), not escribiendo, col)
            if not escribiendo:
                v = u - (len(nom) + len(ape)) * .05
                s = _pop(v, .3)
                r, cx, cy = 20 * s, M + 885, y + 30          # ✔ / ✖ dibujados (Poppins no trae esos glifos)
                if ok:
                    d.line([(cx - r, cy), (cx - r * .3, cy + r * .7), (cx + r, cy - r * .8)], fill=col + (255,), width=8, joint="curve")
                else:
                    d.line([(cx - r, cy - r), (cx + r, cy + r)], fill=col + (255,), width=8)
                    d.line([(cx + r, cy - r), (cx - r, cy + r)], fill=col + (255,), width=8)
                _texto(d, (M + 925, y + 30), motivo, fuente("sans", 28), col, "lm", 255 * _eo(v / .3))
        return _salida(im, dt)
    return fn


def relojes(titulo, ciudades, ancho=1640):
    """La misma hora en varias ciudades (c09). ciudades = [(nombre, hh, mm, nota), ...]: el reloj k entra en la marca k y sus
    agujas giran desde las 12 hasta su hora; debajo, la hora digital y la nota (p. ej. «jue 5»)."""
    R = 92
    n = len(ciudades)
    paso = (ancho - 120) / n
    h = 96 + 2 * R + 130

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        for k, (nom, hh, mm, nota) in enumerate(ciudades):
            tk = _mk(marcas, k, .4 + k * .7)
            if dt < tk:
                continue
            u = dt - tk
            cx, cy = M + 60 + paso * (k + .5), M + 100 + R
            capa = Image.new("RGBA", (2 * R + 20, 2 * R + 20), (0, 0, 0, 0))
            c = ImageDraw.Draw(capa)
            o = R + 10
            c.ellipse((10, 10, 10 + 2 * R, 10 + 2 * R), fill=(8, 12, 32, 240), outline=ORO + (255,), width=5)
            for i in range(12):                        # marcas de las horas
                a = math.radians(i * 30)
                r0 = R - (18 if i % 3 == 0 else 11)
                c.line([(o + r0 * math.sin(a), o - r0 * math.cos(a)), (o + (R - 5) * math.sin(a), o - (R - 5) * math.cos(a))],
                       fill=ORO_T + (255,), width=4 if i % 3 == 0 else 2)
            q = _eo(u / .9)                            # las agujas giran hasta la hora
            am = math.radians(360 * (mm / 60) * q + 360 * 2 * (1 - q))
            ah = math.radians(30 * ((hh % 12) + mm / 60) * q)
            c.line([(o, o), (o + R * .52 * math.sin(ah), o - R * .52 * math.cos(ah))], fill=BLANCO + (255,), width=9)
            c.line([(o, o), (o + R * .78 * math.sin(am), o - R * .78 * math.cos(am))], fill=BLANCO + (255,), width=5)
            c.ellipse((o - 9, o - 9, o + 9, o + 9), fill=ORO_T + (255,))
            _pegar(im, capa, cx, cy, _pop(u, .3))
            d = ImageDraw.Draw(im)
            a = 255 * _eo((u - .5) / .3)
            _texto(d, (cx, cy + R + 34), f"{hh:02d}:{mm:02d}", fuente("serif", 44), ORO_T if not nota else VERDE, "mm", a)
            _texto(d, (cx, cy + R + 80), nom + (f" · {nota}" if nota else ""), fuente("sans", 26), BLANCO, "mm", a)
        return _salida(im, dt)
    return fn


def capas(titulo, ico_yo, ico_bicho, rotulo, ancho=1500):
    """Las capas del servidor (c09). Dos planos en perspectiva (CAPA 1 abajo, CAPA 2 arriba) cruzados por la frontera de zona.
    marca 0: tu personaje (ícono) camina por la CAPA 1 detrás de un bicho · 1: cruza la frontera y salta a la CAPA 2 · 2: el bicho
    de la CAPA 1 se queda solo y se desvanece con «?» · 3: `rotulo` en rojo."""
    h = 470

    def plano(d, y, txt, activo):
        x0, x1, sk = M_ + 120, M_ + ancho - 120, 90
        col = ORO if activo else (80, 80, 95)
        d.polygon([(x0 + sk, y), (x1 + sk, y), (x1 - sk, y + 120), (x0 - sk, y + 120)], fill=(10, 16, 44, 220), outline=col + (255,))
        _texto(d, (x0 - sk + 20, y + 100), txt, fuente("sans", 26), col, "lm")

    M_ = 26

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        t = [_mk(marcas, i, .4 + i * 1.3) for i in range(4)]
        arriba = dt >= t[1] + .5
        plano(d, M + 110, "CAPA 2", arriba)
        plano(d, M + 270, "CAPA 1", not arriba)
        fx = M + ancho / 2 + 40                       # la frontera de zona, en líneas
        for y in range(int(M + 96), int(M + 400), 22):
            d.line([(fx, y), (fx, y + 12)], fill=CIAN + (220,), width=3)
        _texto(d, (fx, M + 86), "frontera de zona", fuente("sans", 22), CIAN, "mm")
        if dt >= t[0]:                                 # tú y el bicho en la capa 1
            v = min(1.0, (dt - t[0]) / max(.6, t[1] + .5 - t[0]))
            xb = M + 330 + 520 * v
            xy = xb - 110
            yb, yy = M + 330, M + 330
            if arriba:
                u = dt - t[1] - .5
                xy = fx + 60 + 260 * _eo(u / .8)
                yy = M + 330 - 160 * _eo(u / .35)
                xb = fx - 60
            a_b = 1.0
            if dt >= t[2]:
                a_b = 1 - _eo((dt - t[2] - .4) / .5)
            _pegar(im, icono(ico_bicho, 78), xb, yb, _pop(dt - t[0]), a_b)
            _pegar(im, icono(ico_yo, 84), xy, yy, _pop(dt - t[0]))
            d = ImageDraw.Draw(im)
            if dt >= t[2]:
                _texto(d, (fx - 60, yb - 70), "?", fuente("negra", 60), ORO_T, "mm", 255 * _eo((dt - t[2]) / .3))
        if dt >= t[3]:
            _sello(im, rotulo, M + ancho - 330, M + h - 60, dt - t[3], ROJO, 36, ang=-4)
        return _salida(im, dt)
    return fn


def botin(titulo, ico_jefe, ico_item, grupo, rotulo, ancho=1500):
    """El botín azul de una mazmorra (c04). grupo = 5 íconos de clase. marca 0: el jefe y el grupo · 1: cae el objeto (gris) y se
    vuelve AZUL con destello · 2: cinco copias de su apariencia vuelan, una a cada miembro del grupo, con ✔ · 3: `rotulo` verde."""
    h, T = 470, 84
    AZUL = (0, 112, 221)

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        t = [_mk(marcas, i, .4 + i * 1.2) for i in range(4)]
        jx, jy = M + ancho / 2, M + 150
        xs = [M + ancho / 2 + (k - 2) * 230 for k in range(5)]
        gy = M + 360
        if dt >= t[0]:
            _pegar(im, icono(ico_jefe, 100), jx, jy, _pop(dt - t[0]))
            for k, ic in enumerate(grupo):
                _pegar(im, icono(ic, T), xs[k], gy, _pop(dt - t[0] - .08 * k))
            d = ImageDraw.Draw(im)
        if dt >= t[1]:
            u = dt - t[1]
            iy = jy + 60 + 70 * _eo(u / .4)
            azul = u > .55
            ic = icono(ico_item, 76, apagado=not azul)
            if dt < t[2] + .2:
                _pegar(im, ic, jx, iy, _pop(u, .3))
                d = ImageDraw.Draw(im)
                if azul:
                    d.rounded_rectangle((jx - 42, iy - 42, jx + 42, iy + 42), 8, outline=AZUL + (255,), width=5)
                    if u < 1.0:
                        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
                        ImageDraw.Draw(capa).ellipse((jx - 90, iy - 90, jx + 90, iy + 90), fill=AZUL + (int(180 * (1 - (u - .55) / .45)),))
                        im.alpha_composite(capa.filter(ImageFilter.GaussianBlur(14)))
                        d = ImageDraw.Draw(im)
        if dt >= t[2]:
            for k in range(5):
                u = (dt - t[2] - .08 * k) / .55
                if u <= 0:
                    continue
                q = _eo(min(1.0, u))
                x = jx + (xs[k] - jx) * q
                y = (jy + 130) + (gy - 70 - (jy + 130)) * q
                _pegar(im, icono(ico_item, 52), x, y)
                d = ImageDraw.Draw(im)
                d.rounded_rectangle((x - 28, y - 28, x + 28, y + 28), 6, outline=AZUL + (255,), width=4)
                if u >= 1:
                    r, cx, cy = 14, xs[k] + 46, gy + 34
                    d.line([(cx - r, cy), (cx - r * .3, cy + r * .7), (cx + r, cy - r * .8)], fill=VERDE + (255,), width=6, joint="curve")
        if dt >= t[3]:
            s = _pop(dt - t[3], .35)
            _texto(d, (M + ancho / 2, M + h - 34), rotulo, fuente("negra", max(8, int(40 * s))), VERDE, "mm")
        return _salida(im, dt)
    return fn


def mudanza(titulo, canal, retrato, caja, sigue, ancho=1640):
    """Un formato que se muda de canal (anuncio). Izquierda: el canal (`canal`) con la caja `caja` y el medallón `retrato`.
    marca 0: todo aparece · 1: la caja sale por una flecha punteada hacia un canal nuevo en silueta con «?» · 2: sello «PRONTO» ·
    3: en el canal se quedan `sigue` = [texto, ...] (cada uno entra con ✔)."""
    h = 540

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        t = [_mk(marcas, i, .4 + i * 1.4) for i in range(4)]
        lx, rx, cy = M + 300, M + ancho - 300, M + 240
        if dt >= t[0]:                                 # el canal de siempre
            a = 255 * _eo((dt - t[0]) / .3)
            d.rounded_rectangle((lx - 270, cy - 130, lx + 270, cy + 220), 18, fill=(10, 16, 44, int(a * .9)), outline=ORO + (int(a),), width=4)
            _texto(d, (lx, cy - 98), canal, fuente("serif", 30), ORO_T, "mm", a)
        u1 = dt - t[1]
        q = _eo(u1 / 1.0) if u1 > 0 else 0.0
        bx = lx + (rx - lx) * q                         # la caja con el retrato viaja a la derecha
        if dt >= t[1]:
            for i in range(14):
                x = lx + 150 + i * ((rx - lx - 300) / 14)
                if x < bx:
                    d.line([(x, cy + 20), (x + 18, cy + 20)], fill=ORO_T + (200,), width=4)
            d.polygon([(rx - 170, cy + 4), (rx - 140, cy + 20), (rx - 170, cy + 36)], fill=ORO_T + (int(255 * q),))
        if dt >= t[1] - .1 or dt >= t[0]:              # el canal nuevo, en silueta
            a = 255 * _eo((dt - t[1]) / .5) if dt >= t[1] else 0
            if a > 0:
                d.rounded_rectangle((rx - 130, cy - 130, rx + 230, cy + 220), 18, fill=(4, 6, 18, int(a * .9)), outline=GRIS + (int(a),), width=4)
                _texto(d, (rx + 50, cy - 98), "CANAL NUEVO", fuente("serif", 30), BLANCO, "mm", a)
                lat = .8 + .2 * math.sin(dt * 5)
                _texto(d, (rx + 50, cy + 40), "?", fuente("negra", int(110 * lat)), GRIS, "mm", a)
        if dt >= t[0]:
            x = bx if dt >= t[1] else lx
            _pegar(im, _medallon(retrato, 62), x, cy + 10, _pop(dt - t[0]))
            d = ImageDraw.Draw(im)
            _texto(d, (x, cy + 96), caja, fuente("sans", 26), BLANCO, "mm")
        if dt >= t[2]:
            _sello(im, "PRONTO", rx + 50, cy + 180, dt - t[2], VERDE, 40, ang=-6)
        if dt >= t[3] and q >= 1:
            for k, s in enumerate(sigue):
                u = dt - t[3] - .35 * k
                if u <= 0:
                    continue
                y = cy - 30 + k * 52
                a = 255 * _eo(u / .3)
                r, cx = 11, lx - 170
                d.line([(cx - r, y), (cx - r * .3, y + r * .7), (cx + r, y - r * .8)], fill=VERDE + (int(a),), width=5, joint="curve")
                _texto(d, (cx + 26, y), s, fuente("sans", 30), BLANCO, "lm", a)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ 1-nov-2026, `wow_objetos_secretos_forever`
def _caja(d, x0, y0, x1, y1, a=255, borde=ORO, r=12):
    d.rounded_rectangle((x0, y0, x1, y1), r, fill=(6, 9, 26, int(a * .86)), outline=tuple(borde) + (int(a),), width=3)


def ocultos(titulo, cifras, icos, revela=None, sello=None, ancho=1500):
    """Una bolsa enorme con objetos tapados (gancho: 12 594 de 31 800). cifras = [(rótulo, valor, color), ...]: cada cifra corre en
    su marca; con la cifra 1 un 40 % de las casillas se tapan con «?». marca len(cifras): si hay `revela` (texto), una casilla
    tapada se destapa con destello y sale el texto; marca len(cifras)+1: `sello`."""
    cols, fil, t_c, g = 15, 4, 66, 8
    h = 112 + fil * (t_c + g) + 112
    tap = [(i * 7 + (i * i) % 5) % (cols * fil) for i in range(cols * fil * 2)]
    tap = list(dict.fromkeys(tap))[:int(cols * fil * .4)]
    ojo = tap[len(tap) // 2]

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        n = len(cifras)
        t = [_mk(marcas, i, .4 + i * 1.6) for i in range(n + 2)]
        x0, y0 = M + (ancho - cols * (t_c + g) + g) / 2, M + 100
        for i in range(cols * fil):
            x, y = x0 + (i % cols) * (t_c + g), y0 + (i // cols) * (t_c + g)
            _casilla(im, d, x, y, t_c, icos[i % len(icos)], dt - t[0] - i * .012)
            if i in tap and n > 1 and dt >= t[1] + tap.index(i) * .02:
                abierta = revela and i == ojo and dt >= t[n]
                if not abierta:
                    d.rounded_rectangle((x, y, x + t_c, y + t_c), 7, fill=(8, 8, 14, 245), outline=(95, 82, 45, 255), width=2)
                    _texto(d, (x + t_c / 2, y + t_c / 2), "?", fuente("negra", 36), GRIS, "mm")
                elif dt - t[n] < .8:
                    fl = 1 - (dt - t[n]) / .8
                    d.rounded_rectangle((x - 6, y - 6, x + t_c + 6, y + t_c + 6), 10, outline=ORO_T + (int(255 * fl),), width=5)
        yc = y0 + fil * (t_c + g) + 44
        for k, (rot, val, col) in enumerate(cifras):
            u = dt - t[k]
            if u <= 0:
                continue
            xc = M + ancho * (k + .5) / n
            v = int(val * _eo(u / 1.0))
            _texto(d, (xc, yc - 8), f"{v:,}".replace(",", " "), fuente("negra", 50), col, "mm", 255 * _eo(u / .3))
            _texto(d, (xc, yc + 36), rot, fuente("sans", 24), BLANCO, "mm", 255 * _eo(u / .3))
        if revela and dt >= t[n]:
            _sello(im, revela, M + ancho / 2, y0 + 80, dt - t[n], VERDE, 36, ang=-4)
        if sello and dt >= t[n + 1]:
            _sello(im, sello, M + ancho - 280, y0 + 150, dt - t[n + 1], ROJO, 40, ang=-7)
        return _salida(im, dt)
    return fn


def chat(lineas, comando, ancho=860):
    """La ventana de chat del juego: en la marca 0 se teclea `comando` en la caja de entrada, se envía y cada línea de `lineas`
    = [(texto, color), ...] entra en su marca (1, 2, …). Translúcida, sin panel azul: es la interfaz."""
    fh, h = 46, 74 + 46 * max(3, len(lineas)) + 74

    def fn(dt, dur, marcas):
        M = 20
        im = Image.new("RGBA", (ancho + 2 * M, h + 2 * M), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle((M, M, M + ancho, M + h - 70), fill=(0, 0, 0, 150))
        for k, b in enumerate(("General", "Combate")):
            d.rectangle((M + 10 + k * 130, M - 2, M + 130 + k * 130, M + 34), fill=(30, 30, 34, 225), outline=ORO + (200,))
            _texto(d, (M + 70 + k * 130, M + 16), b, fuente("sans", 22), ORO_T, "mm")
        t0 = _mk(marcas, 0, .3)
        for k, (s, col) in enumerate(lineas):
            tk = _mk(marcas, k + 1, t0 + 1.2 + k)
            if dt >= tk:
                _texto(d, (M + 18, M + 54 + k * fh), s, fuente("sans", 30), col, "lm", 255 * _eo((dt - tk) / .25))
        d.rectangle((M, M + h - 58, M + ancho, M + h - 6), fill=(8, 8, 12, 225), outline=ORO + (255,), width=2)
        u = dt - t0
        env = _mk(marcas, 1, t0 + 1.2)
        if 0 < u and dt < env:
            s = comando[:int(u / .09) + 1]
            cur = "|" if int(dt * 3) % 2 else ""
            _texto(d, (M + 16, M + h - 32), "Decir: " + s + cur, fuente("sans", 30), BLANCO, "lm")
        return _salida(im, dt)
    return fn


def duplica(titulo, ico, normal, doble, rotulo_doble, rotulo_normal, sello, ancho=1500):
    """Un efecto que depende del sitio. normal/doble = (texto de cifra, texto de tiempo). marca 0: panel normal · 1: panel doble con
    sus números que saltan · 2: el panel normal se apaga con `sello`."""
    h = 400

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        t = [_mk(marcas, i, .4 + i * 2) for i in range(3)]
        for k, (dat, rot, col, ti) in enumerate(((doble, rotulo_doble, VERDE, t[1]), (normal, rotulo_normal, GRIS, t[0]))):
            if dt < ti:
                continue
            u = dt - ti
            cx = M + ancho * (.27 + .46 * k)
            a = 255 * _eo(u / .3)
            apaga = .42 if k == 1 and dt >= t[2] else 1
            _caja(d, cx - 310, M + 96, cx + 310, M + h - 36, a * apaga, ORO_T if k == 0 else ORO)
            _texto(d, (cx, M + 132), rot, fuente("sans", 27), col, "mm", a * apaga)
            s = _pop(u, .3)
            _texto(d, (cx - 50, M + 240), dat[0], fuente("negra", max(8, int(104 * s))), col, "mm", a * apaga)
            _texto(d, (cx + 190, M + 240), dat[1], fuente("serif", 44), BLANCO, "mm", a * apaga)
            _texto(d, (cx, M + 318), "todos los atributos", fuente("sans", 24), BLANCO, "mm", a * apaga)
            d = ImageDraw.Draw(im)
        if dt >= t[0]:
            _pegar(im, icono(ico, 84), M + ancho / 2, M + 235, _pop(dt - t[0]))
        if dt >= t[2]:
            _sello(im, sello, M + ancho * .73, M + h - 82, dt - t[2], ROJO, 36, ang=-3)
        return _salida(im, dt)
    return fn


def conjunto(titulo, pieza1, pieza2, bonos, totales, sello, ancho=1560):
    """Conjunto de dos piezas. pieza = (ruta, nombre, sub). marca 0: pieza 1 · 1: pieza 2 y un hilo dorado las une · 2..: `bonos`
    = [texto, ...], uno por marca · luego `totales` = (texto a, texto b), que corren · la última marca: sello sobre la pieza 2."""
    h = 480

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        nb = len(bonos)
        t = [_mk(marcas, i, .4 + i * 1.2) for i in range(nb + 4)]
        x1, x2, cy, R = M + 200, M + 620, M + 230, 104
        if dt >= t[1]:
            q = _eo((dt - t[1]) / .6)
            d.line([(x1 + R, cy), (x1 + R + (x2 - x1 - 2 * R) * q, cy)], fill=ORO_T + (255,), width=6)
        for (ruta, nom, sub), x, ti in ((pieza1, x1, t[0]), (pieza2, x2, t[1])):
            if dt < ti:
                continue
            _pegar(im, _medallon(ruta, R), x, cy, _pop(dt - ti))
            d = ImageDraw.Draw(im)
            a = 255 * _eo((dt - ti) / .3)
            _texto(d, (x, cy + R + 34), nom, fuente("serif", 28), ORO_T, "mm", a)
            _texto(d, (x, cy + R + 72), sub, fuente("sans", 24), BLANCO, "mm", a)
        bx = M + 830
        for k, s in enumerate(bonos):
            if dt >= t[2 + k]:
                _texto(d, (bx, M + 130 + k * 66), s, fuente("sans", 33), VERDE, "lm", 255 * _eo((dt - t[2 + k]) / .3))
                d.ellipse((bx - 30, M + 120 + k * 66, bx - 12, M + 138 + k * 66), fill=VERDE + (255,))
        if dt >= t[2 + nb]:
            a = 255 * _eo((dt - t[2 + nb]) / .3)
            _caja(d, bx - 30, M + 300, M + ancho - 50, M + h - 46, a, ORO_T)
            _texto(d, (bx + 320, M + 340), totales[0], fuente("negra", 40), BLANCO, "mm", a)
            _texto(d, (bx + 320, M + 396), totales[1], fuente("negra", 46), ROJO, "mm", 255 * _eo((dt - t[2 + nb] - .5) / .3))
        if dt >= t[3 + nb]:
            _sello(im, sello, x2, cy, dt - t[3 + nb], ROJO, 40, ang=-8)
        return _salida(im, dt)
    return fn


def reloj_oro(titulo, ico, horas, oro, ancho=1460):
    """Un objeto que caduca aunque no juegues. marca 0: barra de `horas` que se vacía · 1: sello DESCONECTADO y zetas: sigue
    bajando · 2: cada vaciado cuesta `oro[0]`: la barra se rellena y el contador sube hasta `oro[1]` · 3: rótulo «al mes»."""
    h = 360

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        t = [_mk(marcas, i, .4 + i * 1.4) for i in range(4)]
        if dt >= t[0]:
            _pegar(im, icono(ico, 110), M + 120, M + 190, _pop(dt - t[0]))
            d = ImageDraw.Draw(im)
            v = (dt - t[0]) * (.25 if dt < t[1] else .45)
            q = 1 - (v % 1.0)
            _barra_vida(d, M + 210, M + 130, ancho - 300, 44, q, color=(70, 150, 255))
            _texto(d, (M + 210 + (ancho - 300) / 2, M + 152), f"{int(horas * q)} h", fuente("negra", 30), BLANCO, "mm")
        if dt >= t[1]:
            a = 255 * _eo((dt - t[1]) / .3)
            _texto(d, (M + 210, M + 218), "DESCONECTADO", fuente("serif", 32), GRIS, "lm", a)
            for k in range(3):
                y = M + 214 - ((dt * .8 + k * .33) % 1) * 40
                _texto(d, (M + 500 + k * 34, y), "z", fuente("negra", 30 + k * 6), BLANCO, "mm", a * .8)
        if dt >= t[2]:
            u = dt - t[2]
            v = oro[0] if u < 1.1 else oro[1]
            _texto(d, (M + ancho - 100, M + 262), f"{v} de oro", fuente("negra", 52), ORO_T, "rm", 255 * _eo(u / .3))
        if dt >= t[3]:
            _texto(d, (M + ancho - 100, M + 308), "al mes, juegues o no", fuente("sans", 26), ROJO, "rm", 255 * _eo((dt - t[3]) / .3))
        return _salida(im, dt)
    return fn


def subasta(titulo, lotes, sello=None, cab=("OBJETO", "PRECIO"), ancho=1320):
    """Tabla del mercado negro: lotes = [(ícono, nombre, valor, color), ...]; cada fila entra en su marca y, si valor es número,
    el precio corre hasta él (texto: se escribe tal cual). La marca len(lotes): `sello`."""
    fila = 72
    h = 150 + len(lotes) * fila + 30

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        x0, x1, y0 = M + 50, M + ancho - 50, M + 142
        _texto(d, (x0 + 90, y0 - 26), cab[0], fuente("sans", 22), GRIS, "lm")
        _texto(d, (x1 - 10, y0 - 26), cab[1], fuente("sans", 22), GRIS, "rm")
        d.line([(x0, y0 - 6), (x1, y0 - 6)], fill=ORO + (150,), width=2)
        for k, (ic, nom, val, col) in enumerate(lotes):
            tk = _mk(marcas, k, .4 + k * .9)
            if dt < tk:
                continue
            u, y = dt - tk, y0 + k * fila
            a = 255 * _eo(u / .25)
            off = 40 * (1 - _eo(u / .3))
            if u < .6:
                d.rectangle((x0, y, x1, y + fila - 6), fill=ORO_T + (int(60 * (1 - u / .6)),))
            _pegar(im, icono(ic, 56), x0 + 36 + off, y + 32, _pop(u))
            d = ImageDraw.Draw(im)
            _texto(d, (x0 + 90 + off, y + 32), nom, fuente("sans", 32), col, "lm", a)
            s = f"{int(val * _eo(u / .9))} de oro" if isinstance(val, int) else val
            _texto(d, (x1 - 10, y + 32), s, fuente("negra", 34), ORO_T if isinstance(val, int) else GRIS, "rm", a)
        if sello and dt >= _mk(marcas, len(lotes), 1e9):
            _sello(im, sello, M + ancho * .52, M + h / 2 + 30, dt - marcas[len(lotes)], ROJO, 38, ang=-5)
        return _salida(im, dt)
    return fn


def pizarra(palabras, traducciones, remate, ancho=1560):
    """La pizarra del pódcast: pizarra verde oscuro con marco de madera, la frase en tiza se escribe en la marca 0
    (`palabras` = [palabra, ...] en líneas de 3). traducciones = [(i_palabra | tupla de índices, texto), ...]: en la marca k+1 esas
    palabras se encienden y su traducción sale debajo. La marca len(traducciones)+1: `remate` en oro a lo ancho."""
    h = 440

    def fn(dt, dur, marcas):
        M = 26
        im = Image.new("RGBA", (ancho + 2 * M, h + 2 * M), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((M, M, M + ancho, M + h), 12, fill=(92, 58, 28, 255), outline=(40, 24, 10, 255), width=4)
        d.rectangle((M + 22, M + 22, M + ancho - 22, M + h - 22), fill=(20, 44, 36, 250))
        for k in range(30):                             # polvo de tiza
            x, y = M + 30 + (k * 137) % (ancho - 60), M + 30 + (k * 83) % (h - 60)
            d.line([(x, y), (x + 60, y + 6)], fill=(255, 255, 255, 10), width=6)
        f = fuente("serif", 62)
        t0 = _mk(marcas, 0, .3)
        ancs = [d.textlength(p + " ", font=f) for p in palabras]
        total, x = sum(ancs), 0
        xs = []
        for w in ancs:
            xs.append(x)
            x += w
        ox = M + (ancho - total) / 2
        n_tot = sum(len(p) for p in palabras)
        hechas = int((dt - t0) / .05)
        cuenta = 0
        for k, p in enumerate(palabras):
            q = max(0, min(len(p), hechas - cuenta))
            cuenta += len(p)
            lit = None
            for i, (idx, _) in enumerate(traducciones):
                if k in (idx if isinstance(idx, tuple) else (idx,)) and dt >= _mk(marcas, i + 1, 1e9):
                    lit = i
            col = ORO_T if lit is not None else (232, 236, 228)
            _texto(d, (ox + xs[k], M + 120), p[:q], f, col, "lm")
        for i, (idx, tr) in enumerate(traducciones):
            ti = _mk(marcas, i + 1, 1e9)
            if dt < ti:
                continue
            ids = idx if isinstance(idx, tuple) else (idx,)
            a = 255 * _eo((dt - ti) / .3)
            cx = ox + (xs[ids[0]] + xs[ids[-1]] + ancs[ids[-1]]) / 2
            d.line([(cx, M + 158), (cx, M + 196)], fill=ORO_T + (int(a),), width=3)
            _texto(d, (cx, M + 226), tr, fuente("sans", 34 if len(tr) < 20 else 28), CIAN, "mm", a)
        tr = _mk(marcas, len(traducciones) + 1, 1e9)
        if dt >= tr:
            _texto(d, (M + ancho / 2, M + 340), remate, fuente("serif", 50), ORO_T, "mm", 255 * _eo((dt - tr) / .4))
        return _salida(im, dt)
    return fn


def censurado(titulo, pistas, remate, ico_q="inv_misc_questionmark", ancho=1680):
    """Tooltip de legendario con todo borrado, a la izquierda, y las pistas que se le van pegando a la derecha.
    pistas = [(ícono, texto), ...] una por marca; la marca len(pistas): `remate` en sello."""
    h = 560
    fh = 66

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        x0, y0 = M + 46, M + 110
        d.rounded_rectangle((x0, y0, x0 + 520, y0 + 400), 10, fill=(8, 8, 16, 245), outline=NARANJA + (255,), width=3)
        _pegar(im, icono(ico_q, 72), x0 + 56, y0 + 54, 1)
        d = ImageDraw.Draw(im)
        d.rectangle((x0 + 106, y0 + 34, x0 + 490, y0 + 76), fill=NARANJA + (255,))
        lat = 200 + 55 * math.sin(dt * 4)
        _texto(d, (x0 + 298, y0 + 55), "NOMBRE BORRADO", fuente("sans", 26), (10, 6, 0), "mm", lat)
        for k, w in enumerate((.82, .66, .9, .58, .76, .7)):
            y = y0 + 112 + k * 44
            d.rectangle((x0 + 28, y, x0 + 28 + 464 * w, y + 26), fill=(70, 70, 76, 255))
            for j in range(0, int(464 * w), 26):        # estadísticas cifradas: ruido que parpadea
                if (j + k * 7 + int(dt * 8) * 13) % 3 == 0:
                    d.rectangle((x0 + 28 + j, y, x0 + 40 + j, y + 26), fill=(120, 120, 130, 255))
        px = x0 + 570
        for k, (ic, s) in enumerate(pistas):
            tk = _mk(marcas, k, .4 + k * .9)
            if dt < tk:
                continue
            u = dt - tk
            col, fil = k % 2, k // 2
            x, y = px + col * 500, y0 + fil * (fh + 34)
            _pegar(im, icono(ic, 58), x + 30, y + 30, _pop(u))
            d = ImageDraw.Draw(im)
            _texto(d, (x + 72, y + 30), s, fuente("sans", 26), BLANCO, "lm", 255 * _eo(u / .25))
        if dt >= _mk(marcas, len(pistas), 1e9):
            _sello(im, remate, M + ancho * .66, M + h - 86, dt - marcas[len(pistas)], ROJO, 40, ang=-4)
        return _salida(im, dt)
    return fn


def tiempos(titulo, tramos, nota=None, ancho=1400):
    """Una línea de tiempo que se recorre: tramos = [(texto, peso, color), ...], cada tramo se llena en su marca; la última marca,
    `nota`."""
    h = 300

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        tot = sum(p for _, p, _ in tramos)
        x, x1 = M + 60, M + ancho - 60
        y = M + 118
        for k, (s, p, col) in enumerate(tramos):
            w = (x1 - M - 60) * p / tot
            d.rounded_rectangle((x + 2, y, x + w - 2, y + 58), 8, fill=(4, 6, 18, 235), outline=ORO + (200,), width=2)
            tk = _mk(marcas, k, .4 + k * 1.3)
            if dt >= tk:
                q = _eo((dt - tk) / .9)
                d.rounded_rectangle((x + 4, y + 3, x + 4 + (w - 8) * q, y + 55), 7, fill=tuple(col) + (235,))
                claro = .299 * col[0] + .587 * col[1] + .114 * col[2] > 170      # relleno claro (amarillo) = texto oscuro
                _texto(d, (x + w / 2, y + 29), s, fuente("negra", 28), (22, 18, 10) if claro else BLANCO, "mm",
                       255 * _eo((dt - tk) / .3))                                   # (blanco sobre amarillo no se leía, 11-nov-2026)
            x += w
        tn = _mk(marcas, len(tramos), 1e9)
        if nota and dt >= tn:
            _texto(d, (M + ancho / 2, y + 112), nota, fuente("serif", 34), ORO_T, "mm", 255 * _eo((dt - tn) / .3))
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ competencia de voces (wow_errores_forever, 5-nov-2026)
def narrador(nombre, lema, n=None, de=None, ico=None, ancho=620):
    """Placa pequeña de quién narra (videos con varias voces que compiten), como un marco de unidad de WoW: retrato redondo
    (icono) a la izquierda, «NARRA · VOZ n DE N» en gris, el nombre en oro que entra cerrando el espaciado y el lema debajo."""
    h = 190

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, None)
        d = ImageDraw.Draw(im)
        x0 = M + 30
        if ico:
            r = 64
            cx, cy = x0 + r, M + h / 2
            ic = icono(ico, 2 * r).copy()
            mk = Image.new("L", ic.size, 0)
            ImageDraw.Draw(mk).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
            ic.putalpha(mk)
            s = _pop(dt, .4)
            if s > .05:
                t = max(2, int(2 * r * s))
                im.alpha_composite(ic.resize((t, t), Image.BILINEAR), (int(cx - t / 2), int(cy - t / 2)))
            d.ellipse((cx - r - 4, cy - r - 4, cx + r + 4, cy + r + 4), outline=ORO + (255,), width=5)
            x0 += 2 * r + 30
        arriba = "NARRA" + (f"  ·  VOZ {n} DE {de}" if n else "")
        _texto(d, (x0, M + 50), arriba, fuente("sans", 24), GRIS, "lm")
        f = fuente("serif", 52)
        tr = 22 * (1 - _eo(dt / .8))
        x = x0
        for ch in nombre.upper():
            _texto(d, (x, M + 104), ch, f, ORO_T, "lm", 255 * _eo(dt / .5))
            x += d.textlength(ch, font=f) + tr
        _texto(d, (x0, M + 152), lema, fuente("sans", 26), (220, 215, 200), "lm", 255 * _eo((dt - .4) / .5))
        return _salida(im, dt)
    return fn


def relevo(sale, entra, lema, ico_sale=None, ico_entra=None, ancho=880):
    """Relevo de voces (wow_bandas_9dic, 2-dic-2026: tres voces narran por turnos e interactúan al cambiar): la voz que SALE
    (retrato a la izquierda) se apaga y encoge bajo «PASA LA PALABRA»; una chispa dorada viaja en arco dejando estela hasta el
    retrato de la voz que ENTRA, que estalla con un anillo de luz; luego «NARRA», su nombre en oro cerrando el espaciado y su lema.
    Distinta de `narrador` (placa fija de una sola voz)."""
    h = 200
    r = 58

    def _retrato(ico, t, gris=0.0):
        ic = icono(ico, 2 * r).copy() if ico else Image.new("RGBA", (2 * r, 2 * r), (40, 40, 60, 255))
        if gris > 0:
            g = ic.convert("L").convert("RGBA")
            ic = Image.blend(ic, g, min(1, gris))
        mk = Image.new("L", ic.size, 0)
        ImageDraw.Draw(mk).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
        ic.putalpha(mk)
        return ic.resize((max(2, t), max(2, t)), Image.BILINEAR)

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, None)
        d = ImageDraw.Draw(im)
        cy = M + h / 2 + 8
        x1, x2 = M + 30 + r, M + 260 + r
        # --- la voz que sale
        u = _eo(dt / .9)
        t1 = int(2 * r * (1 - .22 * u))
        im.alpha_composite(_retrato(ico_sale, t1, gris=u * .85), (int(x1 - t1 / 2), int(cy - t1 / 2)))
        d.ellipse((x1 - t1 / 2 - 3, cy - t1 / 2 - 3, x1 + t1 / 2 + 3, cy + t1 / 2 + 3), outline=GRIS + (int(255 - 120 * u),), width=3)
        _texto(d, (x1, M + 22), "PASA LA PALABRA", fuente("sans", 17), GRIS, "mm", 255 * (1 - .5 * _eo((dt - 1.4) / .6)))
        _texto(d, (x1, M + h - 14), sale.upper(), fuente("sans", 18), (200, 195, 180), "mm", 255 * (1 - .6 * u))
        # --- chispa en arco con estela (.30 → 1.05 s)
        def arco(q):
            ax, ay = x1 + r * .7, cy
            bx, by = x2 - r * .9, cy
            cx_, cy_ = (ax + bx) / 2, cy - 78
            return ((1 - q) ** 2 * ax + 2 * (1 - q) * q * cx_ + q * q * bx, (1 - q) ** 2 * ay + 2 * (1 - q) * q * cy_ + q * q * by)
        q = (dt - .30) / .75
        if 0 < q < 1.35:
            for k in range(14):
                qq = min(1.0, q) - k * .035
                if qq <= 0:
                    continue
                vida = 1 - k / 14
                if q > 1:
                    vida *= max(0, 1 - (q - 1) / .35)
                px, py = arco(qq)
                rr = 2 + 7 * vida
                d.ellipse((px - rr, py - rr, px + rr, py + rr), fill=ORO_T + (int(230 * vida),))
            if q < 1:
                px, py = arco(q)
                d.ellipse((px - 12, py - 12, px + 12, py + 12), fill=(255, 245, 200, 255))
        # --- la voz que entra (pop a 1.0 s + anillo que se expande)
        de = dt - 1.0
        if de > 0:
            s = _pop(de, .4)
            t2 = int(2 * r * s)
            if t2 > 4:
                im.alpha_composite(_retrato(ico_entra, t2), (int(x2 - t2 / 2), int(cy - t2 / 2)))
            d.ellipse((x2 - r - 4, cy - r - 4, x2 + r + 4, cy + r + 4), outline=ORO + (int(255 * min(1, de / .2)),), width=5)
            if de < .7:
                ra = r + 6 + 70 * _eo(de / .7)
                d.ellipse((x2 - ra, cy - ra, x2 + ra, cy + ra), outline=ORO_T + (int(220 * (1 - de / .7)),), width=4)
            x0 = x2 + r + 34
            _texto(d, (x0, M + 54), "NARRA", fuente("sans", 24), GRIS, "lm", 255 * _eo(de / .4))
            # el nombre se AJUSTA al ancho de la placa (3-dic-2026: «EL HUMANO TRAS EL TELÓN» salía cortado en «EL HUMANO TRA»);
            # tope 54 px, piso 34 px; si ni así cabe, el que llama pasa un `ancho` mayor
            tam = 54
            while tam > 34 and d.textlength(entra.upper(), font=fuente("serif", tam)) > M + ancho - 28 - x0:
                tam -= 2
            f = fuente("serif", tam)
            tr = 22 * (1 - _eo(de / .8))
            x = x0
            for ch in entra.upper():
                _texto(d, (x, M + 108), ch, f, ORO_T, "lm", 255 * _eo(de / .5))
                x += d.textlength(ch, font=f) + tr
            _texto(d, (x0, M + 158), lema, fuente("sans", 26), (220, 215, 200), "lm", 255 * _eo((de - .4) / .5))
        return _salida(im, dt)
    return fn


def votacion(titulo, nombres, remate=None, icos=None, ancho=1240):
    """Papeleta de la votación con marco de WoW: los nombres en dos columnas con su casilla (o icono); la marca k enciende el
    nombre k (dorado, palomita con rebote) cuando esa voz pide el voto, en cualquier orden; los ya marcados quedan en blanco.
    Con `remate`, la marca len(nombres) lo saca abajo.
    MIDE los nombres (13-nov-2026, tes_reina_loba: opciones largas se encimaban): dos columnas solo si caben (letra 44 → 36);
    si no, una columna."""
    _d = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    UP = [n.upper() for n in nombres]
    tam, cols = None, 2
    if len(nombres) > 1:
        for t_ in (44, 40, 36):
            if max(_d.textlength(s, font=fuente("serif", t_)) for s in UP) <= ancho * .46 - 100:
                tam = t_
                break
    if tam is None:
        cols = 1
        for t_ in (44, 40, 36, 32, 28):
            tam = t_
            if max(_d.textlength(s, font=fuente("serif", t_)) for s in UP) <= ancho * .86 - 100:
                break
    filas_ = (len(nombres) + 1) // 2 if cols == 2 else len(nombres)
    h = 150 + filas_ * 92 + (90 if remate else 30)

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        ms = list(marcas[:len(nombres)]) + [None] * max(0, len(nombres) - len(marcas))
        on_ = [m is not None and dt >= m for m in ms]
        activa = max((k for k in range(len(nombres)) if on_[k]), key=lambda k: ms[k], default=-1)
        f = fuente("serif", tam)
        for k, nom in enumerate(nombres):
            col, fila = k // filas_, k % filas_
            x = M + (ancho * .08 if col == 0 else ancho * .54)
            y = M + 140 + fila * 92
            on = on_[k]
            c = ORO_T if k == activa else BLANCO if on else GRIS
            if icos and icos[k]:
                _casilla(im, d, x, y - 30, 60, icos[k], (dt - ms[k]) if on else None, apagado=not on)
            else:
                d.rounded_rectangle((x, y - 26, x + 52, y + 26), 7, fill=(4, 6, 18, 235), outline=(95, 82, 45, 255), width=2)
            if on:
                u = _pop(dt - ms[k], .35)
                r = 20 * u
                cx = x + 30
                d.line([(cx - r, y), (cx - r * .3, y + r * .8), (cx + r, y - r)], fill=VERDE + (255,), width=7)
            _texto(d, (x + 84, y), nom.upper(), f, c, "lm")
        mr = marcas[len(nombres)] if remate and len(marcas) > len(nombres) else None
        if mr is not None and dt >= mr:
            _texto(d, (M + ancho / 2, M + h - 52), remate, fuente("sans", 34), BLANCO, "mm", 255 * _eo((dt - mr) / .5))
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ add-ons de Forever (wow_addons_forever, 7-nov-2026)
def _cifra(v):
    """215000000 -> «215 M», 192 -> «192», 94000 -> «94 mil» (como lo dice la voz)."""
    if v >= 1e6:
        return f"{v / 1e6:.0f} M" if v >= 1e7 else f"{v / 1e6:.1f} M".replace(".", ",")
    if v >= 1e3:
        return f"{v / 1e3:.0f} mil"
    return str(int(v))


def buscador(consulta, resultados, total, remate=None, ancho=1180):
    """Buscador de add-ons (CurseForge) con marco de WoW: la consulta se teclea, luego las filas de resultados caen una a una
    (casi todas con el mismo nombre) y el total corre hasta `total`. marcas: [teclea, fila1.., remate]."""
    nf = len(resultados)
    h = 96 + 86 + nf * 64 + (84 if remate else 24)

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, None)
        d = ImageDraw.Draw(im)
        t0 = _mk(marcas, 0, .2)
        y = M + 40
        d.rounded_rectangle((M + 40, y, M + ancho - 40, y + 70), 12, fill=(4, 6, 18, 245), outline=ORO + (255,), width=3)
        n = max(0, min(len(consulta), int((dt - t0) / .055))) if dt >= t0 else 0
        cur = "|" if int(dt * 2.5) % 2 == 0 else ""
        im.alpha_composite(icono("inv_misc_spyglass_02", 48), (M + 56, y + 11))
        _texto(d, (M + 120, y + 35), consulta[:n] + cur, fuente("sans", 36), BLANCO, "lm")
        if n >= len(consulta):
            tt = t0 + len(consulta) * .055
            u = _eo((dt - tt) / 1.6)
            _texto(d, (M + ancho - 70, y + 35), f"{int(round(total * u))} RESULTADOS", fuente("negra", 32), ORO_T, "rm")
        for k, nom in enumerate(resultados):
            tk = _mk(marcas, k + 1, t0 + 1.2 + k * .35)
            if dt < tk:
                continue
            yy = M + 140 + k * 64 - int(24 * (1 - _eo((dt - tk) / .3)))
            a = 255 * _eo((dt - tk) / .3)
            d.rounded_rectangle((M + 40, yy, M + ancho - 40, yy + 54), 8, fill=(10, 14, 36, int(a * .9)), outline=(95, 82, 45, int(a)), width=2)
            if a > 30:
                im.alpha_composite(icono("ability_warrior_defensivestance", 40), (M + 50, yy + 7))
            _texto(d, (M + 108, yy + 27), nom, fuente("sans", 30), BLANCO, "lm", a)
            _texto(d, (M + ancho - 64, yy + 27), "WoW Forever", fuente("sans", 24), GRIS, "rm", a)
        mr = _mk(marcas, nf + 1, 1e9)
        if remate and dt >= mr:
            s = _pop(dt - mr, .35)
            _texto(d, (M + ancho / 2, M + h - 46), remate, fuente("negra", max(8, int(44 * s))), (255, 70, 60), "mm")
        return _salida(im, dt)
    return fn


def descargas(titulo, filas_, remate=None, ancho=1400):
    """Barras de descargas en escala logarítmica: filas_ = [(ícono, nombre, valor), ...]; la fila k entra en la marca k y su
    barra crece mientras la cifra corre («215 M», «192»). remate = (texto, i_marca) en verde."""
    T = 64
    af = T + 26
    h = 96 + len(filas_) * af + (74 if remate else 16)
    top = max(v for _, _, v in filas_)
    vmax = math.log10(top + 1)

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 470, M + ancho - 210
        for k, (ico, nom, v) in enumerate(filas_):
            tk = _mk(marcas, k, .4 + k * .9)
            if dt < tk:
                continue
            y = M + 92 + k * af
            a = 255 * _eo((dt - tk) / .3)
            _casilla(im, d, M + 36, y, T, ico, dt - tk)
            _texto(d, (M + 36 + T + 20, y + T / 2), nom, fuente("sans", 32), BLANCO, "lm", a)
            u = _eo((dt - tk) / 1.2)
            w = (x1 - x0) * math.log10(v + 1) / vmax * u
            d.rounded_rectangle((x0, y + 14, x1, y + T - 14), 8, fill=(4, 6, 18, 235), outline=(95, 82, 45, 255), width=2)
            if w > 6:
                col = VERDE if v == top else ORO_T
                d.rounded_rectangle((x0 + 3, y + 17, x0 + 3 + w, y + T - 17), 6, fill=tuple(col) + (235,))
            _texto(d, (M + ancho - 40, y + T / 2), _cifra(v * u if u < 1 else v), fuente("serif", 48), ORO_T if u < 1 else BLANCO, "rm", a)
        if remate and len(marcas) > remate[1] and dt >= marcas[remate[1]]:
            s = _pop(dt - marcas[remate[1]], .35)
            _texto(d, (M + ancho / 2, M + h - 42), remate[0], fuente("negra", max(8, int(44 * s))), VERDE, "mm")
        return _salida(im, dt)
    return fn


def hecho_en_casa(titulo, addons, sello=None, ancho=1500):
    """Ficha de los add-ons propios: addons = [(ícono, nombre, línea1, línea2), ...] en tarjetas lado a lado que se voltean en
    su marca; el sello (p. ej. «GRATIS») cae en la marca len(addons)."""
    n = len(addons)
    h = 420

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        wc = (ancho - 80 - (n - 1) * 40) / n
        for k, (ico, nom, l1, l2) in enumerate(addons):
            tk = _mk(marcas, k, .3 + k * .8)
            if dt < tk:
                continue
            x = M + 40 + k * (wc + 40)
            q = _eo((dt - tk) / .45)
            cx, half = x + wc / 2, max(2, wc / 2 * math.sin(q * math.pi / 2))
            y0, y1 = M + 96, M + h - 40
            d.rounded_rectangle((cx - half, y0, cx + half, y1), 14, fill=(10, 16, 44, 245), outline=ORO_T + (255,), width=3)
            if q > .9:
                im.alpha_composite(icono(ico, 110), (int(x + 30), int(y0 + 34)))
                d.rounded_rectangle((x + 28, y0 + 32, x + 142, y0 + 146), 10, outline=ORO + (255,), width=3)
                _texto(d, (x + 170, y0 + 70), nom, fuente("serif", 44), ORO_T, "lm")
                _texto(d, (x + 170, y0 + 122), "Add-on hecho en casa", fuente("sans", 24), GRIS, "lm")
                _texto(d, (x + 34, y0 + 196), l1, fuente("sans", 30), BLANCO, "lm")
                _texto(d, (x + 34, y0 + 240), l2, fuente("sans", 30), (190, 230, 190), "lm")
        if sello:
            _sello(im, sello, M + ancho - 190, M + 96, dt - _mk(marcas, n, 1e9), VERDE, tam=52, ang=-8)
        return _salida(im, dt)
    return fn


def meta(titulo, etapas, hecho, remate=None, ancho=1640):
    """Meta colectiva por etapas (el doblaje: Villanorte → … → Azeroth entero): etapas = [(ícono, rótulo), ...]; las primeras
    `hecho` salen ya cumplidas (palomita verde); las demás se encienden en dorado una por marca y la barra avanza; el remate,
    en la marca siguiente."""
    n = len(etapas)
    h = 380

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        xs = [M + 150 + i * (ancho - 300) / (n - 1) for i in range(n)]
        y = M + 170
        d.rounded_rectangle((xs[0], y - 9, xs[-1], y + 9), 9, fill=(4, 6, 18, 235), outline=(95, 82, 45, 255), width=2)
        tks = [None] * hecho + [_mk(marcas, i - hecho, 1e9) for i in range(hecho, n)]
        on = [i < hecho or dt >= tks[i] for i in range(n)]
        last = max((i for i in range(n) if on[i]), default=-1)   # hecho=0 antes de la 1.ª marca: nada encendido (22-nov-2026)
        frac = xs[last] - xs[0] if last >= 0 else 0
        if last >= hecho and last > 0:
            prev = xs[last - 1] - xs[0]
            frac = prev + (frac - prev) * _eo((dt - tks[last]) / .8)
        if frac > 0:
            d.rounded_rectangle((xs[0] + 2, y - 6, xs[0] + frac, y + 6), 6, fill=VERDE + (230,))
        for i, (ico, rot) in enumerate(etapas):
            x = xs[i]
            if on[i]:
                _casilla(im, d, int(x - 42), int(y - 42), 84, ico, (dt + 1) if i < hecho else dt - tks[i])
            else:
                _casilla(im, d, int(x - 42), int(y - 42), 84, ico, 1.0, apagado=True)
            _texto(d, (x, y + 76), rot, fuente("sans", 28), BLANCO if on[i] else GRIS, "mm")
            if i < hecho:
                cx, cy, r = x + 34, y - 40, 14
                d.ellipse((cx - 20, cy - 20, cx + 20, cy + 20), fill=(10, 60, 10, 255), outline=VERDE + (255,), width=3)
                d.line([(cx - r * .7, cy), (cx - r * .2, cy + r * .6), (cx + r * .7, cy - r * .6)], fill=VERDE + (255,), width=5)
        mr = _mk(marcas, n - hecho, 1e9)
        if remate and dt >= mr:
            s = _pop(dt - mr, .35)
            _texto(d, (M + ancho / 2, M + h - 46), remate, fuente("negra", max(8, int(42 * s))), ORO_T, "mm")
        return _salida(im, dt)
    return fn


def enlaces(titulo, items, nota=None, ancho=1240):
    """Placa de enlaces «en la descripción»: items = [(ícono, nombre, sub), ...], uno por marca; una flecha que late apunta
    hacia abajo (la descripción) y `nota` sale al final."""
    h = 96 + len(items) * 112 + (80 if nota else 20)

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        for k, (ico, nom, sub) in enumerate(items):
            tk = _mk(marcas, k, .3 + k * .7)
            if dt < tk:
                continue
            y = M + 96 + k * 112
            a = 255 * _eo((dt - tk) / .3)
            dx = int(60 * (1 - _eo((dt - tk) / .35)))
            d.rounded_rectangle((M + 40 + dx, y, M + ancho - 150 + dx, y + 92), 12, fill=(10, 16, 44, int(a)), outline=ORO + (int(a),), width=2)
            _casilla(im, d, M + 54 + dx, y + 10, 72, ico, dt - tk)
            _texto(d, (M + 150 + dx, y + 32), nom, fuente("serif", 40), ORO_T, "lm", a)
            _texto(d, (M + 150 + dx, y + 70), sub, fuente("sans", 26), BLANCO, "lm", a)
        if dt > .5:
            cx, cy = M + ancho - 85, M + 150 + 14 * math.sin(dt * 5)
            d.polygon([(cx - 34, cy), (cx + 34, cy), (cx, cy + 46)], fill=VERDE + (255,))
            d.rectangle((cx - 13, cy - 44, cx + 13, cy), fill=VERDE + (255,))
        mn = _mk(marcas, len(items), 1e9)
        if nota and dt >= mn:
            _texto(d, (M + ancho / 2, M + h - 44), nota, fuente("sans", 32), (220, 215, 200), "mm", 255 * _eo((dt - mn) / .4))
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ 2-dic-2026, `wow_bandas_9dic` (las 3 bandas de WoW Forever)
# R48 (≥ 3 animaciones nuevas por video): relevo/votacion (arriba) + gema, reputacion, fases y sellos, pensadas para ESE guion.
_srcc = {}
VIOLETA = (170, 80, 235)


def _src(src, tam):
    """Imagen cuadrada de `tam` px: ruta (pegatina o cara; recorte DESDE ARRIBA si es alta, ahí está la cara) o nombre de
    ícono de Wowhead («ico:» opcional)."""
    k = (str(src), tam)
    if k not in _srcc:
        if src and os.path.exists(str(src)):
            im = Image.open(src).convert("RGBA")
            q = min(im.size)
            x0 = (im.width - q) // 2
            y0 = 0 if im.height > im.width else (im.height - q) // 2
            im = im.crop((x0, y0, x0 + q, y0 + q)).resize((tam, tam), Image.LANCZOS)
            f = Image.new("RGBA", (tam, tam), (8, 10, 26, 255))
            f.alpha_composite(im)
            im = f
        else:
            im = icono(str(src).replace("ico:", ""), tam).copy()
        _srcc[k] = im
    return _srcc[k]


def _halo(im, cx, cy, r, color, alfa):
    """Brillo difuso (capa aparte: ImageDraw no mezcla el alfa y abriría un agujero al clip)."""
    if alfa <= 0.01 or r < 2:
        return
    capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(capa).ellipse((cx - r, cy - r, cx + r, cy + r), fill=tuple(color) + (int(255 * min(1, alfa)),))
    im.alpha_composite(capa.filter(ImageFilter.GaussianBlur(max(2, r * .35))))


def _ranura(im, cx, cy, t, src, u, color=ORO, apagado=False):
    """Casilla de inventario centrada con la imagen de `src` (u = s desde que entró; None = vacía con «?»)."""
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((cx - t / 2, cy - t / 2, cx + t / 2, cy + t / 2), 9, fill=(4, 6, 18, 235), outline=(95, 82, 45, 255), width=2)
    if u is None or u <= 0:
        _texto(d, (cx, cy), "?", fuente("serif", int(t * .5)), GRIS, "mm")
        return
    s = _pop(u, .3)
    ic = _src(src, int(t - 10))
    if apagado:
        g = ic.convert("L").convert("RGBA")
        ic = Image.blend(ic, g, .8)
    _pegar(im, ic, cx, cy, s)
    ImageDraw.Draw(im).rounded_rectangle((cx - t / 2, cy - t / 2, cx + t / 2, cy + t / 2), 9, outline=tuple(color) + (255,), width=3)


def gema(titulo, fragmentos, gema_, destino=None, ancho=1500):
    """Piezas que se FUNDEN en una (wow_bandas_9dic, t_puerta: los 5 fragmentos corruptos → la gema corrupta → los Vigías).
    fragmentos = [(ícono|ruta, nombre), ...]; gema_ = (ícono|ruta, nombre); destino = (ícono|ruta, texto, sub) o None.
    Al entrar: una ranura vacía con «?» por fragmento, en arco sobre un altar de runas.
    marca k (k < n): el fragmento k cae en su ranura con su nombre y un hilo violeta baja al altar ·
    marca n: los fragmentos vuelan en espiral al centro, destello y nace la gema, que late en violeta con su nombre ·
    marca n+1 (si hay destino): la gema se desliza a la derecha hasta el medallón del destino (flecha + texto)."""
    n, h, T = len(fragmentos), 560, 104
    cx = 26 + (ancho * .40 if destino else ancho / 2)
    cy, rx, ry = 26 + 410, min(470, ancho * .31), 230
    angs = [math.pi + .24 + k * (math.pi - .48) / max(1, n - 1) for k in range(n)]
    slots = [(cx + rx * math.cos(a), cy + ry * math.sin(a)) for a in angs]

    def fn(dt, dur, marcas):
        t = [marcas[i] if i < len(marcas) else (.5 + i * .6 if i < n else 1e9) for i in range(n + 2)]
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        gx, gy = cx, cy - 40
        # altar: círculo de runas que gira despacio
        rr = 70
        for k in range(12):
            a = k * math.pi / 6 + dt * .4
            x, y = gx + rr * math.cos(a), gy + 22 + rr * .38 * math.sin(a)
            d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=ORO + (150,))
        d.ellipse((gx - rr, gy + 22 - rr * .38, gx + rr, gy + 22 + rr * .38), outline=ORO + (120,), width=2)
        tf = t[n]
        fusion = dt >= tf
        uf = (dt - tf) / .9 if fusion else 0
        # hilos violetas de cada fragmento colocado al altar (hasta la fusión)
        if not fusion or uf < .3:
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            cd = ImageDraw.Draw(capa)
            for k, (sx, sy) in enumerate(slots):
                if dt >= t[k] + .25:
                    a = int(170 * _eo((dt - t[k] - .25) / .4) * (1 - min(1, uf / .3)))
                    cd.line([(sx, sy + T / 2), (gx, gy)], fill=VIOLETA + (a,), width=4)
            im.alpha_composite(capa.filter(ImageFilter.GaussianBlur(2)))
            d = ImageDraw.Draw(im)
        for k, ((src, nom), (sx, sy)) in enumerate(zip(fragmentos, slots)):
            if not fusion:
                lleno = dt >= t[k]
                _ranura(im, sx, sy, T, src, (dt - t[k]) if lleno else None, VIOLETA)
                d = ImageDraw.Draw(im)
                if lleno:
                    _texto(d, (sx, sy + T / 2 + 26), nom, fuente("sans", 24), BLANCO, "mm", 255 * _eo((dt - t[k]) / .35))
                    if dt - t[k] < .5:
                        _halo(im, sx, sy, T * .8, VIOLETA, .6 * (1 - (dt - t[k]) / .5))
                        d = ImageDraw.Draw(im)
            elif uf < 1:                                # vuelo en espiral al centro
                q = _eo(uf)
                a0 = math.atan2(sy - gy, sx - gx) + q * math.pi * 1.2
                r0 = math.hypot(sx - gx, sy - gy) * (1 - q)
                x, y = gx + r0 * math.cos(a0), gy + r0 * math.sin(a0)
                _pegar(im, _src(src, T - 10), x, y, 1 - .6 * q, 1 - .5 * q)
        d = ImageDraw.Draw(im)
        if fusion:
            fl = max(0.0, 1 - abs(uf - 1) / .35)
            if fl > 0:
                _halo(im, gx, gy, 190, (230, 190, 255), .9 * fl)
            ug = dt - tf - .85
            if ug > 0:
                td = t[n + 1]
                mov = _eo((dt - td) / .8) if destino and dt >= td else 0.0
                dx_ = (26 + ancho - 230) - 330 - gx
                x, y = gx + dx_ * mov, gy
                lat = .5 + .5 * math.sin(dt * 5)
                _halo(im, x, y, 120 - 30 * mov, VIOLETA, .55 + .25 * lat)
                g = _src(gema_[0], 150)
                _pegar(im, g, x, y, _pop(ug, .4) * (1 - .25 * mov))
                d = ImageDraw.Draw(im)
                d.rounded_rectangle((x - 75 * (1 - .25 * mov), y - 75 * (1 - .25 * mov), x + 75 * (1 - .25 * mov), y + 75 * (1 - .25 * mov)),
                                    10, outline=VIOLETA + (255,), width=4)
                _texto(d, (x, y + 108), gema_[1].upper(), fuente("serif", 36), (215, 170, 255), "mm", 255 * _eo(ug / .4))
                if mov > 0:                              # la receta queda a la izquierda: 5 fragmentos = la gema (2-dic: se veía vacío)
                    paso_f = min(84, (x - 75 - 70 - (M + 70)) / max(1, n))
                    for k, (src, nom) in enumerate(fragmentos):
                        fx_ = M + 70 + paso_f * (k + .5)
                        _pegar(im, _src(src, int(paso_f - 14)), fx_, y, _pop(mov - k * .06, .3), mov)
                    d = ImageDraw.Draw(im)
                    _texto(d, (M + 70 + paso_f * n / 2, y + 74), f"{n} FRAGMENTOS", fuente("sans", 24), BLANCO, "mm", 255 * mov)
                    _texto(d, (x - 75 - 36, y), "=", fuente("serif", 60), ORO_T, "mm", 255 * mov)
        if destino and dt >= t[n + 1]:
            u = dt - t[n + 1]
            px, py = 26 + ancho - 230, gy
            ax0, ax1 = px - 330 + 75, px - 110
            q = _eo((u - .7) / .4) if u > .7 else 0.0
            if ax1 > ax0 and q > 0:
                d.line([(ax0, py), (ax0 + (ax1 - ax0) * q, py)], fill=ORO_T + (255,), width=6)
                if q > .9:
                    d.polygon([(ax1 + 26, py), (ax1 - 4, py - 18), (ax1 - 4, py + 18)], fill=ORO_T + (255,))
            src, txt, sub = (list(destino) + [None, None])[:3]
            if src and os.path.exists(str(src)):
                _pegar(im, _medallon(src, 82), px, py, _pop(u - .3))
            else:
                _ranura(im, px, py, 150, src, u - .3)
            d = ImageDraw.Draw(im)
            a = 255 * _eo((u - .5) / .4)
            _texto(d, (px, py + 118), txt.upper(), fuente("serif", 34), ORO_T, "mm", a)
            if sub:
                _texto(d, (px, py + 156), sub, fuente("sans", 24), BLANCO, "mm", a)
        return _salida(im, dt)
    return fn


_REP_COLOR = dict(NEUTRAL=(220, 190, 30), AMISTOSO=(70, 175, 55), HONORABLE=(40, 190, 85), VENERADO=(30, 185, 150),
                  EXALTADO=(40, 205, 215))


def reputacion(titulo, faccion, premio=None, sube=None, niveles=("NEUTRAL", "AMISTOSO", "HONORABLE", "VENERADO", "EXALTADO"),
               meta=2, lleno=0.0, hasta=None, pregunta="¿CUÁNTA?", nota_meta=None, sello=None,
               pasos=("barra", "premio", "sube", "meta", "sello"), ancho=1500):
    """Barra de REPUTACIÓN del juego que abre una puerta (wow_bandas_9dic, t_puerta: los Vigías y el Broche de los Celadores).
    faccion = (ícono|ruta, nombre); premio = (ícono|ruta, nombre, sub) a la derecha; sube = (ícono|ruta, rótulo) = lo que la sube.
    La barra va partida en `niveles` con el color de cada rango del juego; `lleno` = dónde empieza (0..1 del total).
    Las marcas disparan los PASOS en el orden de `pasos` (los que no estén, no salen):
      barra  · la placa de la facción y la barra (se llena hasta `lleno`)
      premio · el premio se FORJA a la derecha: chispas doradas, casilla que se enciende, nombre y sub
      sube   · el objeto que sube la reputación cae sobre la barra con «+» que flotan; la barra crece hasta `hasta`
               (por defecto, justo antes del rango `meta`) y se queda latiendo
      meta   · el rango `meta` se enciende en oro con una bandera y la burbuja `pregunta` (y `nota_meta` debajo)
      sello  · `sello` rojo (texto corto) que cae sobre la barra.
    Solo dibuja lo que la voz dice: nunca cifras de reputación que nadie publicó."""
    h = 520 + (78 if sello and nota_meta else 0)        # con nota y sello, el sello va en su fila (2-dic: tapaba la barra)
    nv = len(niveles)
    bx0, bx1 = 26 + 60, 26 + ancho - (440 if premio else 60)
    by, bh = 26 + 230, 46
    hasta = (meta / nv - .03) if hasta is None else hasta

    def fn(dt, dur, marcas):
        t = {p: (marcas[i] if i < len(marcas) else 1e9) for i, p in enumerate(pasos)}
        t.setdefault("barra", 0.0)
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        if dt < t["barra"]:
            return _salida(im, dt)
        u0 = dt - t["barra"]
        a0 = 255 * _eo(u0 / .35)
        # facción
        _ranura(im, M + 92, M + 118, 76, faccion[0], u0)
        d = ImageDraw.Draw(im)
        _texto(d, (M + 146, M + 106), faccion[1].upper(), fuente("serif", 40), ORO_T, "lm", a0)
        _texto(d, (M + 146, M + 142), "REPUTACIÓN", fuente("sans", 22), GRIS, "lm", a0)
        # relleno
        q = lleno * _eo(u0 / .6)
        if dt >= t.get("sube", 1e9):
            us = dt - t["sube"] - .5
            if us > 0:
                q = lleno + (hasta - lleno) * _eo(us / 3.0)
        w = bx1 - bx0
        d.rounded_rectangle((bx0 - 4, by - 4, bx1 + 4, by + bh + 4), 8, fill=(0, 0, 0, 255), outline=ORO + (int(a0),), width=3)
        d.rectangle((bx0, by, bx1, by + bh), fill=(22, 16, 10, 255))
        seg = w / nv
        for k, nom in enumerate(niveles):
            x0 = bx0 + k * seg
            f = max(0.0, min(1.0, (q * w - k * seg) / seg))
            col = _REP_COLOR.get(nom.upper(), (60, 180, 60))
            if f * seg >= 2:
                d.rectangle((x0, by, x0 + f * seg, by + bh), fill=col + (255,))
                d.rectangle((x0, by + 4, x0 + f * seg, by + bh * .36), fill=tuple(min(255, c + 60) for c in col) + (255,))
            if k:
                d.line([(x0, by), (x0, by + bh)], fill=(0, 0, 0, 255), width=3)
            on_meta = k == meta and dt >= t.get("meta", 1e9)
            c = ORO_T if on_meta else (BLANCO if q * w > x0 - bx0 + 1 else GRIS)
            _texto(d, (x0 + seg / 2, by + bh + 30), nom.upper(), fuente("sans", 23 if not on_meta else 26), c, "mm", a0)
        if dt >= t.get("sube", 1e9) and q < hasta + .001 and dt - t["sube"] > .5:     # punta de la barra latiendo
            xq = bx0 + q * w
            _halo(im, xq, by + bh / 2, 34, (255, 250, 200), .35 + .25 * math.sin(dt * 7))
            d = ImageDraw.Draw(im)
        # lo que la sube
        if sube and dt >= t.get("sube", 1e9):
            us = dt - t["sube"]
            sx, sy = bx0 + 60, by + bh + 120
            caida = 1 - _eo(us / .45)
            _ranura(im, sx, sy + 60 * caida, 92, sube[0], us, (90, 160, 255))
            d = ImageDraw.Draw(im)
            _texto(d, (sx + 62, sy + 60 * caida), sube[1], fuente("sans", 28), BLANCO, "lm", 255 * _eo(us / .4))
            for k in range(8):                           # «+» que flotan de la estatuilla a la barra
                s0 = .5 + k * .45
                uu = (us - s0) / .9
                if 0 <= uu <= 1 and us < 4.4:
                    px = sx + 20 + k * 9 + (bx0 + q * w - sx - 20) * _eo(uu) * .7
                    py = sy - 30 + (by + bh + 6 - sy + 30) * _eo(uu)
                    _texto(d, (px, py), "+", fuente("negra", 34), VERDE, "mm", 255 * (1 - uu))
        # la meta
        if dt >= t.get("meta", 1e9):
            um = dt - t["meta"]
            mx = bx0 + meta * seg
            ab = _eo(um / .35)
            d.line([(mx, by - 6), (mx, by - 74)], fill=ORO_T + (int(255 * ab),), width=4)
            d.polygon([(mx, by - 74), (mx + 46, by - 62), (mx, by - 50)], fill=ROJO + (int(255 * ab),))
            if pregunta:
                bxx = mx + 64
                tw = d.textlength(pregunta, font=fuente("serif", 34))
                d.rounded_rectangle((bxx, by - 98, bxx + tw + 36, by - 44), 14, fill=(10, 14, 38, int(235 * ab)),
                                    outline=ORO_T + (int(255 * ab),), width=3)
                _texto(d, (bxx + 18 + tw / 2, by - 71), pregunta, fuente("serif", 34), ORO_T, "mm", 255 * ab)
            if nota_meta:
                _texto(d, (bx0 + (bx1 - bx0) * .62, by + bh + 120), nota_meta, fuente("sans", 28), BLANCO, "mm", 255 * _eo((um - .3) / .4))
        # el premio
        if premio and dt >= t.get("premio", 1e9):
            up = dt - t["premio"]
            px, py = 26 + ancho - 220, by + bh / 2 - 26
            if up < 1.0:
                for k in range(16):                     # chispas de forja
                    a = k * 2 * math.pi / 16 + k
                    r = 30 + 150 * _eo(up / 1.0)
                    x, y = px + r * math.cos(a), py + r * math.sin(a) * .8
                    rr = 5 * (1 - up)
                    d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=ORO_T + (int(255 * (1 - up)),))
                _halo(im, px, py, 120, (255, 220, 120), .8 * (1 - up))
            else:
                _halo(im, px, py, 96, (255, 215, 90), .22 + .12 * math.sin(dt * 3))
            _ranura(im, px, py, 132, premio[0], up - .15)
            d = ImageDraw.Draw(im)
            a = 255 * _eo((up - .35) / .4)
            nom = premio[1].upper().split()
            lin = [" ".join(nom)] if len(premio[1]) <= 16 else [" ".join(nom[:(len(nom) + 1) // 2]), " ".join(nom[(len(nom) + 1) // 2:])]
            for j, l in enumerate(lin):
                _texto(d, (px, py + 96 + 36 * j), l, fuente("serif", 30), ORO_T, "mm", a)
            if len(premio) > 2 and premio[2]:
                _texto(d, (px, py + 100 + 36 * len(lin)), premio[2], fuente("sans", 23), BLANCO, "mm", a)
        if sello and dt >= t.get("sello", 1e9):
            _sello(im, sello, bx0 + (bx1 - bx0) * .62, by + bh + (196 if nota_meta else 30), dt - t["sello"], ROJO, 34, ang=-4)
        return _salida(im, dt)
    return fn


def fases(retrato, nombre, fases_, activa, vida0=None, sello=None, ancho=1640):
    """FASES de un jefe sobre su barra de vida (wow_bandas_9dic, o_fases: Onyxia 100→65 suelo · 65→40 aire · 40→0 suelo+rugido).
    fases_ = [dict(hasta=65, nombre="FASE 1", sub="EN EL SUELO", ico=ícono|ruta, habs=["Aliento de llamas", ...], aire=False), ...]
    activa = índice de la fase que cuenta la voz; vida0 = % de vida al entrar (por defecto, el inicio de esa fase).
    Arriba: retrato en medallón, nombre y la barra de vida con una muesca en cada `hasta` (65 %, 40 %) y el % que corre.
    Abajo: una carta por fase (las pasadas con ✔ y apagadas; las que faltan, grises; la activa con borde de oro que late).
    marca 0: la barra cae de `vida0` al inicio de la fase activa: al cruzar la muesca, destello y la carta se enciende
             (en fases con `aire=True` el retrato se eleva y flota) ·
    marcas 1..k: las habilidades de la fase activa se encienden una a una (punto rojo + texto) ·
    marca k+1 (si hay `sello`): sello rojo sobre la carta activa."""
    h, R = 560, 74
    ini = [100] + [f["hasta"] for f in fases_[:-1]]
    v_ini = ini[activa] if vida0 is None else vida0
    n = len(fases_)
    cw = (ancho - 120 - (n - 1) * 24) / n
    _d = ImageDraw.Draw(Image.new("L", (4, 4)))
    tam_h = 31                                           # las habilidades caben en su carta (hoja 2-dic: se salían)
    while tam_h > 20 and max([_d.textlength(x, font=fuente("sans", tam_h)) for f in fases_ for x in f.get("habs", [])] or [0]) > cw - 84:
        tam_h -= 1

    def fn(dt, dur, marcas):
        nh = len(fases_[activa].get("habs", []))
        t = [marcas[i] if i < len(marcas) else (.3 if i == 0 else 1e9) for i in range(nh + 2)]
        im, M = _base(ancho, h, None)
        d = ImageDraw.Draw(im)
        # vida: cae de v_ini al inicio de la activa en la marca 0; luego baja despacio dentro de su tramo
        v = v_ini
        cruce = None
        if dt >= t[0]:
            u = dt - t[0]
            v = v_ini + (ini[activa] - v_ini) * _eo(u / .9)
            if v_ini != ini[activa]:
                cruce = u - .9
            hasta = fases_[activa]["hasta"]
            if u > .9:
                v = ini[activa] - (ini[activa] - hasta) * .5 * _eo((u - .9) / max(4.0, dur - t[0] - 1.5))
        aire = fases_[activa].get("aire") and dt >= t[0] + .6
        ry = -16 - 10 * math.sin(dt * 2.2) if aire else 0
        mx, my = M + 60 + R, M + 40 + R + ry
        _pegar(im, _medallon(retrato, R), mx, my, _pop(dt, .4))
        d = ImageDraw.Draw(im)
        bx0, bx1, by, bh = M + 60 + 2 * R + 40, M + ancho - 60, M + 92, 44
        _texto(d, (bx0, M + 54), nombre.upper(), fuente("serif", 44), ROJO, "lm")
        _texto(d, (bx1, M + 54), f"{int(round(v))} %", fuente("serif", 46), BLANCO, "rm")
        _barra_vida(d, bx0, by, bx1 - bx0, bh, v / 100, (200, 40, 30))
        for f in fases_[:-1]:                            # muescas
            x = bx0 + (bx1 - bx0) * f["hasta"] / 100
            d.line([(x, by - 12), (x, by + bh + 12)], fill=ORO_T + (255,), width=4)
            _texto(d, (x, by + bh + 32), f"{f['hasta']} %", fuente("sans", 24), ORO_T, "mm")
        if cruce is not None and -.25 < cruce < .6:
            x = bx0 + (bx1 - bx0) * ini[activa] / 100
            _halo(im, x, by + bh / 2, 90, (255, 230, 140), 1 - abs(cruce - .1) / .6)
            d = ImageDraw.Draw(im)
        # cartas
        cy0 = M + 200
        for k, f in enumerate(fases_):
            x0 = M + 60 + k * (cw + 24)
            on = k == activa and dt >= t[0] + .5
            pasada = k < activa
            col = ORO_T if on else (GRIS if not pasada else (150, 150, 150))
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(capa).rounded_rectangle((x0, cy0, x0 + cw, M + h - 34), 14, fill=(6, 10, 30, 200 if on else 150))
            im.alpha_composite(capa)
            d = ImageDraw.Draw(im)
            lat = .5 + .5 * math.sin(dt * 4) if on else 0
            d.rounded_rectangle((x0, cy0, x0 + cw, M + h - 34), 14, outline=(ORO_T if on else (70, 64, 44)) + (255,),
                                width=4 if on else 2)
            if on:
                _halo(im, x0 + cw / 2, cy0, 40, (255, 220, 120), .15 + .15 * lat)
                d = ImageDraw.Draw(im)
            if f.get("ico"):
                _ranura(im, x0 + 58, cy0 + 60, 76, f["ico"], 1.0 if (on or pasada) else None, ORO if on else (95, 82, 45),
                        apagado=not on)
                d = ImageDraw.Draw(im)
            _texto(d, (x0 + 112, cy0 + 42), f["nombre"], fuente("serif", 34), col, "lm")
            _texto(d, (x0 + 112, cy0 + 80), f["sub"], fuente("sans", 23), BLANCO if on else GRIS, "lm")
            rango = f"{ini[k]} - {f['hasta']} %" if f["hasta"] > 0 else f"{ini[k]} - 0 %"
            _texto(d, (x0 + cw - 18, cy0 + 42), rango, fuente("sans", 21), col, "rm")
            if pasada:
                d.line([(x0 + cw - 60, cy0 + 84), (x0 + cw - 46, cy0 + 98), (x0 + cw - 22, cy0 + 70)], fill=VERDE + (255,), width=6)
            if k == activa:
                for j, hab in enumerate(f.get("habs", [])):
                    tj = t[1 + j]
                    if dt < tj:
                        continue
                    uj = dt - tj
                    yj = cy0 + 146 + j * 54
                    a = 255 * _eo(uj / .3)
                    dxj = 30 * (1 - _eo(uj / .35))
                    d.ellipse((x0 + 26 + dxj, yj - 8, x0 + 42 + dxj, yj + 8), fill=ROJO + (int(a),))
                    _texto(d, (x0 + 56 + dxj, yj), hab, fuente("sans", tam_h), BLANCO, "lm", a)
        if sello:
            ts = t[nh + 1]
            if dt >= ts:
                x0 = M + 60 + activa * (cw + 24)
                _sello(im, sello, x0 + cw / 2, M + h - 76, dt - ts, ROJO, 30, ang=-5, ancho_max=cw - 40)
        return _salida(im, dt)
    return fn


def _lacre(r, color, semilla=0):
    """Sello de lacre: círculo de borde ondulado con relieve (cacheado)."""
    k = ("lacre", r, color, semilla)
    if k not in _srcc:
        S = 2 * r + 12
        im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        c = S / 2
        pts = []
        for i in range(40):
            a = i * 2 * math.pi / 40
            rr = r * (1 + .07 * math.sin(i * 2.3 + semilla) + .05 * math.cos(i * 5.1 + semilla))
            pts.append((c + rr * math.cos(a), c + rr * math.sin(a)))
        d.polygon(pts, fill=tuple(color) + (255,))
        d.ellipse((c - r * .66, c - r * .66, c + r * .66, c + r * .66), outline=tuple(max(0, v - 50) for v in color) + (255,), width=3)
        d.ellipse((c - r * .5, c - r * .72, c + r * .1, c - r * .3), fill=tuple(min(255, v + 70) for v in color) + (120,))
        _srcc[k] = im
    return _srcc[k]


def sellos(titulo, n, hitos=None, nueva=None, remate=None, lacre=(150, 22, 26), ancho=1640):
    """Una CADENA DE MISIONES como pergamino de sellos (wow_bandas_9dic: 16 misiones de la Alianza / 15 de la Horda para el
    Amuleto Pirodraco). El pergamino se desenrolla entre dos rodillos; los n sellos de lacre numerados van en dos filas
    serpenteantes unidas por una ruta de tinta que se dibuja con cada sello.
    marca 0: se desenrolla · marca 1: se estampan los sellos uno tras otro (≈ 2,6 s en total) con el contador «k / n» arriba ·
    marca 2: salen los `hitos` = {i: (ícono|ruta, etiqueta)} junto a su sello (y la cinta «NUEVA» del sello `nueva`, que es de
    ORO) · marca 3: `remate` = sello rojo grande al pie (p. ej. «16 MISIONES»)."""
    h = 560
    hitos = hitos or {}
    n1 = (n + 1) // 2
    x0s, x1s = 26 + 70, 26 + ancho - 70
    pad = 110
    paso = (x1s - x0s - 2 * pad) / max(1, n1 - 1)
    ys = (26 + 210, 26 + 340)

    def pos(i):
        if i < n1:
            return x0s + pad + i * paso, ys[0]
        j = i - n1
        return x1s - pad - j * paso - (paso / 2 if n % 2 else 0), ys[1]

    def fn(dt, dur, marcas):
        t = [marcas[i] if i < len(marcas) else (.2 if i == 0 else 1e9) for i in range(4)]
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        if dt < t[0]:
            return _salida(im, dt)
        u = _eo((dt - t[0]) / .8)
        cx = (x0s + x1s) / 2
        a_, b_ = cx - (cx - x0s) * u, cx + (x1s - cx) * u
        py0, py1 = M + 96, M + h - 30
        d.rectangle((a_, py0, b_, py1), fill=(226, 205, 160, 255))
        capa = Image.new("RGBA", im.size, (0, 0, 0, 0))          # bordes tostados del papel
        cd = ImageDraw.Draw(capa)
        cd.rectangle((a_, py0, b_, py1), outline=(120, 80, 30, 150), width=18)
        im.alpha_composite(capa.filter(ImageFilter.GaussianBlur(10)))
        d = ImageDraw.Draw(im)
        for x in (a_, b_):                               # rodillos de madera
            d.rounded_rectangle((x - 16, py0 - 18, x + 16, py1 + 18), 12, fill=(78, 46, 22, 255), outline=ORO + (255,), width=2)
            d.ellipse((x - 10, py0 - 30, x + 10, py0 - 10), fill=ORO + (255,))
            d.ellipse((x - 10, py1 + 10, x + 10, py1 + 30), fill=ORO + (255,))
        if u < .98:
            return _salida(im, dt)
        k_ok = 0
        if dt >= t[1]:
            k_ok = min(n, int((dt - t[1]) / (2.6 / n)) + 1)
        # ruta de tinta punteada entre los sellos estampados
        for i in range(max(0, k_ok - 1)):
            (xa, ya), (xb, yb) = pos(i), pos(i + 1)
            L = math.hypot(xb - xa, yb - ya)
            for s in range(0, int(L), 18):
                q = s / L
                d.ellipse((xa + (xb - xa) * q - 3, ya + (yb - ya) * q - 3, xa + (xb - xa) * q + 3, ya + (yb - ya) * q + 3),
                          fill=(70, 45, 20, 220))
        for i in range(k_ok):
            x, y = pos(i)
            ui = dt - t[1] - i * (2.6 / n)
            col = (205, 160, 40) if nueva == i else lacre
            s = 1.5 - .5 * _pop(ui, .25)
            _pegar(im, _lacre(32, col, i), x, y, s, _eo(ui / .12))
            d = ImageDraw.Draw(im)
            _texto(d, (x, y + 1), str(i + 1), fuente("serif", 26), (255, 240, 220), "mm", 255 * _eo(ui / .2))
        if dt >= t[1]:
            _texto(d, (M + ancho - 60, M + 46), f"{k_ok} / {n}", fuente("serif", 38), ORO_T, "rm")
        if dt >= t[2]:
            for j, (i, (src, et)) in enumerate(sorted(hitos.items())):
                uh = dt - t[2] - j * .35
                if uh <= 0 or i >= k_ok:
                    continue
                x, y = pos(i)
                arriba = y == ys[0]
                iy = y - 92 if arriba else y + 80
                _ranura(im, x, iy, 76, src, uh, (120, 70, 20))
                d = ImageDraw.Draw(im)
                der = x > 26 + ancho * .62
                if arriba:                               # fila de arriba: etiqueta al lado (hacia dentro)
                    _texto(d, (x - 50 if der else x + 50, iy), et, fuente("sans", 27), (60, 34, 12), "rm" if der else "lm",
                           255 * _eo(uh / .35))
                else:                                    # fila de abajo: debajo del ícono (hitos vecinos no se pisan)
                    _texto(d, (x, iy + 54), et, fuente("sans", 23), (60, 34, 12), "mm", 255 * _eo(uh / .35))
            if nueva is not None and nueva < k_ok:
                x, y = pos(nueva)
                un = dt - t[2]
                a = int(255 * _eo(un / .3))
                d.rounded_rectangle((x - 54, y + 38, x + 54, y + 70), 8, fill=(30, 150, 50, a), outline=(255, 255, 255, a), width=2)
                _texto(d, (x, y + 54), "NUEVA", fuente("negra", 22), BLANCO, "mm", a)
                _halo(im, x, y, 60, (255, 220, 100), .35 + .2 * math.sin(dt * 5))
        if remate and dt >= t[3]:
            _sello(im, remate, M + ancho * .80, M + h - 70, dt - t[3], ROJO, 40, ang=-4)   # a la derecha: al centro tapaba un hito (2-dic)
        return _salida(im, dt)
    return fn


# ---------------------------------------------------------------- wow_oro_60 (5-dic-2026): dos formas NUEVAS (R48)
_PERG = {}


def _pergamino(w, h):
    """Hoja de pergamino con bordes quemados y rollos arriba/abajo (se calcula una vez; distinto del panel azul)."""
    k = (w, h)
    if k not in _PERG:
        rng = np.random.default_rng(7)
        base = np.zeros((h, w, 4), np.uint8)
        yy, xx = np.mgrid[0:h, 0:w]
        ruido = rng.normal(0, 1, (h // 8 + 1, w // 8 + 1))
        ruido = np.array(Image.fromarray(((ruido - ruido.min()) / np.ptp(ruido) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)) / 255.
        borde = np.minimum.reduce([xx, w - 1 - xx, yy, h - 1 - yy]).astype(float)
        osc = np.clip(1 - borde / 70, 0, 1) ** 1.6
        base[..., 0] = np.clip(232 - 40 * ruido - 120 * osc, 0, 255)
        base[..., 1] = np.clip(208 - 44 * ruido - 130 * osc, 0, 255)
        base[..., 2] = np.clip(158 - 46 * ruido - 120 * osc, 0, 255)
        base[..., 3] = 250
        im = Image.fromarray(base, "RGBA")
        d = ImageDraw.Draw(im)
        for y0 in (0, h - 34):                         # rollos de madera oscura
            for q in range(34):
                c = int(70 + 60 * math.sin(math.pi * q / 34))
                d.line([(0, y0 + q), (w, y0 + q)], fill=(c, int(c * .62), int(c * .35), 255))
        _PERG[k] = im
    return _PERG[k].copy()


TINTA = (58, 34, 18)


def _cabe(tipo, tam, texto, ancho_max, minimo=20):
    """La fuente más grande (≤ tam) con la que `texto` cabe en ancho_max px."""
    from PIL import ImageDraw as _ID, Image as _I
    dd = _ID.Draw(_I.new("L", (1, 1)))
    while tam > minimo and dd.textlength(texto, font=fuente(tipo, tam)) > ancho_max:
        tam -= 2
    return fuente(tipo, tam)


def factura(titulo, lineas, total, sello=None, ancho=1080):
    """Recibo del herrero/maestro de equitación en pergamino que se DESENROLLA: lineas = [(ícono, concepto, oro), ...];
    marca k: la línea k se escribe a pluma (barrido) y su cifra corre · marca len(lineas): raya doble y TOTAL en oro con
    monedas que caen · marca len+1: `sello` de lacre."""
    fila = 92
    h = 190 + len(lineas) * fila + 150 + (96 if sello else 0)   # el sello va en su fila (tapaba el TOTAL)

    def fn(dt, dur, marcas):
        u0 = _eo(dt / .6)                              # se desenrolla
        hv = max(40, int(h * u0))
        hoja = _pergamino(ancho, h)
        d = ImageDraw.Draw(hoja)
        _texto(d, (ancho / 2, 92), titulo, _cabe("serif", 46, titulo, ancho - 70), TINTA, "mm")   # cabe en el pergamino (8-dic: a 700 px se cortaba)
        d.line([(90, 130), (ancho - 90, 130)], fill=TINTA + (180,), width=2)
        y0 = 160
        for k, (ic, nom, oro) in enumerate(lineas):
            tk = _mk(marcas, k, .7 + k * 1.0)
            if dt < tk:
                continue
            u, y = dt - tk, y0 + k * fila
            _pegar(hoja, icono(ic, 64), 140, y + 40, _pop(u))
            d = ImageDraw.Draw(hoja)
            capa = Image.new("RGBA", (ancho, fila), (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            fv = fuente("negra", 40)
            wv = dc.textlength(f"{oro:,}".replace(",", " ") + " g", font=fv)       # el concepto no pisa la cifra (8-dic)
            dc.text((200, 40), nom, font=_cabe("serif", 38, nom, ancho - 110 - wv - 30 - 200), fill=TINTA + (255,), anchor="lm")
            v = int(oro * _eo(u / .8))
            dc.text((ancho - 110, 40), f"{v:,}".replace(",", " ") + " g", font=fv, fill=(150, 104, 10, 255), anchor="rm")
            corte = int(ancho * _eo(u / .55))          # barrido de pluma de izquierda a derecha
            m = Image.new("L", capa.size, 0)
            ImageDraw.Draw(m).rectangle((0, 0, corte, fila), fill=255)
            capa.putalpha(Image.composite(capa.getchannel("A"), Image.new("L", capa.size, 0), m))
            hoja.alpha_composite(capa, (0, y))
            d = ImageDraw.Draw(hoja)
            for xp in range(200, ancho - 110, 18):     # renglón punteado
                d.line([(xp, y + 74), (xp + 8, y + 74)], fill=TINTA + (70,), width=1)
        kt = _mk(marcas, len(lineas), 1e9)
        if dt >= kt:
            u = dt - kt
            yt = y0 + len(lineas) * fila + 20
            w2 = int((ancho - 180) * _eo(u / .4))
            d.line([(ancho - 90 - w2, yt), (ancho - 90, yt)], fill=TINTA + (255,), width=3)
            d.line([(ancho - 90 - w2, yt + 8), (ancho - 90, yt + 8)], fill=TINTA + (255,), width=3)
            _texto(d, (200, yt + 64), "TOTAL", fuente("serif", 44), TINTA, "lm", 255 * _eo(u / .3))
            v = int(total * _eo((u - .2) / .9)) if u > .2 else 0
            _texto(d, (ancho - 110, yt + 64), f"{v:,}".replace(",", " ") + " de oro", fuente("negra", 56), (176, 120, 0), "rm", 255 * _eo(u / .3))
            xa = 200 + d.textlength("TOTAL", font=fuente("serif", 44)) + 30          # hueco entre TOTAL y la cifra (8-dic:
            xb = ancho - 110 - d.textlength(f"{total:,}".replace(",", " ") + " de oro", font=fuente("negra", 56)) - 24   # tapaban la cifra)
            nmon = max(0, min(7, int((xb - xa) // 30)))     # solo las que caben sin tapar la cifra
            paso = 30 if nmon < 7 else min(34, (xb - xa) / 7)
            for j in range(nmon):                         # monedas que caen sobre el total y se desvanecen al aterrizar
                uj = u - .25 - j * .09
                if 0 < uj < 1.2:
                    yy = yt + 10 + 60 * min(1, uj / .35) - (12 * abs(math.sin(uj * 9)) if uj > .35 else 0)
                    al = min(1, uj / .1) * (1 - _eo((uj - .8) / .4) if uj > .8 else 1)
                    _pegar(hoja, icono("inv_misc_coin_01", 34), xa + 17 + j * paso, yy, 1.0, al)
        if sello and dt >= _mk(marcas, len(lineas) + 1, 1e9):
            _sello(hoja, sello, ancho * .5, h - 70, dt - marcas[len(lineas) + 1], (160, 20, 20), 40, ang=-5)
        hoja = hoja.crop((0, 0, ancho, hv))
        M = 26
        im = Image.new("RGBA", (ancho + 2 * M, h + 2 * M), (0, 0, 0, 0))
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle((M + 10, M + 16, M + ancho - 4, M + hv + 10), fill=(0, 0, 0, 170))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
        im.alpha_composite(hoja, (M, M))
        return _salida(im, dt)
    return fn


def transmuta(titulo, ico_de, nom_de, ico_a, nom_a, viejo, nuevo, sello=None, ancho=1400):
    """La piedra filosofal en marcha: marca 0: la barra de `ico_de` entra a la izquierda · 1: chispas y un arco de luz la
    llevan a la derecha convertida en `ico_a` · 2: reloj de enfriamiento `viejo` (24 h) TACHADO en rojo · 3: reloj `nuevo`
    (1 h) en verde que da la vuelta completa · 4: `sello`."""
    h = 430

    def reloj(d, cx, cy, r, txt, q, col):
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(6, 8, 22, 230), outline=ORO + (255,), width=4)
        if q > 0:
            d.pieslice((cx - r + 8, cy - r + 8, cx + r - 8, cy + r - 8), -90, -90 + 360 * q, fill=col + (150,))
        _texto(d, (cx, cy), txt, fuente("negra", int(r * .55)), BLANCO, "mm")

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        t = [_mk(marcas, i, .4 + i * 1.2) for i in range(5)]
        xa, xb, yi = M + 170, M + 560, M + 200
        if dt >= t[0]:
            u = dt - t[0]
            g = 1 - _eo((u - (t[1] - t[0])) / .5) * .65 if dt >= t[1] else 1
            _pegar(im, icono(ico_de, 120), xa, yi, _pop(u) * (.75 + .25 * g), g)
            d = ImageDraw.Draw(im)
            _texto(d, (xa, yi + 92), nom_de, fuente("sans", 28), GRIS, "mm", 255 * _eo(u / .3))
        if dt >= t[1]:
            u = dt - t[1]
            p = _eo(u / .7)
            pts = [(xa + (xb - xa) * s, yi - 120 * math.sin(math.pi * s)) for s in np.linspace(0, p, 24)]
            if len(pts) > 1:
                d.line(pts, fill=ORO_T + (230,), width=6)
            for j in range(10):                         # chispas
                a = j * 0.63 + u * 3
                rr = 30 + 50 * ((u * 1.3 + j * .1) % 1)
                xx, yy = pts[-1][0] + rr * math.cos(a), pts[-1][1] + rr * math.sin(a)
                d.ellipse((xx - 4, yy - 4, xx + 4, yy + 4), fill=(255, 230, 120, int(220 * max(0, 1 - u / 2.5))))
            if u > .6:
                _pegar(im, icono(ico_a, 130), xb, yi, _pop(u - .6))
                d = ImageDraw.Draw(im)
                _texto(d, (xb, yi + 96), nom_a, fuente("sans", 30), ORO_T, "mm", 255 * _eo((u - .6) / .3))
        xr1, xr2, yr = M + 880, M + 1170, M + 225
        if dt >= t[2]:
            u = dt - t[2]
            reloj(d, xr1, yr, 105 * _pop(u) + 1, viejo, 1.0, (120, 120, 140))
            _texto(d, (xr1, yr + 140), "lo de siempre", fuente("sans", 26), GRIS, "mm", 255 * _eo(u / .3))
            if u > .5:
                q = _eo((u - .5) / .3)
                d.line([(xr1 - 110, yr - 110), (xr1 - 110 + 220 * q, yr - 110 + 220 * q)], fill=ROJO + (255,), width=12)
        if dt >= t[3]:
            u = dt - t[3]
            reloj(d, xr2, yr, 105 * _pop(u) + 1, nuevo, (u / 2.4) % 1.0, (40, 220, 70))
            _texto(d, (xr2, yr + 140), "en esta versión", fuente("sans", 26), VERDE, "mm", 255 * _eo(u / .3))
        if sello and dt >= t[4]:
            _sello(im, sello, (xa + xb) / 2, M + h - 52, dt - t[4], ROJO, 38, ang=-4)   # bajo la transmutación: al centro tapaba «lo de siempre»
        return _salida(im, dt)
    return fn


def enfriamientos(titulo, filas, tope=48, sello=None, ancho=1500):
    """Tabla de enfriamientos (oro al 60, 6-dic): una fila por receta, marca i = entra la fila i. Cada fila = ícono +
    nombre + barra de tiempo a escala real contra `tope` horas. filas = [(icono, nombre, horas, horas_antes|None)]: si
    hay `horas_antes`, primero sale la barra vieja gris y se encoge hasta la nueva (verde); sin ella, la barra crece en
    ámbar/rojo según lo larga que sea. Regla de horas abajo (0 · 12 · 24 · 36 · 48). Marca len(filas) = `sello`."""
    fh, top = 112, 150
    h = top + fh * len(filas) + 150

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        x0, x1 = M + 540, ancho - M - 150
        esc = (x1 - x0) / tope
        yb = M + top - 40 + fh * len(filas)
        for k in range(0, tope + 1, 12):              # regla de horas
            xx = x0 + k * esc
            d.line([(xx, M + top - 30), (xx, yb)], fill=(255, 255, 255, 40), width=2)
            _texto(d, (xx, yb + 26), f"{k} h", fuente("sans", 24), GRIS, "mm")
        for i, (ico, nom, hn, ha) in enumerate(filas):
            t = _mk(marcas, i, .3 + i * 1.4)
            if dt < t:
                continue
            u = dt - t
            y = M + top + fh * i + 10
            _pegar(im, icono(ico, 78), M + 60, y, _pop(u))
            d = ImageDraw.Draw(im)
            _texto(d, (M + 115, y), nom, fuente("sans", 30), BLANCO, "lm", 255 * _eo(u / .3))
            if ha:
                p = _eo((u - .3) / .5)                  # 1) barra vieja crece
                q = _eo((u - 1.0) / .6)                 # 2) se encoge a la nueva
                wv = ha * esc * p
                d.rounded_rectangle((x0, y - 20, x0 + max(wv, 4), y + 20), 8, fill=(120, 120, 140, int(200 - 120 * q)))
                if q > 0:
                    wn = max(hn * esc, 14)
                    w = wv + (wn - wv) * q
                    d.rounded_rectangle((x0, y - 20, x0 + w, y + 20), 8, fill=(40, 220, 70, 255))
                    _texto(d, (x0 + ha * esc + 16, y), f"antes {ha} h", fuente("sans", 24), GRIS, "lm", 255 * q)
                    if q > .5:
                        _texto(d, (x0 + wn + 14, y), f"{hn} h", fuente("negra", 34), VERDE, "lm", 255 * _eo((q - .5) / .5))
            else:
                p = _eo((u - .3) / (.5 + hn / tope * .9))
                col = ROJO if hn >= tope * .75 else ORO_T
                w = max(hn * esc * p, 4)
                d.rounded_rectangle((x0, y - 20, x0 + w, y + 20), 8, fill=col + (255,))
                if p > .9:
                    _texto(d, (x0 + w + 14, y), f"{hn} h", fuente("negra", 34), col, "lm")
        if sello and dt >= _mk(marcas, len(filas), .3 + len(filas) * 1.4):
            _sello(im, sello, x0 + (x1 - x0) * .62, yb + 78, dt - _mk(marcas, len(filas), 0), ROJO, 34, ang=-4)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ wow_oro_60 (8-dic-2026): «lo que NO funciona» y la balanza de Rukiv
def desmentido(titulo, filas_, sello=None, ancho=1560):
    """La FAMA contra la CIFRA REAL (wow_oro_60, nofun: Mano de Tyr, tributo Gordok, elementales, Atriplex).
    filas_ = [(ícono, nombre, real), ...]: la fila k entra en la marca k con cinco estrellas doradas de «fama» que se llenan;
    0,7 s después una raya roja las tacha, se apagan a gris y la cifra `real` cae en rojo desde arriba con una moneda que
    rebota. La marca len(filas_): `sello` (p. ej. «CALDERILLA») cruzado sobre la tabla."""
    T, fila = 72, 98
    h = 120 + len(filas_) * fila + 40

    def estrella(d, cx, cy, r, col):
        p = []
        for i in range(10):
            a = -math.pi / 2 + i * math.pi / 5
            rr = r if i % 2 == 0 else r * .45
            p.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        d.polygon(p, fill=col)

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        xs = M + 40 + T + 28 + 470                    # columna de la fama
        xr = M + ancho - 60                           # la cifra real, a la derecha
        _texto(d, (xs + 130, M + 96), "FAMA", fuente("sans", 24), ORO, "mm", 200)
        _texto(d, (xr, M + 96), "LO QUE PAGA", fuente("sans", 24), (255, 120, 110), "rm", 200)
        for k, (ico, nom, real) in enumerate(filas_):
            t0 = _mk(marcas, k, .4 + k * 1.6)
            if dt < t0:
                continue
            u = dt - t0
            y = M + 120 + k * fila
            a = 255 * _eo(u / .3)
            _casilla(im, d, M + 40, y, T, ico, u)
            _texto(d, (M + 40 + T + 24, y + T / 2), nom, fuente("sans", 34), BLANCO, "lm", a)
            tacha = (u - .7) / .25                      # 0..1: la raya avanza
            for i in range(5):
                lleno = _eo((u - .1 - i * .07) / .15)
                col = ORO_T if tacha < 1 else GRIS
                estrella(d, xs + i * 52 + 26, y + T / 2, 21 * max(.3, lleno), col + (int(a * max(.25, lleno)),))
            if tacha > 0:
                x1 = xs + 4 + (5 * 52 - 4) * min(1.0, tacha)
                d.line([(xs, y + T / 2 + 10), (x1, y + T / 2 - 10)], fill=ROJO + (255,), width=7)
            if u > .95:
                v = u - .95
                caida = (1 - _eo(v / .3)) * -46
                _texto(d, (xr, y + T / 2 + caida), real, fuente("negra", 44), (255, 96, 90), "rm", 255 * _eo(v / .2))
                im.alpha_composite(icono("inv_misc_coin_03", 40), (int(xr - d.textlength(real, font=fuente("negra", 44)) - 58),
                                                                  int(y + T / 2 - 20 + caida * .5 + 8 * math.exp(-5 * v) * math.sin(14 * v))))
        if sello:
            ts = _mk(marcas, len(filas_), .4 + len(filas_) * 1.6 + .6)
            if dt >= ts:
                _sello(im, sello, M + ancho * .66, M + h / 2 + 20, dt - ts, ROJO, 58, ang=-9, ancho_max=ancho * .6)
        return _salida(im, dt)
    return fn


def balanza(titulo, izq, der, sello=None, ancho=1500):
    """Una BALANZA de dos platos (wow_oro_60, nofun_2: la pesca de Rukiv). izq/der = (rótulo, [(ícono, n), ...], cifra).
    marca 0: la balanza nivelada con el plato izquierdo y su rótulo (pocas piezas, «con optimismo») · marca 1: caen al plato
    derecho las piezas de cada ícono, una tras otra con su contador ×n, y el brazo se inclina hacia la derecha con rebote ·
    marca 2: las cifras de cada plato salen debajo (la derecha en verde, la izquierda en gris) · marca 3: `sello`."""
    h = 560

    def fn(dt, dur, marcas):
        im, M = _base(ancho, h, titulo)
        d = ImageDraw.Draw(im)
        t = [_mk(marcas, i, .4 + i * 1.6) for i in range(4)]
        cx, cy = M + ancho / 2, M + 150
        a0 = 255 * _eo((dt - t[0]) / .3)
        if dt < t[0]:
            return _salida(im, dt)
        n_der = sum(n for _, n in der[1])
        caidas = []                                  # (k, t de caída) de cada pieza derecha
        if dt >= t[1]:
            paso = min(.09, 1.6 / max(1, n_der))
            k = 0
            for ico, n in der[1]:
                for _ in range(n):
                    caidas.append((ico, t[1] + k * paso))
                    k += 1
        pesadas = sum(1 for _, tc in caidas if dt >= tc + .2)
        objetivo = .19 * pesadas / max(1, n_der)      # radianes que se inclina (derecha abajo)
        if dt >= t[1] and caidas:
            v = dt - caidas[-1][1] - .2
            ang = objetivo + (0 if v <= 0 else .05 * math.exp(-3 * v) * math.sin(9 * v))
        else:
            ang = 0
        L = ancho * .33
        xl, yl = cx - L * math.cos(ang), cy - L * math.sin(ang)
        xr, yr = cx + L * math.cos(ang), cy + L * math.sin(ang)
        d.polygon([(cx - 34, M + h - 60), (cx + 34, M + h - 60), (cx + 8, cy), (cx - 8, cy)], fill=(96, 72, 30, int(a0)))
        d.line([(xl, yl), (xr, yr)], fill=ORO + (int(a0),), width=10)
        d.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=ORO_T + (int(a0),))
        for (px, py), lado, col in (((xl, yl), izq, GRIS), ((xr, yr), der, VERDE)):
            plato_y = py + 150
            for s in (-1, 1):
                d.line([(px, py), (px + s * 150, plato_y)], fill=ORO + (int(a0 * .8),), width=3)
            d.chord((px - 180, plato_y - 40, px + 180, plato_y + 40), 0, 180, fill=(70, 52, 24, int(a0)), outline=ORO + (int(a0),))
            _texto(d, (px, py - 34), lado[0], fuente("sans", 30), BLANCO, "mm", a0)
        # piezas del plato izquierdo: pocas, desde el inicio
        pl = [ico for ico, n in izq[1] for _ in range(n)]
        for i, ico in enumerate(pl):
            im.alpha_composite(icono(ico, 54), (int(xl - 27 * len(pl) + i * 54), int(yl + 150 - 58)))
        # piezas derechas: pila por ícono, con contador
        col_x = {ico: xr - 120 + j * 150 for j, (ico, _) in enumerate(der[1])}
        cuenta = {}
        for ico, tc in caidas:
            if dt < tc:
                continue
            cuenta[ico] = cuenta.get(ico, 0) + 1
            i = cuenta[ico] - 1
            caida = (1 - _eo((dt - tc) / .2)) * -260
            if i < 6 or dt < tc + .2:                # solo se dibujan 6 de alto; el resto lo dice el contador
                im.alpha_composite(icono(ico, 50), (int(col_x[ico] - 25), int(yr + 150 - 56 - min(i, 5) * 22 + caida)))
        d = ImageDraw.Draw(im)
        for ico, n in der[1]:
            if cuenta.get(ico):
                _texto(d, (col_x[ico], yr + 150 - 56 - 6 * 22 - 24), f"×{cuenta[ico]}", fuente("negra", 34), ORO_T, "mm")
        if dt >= t[2]:
            u = dt - t[2]
            _texto(d, (xl, M + h - 52), izq[2], fuente("negra", max(8, int(44 * _pop(u, .3)))), GRIS, "mm")
            _texto(d, (xr, M + h - 52), der[2], fuente("negra", max(8, int(52 * _pop(u - .25, .3)))), VERDE, "mm")
        if sello and dt >= t[3]:
            _sello(im, sello, cx, M + h / 2 + 40, dt - t[3], ORO_T, 44, ang=-7, ancho_max=ancho * .5)
        return _salida(im, dt)
    return fn


# ============================ wow_oro_60 v2 (9-dic-2026): 6 animaciones nuevas (R48) ============================
# Cada una con su MATERIAL propio (libro de cuentas, círculo rúnico, escalera de madera, pizarra con gis, cementerio de noche,
# losa con relojes de arena) para no repetir la forma de presentar textos del panel azul (R58: nada se recicla en el video).
# OJO: ImageDraw NO mezcla el alfa (escribe el color con su alfa): sobre papel opaco solo colores opacos; lo translúcido va en
# capa aparte y se compone con alpha_composite.

_MATC = {}
TINTA_ROJA, TINTA_VERDE, TINTA_SUAVE = (168, 24, 20), (20, 120, 38), (104, 76, 52)
GIS = (236, 236, 224)


def _capa_texto(texto, f, color, pad=10):
    """El texto en su propia capa RGBA ajustada (para escribirlo a pluma o a gis)."""
    dd = ImageDraw.Draw(Image.new("L", (1, 1)))
    l, t, r, b = dd.textbbox((0, 0), texto, font=f)
    capa = Image.new("RGBA", (int(r - l) + 2 * pad, int(b - t) + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(capa).text((pad - l, pad - t), texto, font=f, fill=tuple(color) + (255,))
    return capa


def _pluma(im, capa, cx, cy, u, dur=.55):
    """Pega `capa` centrada en (cx, cy) descubriéndola de izquierda a derecha, como una pluma o un gis (u = s desde su marca)."""
    if u <= 0:
        return
    corte = int(capa.width * _eo(u / dur))
    if corte <= 0:
        return
    c = capa.copy()
    m = Image.new("L", c.size, 0)
    ImageDraw.Draw(m).rectangle((0, 0, corte, c.height), fill=255)
    c.putalpha(Image.composite(c.getchannel("A"), Image.new("L", c.size, 0), m))
    im.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))


def _ruido(w, h, sem, grano=10):
    rng = np.random.default_rng(sem)
    r = rng.normal(0, 1, (h // grano + 1, w // grano + 1))
    return np.array(Image.fromarray(((r - r.min()) / np.ptp(r) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)) / 255.


def _lineas2(d, cx, cy, texto, f, ancho_max, color, alfa=255, ancla_sup=False):
    """Nombre oficial completo en 1 o 2 renglones centrados (parte por el espacio más parejo; nunca se recorta el nombre).
    ancla_sup=True: el 1.er renglón queda a la altura `cy` (alineado con los nombres de un renglón de la misma fila)."""
    if d.textlength(texto, font=f) <= ancho_max or " " not in texto:
        _texto(d, (cx, cy), texto, f, color, "mm", alfa)
        return
    pal = texto.split(" ")
    k = min(range(1, len(pal)), key=lambda i: abs(d.textlength(" ".join(pal[:i]), font=f) - d.textlength(" ".join(pal[i:]), font=f)))
    hl = f.size * .62
    if ancla_sup:
        cy += hl
    _texto(d, (cx, cy - hl), " ".join(pal[:k]), f, color, "mm", alfa)
    _texto(d, (cx, cy + hl), " ".join(pal[k:]), f, color, "mm", alfa)


def _moneda(d, cx, cy, r, base):
    """Moneda de canto (elipse con su grosor): base = color del metal."""
    osc = tuple(int(c * .55) for c in base)
    d.ellipse((cx - r, cy - r * .42 + 6, cx + r, cy + r * .42 + 6), fill=osc + (255,))
    d.ellipse((cx - r, cy - r * .42, cx + r, cy + r * .42), fill=tuple(base) + (255,), outline=osc + (255,), width=2)
    d.ellipse((cx - r * .55, cy - r * .2, cx + r * .1, cy + r * .05), fill=tuple(min(255, c + 40) for c in base) + (255,))


COBRE, ORO_M = (190, 112, 58), (236, 190, 40)


# ---------- 1 · tachones: libro de cuentas con el precio corregido a mano ----------
def _pagina(w, h, lado):
    """Hoja de libro de cuentas: lado 0 = izquierda (el lomo a su derecha), 1 = derecha."""
    k = ("pag", w, h, lado)
    if k not in _MATC:
        rz = _ruido(w, h, 11 + lado)
        yy, xx = np.mgrid[0:h, 0:w].astype(float)
        lomo = (w - 1 - xx) if lado == 0 else xx
        som = np.clip(1 - lomo / 110, 0, 1) ** 2
        fuera = xx if lado == 0 else (w - 1 - xx)
        osc = np.clip(1 - np.minimum(np.minimum(yy, h - 1 - yy), fuera) / 36, 0, 1) ** 2
        a = np.zeros((h, w, 4), np.uint8)
        a[..., 0] = np.clip(242 - 28 * rz - 95 * som - 55 * osc, 0, 255)
        a[..., 1] = np.clip(228 - 32 * rz - 105 * som - 62 * osc, 0, 255)
        a[..., 2] = np.clip(190 - 34 * rz - 105 * som - 62 * osc, 0, 255)
        a[..., 3] = 255
        im = Image.fromarray(a, "RGBA")
        d = ImageDraw.Draw(im)
        for y in range(118, h - 30, 58):            # renglones del libro (opacos: ImageDraw no mezcla)
            d.line([(46, y), (w - 46, y)], fill=(206, 186, 150, 255), width=1)
        _MATC[k] = im
    return _MATC[k]


def _tapa(w, h):
    k = ("tapa", w, h)
    if k not in _MATC:
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, w - 1, h - 1), 24, fill=(86, 46, 22, 255), outline=(44, 22, 8, 255), width=4)
        d.rounded_rectangle((12, 12, w - 13, h - 13), 18, outline=(150, 112, 40, 255), width=2)
        d.rectangle((w // 2 - 16, 4, w // 2 + 16, h - 5), fill=(64, 32, 14, 255))     # lomo
        _MATC[k] = im
    return _MATC[k]


def _tachon(d, x0, x1, y, u, color, g=7):
    """Dos rayas a mano (no paralelas) sobre una cifra; la segunda llega 0,22 s después."""
    for k, (ya, yb, t0) in enumerate(((14, -12, 0), (-8, 10, .22))):
        q = _eo((u - t0) / .3)
        if q <= 0:
            continue
        xa, xe = x0 - 18, x1 + 18
        d.line([(xa, y + ya), (xa + (xe - xa) * q, y + ya + (yb - ya) * q)], fill=tuple(color) + (255,), width=g - 2 * k)


def _circulo_mano(d, cx, cy, rx, ry, u, color, g=5):
    """Círculo a mano alzada (no cierra perfecto) que se traza en 0,6 s."""
    q = _eo(u / .6)
    if q <= 0:
        return
    a0, n = math.radians(-160), int(70 * q) + 2
    pts = []
    for i in range(n):
        a = a0 + math.radians(395) * q * i / (n - 1)
        r = 1 + .05 * math.sin(3 * a + .7) + .025 * (a - a0)
        pts.append((cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)))
    d.line(pts, fill=tuple(color) + (255,), width=g, joint="curve")


def tachones(titulo, ico, nombre, precio, gph, nota="con el precio de hoy", sello=None, ancho=1500):
    """LIBRO DE CUENTAS abierto con la cifra corregida a mano (wow_oro_60 v2, n.º 2: el Fragmento radiante grande bajó).
    precio = (viejo, nuevo) y gph = (viejo, nuevo), textos ya escritos («2,55 g»). marca 0: el libro se abre desde el lomo;
    hoja izquierda con `ico`, `nombre` y el precio viejo; derecha con `titulo` y el oro por hora viejo · marca 1: tachón rojo a
    mano sobre el precio y el nuevo escrito a pluma en rojo («hoy») · marca 2: tachón sobre el oro por hora, el nuevo en verde,
    `nota` y un círculo a mano que lo rodea · marca 3: `sello` de goma cruzando el lomo."""
    h = 640
    pw, ph = (ancho - 64) // 2, h - 56

    def fn(dt, dur, marcas):
        t = [_mk(marcas, i, .3 + i * 1.8) for i in range(4)]
        M = 26
        im = Image.new("RGBA", (ancho + 2 * M, h + 2 * M), (0, 0, 0, 0))
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((M + 12, M + 22, M + ancho - 2, M + h + 14), 24, fill=(0, 0, 0, 185))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
        im.alpha_composite(_tapa(ancho, h), (M, M))
        if dt < t[0]:
            return _salida(im, dt)
        ab = _eo((dt - t[0]) / .5)
        fg = fuente("negra", 96)
        for lado in (0, 1):
            pg = _pagina(pw, ph, lado).copy()
            d = ImageDraw.Draw(pg)
            c = pw / 2
            if lado == 0:
                d.text((c, 62), nombre, font=_cabe("serif", 44, nombre, pw - 90), fill=TINTA + (255,), anchor="mm")
                _pegar(pg, icono(ico, 100), c, 160, _pop(dt - t[0] - .25))
                d.rectangle((c - 54, 106, c + 54, 214), outline=(128, 94, 30, 255), width=3)
                d.text((c, 246), "en la subasta", font=fuente("serif", 30), fill=TINTA_SUAVE + (255,), anchor="mm")
                d.text((c, 326), precio[0], font=fg, fill=TINTA + (255,), anchor="mm")
                if dt >= t[1]:
                    u = dt - t[1]
                    wv = d.textlength(precio[0], font=fg)
                    _tachon(d, c - wv / 2, c + wv / 2, 326, u, TINTA_ROJA)
                    _pluma(pg, _capa_texto(precio[1], fg, TINTA_ROJA), c + 34, 448, u - .45)
                    wn = d.textlength(precio[1], font=fg)
                    _pluma(pg, _capa_texto("hoy", fuente("serif", 36), TINTA_ROJA), c + 34 - wn / 2 - 58, 460, u - .4, .3)
            else:
                d.text((c, 62), titulo, font=_cabe("serif", 44, titulo, pw - 90), fill=TINTA + (255,), anchor="mm")
                fh = fuente("negra", 112)
                d.text((c, 200), gph[0], font=fh, fill=TINTA + (255,), anchor="mm")
                if dt >= t[2]:
                    u = dt - t[2]
                    wv = d.textlength(gph[0], font=fh)
                    _tachon(d, c - wv / 2, c + wv / 2, 200, u, TINTA_ROJA, 9)
                    _pluma(pg, _capa_texto(gph[1], fh, TINTA_VERDE), c, 356, u - .45)
                    wn = d.textlength(gph[1], font=fh)
                    _circulo_mano(d, c, 360, wn / 2 + 44, 74, u - 1.0, TINTA_VERDE, 6)
                    _pluma(pg, _capa_texto(nota, fuente("serif", 30), TINTA_SUAVE), c, 462, u - 1.3, .5)
            wv = max(2, int(pw * ab))
            if wv < pw:
                pg = pg.resize((wv, ph), Image.BILINEAR)
            x = M + ancho / 2 - wv if lado == 0 else M + ancho / 2
            im.alpha_composite(pg, (int(x), M + 28))
        ImageDraw.Draw(im).line([(M + ancho / 2, M + 30), (M + ancho / 2, M + 26 + ph)], fill=(52, 30, 14, 255), width=3)
        if sello and dt >= t[3]:
            _sello(im, sello, M + ancho / 2, M + h - 52, dt - t[3], TINTA_ROJA, 46, ang=-5, ancho_max=ancho * .62)
        return _salida(im, dt)
    return fn


# ---------- 2 · desencanta: del vendedor a la subasta por el círculo rúnico ----------
def _fondo_arcano(w, h):
    k = ("arcano", w, h)
    if k not in _MATC:
        M = 26
        im = Image.new("RGBA", (w + 2 * M, h + 2 * M), (0, 0, 0, 0))
        ImageDraw.Draw(im).rounded_rectangle((M, M, M + w, M + h), 40, fill=(12, 6, 28, 215))
        im = im.filter(ImageFilter.GaussianBlur(10))
        _halo(im, M + w / 2, M + h / 2 - 10, 230, (110, 40, 190), .45)
        _MATC[k] = im
    return _MATC[k]


def _runas_circulo(r, ang):
    """Círculo de desencantar (dos anillos con marcas que giran en sentidos opuestos)."""
    s = 2 * r + 20
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = s / 2
    d.ellipse((c - r, c - r, c + r, c + r), outline=VIOLETA + (255,), width=4)
    d.ellipse((c - r * .78, c - r * .78, c + r * .78, c + r * .78), outline=(200, 150, 255, 255), width=2)
    for i in range(12):                                # runas: triángulos entre los dos anillos
        a = math.radians(ang + i * 30)
        p = [(c + r * .89 * math.cos(a + e), c + r * .89 * math.sin(a + e)) for e in (-.06, .06)]
        p.append((c + r * .8 * math.cos(a), c + r * .8 * math.sin(a)))
        d.polygon(p, fill=(220, 180, 255, 255))
    for i in range(6):                                 # estrella interior que gira al revés
        a1, a2 = math.radians(-ang * 1.4 + i * 60), math.radians(-ang * 1.4 + i * 60 + 120)
        d.line([(c + r * .74 * math.cos(a1), c + r * .74 * math.sin(a1)), (c + r * .74 * math.cos(a2), c + r * .74 * math.sin(a2))],
               fill=(170, 110, 240, 255), width=2)
    return im


def desencanta(ico_obj, rot_obj, productos, rot_barato, rot_caro, remate=None, ancho=1560):
    """DEL VENDEDOR A LA SUBASTA (wow_oro_60 v2, n.º 7: la ruta del druida con Encantamiento). productos = [(ícono, nombre)].
    marca 0: a la izquierda el objeto con su nombre, 2 monedas de cobre y `rot_barato` · marca 1: el objeto vuela al círculo
    rúnico violeta, que se enciende, gira y suelta chispas · marca 2: brotan los productos a la derecha y sube una pila de
    monedas de oro con `rot_caro` · marca 3: `remate` que se enciende arriba. SIN cifras: solo la comparación que dice la voz."""
    h = 600

    def fn(dt, dur, marcas):
        t = [_mk(marcas, i, .3 + i * 1.5) for i in range(4)]
        M = 26
        im = _fondo_arcano(ancho, h).copy()
        if dt < t[0]:
            return _salida(im, dt)
        xl, xc, xr, cy = M + 250, M + ancho / 2, M + ancho - 300, M + h / 2 - 20
        yo, yn, yb, yr = cy - 40, cy + 46, cy + 196, cy + 236
        # círculo rúnico: siempre girando; brilla al recibir el objeto
        brillo = .3
        if dt >= t[1]:
            u = dt - t[1]
            brillo = .3 + .7 * (_eo((u - .4) / .3) if u < 1.6 else max(0, 1 - (u - 1.6) / 1.2))
        _halo(im, xc, cy, 170, VIOLETA, .25 + .5 * brillo)
        _pegar(im, _runas_circulo(150, dt * 38), xc, cy, 1.0, .55 + .45 * brillo)
        d = ImageDraw.Draw(im)
        # lado del vendedor
        a0 = _eo((dt - t[0]) / .3)
        _texto(d, (xl, yn), rot_obj, _cabe("sans", 30, rot_obj, 400), BLANCO, "mm", 255 * a0)
        for j in range(2):
            _moneda(d, xl - 26 + 52 * j, yb, 22, COBRE)
        _texto(d, (xl, yr), rot_barato, _cabe("sans", 30, rot_barato, 420), GRIS, "mm", 255 * a0)
        u1 = dt - t[1] if dt >= t[1] else -1
        if u1 < 0:
            _ranura(im, xl, yo, 132, ico_obj, dt - t[0])
        else:                                          # la casilla queda en gris: ese botín ya no va al vendedor
            _ranura(im, xl, yo, 132, ico_obj, 9, (90, 90, 96), apagado=True)
        if 0 <= u1 < 1.0:                                 # vuela en arco al centro y se deshace en luz
            q = _eo(u1 / .7)
            x = xl + (xc - xl) * q
            y = yo + (cy - yo) * q - 120 * math.sin(math.pi * q)
            _pegar(im, icono(ico_obj, 120), x, y, 1 - .5 * q, 1 if u1 < .7 else 1 - (u1 - .7) / .3)
            if u1 > .6:
                _halo(im, xc, cy, 60 + 120 * (u1 - .6), (255, 240, 255), 1 - (u1 - .6) / .4)
        if 0 <= u1 < 2.2:                              # chispas violetas que salen del círculo
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            for i in range(30):
                tv = u1 - .6 - (i % 6) * .08
                if not 0 < tv < .9:
                    continue
                a = 2 * math.pi * i / 30 + .37 * (i % 5)
                rr = 90 + 230 * _eo(tv / .9)
                x, y = xc + rr * math.cos(a), cy + rr * .62 * math.sin(a)
                s = 5 if i % 3 else 8
                dc.ellipse((x - s, y - s, x + s, y + s), fill=((230, 200, 255) if i % 2 else VIOLETA) + (int(255 * (1 - tv / .9)),))
            im.alpha_composite(capa)
        # lado de la subasta
        if dt >= t[2]:
            u = dt - t[2]
            n = len(productos)
            for j, (ic, nom) in enumerate(productos):
                tx = xr + (j - (n - 1) / 2) * (196 if n > 2 else 230)
                q = _eo((u - j * .2) / .5)
                if q <= 0:
                    continue
                _ranura(im, xc + (tx - xc) * q, cy + (yo - cy) * q, 124, ic, u - j * .2, VIOLETA)
                _lineas2(ImageDraw.Draw(im), tx, yn, nom, fuente("sans", 24), 188 if n > 2 else 222, BLANCO, 255 * q, ancla_sup=True)
            d = ImageDraw.Draw(im)
            k = int(9 * _eo((u - .5) / .9)) if u > .5 else 0
            for j in range(k):
                _moneda(d, xr, yb - j * 11, 26, ORO_M)
            _texto(d, (xr, yr), rot_caro, _cabe("sans", 30, rot_caro, 420), ORO_T, "mm", 255 * _eo((u - .5) / .3))
        if remate and dt >= t[3]:
            u = dt - t[3]
            f = _cabe("negra", 54, remate, ancho - 200)
            _halo(im, xc, M + 70, 120, VIOLETA, .6 * _eo(u / .4))
            capa = _capa_texto(remate, f, ORO_T)
            _pegar(im, capa, xc, M + 70 + 18 * (1 - _eo(u / .4)), .75 + .25 * _pop(u, .35), _eo(u / .25))
        return _salida(im, dt)
    return fn


# ---------- 3 · escalafon: escalera de madera de la lista ----------
def _escalera(ancho, h, n, titulo, cx, y0, paso):
    k = ("escalera", ancho, h, n, titulo)
    if k not in _MATC:
        M = 26
        im = Image.new("RGBA", (ancho + 2 * M, h + 2 * M), (0, 0, 0, 0))
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dsh = ImageDraw.Draw(sh)
        y1 = y0 + (n - 1) * paso
        dsh.rectangle((cx - 132, y0 - 30, cx + 140, y1 + 40), fill=(0, 0, 0, 150))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
        d = ImageDraw.Draw(im)
        for k_ in range(n):                            # peldaños
            y = y0 + k_ * paso
            d.rectangle((cx - 116, y - 7, cx + 116, y + 7), fill=(132, 88, 44, 255), outline=(60, 36, 16, 255), width=2)
            d.line([(cx - 112, y - 4), (cx + 112, y - 4)], fill=(176, 126, 70, 255), width=2)
        for s in (-1, 1):                              # largueros
            x = cx + s * 120
            d.rectangle((x - 13, y0 - 40, x + 13, y1 + 34), fill=(112, 72, 36, 255), outline=(52, 30, 12, 255), width=3)
            d.line([(x - 6, y0 - 36), (x - 6, y1 + 30)], fill=(160, 112, 60, 255), width=3)
        for k_ in range(n):
            _texto(d, (cx - 152, y0 + k_ * paso), f"N.º {k_ + 1}", fuente("sans", 26), BLANCO, "rm")
        f = _cabe("serif", 38, titulo, 420)            # letrero de tabla arriba
        tw = d.textlength(titulo, font=f)
        d.rounded_rectangle((cx - tw / 2 - 30, M + 6, cx + tw / 2 + 30, M + 70), 8, fill=(96, 60, 28, 255), outline=(48, 26, 10, 255), width=3)
        _texto(d, (cx, M + 38), titulo, f, ORO_T, "mm")
        _MATC[k] = im
    return _MATC[k]


def _etiqueta(im, texto, x, y, fondo, ang=0.0):
    """Etiqueta de cartón colgada de un cordel (x, y = punto del cordel a la izquierda)."""
    f = _cabe("sans", 28, texto, 300)
    tw = int(ImageDraw.Draw(im).textlength(texto, font=f))
    capa = Image.new("RGBA", (tw + 60, 56), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    d.rounded_rectangle((2, 2, capa.width - 3, capa.height - 3), 9, fill=tuple(fondo) + (255,), outline=(20, 14, 8, 255), width=2)
    d.ellipse((12, 22, 24, 34), fill=(20, 14, 8, 255))
    d.text((capa.width / 2 + 10, capa.height / 2), texto, font=f, fill=(255, 255, 255, 255), anchor="mm")
    capa = capa.rotate(ang, expand=True, resample=Image.BICUBIC)
    ImageDraw.Draw(im).line([(x - 34, y), (x + 18, y)], fill=(210, 190, 150, 255), width=2)
    _pegar(im, capa, x + 18 + capa.width / 2, y, 1.0, 1.0)


def escalafon(titulo, n, pos, ico, rot_abajo, rot_arriba, arriba=4, ancho=860):
    """ESCALERA DE MADERA de la lista (wow_oro_60 v2, n.º 7: con o sin Encantamiento). n peldaños con su N.º (el 1 arriba).
    marca 0: la escalera y la ficha `ico` con su número en el peldaño `pos` · marca 1: la ficha se suelta, cae hasta el fondo
    (peldaño n), rebota, se apaga a gris y le cuelga la etiqueta `rot_abajo` · marca 2: sube con estela verde hasta el peldaño
    `arriba`, recupera el color y empuja contra los de arriba (temblor + chispas, tachuelas 1..arriba-1 que brillan) con la
    etiqueta `rot_arriba`."""
    h = 900
    M = 26
    cx, y0 = M + ancho * .44, M + 140
    paso = (h - 180) / (n - 1)
    yk = lambda k: y0 + (k - 1) * paso
    r = 38

    def ficha(gris):
        k = ("ficha", ico, pos, gris)
        if k not in _MATC:
            s = 2 * r + 30
            f = Image.new("RGBA", (s, s), (0, 0, 0, 0))
            d = ImageDraw.Draw(f)
            c = s / 2
            d.ellipse((c - r, c - r, c + r, c + r), fill=(10, 10, 20, 255), outline=ORO + (255,), width=4)
            ic = icono(ico, 2 * r - 14)
            m = Image.new("L", ic.size, 0)
            ImageDraw.Draw(m).ellipse((0, 0, ic.width - 1, ic.height - 1), fill=255)
            f.paste(ic, (int(c - ic.width / 2), int(c - ic.height / 2)), m)
            d = ImageDraw.Draw(f)
            d.ellipse((c + r - 30, c - r - 8, c + r + 6, c - r + 28), fill=ORO_T + (255,), outline=(60, 40, 0, 255), width=2)
            d.text((c + r - 12, c - r + 10), str(pos), font=fuente("negra", 24), fill=(30, 20, 0, 255), anchor="mm")
            if gris:
                g = f.convert("LA").convert("RGBA")
                g.putalpha(f.getchannel("A"))
                f = g
            _MATC[k] = f
        return _MATC[k]

    def fn(dt, dur, marcas):
        t = [_mk(marcas, i, .3 + i * 2.2) for i in range(3)]
        im = _escalera(ancho, h, n, titulo, cx, y0, paso).copy()
        if dt < t[0]:
            return _salida(im, dt)
        d = ImageDraw.Draw(im)
        empuja = dt >= t[2] + .9
        for k in range(1, arriba):                     # tachuelas de los de arriba
            if empuja:
                _halo(im, cx, yk(k), 26, ORO_T, .45 + .35 * abs(math.sin((dt - t[2]) * 6 + k)))
            d = ImageDraw.Draw(im)
            d.ellipse((cx - 11, yk(k) - 11, cx + 11, yk(k) + 11), fill=ORO + (255,), outline=(90, 64, 10, 255), width=2)
        x, y, gris = cx, yk(pos) - 6, 0.0
        if t[1] <= dt < t[2]:
            u = dt - t[1]
            q = min(1.0, (u / .8) ** 2)
            y = yk(pos) - 6 + (yk(n) - yk(pos)) * q
            if u > .8:
                b = u - .8
                y = yk(n) - 6 - 34 * math.exp(-5 * b) * abs(math.sin(9 * b))
            gris = _eo((u - .3) / .6)
            if u > .9:
                b = u - .9
                _etiqueta(im, rot_abajo, cx + 150, yk(n), (110, 26, 22), 7 * math.exp(-3 * b) * math.sin(6 * b))
        elif dt >= t[2]:
            u = dt - t[2]
            q = _eo(u / .9)
            y = yk(n) - 6 + (yk(arriba) - yk(n)) * q
            gris = max(0.0, 1 - u / .5)
            if u < 1.4:                                # estela verde
                for j in range(8):
                    qj = _eo(max(0, u - .04 * (j + 1)) / .9)
                    yj = yk(n) - 6 + (yk(arriba) - yk(n)) * qj
                    _halo(im, cx, yj, 30 - 3 * j, VERDE, .35 * (1 - j / 8) * (1 - max(0, u - .9) / .5))
            if empuja:
                b = u - .9
                y = yk(arriba) - 6 - 9 * abs(math.sin(b * 7))
                x = cx + 3 * math.sin(b * 45)
                capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
                dc = ImageDraw.Draw(capa)
                for i in range(10):                    # chispas contra el peldaño de arriba
                    tv = (b * 2.2 + i * .1) % 1
                    a = math.pi + math.pi * (i / 9)
                    xs, ys = cx + 70 * tv * math.cos(a), yk(arriba) - r - 4 + 40 * tv * math.sin(a)
                    dc.ellipse((xs - 4, ys - 4, xs + 4, ys + 4), fill=ORO_T + (int(255 * (1 - tv)),))
                im.alpha_composite(capa)
                _etiqueta(im, rot_arriba, cx + 150, yk(arriba), (24, 110, 36), 0)
        f0, f1 = ficha(False), ficha(True)
        _pegar(im, f0, x, y, _pop(dt - t[0], .35), 1.0)
        if gris > .01:
            _pegar(im, f1, x, y, _pop(dt - t[0], .35), gris)
        return _salida(im, dt)
    return fn


# ---------- 4 · pizarra: conteo de muertes a gis y el botín que cae ----------
def _pizarra_fondo(w, h):
    k = ("pizarra", w, h)
    if k not in _MATC:
        M = 26
        im = Image.new("RGBA", (w + 2 * M, h + 2 * M), (0, 0, 0, 0))
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle((M + 10, M + 18, M + w, M + h + 10), fill=(0, 0, 0, 190))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
        rz = _ruido(w, h, 23, 6)
        a = np.zeros((h, w, 4), np.uint8)
        a[..., 0] = np.clip(38 + 14 * rz, 0, 255)
        a[..., 1] = np.clip(46 + 14 * rz, 0, 255)
        a[..., 2] = np.clip(42 + 12 * rz, 0, 255)
        a[..., 3] = 255
        im.paste(Image.fromarray(a, "RGBA"), (M, M))
        man = Image.new("RGBA", im.size, (0, 0, 0, 0))   # manchas de gis borrado
        dm = ImageDraw.Draw(man)
        for (x, y, rx, ry) in ((.2, .3, 220, 60), (.7, .7, 260, 70), (.5, .15, 180, 40)):
            dm.ellipse((M + w * x - rx, M + h * y - ry, M + w * x + rx, M + h * y + ry), fill=(230, 230, 220, 22))
        im.alpha_composite(man.filter(ImageFilter.GaussianBlur(26)))
        d = ImageDraw.Draw(im)
        d.rectangle((M, M, M + w - 1, M + h - 1), outline=(112, 70, 34, 255), width=22)   # marco de madera
        d.rectangle((M + 3, M + 3, M + w - 4, M + h - 4), outline=(150, 100, 52, 255), width=3)
        d.rectangle((M + 20, M + 20, M + w - 21, M + h - 21), outline=(60, 36, 16, 255), width=2)
        _MATC[k] = (im, Image.fromarray((150 + 105 * _ruido(w + 2 * M, h + 2 * M, 29, 3)).astype(np.uint8), "L"))
    return _MATC[k]


def pizarra_caidas(ico, nombre, total, caidas, rot_caidas, precio, cadena, ancho=1560):
    """PIZARRA DE CAZADOR a gis (wow_oro_60 v2, n.º 4: el E'ko de los Machacahielo). marca 0: la pizarra con `ico` y `nombre` ·
    marca 1: se tallan `total` muertes de cinco en cinco (3 s) y el contador corre; en cada muerte de `caidas` salta el ícono
    con un círculo de gis (la última sale punteada y con «?» = «o una más») y al final se escribe `rot_caidas` · marca 2:
    `precio` con su moneda · marca 3: `cadena` = (texto, n): n casillas de gis que se palomean."""
    h = 600
    M = 26
    gw, gh, gx, gy = 100, 70, 116, 104
    x0, y0 = M + 62, M + 150
    xr = M + 640 + (ancho - 640) / 2

    def fn(dt, dur, marcas):
        t = [_mk(marcas, i, .3 + i * 1.8) for i in range(4)]
        fondo, grano = _pizarra_fondo(ancho, h)
        im = fondo.copy()
        if dt < t[0]:
            return _salida(im, dt)
        gis = Image.new("RGBA", im.size, (0, 0, 0, 0))   # todo lo de gis en una capa con grano
        dg = ImageDraw.Draw(gis)
        _pluma(gis, _capa_texto(nombre, _cabe("serif", 40, nombre, ancho - 700), GIS), xr, M + 206, dt - t[0] - .2, .6)
        k = 0
        if dt >= t[1]:
            k = min(total, int(total * (dt - t[1]) / 3.0) + 1)
        for j in range(k):
            g, m = divmod(j, 5)
            ox, oy = x0 + (g % 5) * gx, y0 + (g // 5) * gy
            jit = ((j * 37) % 7 - 3)
            if m < 4:
                dg.line([(ox + 14 + m * 22 + jit * .6, oy + 6), (ox + 12 + m * 22 - jit * .5, oy + gh - 4)], fill=GIS + (255,), width=5)
            else:
                dg.line([(ox + 2, oy + gh - 12), (ox + gw - 4, oy + 10)], fill=GIS + (255,), width=5)
        for i, j in enumerate(caidas):
            if j >= k:
                continue
            g = j // 5
            cx_, cy_ = x0 + (g % 5) * gx + gw / 2, y0 + (g // 5) * gy - 14
            u = (dt - t[1]) - 3.0 * j / total
            ultima = i == len(caidas) - 1
            _circulo_mano(dg, cx_, cy_, 28, 22, u, GIS, 3)
            if ultima:
                dg.text((cx_ + 34, cy_), "?", font=fuente("negra", 34), fill=GIS + (255,), anchor="lm")
        _texto(dg, (xr, M + 262), f"derrotados: {k} / {total}", fuente("sans", 30), GIS, "mm", 255 * _eo((dt - t[1]) / .3) if dt >= t[1] else 0)
        if dt >= t[1] + 3.0:
            _pluma(gis, _capa_texto(rot_caidas, _cabe("negra", 56, rot_caidas, ancho - 720), (250, 228, 120)), xr, M + 328, dt - t[1] - 3.0, .6)
        if dt >= t[2]:
            u = dt - t[2]
            _pluma(gis, _capa_texto(precio, fuente("serif", 46), GIS), xr + 30, M + 410, u, .5)
        if dt >= t[3]:
            u = dt - t[3]
            _pluma(gis, _capa_texto(cadena[0], _cabe("serif", 34, cadena[0], ancho - 720), GIS), xr, M + 478, u, .6)
            for i in range(cadena[1]):
                bx = xr - (cadena[1] - 1) * 60 + i * 120
                if u > .4 + i * .15:
                    dg.rectangle((bx - 20, M + 520, bx + 20, M + 560), outline=GIS + (255,), width=4)
                    _texto(dg, (bx + 34, M + 540), f"{i + 1}", fuente("sans", 26), GIS, "lm")
                q = _eo((u - .9 - i * .45) / .25)
                if q > 0:
                    pa, pb, pc = (bx - 12, M + 540), (bx - 2, M + 552), (bx + 18, M + 522)
                    pts = [pa, pb] if q < .5 else [pa, pb, (pb[0] + (pc[0] - pb[0]) * (q - .5) * 2, pb[1] + (pc[1] - pb[1]) * (q - .5) * 2)]
                    dg.line(pts, fill=(140, 255, 120, 255), width=6)
        gis.putalpha(Image.fromarray((np.array(gis.getchannel("A"), float) * np.array(grano, float) / 255).astype(np.uint8), "L"))
        im.alpha_composite(gis)
        # íconos encima del gis (el botín que cae)
        _pegar(im, icono(ico, 96), xr, M + 120, _pop(dt - t[0], .4))
        for i, j in enumerate(caidas):
            if j >= k:
                continue
            g = j // 5
            u = (dt - t[1]) - 3.0 * j / total
            ultima = i == len(caidas) - 1
            _pegar(im, icono(ico, 38), x0 + (g % 5) * gx + gw / 2, y0 + (g // 5) * gy - 14, _pop(u, .3), .45 if ultima else 1.0)
        if dt >= t[2]:
            d = ImageDraw.Draw(im)
            f = fuente("serif", 46)
            wp = d.textlength(precio, font=f)
            _moneda(d, xr + 30 - wp / 2 - 44, M + 412, 22, ORO_M)
        return _salida(im, dt)
    return fn


# ---------- 5 · cementerio: los farmeos que no pagan ----------
def _noche(w, h, titulo):
    k = ("noche", w, h, titulo)
    if k not in _MATC:
        M = 26
        im = Image.new("RGBA", (w + 2 * M, h + 2 * M), (0, 0, 0, 0))
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((M + 8, M + 16, M + w - 4, M + h + 10), 20, fill=(0, 0, 0, 190))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
        cielo = Image.new("RGBA", (w, h))
        dc = ImageDraw.Draw(cielo)
        for y in range(h):
            q = y / h
            dc.line([(0, y), (w, y)], fill=(int(10 + 22 * q), int(12 + 20 * q), int(30 + 22 * q), 238))
        rng = np.random.default_rng(5)
        for _ in range(70):                            # estrellas
            x, y = rng.uniform(0, w), rng.uniform(0, h * .55)
            s = rng.choice([1, 1, 2])
            dc.ellipse((x - s, y - s, x + s, y + s), fill=(220, 225, 255, 238))
        m = Image.new("L", (w, h), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 18, fill=255)
        im.paste(cielo, (M, M), m)
        _halo(im, M + 130, M + 110, 70, (230, 230, 200), .55)          # luna
        ImageDraw.Draw(im).ellipse((M + 92, M + 72, M + 168, M + 148), fill=(236, 234, 214, 255))
        ImageDraw.Draw(im).ellipse((M + 112, M + 86, M + 130, M + 104), fill=(210, 208, 190, 255))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((M, M, M + w - 1, M + h - 1), 18, outline=(120, 124, 140, 255), width=3)
        _texto(d, (M + w / 2, M + 46), titulo, fuente("serif", 40), (210, 214, 228), "mm")
        _MATC[k] = im
    return _MATC[k]


def _suelo(w, h, suelo):
    k = ("suelo", w, h, suelo)
    if k not in _MATC:
        M = 26
        im = Image.new("RGBA", (w + 2 * M, h + 2 * M), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((M + 2, suelo, M + w - 3, M + h - 3), 16, fill=(30, 28, 22, 255))
        d.rectangle((M + 2, suelo, M + w - 3, suelo + 20), fill=(30, 28, 22, 255))
        rng = np.random.default_rng(9)
        for _ in range(140):                           # matas de pasto seco
            x = rng.uniform(M + 10, M + w - 10)
            for e in (-5, 0, 5):
                d.line([(x, suelo + 4), (x + e, suelo - rng.uniform(6, 16))], fill=(56, 62, 40, 255), width=2)
        _MATC[k] = im
    return _MATC[k]


def _lapida(w, h, ico, nombre, epitafio):
    k = ("lapida", w, h, ico, nombre, epitafio)
    if k not in _MATC:
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        m = Image.new("L", (w, h), 0)
        dm = ImageDraw.Draw(m)
        dm.ellipse((0, 0, w - 1, w * .7), fill=255)
        dm.rectangle((0, w * .35, w - 1, h - 1), fill=255)
        rz = _ruido(w, h, len(nombre) + 3, 5)
        a = np.zeros((h, w, 4), np.uint8)
        a[..., 0] = np.clip(112 + 36 * rz, 0, 255)
        a[..., 1] = np.clip(114 + 36 * rz, 0, 255)
        a[..., 2] = np.clip(122 + 34 * rz, 0, 255)
        a[..., 3] = 255
        im.paste(Image.fromarray(a, "RGBA"), (0, 0), m)
        d = ImageDraw.Draw(im)
        d.ellipse((10, 10, w - 11, w * .7 - 10), outline=(80, 82, 90, 255), width=3)
        d.rectangle((10, w * .35, w - 11, h + 5), outline=(80, 82, 90, 255), width=3)
        d.ellipse((13, 13, w - 14, w * .7 - 13), fill=None, outline=(80, 82, 90, 255), width=1)
        d.line([(w * .78, h * .55), (w * .7, h * .66), (w * .76, h * .78), (w * .68, h * .9)], fill=(70, 72, 80, 255), width=2)  # grieta
        ic = icono(ico, 84).convert("LA").convert("RGBA")
        sombra = Image.new("RGBA", ic.size, (40, 40, 46, 255))
        sombra.putalpha(ic.getchannel("A"))
        im.alpha_composite(sombra, (int(w / 2 - 42 + 3), 34 + 3))
        ic.putalpha(220)
        im.alpha_composite(ic, (int(w / 2 - 42), 34))
        d = ImageDraw.Draw(im)
        fn_ = fuente("serif", 30)
        if d.textlength(nombre, font=fn_) > w - 44 and " " in nombre:     # nombre oficial largo: 2 renglones, nunca letra chica
            pal = nombre.split(" ")
            k = min(range(1, len(pal)), key=lambda i: abs(d.textlength(" ".join(pal[:i]), font=fn_) - d.textlength(" ".join(pal[i:]), font=fn_)))
            for i, ln in enumerate((" ".join(pal[:k]), " ".join(pal[k:]))):
                d.text((w / 2, 140 + i * 32), ln, font=_cabe("serif", 30, ln, w - 44), fill=(34, 34, 40, 255), anchor="mm")
            y_ep = 214
        else:
            d.text((w / 2, 152), nombre, font=fn_ if d.textlength(nombre, font=fn_) <= w - 44 else _cabe("serif", 30, nombre, w - 44),
                   fill=(34, 34, 40, 255), anchor="mm")
            y_ep = 200
        for i, ln in enumerate(epitafio):
            d.text((w / 2, y_ep + i * 36), ln, font=_cabe("sans", 26, ln, w - 44), fill=(40, 40, 46, 255), anchor="mm")
        _MATC[k] = im
    return _MATC[k]


def cementerio(titulo, lapidas, contador=None, ancho=1660):
    """CEMENTERIO DE NOCHE de los farmeos que NO pagan (wow_oro_60 v2). lapidas = [(ícono, nombre, [epitafio...])]: la lápida k
    sube de la tierra en la marca k (temblor y terrones) con su ícono grabado en gris y el epitafio · marca len(lapidas):
    `contador` = (ícono, n, rótulo): sobre la última lápida llueven esas piezas y una cifra corre hasta n. Niebla que pasa."""
    h = 640
    n = len(lapidas)
    M = 26
    suelo = M + h - 70
    lw, lh = int(min(320, (ancho - 80) / n - 40)), 330

    def fn(dt, dur, marcas):
        t = [_mk(marcas, i, .3 + i * 1.6) for i in range(n + 1)]
        im = _noche(ancho, h, titulo).copy()
        cxs = [M + 40 + (ancho - 80) * (k + .5) / n for k in range(n)]
        if contador and dt >= t[n]:                    # lluvia de piezas detrás de la última lápida
            u = dt - t[n]
            for i in range(22):
                tv = u - i * .11
                if not 0 < tv < 1.1:
                    continue
                x = cxs[-1] + ((i * 67) % 260 - 130)
                y = M + 120 + (suelo - M - 140) * min(1, (tv / 1.1) ** 2)
                _pegar(im, icono(contador[0], 44), x, y, 1.0, 1 - max(0, tv - .9) / .2)
        for k, (ic, nom, epi) in enumerate(lapidas):
            if dt < t[k]:
                continue
            u = dt - t[k]
            sube = _eo(u / .7)
            vis = max(1, int(lh * sube))
            lap = _lapida(lw, lh, ic, nom, tuple(epi)).crop((0, 0, lw, vis))
            tem = 3 * math.sin(u * 50) * (1 - sube)
            im.alpha_composite(lap, (int(cxs[k] - lw / 2 + tem), int(suelo - vis + 8)))
            if u < 1.0:                                # terrones que saltan
                capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
                dc = ImageDraw.Draw(capa)
                for i in range(12):
                    a = math.pi * (i + .5) / 12
                    x = cxs[k] + (lw / 2 + 30 * u) * math.cos(a) * (1 if i % 2 else -1)
                    y = suelo - 60 * u * math.sin(a) + 160 * u * u
                    dc.ellipse((x - 5, y - 4, x + 5, y + 4), fill=(70, 58, 40, int(255 * (1 - u))))
                im.alpha_composite(capa)
        im.alpha_composite(_suelo(ancho, h, suelo))
        niebla = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dn = ImageDraw.Draw(niebla)
        for i in range(5):
            x = (M + (i * 380 + dt * 40) % (ancho + 400)) - 200
            dn.ellipse((x - 220, suelo - 50, x + 220, suelo + 20), fill=(200, 205, 220, 34))
        im.alpha_composite(niebla.filter(ImageFilter.GaussianBlur(22)))
        if contador and dt >= t[n]:
            u = dt - t[n]
            d = ImageDraw.Draw(im)
            v = int(contador[1] * _eo(u / 2.0))
            _texto(d, (cxs[-1], M + 128), "≈ " + f"{v:,}".replace(",", " "), fuente("negra", 66), ORO_T, "mm", 255 * _eo(u / .3))
            _texto(d, (cxs[-1], M + 184), contador[2], _cabe("sans", 28, contador[2], lw + 120), BLANCO, "mm", 255 * _eo((u - .2) / .3))
        return _salida(im, dt)
    return fn


# ---------- 6 · relojes_arena: tres relojes que arrancan a la vez ----------
def _losa(w, h, titulo, meta):
    k = ("losa", w, h, titulo, meta)
    if k not in _MATC:
        M = 26
        im = Image.new("RGBA", (w + 2 * M, h + 2 * M), (0, 0, 0, 0))
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle((M + 8, M + 16, M + w - 4, M + h + 10), fill=(0, 0, 0, 190))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
        rz = _ruido(w, h, 41, 7)
        yy = np.arange(h)[:, None].repeat(w, 1) / h
        a = np.zeros((h, w, 4), np.uint8)
        a[..., 0] = np.clip(44 - 18 * yy + 16 * rz, 0, 255)
        a[..., 1] = np.clip(40 - 18 * yy + 15 * rz, 0, 255)
        a[..., 2] = np.clip(48 - 18 * yy + 16 * rz, 0, 255)
        a[..., 3] = 240
        im.paste(Image.fromarray(a, "RGBA"), (M, M))
        d = ImageDraw.Draw(im)
        for y in (M + 8, M + 16, M + h - 17, M + h - 9):   # filetes dorados arriba y abajo (sin marco completo)
            d.line([(M + 30, y), (M + w - 30, y)], fill=ORO + (255,), width=2 if y in (M + 8, M + h - 9) else 1)
        _texto(d, (M + w / 2, M + 54), titulo, _cabe("serif", 42, titulo, w - 120), ORO_T, "mm")
        if meta:
            f = fuente("sans", 30)
            mw = d.textlength(meta, font=f)
            _texto(d, (M + w / 2 + 22, M + 100), meta, f, BLANCO, "mm")
            _moneda(d, M + w / 2 - mw / 2 - 18, M + 100, 18, ORO_M)
        _MATC[k] = im
    return _MATC[k]


def _reloj_arena(im, cx, y0, H, W, q, arena, alfa=1.0):
    """Reloj de arena con tapas de madera: q = fracción ya caída (0..1)."""
    capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    tapa, cuello = 20, 8
    yt, yb = y0 + tapa, y0 + H - tapa
    hb = (yb - yt) / 2

    def hw(s):                                         # media anchura: s = 0 en la tapa, 1 en el cuello
        return cuello + (W / 2 - cuello) * math.cos(min(1, s) * math.pi / 2) ** .7
    S = [i / 30 for i in range(31)]
    izq = [(cx - hw(s), yt + s * hb) for s in S] + [(cx - hw(s), yb - s * hb) for s in reversed(S)]
    vidrio = izq + [(2 * cx - x, y) for x, y in reversed(izq)]
    d.polygon(vidrio, fill=(190, 215, 255, 40))
    r = 1 - q
    if r > .005:                                       # arena de arriba (pegada al cuello)
        st = 1 - .88 * r
        ss = [st + (1 - st) * i / 20 for i in range(21)]
        lado = [(cx - hw(s), yt + s * hb) for s in ss]
        d.polygon(lado + [(2 * cx - x, y) for x, y in reversed(lado)], fill=tuple(arena) + (255,))
    if q > .005:                                       # montón de abajo
        sb = .88 * q
        ss = [sb * i / 20 for i in range(21)]
        lado = [(cx - hw(s), yb - s * hb) for s in ss]
        cima = yb - sb * hb - 14 * min(1, q * 3)
        d.polygon(lado + [(cx, cima)] + [(2 * cx - x, y) for x, y in reversed(lado)], fill=tuple(arena) + (255,))
        if q < .999:
            d.line([(cx, yt + hb), (cx, cima)], fill=tuple(arena) + (255,), width=3)
    d.line(vidrio + [vidrio[0]], fill=(210, 230, 255, 210), width=3)
    for yy in (y0, y0 + H - tapa):                     # tapas y postes de madera
        d.rounded_rectangle((cx - W / 2 - 18, yy, cx + W / 2 + 18, yy + tapa), 5, fill=(112, 72, 36, 255), outline=(52, 30, 12, 255), width=2)
    for s in (-1, 1):
        d.rectangle((cx + s * (W / 2 + 8) - 4, yt, cx + s * (W / 2 + 8) + 4, yb), fill=(96, 60, 28, 255))
    if alfa < .99:
        capa.putalpha(capa.getchannel("A").point(lambda v: int(v * alfa)))
    im.alpha_composite(capa)


def relojes_arena(titulo, relojes, meta=None, cinta=None, ancho=1560):
    """TRES RELOJES DE ARENA que arrancan a la vez (wow_oro_60 v2, la cuenta final). relojes = [(rótulo, horas, color_arena)]
    de menos a más horas. Las horas que corren salen de las MARCAS (así la arena va al ritmo de la voz): marca 0 arranca todo;
    la marca k (k ≥ 1) es cuando termina el reloj k-1 y su cifra se clava «≈ N h» · marca len(relojes)+1: `cinta` dorada que
    se desenrolla debajo."""
    h = 660
    n = len(relojes)
    M = 26
    W, H = 168, 290

    def fn(dt, dur, marcas):
        t = [_mk(marcas, i, .3 + i * 2.0) for i in range(n + 2)]
        pts = [(t[0], 0.0)] + [(t[k + 1], float(relojes[k][1])) for k in range(n)]

        def horas(x):
            if x <= pts[0][0]:
                return 0.0
            for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
                if x <= xb:
                    return ya + (yb - ya) * (x - xa) / max(1e-6, xb - xa)
            return pts[-1][1]
        im = _losa(ancho, h, titulo, meta).copy()
        hh = horas(dt)
        for k, (rot, hk, col) in enumerate(relojes):
            cx = M + ancho * (k + .5) / n
            listo = dt >= t[k + 1]
            if listo:
                _halo(im, cx, M + 180 + H / 2, W * .8, col, .25 + .15 * math.sin((dt - t[k + 1]) * 5))
            _reloj_arena(im, cx, M + 180, H, W, min(1.0, hh / hk), col, _eo((dt - t[0] + .3) / .4))
            d = ImageDraw.Draw(im)
            _texto(d, (cx, M + 150), rot, _cabe("sans", 30, rot, ancho / n - 30), col, "mm")
            if not listo:
                _texto(d, (cx, M + 516), f"{int(hh)} h", fuente("negra", 40), BLANCO, "mm", 255 if dt >= t[0] else 0)
            else:
                u = dt - t[k + 1]
                _texto(d, (cx, M + 516), f"≈ {hk} h", fuente("negra", max(8, int(52 * _pop(u, .3)))), col, "mm")
        if cinta and dt >= t[n + 1]:
            u = dt - t[n + 1]
            f = _cabe("negra", 38, cinta, ancho - 300)
            tw = ImageDraw.Draw(im).textlength(cinta, font=f)
            wf = tw + 120
            wv = wf * _eo(u / .5)
            cy, cx = M + h - 64, M + ancho / 2
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            for s in (-1, 1):                          # puntas con muesca
                xe = cx + s * wv / 2
                dc.polygon([(xe, cy - 30), (xe + s * 46, cy - 30), (xe + s * 30, cy), (xe + s * 46, cy + 30), (xe, cy + 30)], fill=(150, 112, 20, 255))
            dc.rectangle((cx - wv / 2, cy - 32, cx + wv / 2, cy + 32), fill=ORO + (255,))
            dc.line([(cx - wv / 2, cy - 24), (cx + wv / 2, cy - 24)], fill=(240, 210, 110, 255), width=2)
            tc = Image.new("RGBA", capa.size, (0, 0, 0, 0))   # el texto se recorta con la cinta mientras se desenrolla
            tx = _capa_texto(cinta, f, (48, 28, 6))
            tc.alpha_composite(tx, (int(cx - tx.width / 2), int(cy - tx.height / 2)))
            if wv < wf:
                m = Image.new("L", capa.size, 0)
                ImageDraw.Draw(m).rectangle((cx - wv / 2, cy - 40, cx + wv / 2, cy + 40), fill=255)
                tc.putalpha(Image.composite(tc.getchannel("A"), Image.new("L", capa.size, 0), m))
            capa.alpha_composite(tc)
            im.alpha_composite(capa)
        return _salida(im, dt)
    return fn
