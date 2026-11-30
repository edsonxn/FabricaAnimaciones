# -*- coding: utf-8 -*-
"""MOTION GRAPHICS de AJUSTES y MACROS con la interfaz de WoW (Crónicas de Warcraft), hechos para «30 AJUSTES y MACROS que DEBES
poner en WoW Forever» (wow_ajustes_macros, 30-nov-2026; REGLA ≥ 3 ANIMACIONES NUEVAS, RGC §R48). Sirven a cualquier guía de
interfaz, atajos o macros. Dos pieles del kit: `estilo="original"` (panel azul noche y borde dorado de mg_wow) y
`estilo="madera"` (tabla de madera con veta, filo de pergamino y oro viejo, Georgia: el «madera» del kit del 25-nov).
Uso en efectos.py igual que mg_wow/mg_oro (fn(dt, dur, marcas) -> BGRA). SIN marcas todo termina antes de ~3,3 s, así sirven de
FICHA en la pausa «post» de 6,5 s (se lee completa ≥ 3 s antes de salir); con marcas, la línea/paso k entra en la marca k.
Los datos son los de `videos/<v>/_fichas.json` (titulo, lineas, tipo AJUSTE/MACRO, extra, buscar):
  opciones(titulo, lineas, n, buscar, nota)         MENÚ DE OPCIONES que se despliega por la ruta «A › B › C» (cada paso abre su
                                                    lista y el cursor elige) y el ajuste final se RESALTA: casilla que se marca
                                                    ☑ con brillo dorado (☐ = se desmarca, píldora APAGADO), desplegable ▼ o
                                                    deslizador al tope; «/comando» en caja de código; `buscar` = buscador de
                                                    Opciones que teclea la palabra
  macro(titulo, lineas, n, icono, extra, ranura)    EDITOR DE MACROS: icono + nombre, el texto se teclea letra a letra en
                                                    monoespaciado con colores (comando, [condiciones], hechizo), números de línea,
                                                    contador «N/255» y el icono vuela a la barra de acción
  barras_accion(titulo, iconos, barras, cuenta)     BARRA ANTES/DESPUÉS: botones revueltos → se marcan ☑ 2 ☑ 3 ☑ 4 ☑ 5, suben
                                                    las barras y cada botón vuela a su ranura; contador «12 → 48»
  teclado(titulo, teclas, mods, combos, total)      TECLADO CON BINDEOS: las teclas se iluminan una a una, luego Mayús/Ctrl/Alt
                                                    multiplican («12 × 4 = 48») y las teclas de cada combo laten («Montura»)
  rueda(titulo, opciones, ruta, tecla)              TECLA MANTENIDA → RUEDA de señales que se abre; el puntero recorre cada
                                                    opción (En camino · Atacar · Ayuda · Advertencia)
  ficha(n, datos, estilo, icono, iconos, etiquetas) elige solo: MACRO → macro; AJUSTE → opciones (o teclado si una línea es
                                                    «teclas × (mods) = N», o rueda si dice «Mantén pulsado: …»)
Prueba (cuadros finales a previews/mg_macros_*.jpg 640x360 + hoja de las 30 fichas): python nucleo/mg_macros.py
"""
import math
import os
import re

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from mg_wow import _FD, BLANCO, ORO, ORO_T, ROJO, _base, _eo, _mk, _pegar, _pop, _salida, _texto, fuente
from mg_wow60 import _img

MARFIL, ORO_V, PERG = (252, 241, 214), (236, 186, 92), (226, 204, 160)
_EST = {
    "original": dict(txt=BLANCO, acento=ORO_T, borde=ORO, sub=(172, 174, 192), caja=(6, 9, 26), chip=(18, 26, 64),
                     activo=(92, 70, 12), cond=(120, 205, 255), coment=(150, 160, 190), halo=(255, 200, 40)),
    "madera": dict(txt=MARFIL, acento=ORO_V, borde=ORO_V, sub=(214, 188, 142), caja=(18, 11, 5), chip=(48, 30, 15),
                   activo=(124, 74, 24), cond=(168, 214, 140), coment=(196, 170, 128), halo=(255, 190, 90)),
}
ESTILOS = ("original", "madera")
_fx = {}
_D0 = ImageDraw.Draw(Image.new("RGBA", (8, 8)))


def _f(est, tipo, tam):
    """tipo: txt | negra | serif | mono. Madera = Georgia (como el «madera» del kit); original = Poppins/Georgia."""
    tam = int(tam)
    if tipo == "mono":
        nombre = "consolab.ttf"
    elif est == "madera":
        nombre = "georgiab.ttf"
    else:
        return fuente({"txt": "sans", "negra": "negra", "serif": "serif"}[tipo], tam)
    k = (nombre, tam)
    if k not in _fx:
        r = next((os.path.join(c, nombre) for c in _FD if os.path.exists(os.path.join(c, nombre))), "C:/Windows/Fonts/" + nombre)
        _fx[k] = ImageFont.truetype(r, tam)
    return _fx[k]


def _tl(s, f):
    return _D0.textlength(s, font=f)


def _encaja(est, tipo, s, tam, ancho, minimo=20):
    while tam > minimo and _tl(s, _f(est, tipo, tam)) > ancho:
        tam -= 2
    return _f(est, tipo, tam)


def _partir(s, f, ancho):
    """Parte s en renglones que quepan en `ancho` (por palabras)."""
    pal, out, l1 = s.split(), [], ""
    for w in pal:
        c = (l1 + " " + w).strip()
        if _tl(c, f) > ancho and l1:
            out.append(l1)
            l1 = w
        else:
            l1 = c
    if l1:
        out.append(l1)
    return out or [""]


# ------------------------------------------------------------------ panel «madera» (piel cálida del kit)
_bm = {}


