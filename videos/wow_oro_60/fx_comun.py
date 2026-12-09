# -*- coding: utf-8 -*-
"""Oro al 60 v2 (9-dic-2026): helpers COMUNES de efectos.py, efectos_a.py (0-832,5 s) y efectos_b.py (832,5-1606,25 s).
Cada parte se escribe en su propia sesión y la importa efectos.py. Plan completo: PLAN_EFECTOS_V2.md.
Las marcas de mg()/mapa()/atlm() van en SEGUNDOS ABSOLUTOS (número, frase de la voz o (frase, desfase))."""
import functools
import json as _json
import os
import mg_tes as T  # noqa: F401
import mg_wow as M
import mg_wow_estilos as E

D = _D = os.path.dirname(os.path.abspath(__file__))
_PEG, _PAN, _CAR = (os.path.join(_D, c) for c in ("pegatinas", "pantallas", "caras"))
TEMA_PEG = "wow"
V, RJ = "verde", "#ff3b3b"
ORO_M = (238, 196, 66)
OG = r"medios\_overgear" + "\\"
OGF = OG + "forever\\"
CREATIVO = OG + "CRONICAS10_forever.mp4"

# comentarios del guion v2 (id → nombre), cotejados con su texto real; NINGUNO se usa dos veces (§R46)
QUIEN = {"UgzGZ_PPoIbMST_YG7d4AaABAg": "Julián Rivera", "UgxxdiAoAV55OX6y3AR4AaABAg": "Pasku",
         "Ugx1ugf0vABm0tGEwIh4AaABAg": "Serolf", "UgyKakOPG_67Bav8Mep4AaABAg": "Obatalá",
         "UgzXzWw_upWC6DggDkF4AaABAg": "Artemisa", "Ugx6_5FJdQtbK7XuqC54AaABAg": "Max",
         "UgwH1KJ47xKoYfNUsZd4AaABAg": "Joel", "UgyKAtV0IIpv3ABrYnB4AaABAg": "Zé",
         "Ugza2HN8AS34_9Foy_t4AaABAg": "Frander", "Ugxv5jERITGKwPYTWVl4AaABAg": "Krein",
         "Ugy5C7_BC1Fg-UXhpi14AaABAg": "Valentine", "Ugzn_XcDfdHVj2xegC14AaABAg": "Orlis",
         "UgyuivCUoUL9RjwKpi14AaABAg": "Delnardo"}


def F(slug): return os.path.join(_PEG, slug + ".png")


def Fc(slug):
    c = os.path.join(_CAR, str(slug) + ".png")
    return c if os.path.exists(c) else slug


_MARCO_ICO = ("polaroid", "carta", "estampilla", "naipe", "museo", "clasico")
_MARCO_FOTO = ("polaroid", "museo", "carta", "rasgado", "naipe", "estampilla", "cristal", "clasico", "pergamino")
_rot_marco = dict(ico=0, foto=0, cara=0)
_EST_CARA = ("flota", "inclina", "brillo", "pulso")


def pv(en, slug, titulo, dur=4.0, x=.17, y=.62, tam=400, **anim):
    """Pegatina variada (peg_anim.variado). slug = pegatinas/<slug>.png, caras/<slug>.png o una ruta existente
    (íconos: ico(nombre); PNJ: npcR(modelo)). El marco rota solo; entrada=/estancia=/salida=/marco= lo fijan."""
    import peg_anim as PA
    base = os.path.splitext(os.path.basename(str(slug)))[0]
    if "marco" not in anim:
        k = "ico" if base.startswith(("o_", "ico_", "vuelo_")) else "foto"
        lista = _MARCO_ICO if k == "ico" else _MARCO_FOTO
        anim["marco"] = lista[_rot_marco[k] % len(lista)]
        _rot_marco[k] += 1
    if base.startswith(("o_", "ico_", "vuelo_")):
        tam = min(tam, 340)
    if os.path.exists(str(slug)):
        ruta = slug
    else:
        c = Fc(slug)
        ruta = c if c != slug else F(slug)
    if os.path.dirname(os.path.abspath(ruta)) == os.path.abspath(_CAR) and "estancia" not in anim:
        anim["estancia"] = _EST_CARA[_rot_marco["cara"] % len(_EST_CARA)]
        _rot_marco["cara"] += 1
    return dict(tipo="mg", fn=PA.variado(ruta, titulo, tam, tema=TEMA_PEG, **anim), en=en, dur=dur, x=x, y=y, sale=.06,
                nombre=f"pegatina {base} {titulo}", ver=1.0)


def pt(en, slug, titulo, dur=3.2, y=.24, x=.87, tam=280): return pv(en, slug, titulo, dur=dur, x=x, y=y, tam=tam)


def filav(en, items, y=.62, tam=280, dur=4.2, xs=(.12, .28, .44, .60, .76)):
    """items = [(slug, título, en|None)]: fila de pegatinas que entran una a una."""
    return [pv(it[2] or en, it[0], it[1], dur=dur, x=xs[i], y=y, tam=tam) for i, it in enumerate(items)]


def com(en, id_, dur=5.4, x=.30, y=.30, tam=760):
    """Tarjeta del comentario pegatinas/com_<id>.png (ya cotejada). Nunca junto al Overgear."""
    return dict(tipo="mg", fn=T.pegatina(F("com_" + id_), "", tam), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre=f"pegatina com_{id_} {QUIEN.get(id_, '')}".strip(), ver=1.0)


def pant(slug, de, a, zoom=(1.0, 1.10), pan=(0, 0, 0, 0), oscuro=0.0, ruta=None, nombre=None):
    r = ruta or os.path.join(_PAN, slug + ".jpg")
    return dict(tipo="pantalla", fn=M.pantalla(r, zoom, pan, oscuro=oscuro), de=de, a=a, entra=.5, sale=.5,
                nombre="pantalla " + (nombre or slug), ver=2.0)


def mapa(nom, puntos, de, a, marcas, titulo, sub=None, estilo=None, zmax=1.5):
    """mapas/<nom>.jpg; puntos = [(x%, y%, rot, sub, foto|"ico:<n>"|None)], una marca por punto."""
    return E.mapa_e(nom, [E.P(x, y, r, sb, Fc(f) if f and not str(f).startswith("ico:") else f) for x, y, r, sb, f in puntos],
                    de, a, marcas, titulo, sub, estilo=estilo, zmax=zmax)


def rotA(en, titulo, sub="", dur=3.0, x=.5, y=.84):
    """Placa de piedra del Kit Atlas con título (y subtítulo)."""
    import cv2 as _cv2
    import numpy as _np
    import mg_atlas as _MA
    from PIL import ImageDraw as _ID
    f1, f2 = _MA.fuente("cinzel", 40, "Black"), _MA.fuente("friz", 27)
    titulo = titulo.upper()
    tw = int(max(_MA.texto_ancho(f1, titulo), _MA.texto_ancho(f2, sub) if sub else 0) + 64)
    th = 100 if sub else 66
    pl = _MA.placa(tw, th, op=232)
    d = _ID.Draw(pl)
    d.text(((tw - _MA.texto_ancho(f1, titulo)) / 2, 10), titulo, font=f1, fill=(252, 240, 214, 255))
    if sub:
        d.text(((tw - _MA.texto_ancho(f2, sub)) / 2, 60), sub, font=f2, fill=(222, 204, 170, 255))
    sm = _MA.sombra(pl, 7, .55)[0]
    arr = _cv2.cvtColor(_np.array(sm), _cv2.COLOR_RGBA2BGRA)
    return dict(tipo="mg", fn=lambda dt, du, m: arr, en=en, dur=dur, x=x, y=y, sale=.3, nombre="rótulo atlas " + titulo, ver=1.0)


def rot(en, texto, sello=None, dur=4.0): return E.rotulo_e(en, texto, sello=sello, dur=dur, izq=150, y=.85)


def mg(fn, de, a, marcas, nombre, y=.50, x=.5):
    """MG de mg_wow: mg(M.X(...), de, a, [marcas ABSOLUTAS], "nombre")."""
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


def atl(en, dur, pieza, nombre, **kw):
    """Una pieza de nucleo/mg_atlas.py a pantalla completa: pieza(im, t_rel, dur=dur, **kw). Tiempos de kw RELATIVOS."""
    import cv2 as _cv2
    import numpy as _np
    from PIL import Image as _Im

    def fn(dt, du, m):
        im = _Im.new("RGBA", (1920, 1080), (0, 0, 0, 0))
        pieza(im, dt, dur=du, **kw)
        return _cv2.cvtColor(_np.array(im), _cv2.COLOR_RGBA2BGRA)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=.5, y=.5, sale=.01, nombre="atlas " + nombre, ver=1.0)


def atlm(en, dur, dib, nombre, marcas=()):
    """Composición libre con piezas Atlas: dib(im, dt, du, m) con m = marcas RELATIVAS (las pasas ABSOLUTAS)."""
    import cv2 as _cv2
    import numpy as _np
    from PIL import Image as _Im

    def fn(dt, du, m):
        im = _Im.new("RGBA", (1920, 1080), (0, 0, 0, 0))
        dib(im, dt, du, m)
        return _cv2.cvtColor(_np.array(im), _cv2.COLOR_RGBA2BGRA)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, marcas=list(marcas), x=.5, y=.5, sale=.01, nombre="atlas " + nombre, ver=1.0)