def _veta(w, h, seed=7):
    rng = np.random.default_rng(seed)
    a = rng.random((max(2, h // 6), max(2, w // 90))).astype(np.float32)
    a = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255
    y = np.arange(h, dtype=np.float32)[:, None]
    g = .5 + .5 * np.sin(y * .11 + a * 10)
    f = rng.random((h, max(2, w // 14))).astype(np.float32)
    f = np.asarray(Image.fromarray((f * 255).astype(np.uint8)).resize((w, h), Image.BILINEAR), np.float32) / 255
    v = .55 * g + .45 * f
    osc, cla = np.array([30, 18, 9], np.float32), np.array([70, 44, 23], np.float32)
    col = osc + (cla - osc) * v[..., None]
    for yy in range(150, h, 150):                       # juntas de los tablones
        col[yy:yy + 3] *= .5
        col[yy + 3:yy + 5] *= 1.15
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    col *= (1 - .42 * (((xx / w - .5) * 2) ** 2 * .5 + ((yy / h - .5) * 2) ** 2 * .5))[..., None]
    return Image.fromarray(np.dstack([np.clip(col, 0, 255).astype(np.uint8), np.full((h, w), 246, np.uint8)]), "RGBA")


def _base_madera(w, h, titulo):
    k = (w, h, titulo)
    if k not in _bm:
        M = 26
        im = Image.new("RGBA", (w + 2 * M, h + 2 * M), (0, 0, 0, 0))
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((M + 6, M + 14, M + w - 6, M + h + 8), 18, fill=(0, 0, 0, 210))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
        mask = Image.new("L", (w, h), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), 16, fill=255)
        im.paste(_veta(w, h), (M, M), mask)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((M, M, M + w - 1, M + h - 1), 16, outline=ORO_V + (255,), width=4)
        d.rounded_rectangle((M + 9, M + 9, M + w - 10, M + h - 10), 11, outline=PERG + (120,), width=2)
        for cx, cy in ((M + 22, M + 22), (M + w - 22, M + 22), (M + 22, M + h - 22), (M + w - 22, M + h - 22)):
            d.polygon([(cx, cy - 8), (cx + 8, cy), (cx, cy + 8), (cx - 8, cy)], fill=ORO_V + (255,))
        if titulo:
            f = _f("madera", "serif", 40)
            cx, cy = M + w / 2, M + 46
            _texto(d, (cx, cy), titulo, f, ORO_V, "mm")
            mitad = d.textlength(titulo, font=f) / 2
            for s in (-1, 1):
                x0, x1 = cx + s * (mitad + 22), cx + s * (mitad + 150)
                d.line([(x0, cy), (x1, cy)], fill=ORO_V + (200,), width=2)
                d.polygon([(x0, cy - 6), (x0 + s * 6, cy), (x0, cy + 6), (x0 - s * 6, cy)], fill=PERG + (255,))
        _bm[k] = (im, M)
    im, M = _bm[k]
    return im.copy(), M


def _panel(est, w, h, titulo):
    return _base_madera(w, h, titulo) if est == "madera" else _base(w, h, titulo)


def _est(estilo, n=None):
    if estilo in ESTILOS:
        return estilo
    return "madera" if isinstance(n, int) and n % 2 else "original"


def _tit(tipo, n):
    return f"{tipo} · N.º {n}" if n is not None else tipo


# ------------------------------------------------------------------ piezas comunes
def _comp(im, capa, x, y):
    """alpha_composite que admite coordenadas negativas o fuera del lienzo."""
    x, y = int(x), int(y)
    cx0, cy0 = max(0, -x), max(0, -y)
    cx1, cy1 = min(capa.width, im.width - x), min(capa.height, im.height - y)
    if cx1 <= cx0 or cy1 <= cy0:
        return
    im.alpha_composite(capa.crop((cx0, cy0, cx1, cy1)), (x + cx0, y + cy0))


def _halo(im, caja, color, r=10, radio=14, alfa=150, ancho=0):
    """Brillo difuso en capa aparte (ImageDraw no mezcla el alfa: regla del doc, 21-oct)."""
    if alfa <= 2:
        return
    x0, y0, x1, y1 = [int(v) for v in caja]
    p = r * 3
    capa = Image.new("RGBA", (x1 - x0 + 2 * p, y1 - y0 + 2 * p), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    if ancho:
        d.rounded_rectangle((p, p, p + x1 - x0, p + y1 - y0), radio, outline=tuple(color) + (int(alfa),), width=ancho)
    else:
        d.rounded_rectangle((p, p, p + x1 - x0, p + y1 - y0), radio, fill=tuple(color) + (int(alfa),))
    _comp(im, capa.filter(ImageFilter.GaussianBlur(r)), x0 - p, y0 - p)


def _onda(im, cx, cy, u, color, r0=14, r1=58, dur=.45):
    """Aro que se expande al marcar/aterrizar."""
    if not 0 < u < dur:
        return
    q = u / dur
    r = r0 + (r1 - r0) * _eo(q)
    capa = Image.new("RGBA", (int(2 * r1 + 20), int(2 * r1 + 20)), (0, 0, 0, 0))
    c = capa.width / 2
    ImageDraw.Draw(capa).ellipse((c - r, c - r, c + r, c + r), outline=tuple(color) + (int(230 * (1 - q)),), width=5)
    _comp(im, capa.filter(ImageFilter.GaussianBlur(1.2)), cx - c, cy - c)


def _tick(d, cx, cy, s, q, color, w=6):
    """Palomita dibujada en progreso q (0..1)."""
    if q <= 0:
        return
    p = [(cx - .34 * s, cy + .02 * s), (cx - .08 * s, cy + .28 * s), (cx + .40 * s, cy - .32 * s)]
    l1 = math.dist(p[0], p[1])
    l2 = math.dist(p[1], p[2])
    L = (l1 + l2) * min(1.0, q)
    if L <= l1:
        pts = [p[0], (p[0][0] + (p[1][0] - p[0][0]) * L / l1, p[0][1] + (p[1][1] - p[0][1]) * L / l1)]
    else:
        k = (L - l1) / l2
        pts = [p[0], p[1], (p[1][0] + (p[2][0] - p[1][0]) * k, p[1][1] + (p[2][1] - p[1][1]) * k)]
    d.line([(x + 1, y + 2) for x, y in pts], fill=(0, 0, 0, 160), width=w + 2, joint="curve")
    d.line(pts, fill=tuple(color) + (255,), width=w, joint="curve")


def _casilla_aj(im, x, y, s, estado, u, E, alfa=255):
    """Casilla de opciones (esquina sup. izq. x,y; lado s). estado ☑/☐; u = s desde que se marca (None = aún no)."""
    d = ImageDraw.Draw(im)
    a = int(alfa)
    d.rounded_rectangle((x, y, x + s, y + s), 6, fill=E["caja"] + (a,), outline=E["acento"] + (a,), width=3)
    cx, cy = x + s / 2, y + s / 2
    if estado == "☑":
        if u is not None and u > 0:
            _halo(im, (x - 4, y - 4, x + s + 4, y + s + 4), E["halo"], 9, 8, 150 + 60 * math.sin(u * 5))
            _tick(ImageDraw.Draw(im), cx, cy, s * 1.05, u / .22, E["acento"], max(4, int(s * .14)))
            _onda(im, cx, cy, u - .15, E["halo"], s * .4, s * 1.5)
    else:                                              # ☐: estaba marcada y se desmarca
        if u is None or u <= 0:
            _tick(d, cx, cy, s * 1.05, 1.0, E["acento"], max(4, int(s * .14)))
        elif u < .3:
            q = 1 - u / .3
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            _tick(ImageDraw.Draw(capa), cx, cy, s * 1.05 * (.5 + .5 * q), 1.0, E["acento"], max(4, int(s * .14)))
            capa.putalpha(capa.getchannel("A").point(lambda v: int(v * q)))
            im.alpha_composite(capa)


def _pildora(im, x, ym, txt, f, fondo, alfa=255):
    d = ImageDraw.Draw(im)
    w = _tl(txt, f) + 28
    h = f.size + 14
    d.rounded_rectangle((x, ym - h / 2, x + w, ym + h / 2), h / 2, fill=tuple(fondo) + (int(alfa),),
                        outline=(255, 255, 255, int(alfa * .7)), width=2)
    _texto(d, (x + w / 2, ym + 1), txt, f, BLANCO, "mm", alfa)
    return w


def _cursor(im, x, y, E, alfa=1.0):
    """Puntero de ratón (punta en x,y)."""
    if alfa <= .02:
        return
    s = 1.25
    pts = [(0, 0), (0, 34), (9, 26), (16, 41), (23, 38), (16, 24), (28, 24)]
    capa = Image.new("RGBA", (60, 70), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    d.polygon([(6 + px * s + 3, 4 + py * s + 4) for px, py in pts], fill=(0, 0, 0, 150))
    d.polygon([(6 + px * s, 4 + py * s) for px, py in pts], fill=E["acento"] + (255,), outline=(30, 18, 4, 255))
    if alfa < .99:
        capa.putalpha(capa.getchannel("A").point(lambda v: int(v * alfa)))
    _comp(im, capa, x - 6, y - 4)


def _ranura(im, x, y, t, src, E, s=1.0, alfa=1.0, tecla=None, brillo=0.0):
    """Botón de barra de acción (esquina sup. izq.); src = ruta/ícono o None (vacío); tecla = rótulo arriba a la derecha."""
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x, y, x + t, y + t), 8, fill=E["caja"] + (245,), outline=(95, 82, 45, 255), width=2)
    if src is not None and s > .02:
        _pegar(im, _img(src, int(t - 8)), x + t / 2, y + t / 2, s, alfa)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((x, y, x + t, y + t), 8, outline=E["borde"] + (int(255 * alfa),), width=2)
    if brillo > .01:
        _halo(im, (x, y, x + t, y + t), E["halo"], 8, 8, 200 * brillo, 4)
    if tecla:
        _texto(ImageDraw.Draw(im), (x + t - 7, y + 4), tecla, _f("original", "negra", max(14, int(t * .26))), BLANCO, "ra")


def _grupos_color(linea, E):
    """Color de cada carácter de una línea de macro: comando inicial (/cast, #showtooltip), [condiciones], «;» y lo demás."""
    cols = [E["txt"]] * len(linea)
    m = re.match(r"\s*([/#]\S+)", linea)
    if m:
        for i in range(m.start(1), m.end(1)):
            cols[i] = E["acento"]
    prof = 0
    for i, c in enumerate(linea):
        if c == "[":
            prof += 1
        if prof > 0:
            cols[i] = E["cond"]
        if c == "]":
            prof = max(0, prof - 1)
        if c in ";!" and prof == 0:
            cols[i] = E["acento"] if c == "!" else E["sub"]
    out, i = [], 0
    while i < len(linea):
        j = i
        while j < len(linea) and cols[j] == cols[i]:
            j += 1
        out.append((i, linea[i:j], cols[i]))
        i = j
    return out


def _mono(d, x, y, linea, E, f, cw, hasta=None, alfa=255):
    """Escribe una línea monoespaciada con sus colores (los primeros `hasta` caracteres)."""
    for i, s, col in _grupos_color(linea, E):
        if hasta is not None:
            if i >= hasta:
                break
            s = s[:hasta - i]
        _texto(d, (x + i * cw, y), s, f, col, "lm", alfa)


def _envolver_mono(linea, maxc):
    """Renglones visuales de una línea de macro (parte por espacio/coma/punto y coma)."""
    out, ini = [], 0
    while len(linea) - ini > maxc:
        corte = max((linea.rfind(c, ini, ini + maxc) for c in " ,;"), default=-1)
        corte = ini + maxc if corte <= ini else corte + 1
        out.append((ini, linea[ini:corte]))
        ini = corte
    out.append((ini, linea[ini:]))
    return out


# ------------------------------------------------------------------ 1. MENÚ DE OPCIONES
def _items(seg):
    """«☑ 2 ☑ 3» → [("☑","2"),("☑","3")]; «Interfaz» → [(None,"Interfaz")]."""
    if "☑" not in seg and "☐" not in seg:
        return [(None, seg.strip())]
    out = []
    pre = re.split(r"[☑☐]", seg)[0].strip()
    if pre:
        out.append((None, pre))
    for m in re.finditer(r"([☑☐])\s*([^☑☐]*)", seg):
        out.append((m.group(1), m.group(2).strip()))
    return out


def _filas_opciones(lineas):
    filas = []
    for ln in lineas:
        s = ln.strip()
        if "›" in s:
            segs = [x.strip() for x in s.split("›")]
            cont = segs[0] == ""
            segs = [x for x in segs if x]
            chips = []
            for j, sg in enumerate(segs):
                fin = j == len(segs) - 1 and (len(segs) > 1 or cont)
                it = _items(sg)
                valor = fin and all(e is None for e, _ in it)
                tope = bool(re.search(r"m[áa]ximo|tope", sg))
                # ▼ solo en un VALOR (empieza con mayúscula: «Ambos», «Español»); «mantén Alt…» es una instrucción
                chips.append(dict(items=it, fin=fin, valor=valor and not tope and sg[:1].isupper(), slider=valor and tope))
            filas.append(dict(tipo="ruta", chips=chips, cont=cont))
        elif "☑" in s or "☐" in s:
            chips = [dict(items=_items(x), fin=True, valor=False, slider=False) for x in s.split("·") if x.strip()]
            filas.append(dict(tipo="casillas", chips=chips, cont=False))
        elif s.startswith(("/", "#")):
            filas.append(dict(tipo="cmd", texto=s))
        else:
            filas.append(dict(tipo="texto", texto=s))
    for a, b in zip(filas, filas[1:]):                 # «Opciones › Combate» + fila de casillas: Combate es la CATEGORÍA
        if a["tipo"] == "ruta" and (b["tipo"] == "casillas" or (b["tipo"] == "ruta" and b["cont"])):
            c = a["chips"][-1]
            if all(e is None for e, _ in c["items"]):
                c.update(fin=False, valor=False, slider=False, cat=True)
    return filas


def opciones(titulo, lineas, n=None, buscar=None, nota=None, tipo="AJUSTE", estilo=None, ancho=1680):
    """MENÚ DE OPCIONES (marca k = línea k). Cada «›» abre el siguiente paso (su lista se despliega un instante y el cursor lo
    elige); el último paso queda RESALTADO en oro: ☑ se marca con brillo, ☐ se desmarca con píldora APAGADO, un valor sale como
    desplegable ▼ y «al máximo/al tope» como deslizador lleno. Líneas sin «›»: «☑ a · b · ☑ c» = fila de casillas;
    «/comando» = caja de código; lo demás, texto. buscar = palabra que se teclea en el buscador de Opciones (abajo)."""
    E = _EST[_est(estilo, n)]
    est = _est(estilo, n)
    filas = _filas_opciones(lineas)
    X0, AW = 60, ancho - 120                           # margen y ancho útil (relativos a M)
    PAD, GAP_R, GAP_C = 22, 54, 24

    def ancho_chip(c, fs):
        f = _f(est, "txt", fs)
        w = 0
        for e, t in c["items"]:
            if e:
                w += fs * 1.05 + 12
            w += _tl(t, f) + 26
            if e == "☐" and c["fin"]:
                w += _tl("APAGADO", _f(est, "negra", int(fs * .8))) + 28 + 12
        w += 2 * PAD - 26
        if c["valor"]:
            w += 44
        if c["slider"]:
            w += 170
        return w

    # ---- maquetación (una vez): tamaño de letra que quepa; si no, se parte en renglones
    lay, y, paso_n = [], 140, 0
    for i, fl in enumerate(filas):
        if fl["tipo"] in ("ruta", "casillas"):
            sep = GAP_R if fl["tipo"] == "ruta" else GAP_C
            ind = 64 if fl["cont"] else 0
            fs = 34
            while fs > 28 and sum(ancho_chip(c, fs) for c in fl["chips"]) + sep * (len(fl["chips"]) - 1) > AW - ind:
                fs -= 2
            ch = fs + 32
            x = ind
            for j, c in enumerate(fl["chips"]):
                w = min(ancho_chip(c, fs), AW - 64)
                if x + w > AW and x > ind:
                    x, y = 64, y + ch + 20
                lay.append(dict(fila=i, j=j, c=c, x=X0 + x, y=y, w=w, h=ch, fs=fs, paso=paso_n, tipo=fl["tipo"],
                                primero=(j == 0 and not fl["cont"] and fl["tipo"] == "ruta"), cont=fl["cont"] and j == 0))
                paso_n += 1
                x += w + sep
            y += ch + 26
        elif fl["tipo"] == "cmd":
            fm = _f(est, "mono", 36)
            w = min(AW, _tl(fl["texto"], fm) + 2 * PAD)
            fm = fm if _tl(fl["texto"], fm) + 2 * PAD <= AW else _encaja(est, "mono", fl["texto"], 36, AW - 2 * PAD, 24)
            lay.append(dict(fila=i, tipo="cmd", texto=fl["texto"], x=X0, y=y, w=w, h=60, f=fm, paso=paso_n))
            paso_n += 1
            y += 60 + 26
        else:
            f = _f(est, "txt", 32)
            rs = _partir(fl["texto"], f, AW)
            lay.append(dict(fila=i, tipo="texto", rs=rs, x=X0, y=y, w=AW, h=46 * len(rs), f=f, paso=paso_n))
            paso_n += 1
            y += 46 * len(rs) + 22
    y_busca = y + 6
    if buscar:
        y += 86
    y_nota = y + 4
    if nota:
        y += 50
    h = y + 26
    paso = min(.40, 2.1 / max(1, paso_n))
    t0 = .30
    # momento de cada paso: sin marcas, en cadena; con marcas, la línea i arranca en su marca
    prim = {}
    for L in lay:
        prim.setdefault(L["fila"], L["paso"])

    def t_de(L, marcas):
        if marcas and L["fila"] < len(marcas):
            return marcas[L["fila"]] + (L["paso"] - prim[L["fila"]]) * paso
        return t0 + L["paso"] * paso
    def fn(dt, dur, marcas):
        im, M = _panel(est, ancho, h, _tit(tipo, n))
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .3)
        _texto(d, (M + ancho / 2, M + 102), titulo, _encaja(est, "negra", titulo, 46, ancho - 140), E["txt"], "mm", a0)
        visibles, fantasmas = [], []
        for L in lay:
            tk = t_de(L, marcas)
            u = dt - tk
            if u <= 0:
                continue
            visibles.append((L, tk))
            x, yy, w, hh = M + L["x"], M + L["y"], L["w"], L["h"]
            if L["tipo"] == "texto":
                for r, s in enumerate(L["rs"]):
                    _texto(d, (x, yy + 23 + 46 * r), s, L["f"], E["txt"], "lm", 255 * _eo(u / .3))
                continue
            if L["tipo"] == "cmd":
                q = _eo(u / .2)
                d.rounded_rectangle((x, yy, x + w * q, yy + hh), 10, fill=E["caja"] + (250,), outline=E["borde"] + (200,), width=2)
                n_c = int(len(L["texto"]) * min(1.0, u / .55)) + 1
                _texto(d, (x + PAD, yy + hh / 2), L["texto"][:n_c], L["f"], E["acento"], "lm")
                continue
            c = L["c"]
            # chevrón desde el chip anterior de la ruta
            if L["tipo"] == "ruta" and L["j"] > 0:
                prev = next(P for P in lay if P.get("fila") == L["fila"] and P.get("j") == L["j"] - 1)
                if prev["y"] == L["y"]:
                    cx, cy = M + L["x"] - GAP_R / 2, yy + hh / 2
                    q = _eo(u / .2)
                    d.line([(cx - 9, cy - 13 * q), (cx + 7, cy), (cx - 9, cy + 13 * q)], fill=E["acento"] + (255,), width=5)
                else:                                  # sigue en el renglón de abajo: gancho
                    gx = M + L["x"] - 34
                    d.line([(gx, yy - 16), (gx, yy + hh / 2), (gx + 22, yy + hh / 2)], fill=E["acento"] + (220,), width=4)
            if L.get("cont"):
                gx = M + L["x"] - 40
                d.line([(gx, yy - 22), (gx, yy + hh / 2), (gx + 26, yy + hh / 2)], fill=E["acento"] + (220,), width=4)
            # el chip crece desde su izquierda
            q = _eo(u / .22)
            fin = c["fin"]
            fill = E["activo"] if fin else E["chip"]
            if fin:
                _halo(im, (x, yy, x + w * q, yy + hh), E["halo"], 12, 12, (110 + 40 * math.sin(dt * 4)) * q)
                d = ImageDraw.Draw(im)
            d.rounded_rectangle((x, yy, x + max(hh * .6, w * q), yy + hh), 12, fill=fill + (250,),
                                outline=(E["acento"] if fin or L["primero"] or c.get("cat") else E["borde"]) + (255 if fin else 190,),
                                width=3 if fin else 2)
            if not fin and L["tipo"] == "ruta" and L["j"] > 0 and u < .75:
                fantasmas.append((L, u))
            at = 255 * _eo((u - .12) / .2)
            if at <= 0:
                continue
            f = _f(est, "serif" if L["primero"] and est == "original" else "txt", L["fs"])
            cx = x + PAD
            cy = yy + hh / 2
            s_box = L["fs"] * 1.05
            for e, t in c["items"]:
                if e:
                    ue = (u - .30) if fin else None
                    _casilla_aj(im, cx, cy - s_box / 2, s_box, e, ue, E, at)
                    d = ImageDraw.Draw(im)
                    cx += s_box + 12
                col = E["acento"] if (L["primero"] and not fin) else E["txt"]
                _texto(d, (cx, cy + 1), t, f, col, "lm", at)
                cx += _tl(t, f) + 26
                if e == "☐" and fin and u > .45:
                    _pildora(im, cx - 14, cy, "APAGADO", _f(est, "negra", int(L["fs"] * .8)), (190, 38, 34),
                             255 * _eo((u - .45) / .2))
                    d = ImageDraw.Draw(im)
                    cx += _tl("APAGADO", _f(est, "negra", int(L["fs"] * .8))) + 40
            if c["valor"]:
                tx = x + w - PAD - 8
                d.polygon([(tx - 12, cy - 6), (tx + 12, cy - 6), (tx, cy + 9)], fill=E["acento"] + (int(at),))
            if c["slider"]:
                sx0, sx1 = x + w - PAD - 160, x + w - PAD - 10
                q2 = _eo((u - .3) / .5)
                d.rounded_rectangle((sx0, cy - 5, sx1, cy + 5), 5, fill=(0, 0, 0, int(at * .7)))
                d.rounded_rectangle((sx0, cy - 5, sx0 + (sx1 - sx0) * max(.1, q2), cy + 5), 5, fill=E["acento"] + (int(at),))
                kx = sx0 + (sx1 - sx0) * max(.1, q2)
                d.ellipse((kx - 13, cy - 13, kx + 13, cy + 13), fill=E["txt"] + (int(at),), outline=E["acento"] + (int(at),), width=3)
        # listas que se despliegan bajo cada paso (filas sin texto: la interfaz, sin inventar opciones)
        for L, u in fantasmas:                        # en capa aparte: ImageDraw no mezcla el alfa (abriría un agujero)
            q = _eo(u / .14) * (1 - _eo((u - .35) / .4))
            if q <= .02:
                continue
            x, yy = M + L["x"], M + L["y"] + L["h"] + 4
            capa = Image.new("RGBA", (int(L["w"]) + 4, 3 * 26 + 18), (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            dc.rounded_rectangle((0, 0, L["w"], 3 * 26 + 14), 8, fill=E["caja"] + (240,), outline=E["borde"] + (210,), width=2)
            for r in range(3):
                dc.rounded_rectangle((14, 12 + r * 26, L["w"] * (.75 - .12 * r) , 26 + r * 26), 4, fill=E["sub"] + (110,))
            capa.putalpha(capa.getchannel("A").point(lambda v: int(v * q)))
            _comp(im, capa, x, yy)
        d = ImageDraw.Draw(im)
        # buscador
        if buscar:
            tb = (t_de(lay[-1], marcas) + .35) if lay else 1.0
            ub = dt - tb
            if ub > 0:
                ab = 255 * _eo(ub / .25)
                yb = M + y_busca
                fl = _f(est, "txt", 28)
                lab = "¿Otro nombre? Búscalo:"
                _texto(d, (M + X0, yb + 34), lab, fl, E["sub"], "lm", ab)
                bx = M + X0 + _tl(lab, fl) + 24
                fb = _f(est, "txt", 32)
                bw = max(360, _tl(buscar, fb) + 110)
                capa = Image.new("RGBA", (int(bw) + 4, 60), (0, 0, 0, 0))
                ImageDraw.Draw(capa).rounded_rectangle((0, 0, bw, 56), 28, fill=E["caja"] + (250,), outline=E["acento"] + (255,), width=3)
                capa.putalpha(capa.getchannel("A").point(lambda v: int(v * ab / 255)))
                _comp(im, capa, bx, yb + 6)
                d = ImageDraw.Draw(im)
                d.ellipse((bx + 20, yb + 20, bx + 42, yb + 42), outline=E["acento"] + (int(ab),), width=4)
                d.line([(bx + 39, yb + 39), (bx + 50, yb + 50)], fill=E["acento"] + (int(ab),), width=5)
                nb = int(len(buscar) * min(1.0, ub / .5))
                cur = "|" if (dt * 2.5) % 1 < .6 and nb < len(buscar) else ""
                _texto(d, (bx + 66, yb + 35), buscar[:nb] + cur, fb, E["txt"], "lm", ab)
        if nota:
            tn = (t_de(lay[-1], marcas) + .6) if lay else 1.0
            if dt > tn:
                _texto(d, (M + ancho / 2, M + y_nota + 22), nota, _encaja(est, "serif", nota, 30, ancho - 120), E["sub"], "mm",
                       255 * _eo((dt - tn) / .3))
        # cursor: va al último paso visto y se esconde al terminar
        chips = [(L, tk) for L, tk in visibles if L["tipo"] in ("ruta", "casillas")]
        if chips:
            L, tk = chips[-1]
            tgt = (M + L["x"] + min(L["w"] - 30, 60 + L["w"] * .35), M + L["y"] + L["h"] - 14)
            if len(chips) > 1:
                P, _ = chips[-2]
                org = (M + P["x"] + min(P["w"] - 30, 60 + P["w"] * .35), M + P["y"] + P["h"] - 14)
            else:
                org = (tgt[0] - 120, tgt[1] + 90)
            q = _eo((dt - tk + .05) / .22)
            ult = max(t for _, t in chips)
            vis = 1 - _eo((dt - ult - .9) / .3) if len(chips) == sum(1 for L2 in lay if L2["tipo"] in ("ruta", "casillas")) else 1
            _cursor(im, org[0] + (tgt[0] - org[0]) * q, org[1] + (tgt[1] - org[1]) * q, E, vis)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ 2. EDITOR DE MACROS
def macro(titulo, lineas, n=None, icono=None, extra=None, ranura=0, estilo=None, ancho=1680):
    """EDITOR DE MACROS. Marca 0: empieza a teclear (sin marca a 0,35 s; acaba ≤ 2,3 s); marca 1: el icono vuela a la barra de
    acción (ranura 0-11, tecla 1…=). lineas = texto EXACTO (una por renglón; «—» = separador entre dos macros); los renglones
    largos se parten en la caja (solo el primero lleva número). extra = «Rótulo: /texto…» (variante, debajo)."""
    est = _est(estilo, n)
    E = _EST[est]
    icono = icono or "inv_misc_questionmark"
    fm = _f(est, "mono", 38)
    cw = _tl("M", fm)
    BX0, BX1 = 50, ancho - 50
    GUT = 62
    maxc = int((BX1 - BX0 - GUT - 30) / cw)
    vis, off, bloques = [], 0, [[0, 0]]                 # renglones visuales: (n.º | None, texto, off, linea_completa, ini)
    num = 0
    for ln in lineas:
        if ln.strip() in ("—", "-", "–"):
            vis.append(("sep", "", off, "", 0))
            bloques.append([off, off])                 # otra macro: su contador empieza de cero
            num = 0
            continue
        num += 1
        for k, (ini, s) in enumerate(_envolver_mono(ln, maxc)):
            vis.append((num if k == 0 else None, s, off + ini, ln, ini))
        bloques[-1][1] = off + len(ln)
        off += len(ln) + 1
    C = off
    RH = 54
    y_nom = 108
    y_box = y_nom + 92
    h_box = sum(34 if v[0] == "sep" else RH for v in vis) + 30
    y_ext = y_box + h_box + 22
    ext_r = []
    if extra:
        lab, _, resto = extra.partition(":")
        fe = _f(est, "mono", 30)
        if resto.strip().startswith("/"):
            partes = [p.strip() for p in resto.split("·")]
            ext_r = [(lab.strip() + ":", partes)]
        else:
            ext_r = [(None, _partir(extra, _f(est, "txt", 30), ancho - 140))]
        n_ext = sum(len(p) for _, p in ext_r)
        h_ext = 40 * n_ext + 20
    else:
        h_ext = 0
    y_bar = y_ext + h_ext + 18
    T = 76
    h = y_bar + T + 50
    dur_t = min(1.95, max(.6, C * .026))

    def fn(dt, dur, marcas):
        im, M = _panel(est, ancho, h, _tit("MACRO", n))
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .3)
        t0 = _mk(marcas, 0, .35)
        tv = _mk(marcas, 1, t0 + dur_t + .25)
        nc = int(C * max(0.0, min(1.0, (dt - t0) / dur_t)))
        # fila del nombre: icono + nombre + contador
        ix, iy = M + BX0, M + y_nom
        _ranura(im, ix, iy, 78, icono, E, _pop(dt - .05, .35))
        d = ImageDraw.Draw(im)
        fnm = _encaja(est, "negra", titulo, 44, ancho - 520)
        _texto(d, (ix + 100, iy + 39), titulo, fnm, E["txt"], "lm", a0)
        # contador del bloque que se escribe (límite real de una macro: 255 caracteres)
        blq = next((b for b in reversed(bloques) if b[0] <= nc), bloques[0])
        usados = max(0, min(nc, blq[1]) - blq[0])
        fc = _f(est, "mono", 30)
        _texto(d, (M + BX1, iy + 39), f"{usados}/255", fc, E["sub"], "rm", a0)
        _texto(d, (M + BX1 - _tl(f"{usados}/255", fc) - 14, iy + 39), "caracteres", _f(est, "txt", 24), E["sub"], "rm", a0)
        # caja de texto
        bx0, by0, bx1, by1 = M + BX0, M + y_box, M + BX1, M + y_box + h_box
        d.rounded_rectangle((bx0, by0, bx1, by1), 10, fill=E["caja"] + (250,), outline=E["borde"] + (255,), width=3)
        d.line([(bx0 + GUT, by0 + 8), (bx0 + GUT, by1 - 8)], fill=E["borde"] + (90,), width=2)
        yy = by0 + 15
        cur = None
        fnum = _f(est, "mono", 26)
        for nr, s, o, ln, ini in vis:
            if nr == "sep":
                for xx in range(int(bx0 + GUT + 20), int(bx1 - 20), 22):
                    d.line([(xx, yy + 17), (xx + 11, yy + 17)], fill=E["sub"] + (150,), width=2)
                _texto(d, (bx1 - 30, yy + 17), " otra macro ", _f(est, "txt", 22), E["sub"], "rm")
                yy += 34
                continue
            if nr is not None and nc > o:
                _texto(d, (bx0 + GUT - 14, yy + RH / 2), str(nr), fnum, E["sub"], "rm")
            elif nr is None and nc > o:
                d.line([(bx0 + GUT - 30, yy + 8), (bx0 + GUT - 30, yy + RH / 2), (bx0 + GUT - 16, yy + RH / 2)],
                       fill=E["sub"] + (170,), width=2)
            if nc > o:
                k = min(len(s), nc - o)
                # colores calculados sobre la línea completa, para que [condición] partida conserve su color
                tx = bx0 + GUT + 18
                for i, seg, col in _grupos_color(ln, E):
                    a, b = max(i, ini), min(i + len(seg), ini + k)
                    if b > a:
                        _texto(d, (tx + (a - ini) * cw, yy + RH / 2), ln[a:b], fm, col, "lm")
                if o <= nc <= o + len(s):
                    cur = (tx + (nc - o) * cw, yy + RH / 2)
            yy += RH
        if cur is None and nc == 0:
            cur = (bx0 + GUT + 18, by0 + 15 + RH / 2)
        if cur and (dt * 2.2) % 1 < .6:
            d.rectangle((cur[0] + 1, cur[1] - 20, cur[0] + 4, cur[1] + 20), fill=E["acento"] + (255,))
        # variante (extra)
        if ext_r and dt > t0 + dur_t:
            ae = 255 * _eo((dt - t0 - dur_t) / .3)
            ye = M + y_ext
            fe = _f(est, "mono", 30)
            for lab, partes in ext_r:
                if lab:
                    fl = _f(est, "txt", 28)
                    _texto(d, (M + BX0 + 6, ye + 20), lab, fl, E["acento"], "lm", ae)
                    xe = M + BX0 + 6 + _tl(lab, fl) + 18
                    for p in partes:
                        p = p if _tl(p, fe) <= M + BX1 - xe else p
                        _mono(d, xe, ye + 20, p, E, fe, _tl("M", fe), alfa=ae)
                        ye += 40
                else:
                    for s in partes:
                        _texto(d, (M + BX0 + 6, ye + 20), s, _f(est, "txt", 30), E["sub"], "lm", ae)
                        ye += 40
        # barra de acción: 12 botones con su tecla; el icono vuela a `ranura`
        teclas = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "-", "="]
        bw = 12 * T + 11 * 8
        x0 = M + (ancho - bw) / 2
        yb = M + y_bar
        ub = dt - tv
        for i in range(12):
            lleno = i == ranura and ub > .55
            _ranura(im, x0 + i * (T + 8), yb, T, icono if lleno else None, E, tecla=teclas[i],
                    brillo=(max(0.0, 1 - (ub - .55) / .9) if lleno else 0.0))
        if 0 < ub <= .55:
            q = _eo(ub / .55)
            sx, sy = ix + 39, iy + 39
            ex, ey = x0 + ranura * (T + 8) + T / 2, yb + T / 2
            mx, my = (sx + ex) / 2 + 160, min(sy, ey) - 40
            px = (1 - q) ** 2 * sx + 2 * (1 - q) * q * mx + q ** 2 * ex
            py = (1 - q) ** 2 * sy + 2 * (1 - q) * q * my + q ** 2 * ey
            _halo(im, (px - 40, py - 40, px + 40, py + 40), E["halo"], 12, 12, 120)
            _pegar(im, _img(icono, int(T - 8)), px, py, 1.0 + .25 * math.sin(q * math.pi))
        if ub > .5:
            _onda(im, x0 + ranura * (T + 8) + T / 2, yb + T / 2, ub - .55, E["halo"], 20, 70, .5)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ 3. BARRAS DE ACCIÓN ANTES / DESPUÉS
def barras_accion(titulo, iconos, barras=("2", "3", "4", "5"), cuenta=(12, 48), rotulo="BOTONES A MANO", ruta=None,
                  nota=None, n=None, estilo=None, ancho=1680):
    """Marca 0: botones REVUELTOS sobre la barra 1 (antes) · 1: se marcan ☑ Barra 2… una a una y cada barra sube · 2: cada
    botón vuela a su ranura (repartidos entre las barras) y el contador corre cuenta[0] → cuenta[1]. ruta = texto de arriba
    («Opciones › Barras de acción»); nota = línea de abajo («Montura: Mayús + Espacio»)."""
    est = _est(estilo, n)
    E = _EST[est]
    nb = 1 + len(barras)
    T, G = 62, 6
    bw = 12 * T + 11 * G
    BX = 330
    y_ruta = 132
    y_top = 190
    h_bars = nb * (T + 16)
    h = y_top + h_bars + 30 + (56 if nota else 0) + 20
    rng = np.random.default_rng(11)
    dest = [(i % min(nb, 4), i // min(nb, 4)) for i in range(len(iconos))]   # (barra, ranura)
    rev = [(BX + 40 + rng.random() * (bw - 120), y_top + h_bars - T * 1.6 - rng.random() * T * 1.6, rng.uniform(-38, 38))
           for _ in iconos]

    def fn(dt, dur, marcas):
        im, M = _panel(est, ancho, h, _tit("AJUSTE", n))
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .3)
        _texto(d, (M + ancho / 2, M + 92), titulo, _encaja(est, "negra", titulo, 44, ancho - 140), E["txt"], "mm", a0)
        if ruta:
            fr = _f(est, "txt", 28)
            partes = [p.strip() for p in ruta.split("›")]
            x = M + 60
            for k, p in enumerate(partes):
                _texto(d, (x, M + y_ruta + 4), p, fr, E["acento"] if k == len(partes) - 1 else E["sub"], "lm", a0)
                x += _tl(p, fr) + 14
                if k < len(partes) - 1:
                    d.line([(x, M + y_ruta - 6), (x + 9, M + y_ruta + 4), (x, M + y_ruta + 14)], fill=E["sub"] + (int(a0),), width=3)
                    x += 26
        t1 = _mk(marcas, 1, .9)
        t2 = _mk(marcas, 2, t1 + .32 * len(barras) + .1)
        # casillas a la izquierda + barras que suben
        fb = _f(est, "txt", 30)
        for k in range(nb):
            yb = M + y_top + (nb - 1 - k) * (T + 16)
            tk = t1 + (k - 1) * .32 if k > 0 else -1
            u = dt - tk
            if k > 0:
                yc = yb + T / 2
                _casilla_aj(im, M + 60, yc - 20, 40, "☑", u - .05 if u > 0 else None, E, a0)
                d = ImageDraw.Draw(im)
                _texto(d, (M + 116, yc + 1), f"Barra {barras[k - 1]}", fb, E["txt"] if u > 0 else E["sub"], "lm", a0)
            else:
                _texto(d, (M + 60, yb + T / 2), "Principal", fb, E["sub"], "lm", a0)
            if k > 0 and u <= 0:
                continue
            q = _eo(u / .3) if k > 0 else 1.0
            for i in range(12):
                xx = M + BX + i * (T + G)
                _ranura(im, xx, yb + (1 - q) * 40, T, None, E)
        # botones: revueltos → a su ranura
        for i, ic in enumerate(iconos):
            bi, si = dest[i]
            ex = M + BX + si * (T + G) + T / 2
            ey = M + y_top + (nb - 1 - bi) * (T + 16) + T / 2
            rx, ry, ang = M + rev[i][0], M + rev[i][1], rev[i][2]
            u = dt - (t2 + i * .05)
            q = _eo(u / .45) if u > 0 else 0.0
            if dt < _mk(marcas, 0, .15):
                continue
            px, py = rx + (ex - rx) * q, ry + (ey - ry) * q - math.sin(q * math.pi) * 60
            a = ang * (1 - q)
            sp = _img(ic, T - 8)
            if abs(a) > .5:
                sp = sp.rotate(a, expand=True, resample=Image.BICUBIC)
            _pegar(im, sp, px, py, _pop(dt - _mk(marcas, 0, .15) - i * .015, .3))
            if q >= 1:
                ImageDraw.Draw(im).rounded_rectangle((ex - T / 2, ey - T / 2, ex + T / 2, ey + T / 2), 8, outline=E["borde"] + (255,), width=2)
            _onda(im, ex, ey, u - .45, E["halo"], 10, 44, .35)
        d = ImageDraw.Draw(im)
        if dt < t2 + .2:
            _texto(d, (M + BX + bw / 2, M + y_top + h_bars + 8), "ANTES: TODO REVUELTO", _f(est, "negra", 24), (235, 80, 70), "mm",
                   255 * _eo((dt - .2) / .3) * (1 - _eo((dt - t2) / .2)))
        # contador
        cx = M + BX + bw + (ancho - BX - bw) / 2
        q = _eo((dt - t1) / (t2 + .05 * len(iconos) + .4 - t1)) if dt > t1 else 0.0
        val = int(round(cuenta[0] + (cuenta[1] - cuenta[0]) * q))
        fin = q >= 1
        if fin:
            _halo(im, (cx - 110, M + y_top + 40, cx + 110, M + y_top + 190), E["halo"], 18, 30, 70 + 30 * math.sin(dt * 4))
            d = ImageDraw.Draw(im)
        fn_ = _f(est, "negra", int(120 * (1 + .1 * max(0.0, 1 - (dt - t2 - .05 * len(iconos) - .4) / .3)) if fin else 120))
        _texto(d, (cx, M + y_top + 120), str(val), fn_, E["acento"] if fin else E["txt"], "mm", a0)
        for r, s in enumerate(_partir(rotulo, _f(est, "negra", 28), ancho - BX - bw - 60)):
            _texto(d, (cx, M + y_top + 220 + r * 36), s, _f(est, "negra", 28), E["sub"], "mm", a0)
        if nota:
            tn = t2 + .05 * len(iconos) + .5
            if dt > tn:
                _texto(d, (M + ancho / 2, M + h - 52), nota, _encaja(est, "txt", nota, 32, ancho - 140), E["txt"], "mm",
                       255 * _eo((dt - tn) / .3))
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ 4. TECLADO CON BINDEOS
_TECLADO = [
    [("", 1), ("1", 1), ("2", 1), ("3", 1), ("4", 1), ("5", 1), ("6", 1)],
    [("Tab", 1.5), ("Q", 1), ("W", 1), ("E", 1), ("R", 1), ("T", 1)],
    [("Bloq", 1.75), ("A", 1), ("S", 1), ("D", 1), ("F", 1), ("G", 1)],
    [("Mayús", 2.25), ("Z", 1), ("X", 1), ("C", 1), ("V", 1), ("B", 1)],
    [("Ctrl", 1.5), ("", 1), ("Alt", 1.25), ("Espacio", 3.5)],
]


def _teclas_de(linea):
    """«1 2 3 4 Q E R F Z X C V × (sola · Mayús · Ctrl · Alt) = 48» → (teclas, mods, total)."""
    izq, _, der = linea.partition("×")
    teclas = izq.split()
    m = re.search(r"\(([^)]*)\)", der)
    mods = [x.strip() for x in m.group(1).split("·")] if m else []
    t = re.search(r"=\s*(\d+)", der)
    return teclas, mods, int(t.group(1)) if t else None


def teclado(titulo, teclas=("1", "2", "3", "4", "Q", "E", "R", "F", "Z", "X", "C", "V"), mods=("sola", "Mayús", "Ctrl", "Alt"),
            combos=(), total=None, etiquetas=None, nota=None, n=None, estilo=None, ancho=1680):
    """Marca 0: las teclas se encienden una a una («12 TECLAS») · 1: cada modificador (Mayús, Ctrl, Alt) se enciende y
    multiplica («× 4») · 2: « = total» · 3: combos [(rótulo, «Mayús + Espacio»)]: sus teclas laten en otro color. etiquetas = {tecla: ícono}
    (se pinta en la tecla). mods: «sola» = sin modificador (cuenta, pero no es tecla)."""
    est = _est(estilo, n)
    E = _EST[est]
    KU, KG = 92, 9
    total = total or len(teclas) * max(1, len(mods))
    pos = {}
    y = 0
    for fila in _TECLADO:
        x = 0
        for lab, w in fila:
            ww = w * KU + (w - 1) * KG
            if lab:
                pos[lab] = (x, y, ww)
            else:
                pos.setdefault(f"_{len(pos)}", (x, y, ww))
            x += ww + KG
        y += KU + KG
    KW = max(p[0] + p[2] for p in pos.values())
    KX, KY = 64, 140
    h = KY + y + 30 + (54 if nota else 0)
    RX = KX + KW + 70                                  # columna derecha (la cuenta)
    RW = ancho - RX - 50
    reales = [m for m in mods if m in pos]

    def fn(dt, dur, marcas):
        im, M = _panel(est, ancho, h, _tit("AJUSTE", n))
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .3)
        _texto(d, (M + ancho / 2, M + 92), titulo, _encaja(est, "negra", titulo, 44, ancho - 140), E["txt"], "mm", a0)
        t0 = _mk(marcas, 0, .3)
        pk = min(.08, 1.0 / max(1, len(teclas)))
        t1 = _mk(marcas, 1, t0 + pk * len(teclas) + .2)
        pm = .25
        t2 = _mk(marcas, 2, t1 + pm * len(mods) + .05)
        t3 = _mk(marcas, 3, t2 + .3)
        on = {}
        for i, k in enumerate(teclas):
            on[k] = ("tecla", t0 + i * pk)
        for j, m in enumerate(mods):
            if m in pos:
                on[m] = ("mod", t1 + j * pm)
        for r, (lab, combo) in enumerate(combos):
            for k in [c.strip() for c in combo.split("+")]:
                if k in pos and k not in on:
                    on[k] = ("combo", t3)
        fk = _f(est, "negra", 34)
        fk2 = _f(est, "txt", 24)
        for lab, (x, yy, ww) in pos.items():
            X, Y = M + KX + x, M + KY + yy
            est_k = on.get(lab)
            u = dt - est_k[1] if est_k else -1
            lit = u > 0
            baja = 4 if 0 < u < .14 else 0
            col = E["activo"] if lit else E["chip"]
            otro = (120, 200, 255) if est == "original" else (240, 140, 70)   # modificadores y combos: otro color
            if lit:
                hc = E["halo"] if est_k[0] == "tecla" else otro
                _halo(im, (X, Y, X + ww, Y + KU), hc, 10, 12, 120 + 40 * math.sin(dt * 4 + x * .01))
                d = ImageDraw.Draw(im)
            if est_k and est_k[0] != "tecla" and any(lab in [c.strip() for c in cb.split("+")] for _, cb in combos) and dt > t3:
                _halo(im, (X - 3, Y - 3, X + ww + 3, Y + KU + 3), otro, 6, 14, 230 * _eo((dt - t3) / .3), 5)
                d = ImageDraw.Draw(im)
            d.rounded_rectangle((X, Y + 6, X + ww, Y + KU), 12, fill=(0, 0, 0, 200))
            d.rounded_rectangle((X, Y + baja, X + ww, Y + KU - 6 + baja), 12, fill=col + (250,),
                                outline=(E["acento"] if lit else E["borde"]) + (255 if lit else 130,), width=3 if lit else 2)
            if lab.startswith("_"):
                continue
            ic = (etiquetas or {}).get(lab)
            if ic and lit:
                _pegar(im, _img(ic, 46), X + 30, Y + 30 + baja, _pop(u, .3))
                d = ImageDraw.Draw(im)
                _texto(d, (X + ww - 12, Y + KU - 20 + baja), lab, _f(est, "negra", 28), E["txt"], "rm")
            else:
                f = fk if len(lab) <= 2 else fk2
                _texto(d, (X + ww / 2, Y + (KU - 6) / 2 + baja), lab, f, E["txt"] if lit else E["sub"], "mm")
            if est_k and est_k[0] == "mod" and 0 < u < .5:   # al prender un modificador, todas las teclas laten
                for k in teclas:
                    if k in pos:
                        px, py, pw = pos[k]
                        _onda(im, M + KX + px + pw / 2, M + KY + py + KU / 2, u, E["halo"], 18, 50, .5)
                d = ImageDraw.Draw(im)
        # columna derecha: la cuenta
        cx = M + RX + RW / 2
        fbig = _f(est, "negra", 72)
        if dt > t0:
            nk = min(len(teclas), int((dt - t0) / pk) + 1)
            _texto(d, (cx, M + 190), f"{nk} TECLAS", fbig if est == "original" else _f(est, "negra", 64), E["txt"], "mm", a0)
        fm = _f(est, "negra", 30)
        chips = []
        for j, m in enumerate(mods):
            chips.append((m, t1 + j * pm))
        cw_ = (RW - 10 * (len(chips) - 1)) / max(1, len(chips))
        for j, (m, tm) in enumerate(chips):
            u = dt - tm
            x = M + RX + j * (cw_ + 10)
            lit = u > 0
            d.rounded_rectangle((x, M + 260, x + cw_, M + 326), 33, fill=(E["activo"] if lit else E["chip"]) + (250,),
                                outline=(E["acento"] if lit else E["borde"]) + (255 if lit else 120,), width=3 if lit else 2)
            _texto(d, (x + cw_ / 2, M + 293), m, _encaja(est, "negra", m, 30, cw_ - 20), E["txt"] if lit else E["sub"], "mm")
            if lit:
                _onda(im, x + cw_ / 2, M + 293, u, E["halo"], 20, 70, .4)
                d = ImageDraw.Draw(im)
        nm = sum(1 for _, tm in chips if dt > tm)
        if nm:
            _texto(d, (cx, M + 372), f"× {nm}", _f(est, "negra", 44), E["acento"], "mm")
        if dt > t2:
            u = dt - t2
            s = 1 + .15 * max(0.0, 1 - u / .35)
            _halo(im, (cx - 150, M + 410, cx + 150, M + 530), E["halo"], 18, 30, 80 + 30 * math.sin(dt * 4))
            d = ImageDraw.Draw(im)
            _texto(d, (cx, M + 470), f"= {total}", _f(est, "negra", int(96 * s)), E["acento"], "mm", 255 * _eo(u / .25))
        if combos and dt > t3:
            ac = 255 * _eo((dt - t3) / .3)
            for r, (lab, combo) in enumerate(combos):
                s = f"{lab}: {combo}"
                _texto(d, (cx, M + 572 + r * 44), s, _encaja(est, "txt", s, 32, RW), E["txt"], "mm", ac)
        if nota:
            _texto(d, (M + ancho / 2, M + h - 40), nota, _encaja(est, "txt", nota, 30, ancho - 140), E["sub"], "mm", a0)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ 5. TECLA MANTENIDA → RUEDA DE SEÑALES
def _glifo(d, cx, cy, r, nombre, color, a=255):
    s = nombre.lower()
    c = tuple(color) + (int(a),)
    if "camino" in s:                                  # flecha
        d.polygon([(cx - r * .7, cy - r * .22), (cx + r * .1, cy - r * .22), (cx + r * .1, cy - r * .55), (cx + r * .75, cy),
                   (cx + r * .1, cy + r * .55), (cx + r * .1, cy + r * .22), (cx - r * .7, cy + r * .22)], fill=c)
    elif "atac" in s:                                  # espadas cruzadas
        for sg in (-1, 1):
            d.line([(cx - sg * r * .65, cy - r * .65), (cx + sg * r * .5, cy + r * .5)], fill=c, width=max(4, int(r * .16)))
            d.line([(cx + sg * r * .28, cy + r * .62), (cx + sg * r * .62, cy + r * .28)], fill=c, width=max(4, int(r * .14)))
    elif "ayuda" in s:                                 # cruz
        w = r * .22
        d.rectangle((cx - w, cy - r * .65, cx + w, cy + r * .65), fill=c)
        d.rectangle((cx - r * .65, cy - w, cx + r * .65, cy + w), fill=c)
    elif "advert" in s:                                # triángulo con «!»
        d.polygon([(cx, cy - r * .75), (cx + r * .78, cy + r * .6), (cx - r * .78, cy + r * .6)], outline=c, width=max(4, int(r * .12)))
        d.rectangle((cx - r * .07, cy - r * .3, cx + r * .07, cy + r * .2), fill=c)
        d.ellipse((cx - r * .09, cy + r * .3, cx + r * .09, cy + r * .48), fill=c)
    else:
        d.ellipse((cx - r * .4, cy - r * .4, cx + r * .4, cy + r * .4), fill=c)


def rueda(titulo, opciones_, ruta=None, tecla="TECLA", nota=None, n=None, estilo=None, ancho=1500):
    """Marca 0: se MANTIENE la tecla (aro que se llena) · 1: la rueda se abre con sus opciones · 2: el puntero recorre cada
    opción (se ilumina) y se queda en la primera. ruta = «Atajos de teclado › Marcas» arriba."""
    est = _est(estilo, n)
    E = _EST[est]
    R = 200
    CY = 262 + R                                       # centro de la rueda (deja sitio al rótulo de arriba)
    h = CY + R + 104 + (50 if nota else 0)
    N = len(opciones_)

    def fn(dt, dur, marcas):
        im, M = _panel(est, ancho, h, _tit("AJUSTE", n))
        d = ImageDraw.Draw(im)
        a0 = 255 * _eo(dt / .3)
        _texto(d, (M + ancho / 2, M + 92), titulo, _encaja(est, "negra", titulo, 44, ancho - 140), E["txt"], "mm", a0)
        if ruta:
            fr = _f(est, "txt", 28)
            partes = [p.strip() for p in ruta.split("›")]
            wt = sum(_tl(p, fr) for p in partes) + 40 * (len(partes) - 1)
            x = M + ancho / 2 - wt / 2
            for k, p in enumerate(partes):
                _texto(d, (x, M + 142), p, fr, E["acento"] if k == len(partes) - 1 else E["sub"], "lm", a0)
                x += _tl(p, fr) + 12
                if k < len(partes) - 1:
                    d.line([(x, M + 132), (x + 9, M + 142), (x, M + 152)], fill=E["sub"] + (int(a0),), width=3)
                    x += 28
        t0 = _mk(marcas, 0, .3)
        t1 = _mk(marcas, 1, t0 + .7)
        t2 = _mk(marcas, 2, t1 + .45)
        # tecla mantenida (izquierda)
        kx, ky = M + 250, M + CY
        u0 = dt - t0
        pres = 5 if u0 > 0 else 0
        d.rounded_rectangle((kx - 90, ky - 60 + 8, kx + 90, ky + 60 + 8), 16, fill=(0, 0, 0, 200))
        d.rounded_rectangle((kx - 90, ky - 60 + pres, kx + 90, ky + 60 + pres - 6), 16,
                            fill=(E["activo"] if u0 > 0 else E["chip"]) + (250,), outline=E["acento"] + (255,), width=3)
        _texto(d, (kx, ky + pres - 3), tecla, _encaja(est, "negra", tecla, 34, 160), E["txt"], "mm", a0)
        if u0 > 0:
            q = min(1.0, u0 / max(.1, t1 - t0))
            d.arc((kx - 118, ky - 88, kx + 118, ky + 92), -90, -90 + 360 * q, fill=E["acento"] + (255,), width=7)
            _texto(d, (kx, ky + 128), "MANTÉN", _f(est, "negra", 30), E["acento"], "mm", 255 * _eo(u0 / .3))
        # rueda
        cx, cy = M + ancho / 2 + 180, M + CY
        u1 = dt - t1
        if u1 > 0:
            s = _pop(u1, .4)
            rr = R * s
            capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
            dc = ImageDraw.Draw(capa)
            dc.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=E["caja"] + (235,), outline=E["borde"] + (255,), width=4)
            dc.ellipse((cx - rr * .34, cy - rr * .34, cx + rr * .34, cy + rr * .34), fill=E["chip"] + (255,), outline=E["borde"] + (200,), width=3)
            sel = 0
            if dt > t2:
                paso = .28
                k = int((dt - t2) / paso)
                sel = k if k < N else 0
            for i, op in enumerate(opciones_):
                ang = -math.pi / 2 + 2 * math.pi * i / N
                ox, oy = cx + math.cos(ang) * rr * .68, cy + math.sin(ang) * rr * .68
                a_ = 2 * math.pi / N
                dc.line([(cx + math.cos(ang + a_ / 2) * rr * .36, cy + math.sin(ang + a_ / 2) * rr * .36),
                         (cx + math.cos(ang + a_ / 2) * rr * .98, cy + math.sin(ang + a_ / 2) * rr * .98)], fill=E["borde"] + (150,), width=2)
                if dt > t2 and i == sel:
                    st, en = math.degrees(ang - a_ / 2), math.degrees(ang + a_ / 2)
                    dc.pieslice((cx - rr * .97, cy - rr * .97, cx + rr * .97, cy + rr * .97), st, en, fill=E["activo"] + (230,))
                    dc.ellipse((cx - rr * .36, cy - rr * .36, cx + rr * .36, cy + rr * .36), fill=E["chip"] + (255,), outline=E["borde"] + (200,), width=3)
                _glifo(dc, ox, oy, rr * .2, op, E["acento"] if (dt > t2 and i == sel) else E["txt"])
            im.alpha_composite(capa)
            d = ImageDraw.Draw(im)
            if dt > t2:
                ang = -math.pi / 2 + 2 * math.pi * sel / N
                d.line([(cx, cy), (cx + math.cos(ang) * rr * .3, cy + math.sin(ang) * rr * .3)], fill=E["acento"] + (255,), width=8)
            # rótulos fuera de la rueda
            fo = _f(est, "negra", 32)
            for i, op in enumerate(opciones_):
                ang = -math.pi / 2 + 2 * math.pi * i / N
                lx, ly = cx + math.cos(ang) * (rr + 34), cy + math.sin(ang) * (rr + 34)
                anc = "mm"
                if abs(math.cos(ang)) > .3:
                    anc = "lm" if math.cos(ang) > 0 else "rm"
                elif math.sin(ang) < 0:
                    anc = "mb"
                else:
                    anc = "mt"
                act = dt > t2 and i == (int((dt - t2) / .28) if int((dt - t2) / .28) < N else 0)
                _texto(d, (lx, ly), op, fo, E["acento"] if act else E["txt"], anc, 255 * _eo(u1 / .3))
        if nota:
            _texto(d, (M + ancho / 2, M + h - 36), nota, _encaja(est, "txt", nota, 30, ancho - 140), E["sub"], "mm", a0)
        return _salida(im, dt)
    return fn


# ------------------------------------------------------------------ elección automática para la FICHA del «post»
def ficha(n, datos, estilo=None, icono=None, iconos=None, etiquetas=None, **kw):
    """FICHA del puesto n con los datos de _fichas.json: MACRO → macro (icono = ícono del hechizo/objeto); AJUSTE → opciones,
    salvo «teclas × (mods) = N» → teclado (el resto de líneas: ruta arriba, «X: A + B» = combos) y «Mantén pulsado: a · b» →
    rueda. Sin marcas: completa antes de ~3,3 s (pausa «post» de 6,5 s)."""
    tit, lin, tipo = datos["titulo"], list(datos["lineas"]), datos.get("tipo", "AJUSTE")
    if tipo == "MACRO":
        return macro(tit, lin, n=n, icono=icono, extra=datos.get("extra"), estilo=estilo, **kw)
    tl = next((l for l in lin if "×" in l and "=" in l and "(" in l), None)
    if tl:
        teclas, mods, total = _teclas_de(tl)
        combos = [tuple(x.strip() for x in l.split(":", 1)) for l in lin if ":" in l and "+" in l and "›" not in l]
        return teclado(tit, teclas, mods, combos, total, etiquetas, n=n, estilo=estilo, **kw)
    ml = next((l for l in lin if l.lower().startswith("mantén pulsado:")), None)
    if ml:
        ops = [x.strip() for x in ml.split(":", 1)[1].split("·")]
        ruta = next((l for l in lin if "›" in l), None)
        return rueda(tit, ops, ruta=ruta, tecla="TECLA", n=n, estilo=estilo, **kw)
    return opciones(tit, lin, n=n, buscar=(datos.get("buscar") or "").split("/")[0].strip() or None, estilo=estilo, **kw)


# ------------------------------------------------------------------ prueba
def _cuadro(fn, t, dur=6.5, marcas=()):
    a = fn(t, dur, list(marcas))
    im = Image.fromarray(a[..., [2, 1, 0, 3]])
    fondo = Image.new("RGB", (1920, 1080), (58, 82, 64))
    if im.width > 1920 or im.height > 1080:
        print("  ¡SE SALE DEL CUADRO!", im.size)
    fondo.paste(im, ((1920 - im.width) // 2, (1080 - im.height) // 2), im)
    return fondo


def _prueba():
    import json
    import sys
    raiz = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "videos", "wow_ajustes_macros")
    prev = os.path.join(raiz, "previews")
    os.makedirs(prev, exist_ok=True)
    pg = lambda s: os.path.join(raiz, "pegatinas", s + ".png")
    fichas = json.load(open(os.path.join(raiz, "_fichas.json"), encoding="utf-8"))
    ic = {"p29": pg("o_disparar"), "p27": pg("o_pocion_sanacion_superior"), "p23": pg("o_venda_seda"), "p21": pg("o_llamar_mascota"),
          "p19": pg("o_nova_escarcha"), "p17": pg("o_descarga_escarcha"), "p15": pg("o_abrumar"), "p13": pg("o_miedo"),
          "p11": pg("o_tortura_mental"), "p09": pg("o_bengala"), "p07": "inv_misc_questionmark", "p05": pg("o_sanacion_relampago"),
          "p03": "inv_misc_questionmark", "p01": pg("o_polimorfia")}
    botones = [pg(s) for s in ("o_descarga_escarcha", "o_nova_escarcha", "o_polimorfia", "o_contrahechizo", "o_bengala", "o_miedo",
                               "o_abrumar", "o_actitud_batalla", "o_pocion_sanacion", "o_venda_seda", "o_disparar", "o_punicion",
                               "o_sanacion_relampago", "o_tortura_mental", "o_rejuvenecimiento", "o_fuego_lunar")]
    sueltas = {
        "opciones": opciones("Vida y maná en números", fichas["p28"]["lineas"], n=28, estilo="original"),
        "opciones_madera": opciones("Placas que avisan", fichas["p20"]["lineas"], n=20, buscar="placas", estilo="madera"),
        "macro": macro("Pega y cura (sacerdote)", fichas["p05"]["lineas"], n=5, icono=ic["p05"], extra=fichas["p05"]["extra"],
                       estilo="original"),
        "macro_madera": macro("Busca al bicho por nombre", fichas["p07"]["lineas"], n=7, estilo="madera"),
        "barras": barras_accion("48 botones sin estirar la mano", botones, ruta="Opciones › Barras de acción",
                                nota="Montura: Mayús + Espacio", n=24, estilo="original"),
        "teclado": ficha(24, fichas["p24"], estilo="madera",
                         etiquetas={"1": pg("o_descarga_escarcha"), "2": pg("o_nova_escarcha"), "3": pg("o_polimorfia"),
                                    "4": pg("o_contrahechizo"), "Q": pg("o_bengala"), "E": pg("o_miedo")}),
        "rueda": ficha(25, fichas["p25"], estilo="original"),
    }
    sel = sys.argv[1:]
    minis = []
    for nom, fn in sueltas.items():
        if sel and nom not in sel and sel != ["todo"]:
            continue
        a3, a6 = np.asarray(_cuadro(fn, 3.3), np.int16), _cuadro(fn, 6.0)
        dif = np.abs(a3 - np.asarray(a6, np.int16)).mean()
        r = os.path.join(prev, f"mg_macros_{nom}.jpg")
        a6.resize((640, 360), Image.LANCZOS).save(r, quality=88)
        a6.save(os.path.join(prev, f"_mg_macros_{nom}_1080.jpg"), quality=90)
        _cuadro(fn, 1.1).resize((640, 360), Image.LANCZOS).save(os.path.join(prev, f"mg_macros_{nom}_medio.jpg"), quality=85)
        print(f"{nom:18s} 3,3 s vs 6 s: dif media {dif:.2f}  → {r}")
        minis.append((nom, a6.resize((640, 360), Image.LANCZOS)))
    if sel and sel != ["todo"]:
        return
    # hoja con las 30 fichas en su cuadro final
    if True:
        for k in sorted(fichas, key=lambda s: s):
            if not k.startswith("p"):
                continue
            n = int(k[1:])
            fn = ficha(n, fichas[k], icono=ic.get(k))
            minis.append((k, _cuadro(fn, 6.0).resize((640, 360), Image.LANCZOS)))
    cols = 4
    filas = (len(minis) + cols - 1) // cols
    hoja = Image.new("RGB", (cols * 640, filas * 384), (24, 24, 24))
    dh = ImageDraw.Draw(hoja)
    for i, (nom, m) in enumerate(minis):
        x, y = (i % cols) * 640, (i // cols) * 384
        hoja.paste(m, (x, y + 24))
        dh.text((x + 8, y + 4), nom, fill=(255, 255, 255), font=_f("original", "txt", 16))
    r = os.path.join(prev, "mg_macros_hoja.jpg")
    hoja.save(r, quality=85)
    print("hoja:", r, hoja.size)
    for t in range(0, len(minis), 6):                  # tandas de 6 (2 × 3) para mirarlas
        tanda = minis[t:t + 6]
        th = Image.new("RGB", (1280, 3 * 384), (24, 24, 24))
        dt_ = ImageDraw.Draw(th)
        for i, (nom, m) in enumerate(tanda):
            x, y = (i % 2) * 640, (i // 2) * 384
            th.paste(m, (x, y + 24))
            dt_.text((x + 8, y + 4), nom, fill=(255, 255, 255), font=_f("original", "txt", 16))
        th.save(os.path.join(prev, f"_mg_macros_tanda{t // 6}.jpg"), quality=85)


if __name__ == "__main__":
    _prueba()