def ico(nombre):
    """Ruta del ícono nucleo/datos/iconos_wow/<nombre>.jpg (M.icono truena si no existe: así se valida)."""
    M.icono(nombre, 64)
    return os.path.join(os.path.dirname(os.path.abspath(M.__file__)), "datos", "iconos_wow", nombre.lower() + ".jpg")


@functools.lru_cache(maxsize=None)
def pil(nombre):
    """Ícono como PIL RGBA (tooltip, carta, vuela, medallon, mision, cartel_busca, tablero lo piden en PIL)."""
    from PIL import Image
    return Image.open(ico(nombre)).convert("RGBA")


def npcR(model):
    """Ruta del retrato de PNJ nucleo/datos/wow_png/npc_<id de MODELO>.png."""
    r = os.path.normpath(os.path.join(_D, "..", "..", "nucleo", "datos", "wow_png", f"npc_{model}.png"))
    if not os.path.exists(r):
        raise SystemExit(f"fx_comun: no existe el retrato {r}")
    return r


@functools.lru_cache(maxsize=None)
def npc(model):
    from PIL import Image
    return Image.open(npcR(model)).convert("RGBA")


# ------------------------------------------------------------------ tomas Atlas renderizadas
try:
    _TOMAS = _json.load(open(os.path.join(_D, "atlas", "tomas", "_lista.json"), encoding="utf-8"))
except (OSError, ValueError):
    _TOMAS = {}
# 9-dic: una toma cosida de dos renders 3D sale en UN mp4 pero _lista.json trae «at_x» y «at_x_b»: se unen en «at_x»
for _k in [k for k in _TOMAS if k.endswith("_b") and k[:-2] in _TOMAS]:
    if not os.path.exists(os.path.join(_D, "atlas", "render", _k + ".mp4")):
        _TOMAS[_k[:-2]] = [_TOMAS[_k[:-2]][0], _TOMAS.pop(_k)[1]]
ORD = _ORD = sorted(((n, t) for n, t in _TOMAS.items() if os.path.exists(os.path.join(_D, "atlas", "render", n + ".mp4"))),
                    key=lambda kv: kv[1][0])
HAY = {n for n, _ in _ORD}          # tomas que YA existen: en su hueco manda la toma (y sus ventanas), no el respaldo
_B0 = [b["t0"] for b in _json.load(open(os.path.join(_D, "beats.json"), encoding="utf-8"))]


def si_no(toma, lista):
    """Respaldo condicional: los FX de `lista` solo si la toma Atlas `toma` (p. ej. "at_p14") todavía no existe."""
    return [] if toma in HAY else list(lista)


def _fin(i):
    n, (t0, t1) = _ORD[i]
    if i + 1 < len(_ORD) and _ORD[i + 1][1][0] < t1 + .05:
        return t1
    cerca = [b for b in _B0 if abs(b - t1) < .45]
    return round(min(cerca, key=lambda b: abs(b - t1)) + .36, 3) if cerca else t1


def _fundido(i):
    n, (t0, t1) = _ORD[i]
    entra = sale = .4
    if i and _ORD[i - 1][1][1] > t0 + .05:
        entra = round(min(.5, _ORD[i - 1][1][1] - t0), 2)
    elif i and _ORD[i - 1][1][1] > t0 - .05:
        entra = 0
    if i + 1 < len(_ORD) and _ORD[i + 1][1][0] < t1 + .05:
        sale = 0
    elif _fin(i) != t1:
        sale = 0
    return entra, sale


_FV = .3


def clipW(a, b, esc, desde, nota):
    """Clip real medios/<esc>.mp4 a pantalla completa de a a b (desde + (b-a) ≤ largo del clip)."""
    return dict(tipo="video", ruta=os.path.join(_D, "medios", esc + ".mp4"), de=a, a=b, desde=desde, entra=_FV, sale=_FV,
                nombre=f"clip {nota}")


def ventC(a, b, esc, desde, nota, leyenda, x=.5, y=.47, ancho=.39, desenfoque=.35):
    """Clip real en VENTANA con marco y leyenda (≤ 40 % del cuadro) sobre lo que haya debajo."""
    d = clipW(a, b, esc, desde, nota)
    d.update(marco=True, ancho=ancho, x=x, y=y, desenfoque=desenfoque, leyenda=leyenda, nombre="ventana " + d["nombre"])
    return d


LADO = {"der": (.72, .5), "izq": (.28, .5), "izq-abajo": (.28, .66), "der-arriba": (.72, .32),
        "der-abajo": (.72, .66), "izq-arriba": (.28, .32)}
