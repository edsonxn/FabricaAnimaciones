# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Los 20 VILLANOS de los Zombies de Call of Duty» (SECUENCIA YT, Expediente 141, 3-dic-2026).
Plantilla: videos/cod_zombies_eliminado/efectos.py (kit nucleo/mg_cod.py + peg_estilos/peg_anim/presenta, tema «cod»).
Cada puesto: puesto → cara del villano (se ve la CARA, R44) → juego/mapa → el dato que nadie sabe → su FINAL (acta/caso/MG nuevo).
Citas (post): lo que se OYE es sfx/s_*.mp3 (`_citas_cortar.py`, −18 LUFS, Whisper) en PISTAS voz=True; arriba, `cita()` con
quién habla y la frase en español. Tomas del KIT ATLAS 3D (atlas/tomas.py) en p13, p09, p03b y p01b: entran como FX tipo="video".
    python fab.py cod_villanos_zombies fx --seco   tiempos      FAB_FX_FINAL=1 python fab.py cod_villanos_zombies fx hoja
"""
import os

import mg_cod as C
import mg_wow as W
import peg_estilos as PE

TEMA = "cod"
FUNDIDO = {}

_FX, _FY = .75, .30            # fichas: arriba a la derecha
_AQUI = os.path.dirname(os.path.abspath(__file__))
_PEG = os.path.join(_AQUI, "pegatinas")
_MAP = os.path.join(_AQUI, "mapas")
TEMA_MAPA = "cod"


def P(slug):
    for e in (".png", ".jpg", ".webp"):
        r = os.path.join(_PEG, slug + e)
        if os.path.exists(r):
            return r
    return os.path.join(_PEG, slug + ".png")


def ficha(en, titulo, texto, tipo=None, dur=4.0, x=.27, y=.28, ancho=640):
    return dict(tipo="mg", fn=C.ficha(titulo, texto, tipo, ancho=ancho), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="ficha " + titulo, ver=1.2)


def peg(en, slug, titulo, dur=3.4, x=.17, y=.64, tam=380, giro=-5.0):
    return dict(tipo="mg", fn=C.pegatina(P(slug), titulo, tam, giro=giro), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina " + slug, ver=1.0)


def pv(en, slug, titulo, dur=3.6, x=.17, y=.62, tam=400, **anim):
    """Pegatina con marco + entrada + estancia + salida que rotan (catálogo 5-nov-2026)."""
    import peg_anim as PA
    return dict(tipo="mg", fn=PA.variado(P(slug), titulo, tam, tema=TEMA, **anim), en=en, dur=dur, x=x, y=y, sale=.06,
                nombre="pegatina " + slug, ver=1.0)


def pil(fotos, de, a, marcas, nombre, x=.50, y=.58, tam=300, marco="polaroid"):
    import peg_anim as PA
    return dict(tipo="mg", fn=PA.pila([(P(s), e) for s, e in fotos], tam, TEMA, marco), de=de, a=a, marcas=list(marcas),
                x=x, y=y, sale=.06, nombre="pegatina pila " + nombre, ver=2.0)


def sil(en, slug, nombre=None, sub=None, dur=4.2, lado="izq", alto=880, encuadre=(0, .62)):
    fn = PE.silueta(P(slug), nombre, sub, alto=alto, encuadre=encuadre, lado=lado, tema=TEMA)
    x, y = PE.pos_silueta(fn, lado)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.35, nombre="pegatina " + slug, ver=1.4)


def rel(en, slug, nombre=None, sub=None, dur=3.8, x=.77, y=.52, tam=440):
    return dict(tipo="mg", fn=PE.reliquia(P(slug), nombre, sub, tam, tema=TEMA), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="pegatina " + slug, ver=1.2)


def ban(en, slug, nombre=None, sub=None, foco=(.5, .3, 2.0), dur=4.0, y=.5, lado="der"):
    return dict(tipo="mg", fn=PE.banda(P(slug), nombre, sub, foco, lado=lado, tema=TEMA), en=en, dur=dur, x=.5, y=y, sale=.35,
                nombre="pegatina " + slug, ver=1.2)


def cam(en, slug, nombre=None, dur=3.2, x=.16, y=.66, tam=300, foco=(.5, .3, 1.6)):
    return dict(tipo="mg", fn=PE.camafeo(P(slug), nombre, tam, foco, tema=TEMA), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina " + slug, ver=1.0)


def leg(slug, titulo, lineas, de, a, marcas=(), sello=None, x=.78, y=.52, ancho=460, giro=3.5):
    return dict(tipo="mg", fn=PE.legajo(P(slug), titulo, lineas, sello=sello, ancho=ancho, giro=giro, tema=TEMA), de=de, a=a,
                marcas=list(marcas), x=x, y=y, sale=.35, nombre="pegatina " + slug, ver=1.2)


def aba(fotos, de, a, marcas, nombre, x=.30, y=.64, tam=280):
    return dict(tipo="mg", fn=PE.abanico([(P(s), e) for s, e in fotos], tam, tema=TEMA), de=de, a=a, marcas=list(marcas), x=x, y=y,
                sale=.35, nombre="pegatina " + nombre, ver=2.0)


def pant(slug, de, a, zoom=(1.0, 1.10), pan=(0, 0, 0, 0), oscuro=0.0):
    return dict(tipo="pantalla", fn=W.pantalla(P(slug), zoom, pan, oscuro=oscuro), de=de, a=a, entra=.4, sale=.4,
                nombre="pantalla " + slug, ver=2.0)


def puesto(en, n, titulo, sub, dur=4.2):
    return dict(tipo="mg", fn=C.puesto(n, titulo, sub, total=20), en=en, dur=dur, x=.5, y=.80, sale=.4, nombre=f"puesto {n}", ver=1.4)


def mg(fn, de, a, marcas, nombre, x=.5, y=.52):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


def mg_en(fn, en, dur, nombre, x=.5, y=.5):
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


def caso(en, estado, titulo, sub=None, dur=3.2, x=.72, y=.26):
    """Veredicto del expediente (MG propio de este guion): al cerrar cada puesto."""
    return mg_en(C.caso(estado, titulo, sub), en, dur, "caso " + titulo, x=x, y=y)


def zoom(de, a, cuanto=1.15, cx=0.0, cy=0.0):
    return dict(tipo="zoom", de=de, a=a, cuanto=cuanto, entra=.6, sale=.4, cx=cx, cy=cy)


def vid(n, de, a, desde=0.0, recorte=0.0):
    """Corte rápido con OTRO clip ya bajado (medios/scene-NNN.mp4) a cuadro entero (va PRIMERO en FX)."""
    return dict(tipo="video", ruta=os.path.join(_AQUI, "medios", f"scene-{n:03d}.mp4"), de=de, a=a, desde=desde,
                recorte=recorte, entra=.12, sale=.12, nombre=f"corte clip {n:03d}")


def rev2(letra, arch, de, a, nombre, recorte=0.0, desde=0.0):
    """3-dic (2.ª revisión): clip real a cuadro entero que trajo un buscador (_inv/rev2/<letra>/), mirado en su hoja."""
    return dict(tipo="video", ruta=os.path.join(_AQUI, "_inv", "rev2", letra, arch), de=de, a=a, desde=desde, recorte=recorte,
                entra=.12, sale=.15, nombre=nombre)


def mapa(slug, puntos, de, a, marcas, titulo=None, sub=None, ventana=False, x=.70, y=.42, **kw):
    import mg_mapa as MP
    ruta = next((os.path.join(_MAP, slug + e) for e in (".jpg", ".png") if os.path.exists(os.path.join(_MAP, slug + e))),
                os.path.join(_MAP, slug + ".jpg"))
    fn = MP.mapa(ruta, puntos, TEMA_MAPA, titulo=titulo, sub=sub, modo="ventana" if ventana else "pantalla", **kw)
    if ventana:
        return dict(tipo="mg", fn=fn, de=de, a=a, marcas=marcas, x=x, y=y, sale=.35, nombre="mapa " + slug, ver=3.0)
    fx = dict(tipo="pantalla", fn=fn, de=de, a=a, marcas=marcas, entra=.5, sale=.5, nombre="mapa " + slug, ver=4.0)
    if kw.get("entrada"):
        fx["entra"] = fx["sale"] = .05
    return fx


def _pres(fn, de, a, marcas, nombre):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=.5, y=.5, sale=.06, nombre=nombre, ver=4.0)


def _f(fotos):
    return [(P(s), n) for s, n in fotos]


def carr(fotos, de, a, marcas, titulo=None, marco="carta"):
    import presenta as PR
    return _pres(PR.carrusel(_f(fotos), tema=TEMA, marco=marco, titulo=titulo), de, a, marcas, "carrusel")


def tabl(fotos, hilos, de, a, marcas, titulo=None):
    import presenta as PR
    return _pres(PR.tablero(_f(fotos), hilos, titulo, TEMA), de, a, marcas, "tablero")


def vs(a_, b_, de, a, marcas, ganador=None, titulo=None):
    import presenta as PR
    return _pres(PR.versus(_f([a_])[0], _f([b_])[0], ganador, TEMA, titulo), de, a, marcas, "versus")


def muro(fotos, de, a, marcas, destaca=None, titulo=None):
    import presenta as PR
    return _pres(PR.muro(_f(fotos), tema=TEMA, destaca=destaca, titulo=titulo), de, a, marcas, "muro")






# ------------------------------------------------------------------ MG propios de este guion (29-nov-2026)
def com(en, cid, dur=6.4, x=.36, y=.30, giro=-2):
    """Comentario real del canal (pegatinas/com_<id>.png, ≤ 10 días, ninguno repetido)."""
    return peg(en, "com_" + cid, "", dur=dur, x=x, y=y, tam=760, giro=giro)


def acta(nombre, slug, filas, estado, de, a, marcas, sub=None, x=.66, y=.46, w=1040):
    """INFORME FORENSE (kit `C.acta`, vuelve CON CAMBIOS respecto a cod_villanos del 17-nov: aquí cierra los puestos cuyo
    final es un cuerpo —o la falta de uno—). marcas = una por fila + la del sello."""
    return dict(tipo="mg", fn=C.acta(nombre, P(slug), filas, estado=estado, sub=sub, w=w), de=de, a=a, marcas=list(marcas),
                x=x, y=y, sale=.35, nombre="MG acta " + nombre, ver=2.4)


def cita(quien, traduccion, en, dur, origen="ARCHIVO DE VOZ / EXPEDIENTE 141"):
    """Mientras suena la cita (sfx/s_*.mp3 en PISTAS voz=True): quién habla y la frase en español, arriba, sin tapar el clip."""
    return mg_en(C.radio(quien, traduccion, origen=origen), en, dur, "cita " + quien, x=.5, y=.18)


_D, _I = dict(x=.80, y=.62), dict(x=.18, y=.64)
_I2, _D2 = dict(x=.18, y=.64), dict(x=.80, y=.62)

CAMARA = {}   # los clips se recortan con guion.SECUENCIA["recorte_por"] (CAMARA solo mueve FOTOS)
_G = "INTEL / EXPEDIENTE 141"

# ---- R48: datos de las animaciones nuevas (nucleo/mg_cod.py, sección 3-dic-2026) ----
BOB = dict(atrapados=[("Sally", P("iw_sally")), ("Poindexter", P("iw_poindexter")), ("A.J.", P("iw_aj")), ("Andre", P("iw_andre"))],
           quien=("Willard Wyler", P("wyler")), dueno=("Mefistófeles", P("mephisto")))
_MB = ["cuatro actores", "vendido el alma", "película se lo traga", "vencido Mefistófeles", "vuelve a su cine", "nunca salieron",
       "siguen dentro de un frasco", "sobrevivió a su película", "Sus actores", ("Sus actores|fin", 0)]
_SEN = dict(titulo="SENSOR DE LATIDOS · PORTAL", sujetos=[("Peck", P("peck")), ("Strauss", P("strauss"))])
_ENTRA = [("aparece", "Peck"), ("aparece", "Strauss"), ("entra", "Peck", "Strauss"), ("sale", "Strauss", "REGRESÓ"),
          ("queda", "Peck", "SIN RETORNO…")]
_Z = "villano más odiado de los Zombies#2|fin"

# ---------------------------------------------------------------- TOMAS 3D (Kit Atlas: atlas/tomas.py → atlas/render/<n>.mp4)
import json as _json  # noqa: E402

import mg_atlas as MA  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

_LUGARES = {
    "C1_interrogatorio": "Camp Edward mapa de pared Alpha Omega placa del título sala APD INTERROGATION pirámide A.P.D. foco de "
                         "interrogatorio descargas Cornelius Pernell director Yuri Zavoyski sujeto de pruebas profecía Éter luz morada",
    "C2_submarino": "Terminus muelle del submarino dársena detrás del Bio Lab minisubmarino ojivas S.A.M. hackeo rumbo media vuelta",
    "C3_contencion": "Reckoning T2 Contención de entidades oscuras cámara del Forsaken campo de contención S.A.M. "
                     "potenciadores Max Ammo Insta-Kill Nuke Fire Sale",
    "C4_bufanda": "Black Ops 6 Reckoning T1 minimapa original oficina del Director escritorio foto de Monty bufanda roja ficha S.A.M.",
}
_TOMAS = _json.load(open(os.path.join(_AQUI, "atlas", "tomas", "_lista.json"), encoding="utf-8"))
# (entra, sale) por toma: C2 entra .3 (el pv de Terminus acaba en ≈489,6) y sale .25 hacia la cinemática real de «Ella»;
# C4 sale corto (.15): en «catalogada» entra el clip real del escritorio con la cámara aún en movimiento
_FUND = {"C2_submarino": (.3, .25), "C4_bufanda": (.35, .15)}


def toma3d(n, de=None, a=None, entra=None, sale=None):
    """La toma entera, o un tramo [de, a] de ella (ventanas de clip real, U13): desde = de − t0, la toma sigue donde iba."""
    t0, t1 = _TOMAS[n]
    e, s = _FUND.get(n, (.4, .4))
    de, a = t0 if de is None else de, t1 if a is None else a
    return dict(tipo="video", ruta=os.path.join(_AQUI, "atlas", "render", n + ".mp4"), de=de, a=a, desde=round(de - t0, 3),
                entra=e if entra is None else entra, sale=s if sale is None else sale,
                nombre=f"toma 3D {n}{'' if de == t0 else ' (sigue)'} {_LUGARES.get(n, '')}".strip())


def fx_anclas(toma, piezas, marcas=()):
    """FX mg a cuadro entero sobre la toma 3D (docs/atlas3d_flujo.md §7.2): pieza = f(img, dt, Q, M); Q(id) = (x, y) del ancla.
    (Aquí `_D` es una posición y `P` la ruta de una pegatina: el localizador de anclas se llama Q.)"""
    g0, g1 = _TOMAS[toma]
    ruta = os.path.join(_AQUI, "atlas", "render", toma + ".anclas.json")
    cache = {}

    def fn(dt, dur, M):
        if "an" not in cache:
            A = _json.load(open(ruta, encoding="utf-8"))
            cache["an"], cache["fps"] = A["anclas"], A["fps"]
        an = cache["an"]
        k = min(max(int(round(dt * cache["fps"])), 0), len(an) - 1)

        def Q(i):
            v = an[k].get(i)
            return (v[0], v[1]) if v and v[2] and 0 <= v[0] < 1920 and 0 <= v[1] < 1080 else None
        img = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
        for p in piezas:
            p(img, dt, Q, M)
        return np.ascontiguousarray(np.asarray(img)[..., [2, 1, 0, 3]])
    return dict(tipo="mg", de=g0, a=g1, fn=fn, marcas=list(marcas), x=.5, y=.5, nombre=f"anclas {toma} " + _LUGARES.get(toma, ""))


_MOR = (163, 92, 255)
_PU = [(n, Image.open(P("pu_" + n)).convert("RGBA")) for n in ("max_ammo", "insta_kill", "nuke", "fire_sale")]


# Capa 2D anclada con el ESTILO DEL CANAL (R37): HUD de CoD de mg_cod (Bahnschrift, cristal oscuro, ámbar), no la placa
# café con filo dorado de mg_atlas (esa es de WoW). Del kit solo se usa MA.vuela (el ícono que vuela, neutro).
def _env(t, dur, e=.3, s=.3):
    return 0.0 if t < 0 or t > dur else max(0.0, min(1.0, t / e, (dur - t) / s))


def _capa(img, a, dibuja):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dibuja(lay, ImageDraw.Draw(lay))
    if a < 1:
        al = lay.getchannel("A").point(lambda v: int(v * a))
        lay.putalpha(al)
    img.alpha_composite(lay)


def _guia(d, x0, y0, x1, y1, col):
    d.line([(x0, y0), (x1, y1)], fill=col + (235,), width=3)
    r = 11
    d.polygon([(x0, y0 - r), (x0 + r, y0), (x0, y0 + r), (x0 - r, y0)], fill=col + (255,))
    d.polygon([(x0, y0 - 5), (x0 + 5, y0), (x0, y0 + 5), (x0 - 5, y0)], fill=C.OSCURO + (255,))


def et3d(img, t, xy, titulo, sub="", dur=3.0, lado="arriba", color=C.AMBAR, dist=110):
    """Etiqueta HUD anclada a un punto del 3D: rombo en el ancla, línea guía y placa de cristal oscuro con barra de color."""
    a = _env(t, dur)
    if a <= 0 or xy is None:
        return
    f1, f2 = C.fuente("b", 40, "Bold Condensed"), C.fuente("b", 26, "SemiBold Condensed")
    w = int(max(C._ancho(titulo, f1), C._ancho(sub, f2) if sub else 0) + 52)
    h = 92 if sub else 60
    x, y = xy
    dx, dy = {"arriba": (0, -dist - h / 2), "abajo": (0, dist + h / 2), "izq": (-dist - w / 2, -dist * .45),
              "der": (dist + w / 2, -dist * .45)}[lado]
    cx = min(max(x + dx, w / 2 + 30), 1920 - w / 2 - 30)
    cy = min(max(y + dy, h / 2 + 30), 1080 - h / 2 - 30)
    k = min(1.0, t / .3)                                          # la placa se despliega desde la barra

    def dib(lay, d):
        bx = cx - w / 2
        _guia(d, x, y, cx if lado in ("arriba", "abajo") else (bx if lado == "der" else bx + w), cy, color)
        ww = 8 + (w - 8) * C._eo(k)
        d.rectangle((bx, cy - h / 2, bx + ww, cy + h / 2), fill=C.OSCURO + (214,))
        d.rectangle((bx, cy - h / 2, bx + 8, cy + h / 2), fill=color + (255,))
        if k > .6:
            C._txt(d, (bx + 26, cy - h / 2 + 8), titulo.upper(), f1, C.BLANCO, "la", 255, track=1)
            if sub:
                C._txt(d, (bx + 27, cy + h / 2 - 34), sub, f2, C.HUESO, "la", 255)
    _capa(img, a, dib)


def ret3d(img, t, xy, ruta, nombre, sub="", dur=3.0, color=_MOR, lado_px=170, dist=150):
    """Retrato con la CARA (R44) sobre un punto del 3D: marco de color con escuadras y placa de nombre debajo."""
    a = _env(t, dur)
    if a <= 0 or xy is None:
        return
    x, y = xy
    s = .82 + .18 * C._reb(t / .4)
    L = int(lado_px * s)
    foto = C._retrato(ruta, L)
    f1, f2 = C.fuente("b", 34, "Bold Condensed"), C.fuente("b", 22, "SemiBold Condensed")
    pw = int(max(C._ancho(nombre, f1), C._ancho(sub, f2) if sub else 0) + 34)
    cx = min(max(x, max(L, pw) / 2 + 30), 1920 - max(L, pw) / 2 - 30)
    top = max(30, y - dist - L - 70)

    def dib(lay, d):
        _guia(d, x, y, cx, top + L + 70, color)
        x0 = int(cx - L / 2)
        d.rectangle((x0 - 5, top - 5, x0 + L + 5, top + L + 5), fill=color + (255,))
        lay.alpha_composite(foto, (x0, int(top)))
        C._escuadras(d, x0 - 14, top - 14, x0 + L + 14, top + L + 14, 255, L=26, color=C.BLANCO, ancho=3)
        d.rectangle((cx - pw / 2, top + L + 8, cx + pw / 2, top + L + 70), fill=C.OSCURO + (222,))
        C._txt(d, (cx, top + L + 26), nombre.upper(), f1, C.BLANCO, "mm", 255, track=1)
        if sub:
            C._txt(d, (cx, top + L + 54), sub, f2, color, "mm", 255)
    _capa(img, a, dib)


def tag3d(img, t, texto, dur=9.0):
    """Etiqueta de juego/mapa arriba a la izquierda (HUD de CoD)."""
    a = _env(t, dur, .35, .4)
    if a <= 0:
        return
    f = C.fuente("b", 30, "Bold Condensed")
    w = int(C._ancho(texto, f) + 44)

    def dib(lay, d):
        d.rectangle((48, 46, 48 + w, 96), fill=C.OSCURO + (200,))
        d.rectangle((48, 46, 54, 96), fill=C.AMBAR + (255,))
        C._txt(d, (68, 71), texto, f, C.AMBAR, "lm", 255, track=2)
    _capa(img, a, dib)


# marcas de C3 (1 sola vez en la transcripción, todas dentro de [735.35, 744.89]): M[0] 735.55 · M[1] 737.79 · M[2] 738.51 ·
# M[3] 740.87 · M[4] 743.01
C2_PIEZAS = [   # 3-dic (revisar-antes-de-render #45): el rumbo hackeado tiene cara y el muelle, rótulo (HUD del canal, no mg_atlas)
    lambda img, dt, Q, M: tag3d(img, dt - M[0] - .1, "BLACK OPS 6 · TERMINUS", dur=6.2),
    lambda img, dt, Q, M: ret3d(img, dt - M[1] - .05, Q("vuelta"), P("modi"), "Revati Modi", "rumbo hackeado por S.A.M.", dur=2.4,
                                color=_MOR),
    lambda img, dt, Q, M: et3d(img, dt - M[2], Q("muelle"), "El muelle", "Terminus · de vuelta a la isla", dur=2.0, lado="arriba",
                               color=C.AMBAR),
]

C3_PIEZAS = [
    lambda img, dt, Q, M: tag3d(img, dt - M[0] - .1, "BLACK OPS 6 · RECKONING", dur=9.0),
    lambda img, dt, Q, M: ret3d(img, dt - M[1] - .05, Q("celda"), P("forsaken"), "El Forsaken", "Kazimir Zykov", dur=2.8),
    lambda img, dt, Q, M: et3d(img, dt - M[2], Q("sala"), "Contención", "de entidades oscuras · Reckoning T2", dur=3.3,
                               lado="der", color=C.ROJO),
    lambda img, dt, Q, M: et3d(img, dt - M[3], Q("sam"), "S.A.M.", "Synaptic Algorithm Module", dur=2.6, lado="izq",
                               color=_MOR),
    *[(lambda n, ic, d: lambda img, dt, Q, M: MA.vuela(img, dt - M[4] - d, Q("celda"), Q("pu_" + n), ic, dur=.7))(n, ic, d)
      for (n, ic), d in zip(_PU, (.04, .25, .47, .68))],
]


def velo_subs(y0):
    """Velo oscuro de cuadro entero desde y0 (fracción) hacia abajo, igual al velo_abajo de C.remitente (3-dic-2026)."""
    h, w = 1080, 1920
    al = np.zeros((h, w), np.float32)
    y = int(h * y0)
    al[y:] = 255
    al[max(0, y - 60):y] = np.linspace(0, 255, min(60, y))[:, None]
    im = Image.fromarray(np.dstack([np.full((h, w), c, np.float32) for c in (8, 9, 10)] + [al]).astype(np.uint8), "RGBA")

    def fn(dt, dur, marcas):
        return C._bgra(im, min(1.0, dt / .12, (dur - dt) / .2))
    return fn


T35 = next(b["t0"] for b in _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "beats.json"),
                                            encoding="utf-8")) if b["id"] == "scene-035")

FX = [
    vid(77, de=("Carver las pisa", -.2), a=("las pisa|fin", .35)),   # ventana del pisotón real (C.operador)
    # ================= GANCHO (~24 s): un elemento nuevo cada 2-3 s
    # ★ NUEVO R48: C.misteriosa — la Caja Misteriosa reparte el final de cada villano (0,45-22,45 s)
    mg(C.misteriosa([dict(foto=P("peck"), cab="WILLIAM PECK", rotulo="NADIE LO MATÓ", efecto="eter", rotulo2="TIRADO EN EL ÉTER", gamma=.62),
                     dict(foto="pizza", cab="MOTIVO", rotulo="UNA PIZZA"),
                     dict(foto=P("zakhaev_hd"), cab="VICTOR ZAKHAEV", rotulo="SIGUE VIVO", efecto="chip",
                          chip=(P("weaver"), "VIALES DE UN HÉROE MUERTO")),
                     dict(foto=P("modi"), cab="REVATI MODI", rotulo="SE LA TRAGÓ", efecto="traga", rotulo2="SU PROPIO PACIENTE"),
                     dict(foto=P("monty_bufanda"), cab="DOCTOR MONTY", rotulo="EL VILLANO FINAL", efecto="bufanda",
                          rotulo2="SOLO SU BUFANDA")],
                    thundergun=P("thundergun")),
       de=("Al villano más odiado", -.1), a=("Expediente", -.46),
       marcas=["Al villano más odiado", "no lo mató nadie", ("oscuridad del Éter", 0), ("Por una pizza", .93), "Uno sigue vivo",
               "con los viales", "A otra se la tragó", "tragó su propio paciente", "villano final de toda la saga",
               "quedó una bufanda", ("solo quedó una bufanda", 1.95)],
       nombre="caja misteriosa", x=.27, y=.30),
    mg_en(C.sello("CLASIFICADO", "EXPEDIENTE 141"), "Expediente ciento cuarenta y uno", 2.4, "sello expediente", x=.33, y=.42),
    mg_en(C.contador(20, "VILLANOS", "DE LOS ZOMBIES"), "Los veinte villanos", 2.6, "contador veinte", x=.70, y=.30),
    mg_en(C.objetivo("Lo que pasó después", "No cómo los matas tú"), "No cómo los matas tú", 3.0, "objetivo despues", x=.30, y=.82),

    # ================= 20 · Victor Zakhaev (MW3)
    puesto("Número veinte. Victor Zakhaev", 20, "Victor Zakhaev", "MODERN WARFARE III · ZOMBIES"),
    pv(("Número veinte. Victor Zakhaev", .9), "zakhaev_hd", "Victor Zakhaev", dur=2.4, tam=300, estancia="flota", marco="polaroid", x=.15, y=.36),   # la cara en su nombre
    pv("No el del Modern Warfare original", "c_mw3", "MW3 · 2023", dur=2.8, tam=280, **_D),
    rev2("A", "zakhaev_vial.mp4", 41.45, 43.38, "clip Zakhaev lanza el vial (rO5sRpf4zRM@133,25)"),
    rev2("A", "zakhaev_vial_policia.mp4", 43.38, 45.25, "clip el vial vuela a la policía (rO5sRpf4zRM@139,7)"),
    pv("Lanzó un vial de Aetherium", "outbreak_mw3", "Operación Deadbolt", dur=3.0, tam=320, **_I),
    ficha("y así empezó el brote", "Aetherium", "Un vial contra la policía: *empieza el brote*.", _G, dur=1.9, x=.25),
    acta("Victor Zakhaev", "zakhaev_hd", [("JUEGO", "MW3 Zombies · 2023"), ("ÚLTIMA VEZ", "Herido, pero respira")], "sobrevivio",
         de="Al final queda herido", a=("Esos viales los sacó", -.1), marcas=["queda herido", "pero respira", "Sigue vivo#2"]),
    pv("el cadáver de Grigori Weaver", "weaver", "Grigori Weaver", dur=3.0, tam=300, estancia="flota", marco="polaroid", **_I),
    pv("el héroe de Cold War", "c_cw", "Cold War", dur=2.4, tam=260, **_D2),
    pv("la doctora Ava Jansen", "jansen", "Ava Jansen", dur=3.0, tam=300, **_D),
    pv("cautiva en Black Ops 7", "c_bo7", "Black Ops 7", dur=2.4, tam=260, **_I2),
    caso("El único de esta lista que no tiene final", "sin_resolver", "Victor Zakhaev", "Sin final… todavía", dur=3.6),

    # ================= 19 · George Romero (Call of the Dead) — abre con la gracia a Bap
    com("Bap se suscribió", "Ugzdc7XqC8OS0A22J6R4AaABAg", dur=5.6),
    puesto("Número diecinueve. George Romero", 19, "George Romero", "BLACK OPS · CALL OF THE DEAD"),
    pv("el jefe de Call of the Dead", "romero", "George Romero", dur=3.2, tam=330, **_D),
    pv("en un faro de Siberia", "cotd", "Call of the Dead", dur=2.6, tam=300, **_I),
    ficha("Nunca murió", "Romero", "Lo derribas, *se mete al agua* y vuelve.", _G, dur=3.6, x=.73),
    rev2("A", "romero_rayo_agua.mp4", 85.0, 87.9, "clip Romero vuelve del agua (kZwzoTjvU8g@112,6)"),
    pv("Y Brutus, el guardia de Alcatraz", "brutus", "Brutus", dur=2.8, tam=300, **_I),
    ficha("ruge con su mismo rugido", "Audio reciclado", "Brutus ruge con *el rugido de Romero*.", _G, dur=3.2, x=.73),
    pv("el mapa de Tag der Toten", "tag_der_toten", "Tag der Toten · BO4", dur=3.0, tam=300, **_D),
    ficha("En una mesa, junto a un farol", "El faro, rehecho", "Junto al farol: *las gafas de Romero*.", "INTEL / BLACK OPS 4",
          dur=3.6, x=.27),
    pv("Richtofen se pone sentimental", "richtofen", "Richtofen", dur=2.6, tam=300, **_I),
    cita("RICHTOFEN · TAG DER TOTEN", "«Un gran hombre, Sammy… iluminó los rincones más oscuros de nuestras almas.»",
         ("sentimental Escucha|fin", .05), 6.0),
    pv(("sentimental Escucha|fin", .1), "richtofen_pr", "Richtofen", dur=7.0, tam=330, marco="polaroid", estancia="flota", **_D),   # 4-dic: la CARA de quien habla

    # ================= gracias 1 (Alex + Mal Portao) → gancho al conserje
    com("Alex escribió", "UgwstOn5-MBAsGk6o8B4AaABAg", dur=4.6, x=.33, y=.30, giro=-2),
    com("Y Mal Portao", "Ugw46cYB3L5GA6Y06f54AaABAg", dur=4.4, x=.66, y=.50, giro=2),
    mg_en(C.contador(279, "SUSCRIPTOR", "SE COLÓ SIN SALUDAR", desde=278), "falta el doscientos setenta y nueve", 3.0,
          "contador 279", x=.50, y=.36),

    # ================= 18 · Oz (Exo Zombies, AW)
    puesto("Número dieciocho. Oz", 18, "Oz", "ADVANCED WARFARE · EXO ZOMBIES"),
    pv("el conserje de Atlas", "oz", "Oz · conserje", dur=3.0, tam=320, **_D),
    pv("en los Exo Zombies de Advanced Warfare", "c_aw", "Advanced Warfare", dur=2.6, tam=260, x=.16, y=.30),
    ficha("Y era el paciente cero", "Paciente cero", "*Atlas* planeó el brote con él.", "INTEL / ATLAS", dur=3.6, x=.73),
    pv("Lennox lo ejecuta", "lennox", "Lennox", dur=2.8, tam=290, estancia="flota", marco="polaroid", **_I),
    pv("en la azotea de Burger Town", "burger_aw", "Burger Town", dur=2.6, tam=280, **_D2),
    pv("Lilith lo remata", "lilith", "Lilith", dur=2.8, tam=290, estancia="flota", marco="polaroid", **_D),
    rev2("A", "oz_lanzallamas.mp4", 152.1, 154.7, "clip Lilith con el lanzallamas (UsUwBBTsz6g@61,06)"),   # 3-dic rev2 A (mejor que la pegatina)
    rev2("A", "oz_clon_ojos.mp4", 160.1, 161.75, "clip el clon de Oz abre los ojos (UsUwBBTsz6g@144,85)"),
    caso("Lo mataron dos veces", "a_medias", "Oz", "Muerto ×2 · miles de repuestos", dur=3.6),

    # ================= Thundergun (corrección ACEPTADA, sin burla)
    com("Eric, Wiz y Luis nos corrigieron", "Ugx5tdf8egTLnbjyyYJ4AaABAg", dur=4.2, x=.30, y=.62, giro=-2),
    com("dijimos que la Thundergun", "UgzuLj2pSpRxWSEJ9xJ4AaABAg", dur=4.0, x=.66, y=.44, giro=2),
    com("En Kino der Toten, antes de un parche", "UgwaqIDdUYnku--27zN4AaABAg", dur=3.6, x=.36, y=.58, giro=-1),
    pv("la Thundergun nunca se pudo", "thundergun", "Thundergun", dur=3.0, tam=300, **_I),
    mg_en(C.logro("Corrección aceptada", "Antes de un parche, sí se podía"), "Corregido, y gracias", 2.8, "logro correccion",
          x=.5, y=.30),
    pv("Y del cine de Kino", "kino", "Kino der Toten", dur=2.4, tam=280, **_I),

    # ================= 17 · Willard Wyler (Spaceland, IW)
    puesto("Número diecisiete. Willard Wyler", 17, "Willard Wyler", "INFINITE WARFARE · ZOMBIES IN SPACELAND"),
    pv("el director de Infinite Warfare", "wyler", "Willard Wyler", dur=1.8, tam=320, **_D),
    # ★ NUEVO R48: C.bobina — la bobina de 35 mm de los atrapados (grande · banda sobre el clip · grande)
    mg(C.bobina(**BOB), de="que encerró a cuatro", a=("Al final, los actores lo arrastran", -.15), marcas=_MB, nombre="bobina 1",
       x=.5, y=.5),
    mg(C.bobina(**BOB, modo="banda"), de=("propia película", .19), a=("siguen dentro", -.05), marcas=_MB, nombre="bobina 2",
       x=.5, y=.22),
    mg(C.bobina(**BOB), de=("siguen dentro", -.1), a=("Número dieciséis", -1.25), marcas=_MB, nombre="bobina 3", x=.5, y=.5),

    # ================= 16 · Peter Straub (WWII)
    puesto("Número dieciséis. Peter Straub", 16, "Peter Straub", "WWII · NAZI ZOMBIES"),
    pv(("Número dieciséis. Peter Straub", .9), "straub", "Peter Straub", dur=3.4, tam=320, **_D),   # 3-dic: la cara en su nombre (antes 1,4 s tarde)
    pv("que llamaba a sus zombis", "c_ww2", "Call of Duty: WWII", dur=2.4, tam=260, **_I2),
    rev2("A", "straub_lab_rec.mp4", 228.87, 232.75, "clip laboratorio de Straub (K31WqBmTdcw@4,0)"),
    ficha("acaban con él", "Muerte", "Sus *«hijos»* se sueltan y acaban con él.", "INTEL / WWII", dur=3.4, x=.27),
    ficha("Y se levanta, y se va riendo", "El mapa siguiente", "Se levanta. *Y se va riendo.*", "INTEL / WWII", dur=3.4, x=.73),
    mg_en(C.descifra("GLÜCKSBRINGER", "AMULETO DE LA SUERTE", "SEGUNDO NOMBRE", "Peter G. Straub"),
          "Su segundo nombre era", 3.8, "descifra glucksbringer", x=.5, y=.34),
    mg_en(C.fallida("NO LE FUNCIONÓ", "Amuleto de la suerte · Peter Straub"), "No le funcionó", 2.4, "fallida amuleto"),

    # ================= 15 · Takeshi y Mitsuhime (Kowakujō, BO7)
    puesto("Número quince. La familia", 15, "Takeshi y Mitsuhime", "BLACK OPS 7 · KOWAKUJŌ"),
    pv("Takeshi y Mitsuhime", "masaki", "Clan Masaki", dur=2.8, tam=260, **_D),
    pv("en el mapa de Kowakujō", "kowakujo", "Kowakujō", dur=2.8, tam=300, **_I),
    pv("A Takeo Masaki", "takeo", "Takeo Masaki", dur=3.2, tam=320, **_D),
    ficha("lo desterraron por matar a su padre", "Acusación", "Matar a su padre, *el shogun*.", "INTEL / CLAN MASAKI",
          dur=3.6, x=.27),
    pv("y mató a su gemelo, Takeshi", "takeshi_h", "Takeshi · el gemelo", dur=3.2, tam=540, estancia="flota", marco="polaroid", x=.27, y=.55),
    mg_en(C.caso("falso", "La acusación contra Takeo", "Era inocente"), "Pero Takeo era inocente", 1.75, "caso takeo", x=.72, y=.26),
    ficha("Al shogun lo envenenó Mitsuhime", "Mitsuhime", "La esposa de Takeshi: *la envenenadora*.", "INTEL / CLAN MASAKI",
          dur=4.0, x=.27),
    ficha("el espíritu de una espada maldita", "El onryō", "Clavó la espada en el cadáver *para culpar a Takeo*.",
          "INTEL / KOWAKUJŌ", dur=4.6, x=.27),
    pv("una espada maldita", "espada_onryo", "La espada maldita", dur=2.1, tam=320, **_D),
    rev2("A", "kowa_onryo_rec.mp4", 276.6, 279.6, "clip el espíritu y la espada (GQ3VpoO1Ptg@1366,7)"),   # 3-dic rev2 D: «espada» y «clavó la espada»
    caso("El samurái cargó toda la saga", "verdad", "Takeo Masaki", "Una culpa ajena", dur=3.4),

    # ================= 14 · Wolfram Von List (Vanguard) — cita
    puesto("Número catorce. Wolfram Von List", 14, "Wolfram Von List", "VANGUARD · ZOMBIES"),
    pv(("Número catorce. Wolfram Von List", .9), "vonlist", "Wolfram Von List", dur=3.6, tam=320, **_D),   # 3-dic: en su nombre
    pv("en los Zombies de Vanguard", "c_vg", "Vanguard", dur=2.4, tam=260, **_I2),
    # 3-dic: el mismo velo de C.remitente, desde el corte al clip 035 hasta que entra la carta: «Spouse? Please…» (subtítulo en
    # inglés del intel, y .843 del clip → .738 tras recorte_por (.18, .40, .18, 0)); va antes de der_anfang para quedar debajo
    dict(tipo="mg", fn=velo_subs(.73), de=T35, a=297.95, x=.5, y=.5, sale=.2, nombre="MG velo subtítulos 035", ver=1.0),
    dict(tipo="mg", fn=velo_subs(.73), de=320.0, a=320.8, x=.5, y=.5, sale=.2, nombre="MG velo subtítulos 037", ver=1.0),  # 4-dic revisar-master
    pv("el profesor Krafft", "der_anfang", "Der Anfang", dur=2.6, tam=300, x=.33, y=.62),
    # ★ NUEVO R48: C.remitente — la carta de dos manos (bolsa de pruebas, visor nocturno, balazo, 3 días) · RECREACIÓN
    mg(C.remitente(("Mi amor:", "sigue trabajando."), "Tu Sasha", "W. v. List", "W. Von List", P("vonlist_hd"), de="Sasha",
                   para="Prof. Krafft", nota_de="murió hace meses", prueba="PRUEBA 14-A / CORRESPONDENCIA", horas=72,
                   remate=("3 DÍAS", "CON EL CADÁVER"), flecha_para=(.742, .60), dock=(.50, .80, .34),
                   velo_abajo=.73),   # reposo a la derecha (no detrás de la cita); velo sobre los subtítulos en inglés del intel
       de=("Von List confiesa", .7), a=("Nyzva nos pidió", -.35),
       marcas=["confiesa", "murió hace meses", "cartas de amor", "Krafft recibía", "escribía", ("las escribía él|fin", -.18),
               ("las escribía él Escúchalo|fin", .3), ("las escribía él Escúchalo|fin", 7.84), "Krafft le disparó",
               ("Krafft le disparó", .56), "se quedó tres días", ("encerrado con el cadáver", .85)], nombre="remitente", x=.5, y=.5),
    cita("WOLFRAM VON LIST · VANGUARD",
         "«Sasha murió hace meses. Y me alegra dejar de fingir. Escribir esas cartas de amor me daba asco.»",
         ("las escribía él Escúchalo|fin", .05), 9.2),
    com("Nyzva nos pidió", "UgxsQSb5IxRYJxzfZCB4AaABAg", dur=5.0, x=.34, y=.30),
    mg_en(C.objetivo("Eso no sale jugando", "Tres días con el cadáver", completo=True), "eso no sale jugando", 2.8,
          "objetivo nyzva", x=.70, y=.82),

    # ================= 13 · Yuri Zavoyski (Five / Ascension) — Atlas C1 + cita
    puesto("Número trece. Yuri Zavoyski", 13, "Yuri Zavoyski", "BLACK OPS · FIVE / ASCENSION"),
    pv("el científico de Ascension", "yuri", "Yuri Zavoyski", dur=3.2, tam=320, **_D),
    pv("que en Five te robaba las armas", "five", "Five", dur=2.4, tam=280, **_I),
    # p13_1 + p13_2 = toma Atlas C1_interrogatorio: el cartel de pared de Camp Edward cuenta el suceso; encima solo el legajo de
    # Yuri y el sello de Pernell (a la DERECHA, sobre líneas sin rótulo) · en la cita, zoom lento sobre la imagen del proyector
    # U13: sin clip real de 339,66 a 362,93 (23 s) → VENTANA en «lo llevaron a Camp Edward como sujeto de pruebas»: el garaje
    # real de Camp Edward (Alpha Omega, uYDm6uAuIkg@312, el logo de Broken Arrow en el proyector; cuadro mirado); la toma
    # vuelve en «Aquí» y señala la sala. Máximo sin clip: 344,4 → 362,9 = 18,5 s
    dict(tipo="video", ruta=os.path.join(_AQUI, "medios", "scene-041.mp4"), de=342.5, a=344.75, desde=0.0, recorte=0.0,
         entra=.12, sale=.12, nombre="ventana clip real 041 Camp Edward garaje Broken Arrow (Alpha Omega)"),
    toma3d("C1_interrogatorio", a=342.84, sale=.3),
    toma3d("C1_interrogatorio", de=344.40, entra=.3),
    leg("yuri", "SUJETO DE PRUEBAS", ["IDENT K-642 · MKALPHA", "CAMP EDWARD · 1965"], de=("sujeto de pruebas", 0),
        a=("de la pirámide|fin", .05), x=.84, y=.44, ancho=440, giro=3.0),
    mg_en(C.sello("PERNELL", "DIRECTOR · BROKEN ARROW", giro=-6), "director Cornelius Pernell", 2.0, "sello pernell", x=.80, y=.25),
    zoom(("le dejó una profecía Escucha|fin", 0.0), ("Número doce", -.3), cuanto=1.12),
    cita("YURI ZAVOYSKI · ALPHA OMEGA", "«Ella me dice que tú también estarás allí, Pernell.»",
         ("le dejó una profecía Escucha|fin", .05), 5.2),
    pv(("le dejó una profecía Escucha|fin", .1), "yuri", "Yuri Zavoyski", dur=7.0, tam=330, **_D),

    # ================= 12 · S.A.M. (BO6)
    puesto("Número doce. S.A.M.", 12, "S.A.M.", "BLACK OPS 6 · ZOMBIES"),
    pv("la inteligencia artificial de Black Ops 6", "c_bo6", "Black Ops 6", dur=2.4, tam=260, x=.16, y=.30),
    pv("la esencia de Samantha Maxis", "samantha", "Samantha Maxis", dur=3.0, tam=320, estancia="flota", marco="polaroid", **_D),
    pv("Con Richtofen, la destruyes", "richtofen_p", "Final de Richtofen", dur=2.8, tam=280, **_I),
    rev2("B", "sam_cuerpo_nuevo.mp4", 376.55, 380.23, "clip S.A.M. cuerpo nuevo (u9XRwdjK9HI@30,9)"),   # Samantha en 379,77
    ficha("Se mira las manos, y sonríe", "Final de S.A.M.", "Un cuerpo nuevo: *el de Samantha*.", "INTEL / BLACK OPS 6",
          dur=3.4, x=.73),
    rev2("B", "verruckt_pasillo_waw.mp4", 395.5, 400.35, "clip Verrückt pasillo WaW (ohdyNbdzIpI@171)"),
    pv("convertidos en dos gemelas", "gemelas_bo7", "Las gemelas · Black Ops 7", dur=2.6, tam=260, **_D2),
    caso("La máquina que quería ser humana", "a_medias", "S.A.M.", "Lo logró en la mitad de los finales", dur=3.6),

    # ================= crítica 1: Pedro (la «uve») y Rambo (los runners) — contraburla del comentario
    com("Pedro pregunta por qué decimos", "UgxLRnzUqVfcw7Ynsex4AaABAg", dur=4.6, x=.32, y=.30),
    mg_en(C.descifra("VERRÜCKT", "FERRÚKT", "PRONUNCIACIÓN ALEMANA", "La V alemana suena a F"), "Porque en alemán la uve",
          3.6, "descifra verruckt", x=.66, y=.40),
    pv("el nombre de los coches Volkswagen", "verruckt", "Verrückt", dur=2.4, tam=280, **_D2),
    com("Y Rambo asegura", "Ugw6fjpdcxhBNad_fjh4AaABAg", dur=4.8, x=.34, y=.30, giro=2),
    mg_en(C.fallida("CORRER NO TE HACE JEFE FINAL", "Si no, los gimnasios estarían llenos"), "Correr no te hace jefe final",
          3.0, "fallida correr"),

    # ================= 11 · Aleksandra Valentina (Mauer der Toten, CW)
    puesto("Número once. Aleksandra Valentina", 11, "Aleksandra Valentina", "COLD WAR · MAUER DER TOTEN"),
    pv(("Número once. Aleksandra Valentina", .9), "valentina", "Aleksandra Valentina", dur=3.8, tam=320, estancia="flota", marco="polaroid", **_D),   # 3-dic: en su nombre
    pv("reina de los muertos en Berlín", "mauer", "Mauer der Toten", dur=2.8, tam=300, **_I),
    ficha("la máquina de conversión", "Su final", "Atada a la máquina: *la vacía*.", "INTEL / COLD WAR", dur=3.6, x=.73),
    # (sin pegatina del Forsaken aquí: su foto ya está en la columna «Falso» de C.espejo y la tapaba)
    mg(C.espejo("Dos padres", ("Falso", "El Forsaken", ["La visitaba", "desde los cinco años"], P("forsaken")),
                ("Real", "Su padre", ["Diseñó la máquina", "donde murió"], None), "VALENTINA"),
       de="El padre que la visitaba", a=("Número diez", -.1), marcas=["era el Forsaken", "la había diseñado su padre",
                                                                        "Dos padres"], nombre="espejo padres", y=.40),

    # ================= 10 · Doctor Groph (Moon / Der Eisendrache)
    puesto("Número diez. El doctor Groph", 10, "Doctor Groph", "BLACK OPS · MOON / DER EISENDRACHE"),
    pv("el científico que oías por la radio", "groph", "Doctor Groph", dur=3.2, tam=320, estancia="flota", marco="polaroid", **_D),
    pv("en Moon, en Black Ops 1", "moon", "Moon", dur=2.3, tam=280, **_I),
    # ★ NUEVO R48: C.rastreo — rastreo balístico en espejo Tierra-Luna; el testigo Groph sigue «AL AIRE»
    mg(C.rastreo(cuerpos={"luna": dict(pos=(.62, .28), r=84, nombre="Luna", pin="Griffin Station", pin_en=8),
                          "tierra": dict(pos=(.26, .60), r=140, nombre="Tierra", pin="Der Eisendrache", pin_en=4,
                                         foto=P("eisendrache"))},
                 salvas=[dict(de="luna", a="tierra", n=3, lado=1, juego="BLACK OPS · MOON", portada=P("c_bo1"),
                              cara=(P("maxis"), "Maxis", "desde la Luna")),
                         dict(de="tierra", a="luna", n=1, lado=-1, juego="BLACK OPS III · DER EISENDRACHE", portada=P("c_bo3"),
                              equipo=[P("dempsey_p"), P("nikolai_p"), P("takeo_p"), P("richtofen_pr")], arriba=[0, 0, 0, .2],
                              rotulo_equipo="PRIMIS")],
                 testigo=dict(foto=P("groph"), nombre="Dr. Groph", lugar="Griffin Station · Luna", en="luna",
                              cita=("¿TREINTA SEGUNDOS", "PARA EL IMPACTO?"), gamma=.8, brillo=1.15), cuenta=30, minimapa=(40, 56, 420)),
       de="En Moon, Maxis", a=("Murió como había trabajado", .2),   # 3-dic rev2: luego el impacto REAL (clip de B)
       marcas=["Maxis disparó", "cohetes desde la Luna", ("contra la Tierra", .5), "En Black Ops 3, en el castillo",
               "castillo de Der Eisendrache", "el equipo lo hace", "al revés", "desde la Tierra, contra la Luna", "con el doctor Groph",
               "Lo narró por la radio", "hasta el impacto", ("hasta el impacto", .7)],
       nombre="rastreo groph", x=.5, y=.5),
    rev2("B", "groph_luna_impacto.mp4", 479.3, 482.93, "clip la Luna estalla (Q9-FIr48d7Y@58,8)"),

    # ================= 9 · Revati Modi (Terminus, BO6) — Atlas C2 + cita
    puesto("Número nueve. Revati Modi", 9, "Revati Modi", "BLACK OPS 6 · TERMINUS"),
    pv("la directora de la prisión secreta", "modi", "Revati Modi", dur=3.2, tam=320, **_D),
    pv("de Terminus, en Black Ops 6", "terminus", "Terminus", dur=2.6, tam=300, **_I),
    # p09_1 de «Huyó» a «Ella» = toma Atlas C2_submarino: minimapa de Terminus, rastro de sonar hackeado; encima C2_PIEZAS ·
    # «Ella abrió la escotilla» = cinemática real
    toma3d("C2_submarino"),
    fx_anclas("C2_submarino", C2_PIEZAS, marcas=["Huyó en un minisubmarino", "le hackeó el rumbo", "al muelle"]),   # 3-dic (revisión #45)
    {**cita("REVATI MODI · TERMINUS", "«Ninguno de ustedes puede apreciar lo que he logrado aquí.»",
            ("para insultarlos Escucha|fin", .05), 4.2), "x": .73},   # centrada tapaba la frente y los ojos de Modi
    pv("el Paciente Trece se tragó", "paciente13", "Paciente 13", dur=3.2, tam=320, **_D),
    pv("nombrado empleada del mes", "modi_empleada_mes", "Empleada del mes · 1991", dur=3.2, tam=460, x=.72, y=.50),   # 3-dic rev2 D
    ficha("intentó denunciarla", "El Paciente 13", "Era *Owen Guthrie*: quiso denunciarla.", "INTEL / TERMINUS", dur=3.6, x=.27),

    # ================= 8 · El Avogadro / Cornelius Pernell — cita
    puesto("Número ocho. El Avogadro", 8, "El Avogadro", "BLACK OPS II · TRANZIT"),
    pv("el ente eléctrico de TranZit", "avogadro", "El Avogadro", dur=3.2, tam=320, **_D),
    pv("En Black Ops 4 se revela", "alpha_omega", "Alpha Omega · BO4", dur=2.8, tam=300, **_I),
    ficha("Cornelius Pernell, el que torturó", "Identidad", "El Avogadro *es Cornelius Pernell*.", "INTEL / BLACK OPS 4",
          dur=3.6, x=.73),
    mg_en(C.objetivo("La profecía se cumplió", "«Tú también estarás allí, Pernell»", completo=True), "La profecía se cumplió",
          3.0, "objetivo profecia", x=.30, y=.82),
    rev2("B", "avogadro_encerrado_recorte.mp4", 537.3, 540.7, "clip Avogadro encerrado (NzGNqj1pVvc@94,4)"),
    pv("en World at War, en dos mil ocho", "shi_no_numa", "Shi No Numa · 2008", dur=3.0, tam=300, **_I),
    pv("la radio de Shi No Numa", "radio_shinonuma", "La radio", dur=2.9, tam=300, **_D),   # 3-dic rev2 D
    cita("EL AVOGADRO · ALPHA OMEGA", "«Cornelius Pernell era un nombre mortal. No abarca lo que me he convertido.»",
         ("director Pernell contesta esto|fin", .05), 5.8),

    # ================= 7 · Brutus (Mob of the Dead) — cita (audio del juego)
    puesto("Número siete. Brutus", 7, "Brutus", "BLACK OPS II · MOB OF THE DEAD"),
    pv(("Número siete. Brutus", .8), "brutus", "Brutus", dur=2.6, tam=300, estancia="flota", marco="polaroid", x=.15, y=.36),   # 3-dic: su cara en su puesto
    pv("el guardia de Mob of the Dead", "mob", "Mob of the Dead", dur=2.8, tam=300, **_D),
    # solo 1,6-4,1 s del clip (Brutus sale entre llamas y camina); antes hay una mancha en el suelo y después el cuerpo colgado;
    # recorte .07 = fuera las huellas rojas de la pared derecha
    rev2("B", "brutus_motd_aparece_recorte.mp4", 559.6, 562.1, "clip Brutus sale de la oficina (Khmb8HrNPZE@6,6)", recorte=.07, desde=1.6),
    mg_en(C.descifra("CELLBREAKER", "BRUTUS", "NOMBRE EN LOS ARCHIVOS", "zm_prison"), "En los archivos del juego se llama",
          3.4, "descifra cellbreaker", x=.66, y=.36),
    pv("era el propio alcaide de Alcatraz", "blood_dead", "Blood of the Dead", dur=2.8, tam=300, **_I),
    pv("el Hombre Sombra le dictó todo", "shadowman", "El Hombre Sombra", dur=3.0, tam=300, **_D),
    pv("un Richtofen sale", "richtofen_gw_cristal", "Richtofen", dur=2.5, tam=300, **_I),   # 3-dic rev2 D
    pv("cámara criogénica", "camara_criogenica_botd", "Cámara criogénica", dur=2.3, tam=300, **_D),
    pv("un cristal del bastón", "cristal_fuego", "Cristal del bastón de fuego", dur=2.0, tam=300, **_D),
    ficha("lo destruye con un cristal", "Su final", "Un Richtofen *criogenizado* lo destruye.", "INTEL / BLOOD OF THE DEAD",
          dur=2.5, x=.27),
    mg_en(C.logro("Almas liberadas", "Alcatraz queda libre"), "Las almas de la prisión quedan libres", 2.8, "logro almas",
          x=.5, y=.30),
    cita("BRUTUS · ARCHIVO DEL JUEGO", "«Esta es mi cadena perpetua.»", ("Él mismo lo había dicho|fin", .05), 7.0),
    pv(("Él mismo lo había dicho|fin", .1), "brutus", "Brutus", dur=7.5, tam=330, **_D),

    # ================= 6 · El Hombre Sombra (BO3) — cita de Monty
    puesto("Número seis. El Hombre Sombra", 6, "El Hombre Sombra", "BLACK OPS III · SHADOWS OF EVIL"),
    pv("el gran villano de Black Ops 3", "shadowman", "El Hombre Sombra", dur=3.0, tam=320, **_D),
    pv("En Revelations lo encierran", "revelations_bo3", "Revelations", dur=2.8, tam=300, **_I),
    rev2("B", "hombre_sombra_estatua.mp4", 601.0, 604.35, "clip Hombre Sombra en la estatua (F50zibyptug@121)"),
    pv("la Llave de Invocación", "summoning_key", "Llave de Invocación", dur=3.0, tam=300, **_D),
    rev2("B", "tdt_llave_rota_destello.mp4", 611.5, 613.9, "clip la Llave rota, destello (Gln1xw97Nvg@119,65)", recorte=.07),
    mg_en(C.fallida("LA LLAVE SE ROMPIÓ", "Y su alma con ella"), "La llave se rompió", 2.6, "fallida llave"),
    pv("el mejor amigo de Monty", "monty", "Doctor Monty", dur=3.0, tam=300, estancia="flota", marco="polaroid", **_I),
    cita("DOCTOR MONTY · ARCHIVO DEL JUEGO", "«Era mi amigo. Era mi mejor amigo.»", ("Lo cuenta él mismo|fin", .05), 4.4),

    # ================= 5 · El Alcaide, Jack McGregor (BO7)
    puesto("Número cinco. El Alcaide", 5, "El Alcaide · Jack McGregor", "BLACK OPS 7 · REX INFERNUS"),
    pv("Jack McGregor, el villano", "warden", "Jack McGregor", dur=3.2, tam=320, **_D),
    ficha("un desertor de mil ochocientos sesenta y cinco", "1865", "Un desertor que *esclavizó a los Forjadores*.",
          "INTEL / BLACK OPS 7", dur=3.8, x=.27),
    pv("Y Carver las pisa", "carver", "Carver", dur=2.6, tam=290, **_D),
    # ★ NUEVO R48: C.operador — de objetivo a operador: la misma tarjeta en tres estados (ventana = clip 077, el pisotón)
    mg(C.operador("El Alcaide", P("warden_hd"), P("rex_restos"), [("SOMBRERO", (.303, .62), (.19, .16)),
                                                                ("GAFAS", (.456, .718), (.08, .07))],
                  desbloqueo=("FACCIÓN GREMIO · TEMPORADA 6", "RECOMPENSA DEL SÚPER EASTER EGG")),
       de="En Rex Infernus", a=("acabó de operador jugable|fin", 1.9),
       marcas=["derrotan", ("y los Forjadores lo deshacen", .36), "deshacen", "su sombrero", ("su sombrero", .84),
               ("Carver las pisa", -.55), ("las pisa|fin", .35), "dos años antes", ("en un cameo", .62), "Lo deshicieron",
               "acabó de operador", "operador jugable", ("operador jugable", .38)], nombre="operador alcaide", x=.5, y=.5),

    # ================= gracias 2 (Mcfoxy) → gancho a Maxis
    com("Mcfoxy dice que no somos virales", "UgyPIrCzswDayjY0Tc94AaABAg", dur=5.0, x=.34, y=.30),
    mg_en(C.marcador("El algoritmo", 120, "Sigue buscando el oro"), "Se lo explicaremos al algoritmo", 2.8, "marcador algoritmo",
          x=.70, y=.40),

    # ================= 4 · Ludvig Maxis (BO2) — cita
    puesto("Número cuatro. Ludvig Maxis", 4, "Ludvig Maxis", "BLACK OPS II · TRANZIT"),
    pv("el padre de Samantha", "maxis", "Ludvig Maxis", dur=3.2, tam=320, **_D),
    pv("el villano de Black Ops 2", "c_bo2", "Black Ops II", dur=2.4, tam=260, **_I2),
    # 3-dic (revisión #40): la Tierra partida de la intro de Buried (Z8Wdi1otxJE@0,1, cinemática de Black Ops II) debajo de la tarjeta
    dict(tipo="video", ruta=os.path.join(_AQUI, "_inv", "rev2", "C", "tierra_ventana.mp4"), de=("la Tierra destruida", -.3),
         a=("la Tierra destruida", 1.4), desde=0.0, recorte=0.0, entra=.12, sale=.15, nombre="ventana Tierra destruida (Z8Wdi1otxJE@0,1)"),
    mg_en(C.fallida("TIERRA DESTRUIDA", "El final que cuenta · Black Ops II"), "la Tierra destruida", 2.6, "fallida tierra"),
    ficha("Monty lo borró de la existencia", "El Maxis malo", "*Borrado* de la existencia por Monty.", "INTEL / BLACK OPS 4",
          dur=3.4, x=.73),
    pv("otro Maxis, el bueno", "maxis_origins", "Maxis · el bueno", dur=2.8, tam=300, **_I),
    # 3-dic (revisión #5/#31): el Apothicon devora a Maxis y Samantha lo ve (OwHRVzN6i18@74,77-76,40 + @77,90; sin la carne roja
    # de @78+, sin los destellos blancos; recortado abajo por su subtítulo, y .82)
    dict(tipo="video", ruta=os.path.join(_AQUI, "_inv", "rev2", "C", "maxis_ventana.mp4"), de=("Monty lo devoró delante de ella", -.15),
         a=("Monty lo devoró delante de ella", 1.62), desde=0.0, recorte=0.0, entra=.1, sale=.12, nombre="ventana Monty devora a Maxis (OwHRVzN6i18@74,8)"),
    ficha("Monty lo devoró delante de ella", "El Maxis bueno", "Monty *lo devoró* delante de su hija.", "INTEL / BLACK OPS 4",
          dur=3.6, x=.27),
    cita("LUDVIG MAXIS · BLACK OPS 4", "«Llegas demasiado tarde.»", ("Antes le dijo esto|fin", .05), 2.9),

    # ================= 3 · El Forsaken (CW) — cita de Zykov + Atlas C3
    puesto("Número tres. El Forsaken", 3, "El Forsaken", "COLD WAR · FORSAKEN"),
    pv("el villano final de Cold War", "forsaken", "El Forsaken", dur=3.2, tam=320, **_D),
    mg_en(C.radio("SARGENTO ZYKOV", "Te guiaba por las radios.", origen="RADIO / ÉTER OSCURO"), "En las radios te guiaba Zykov",
          3.2, "radio zykov", x=.5, y=.20),
    pv("un sargento soviético", "zykov", "Sargento Zykov", dur=3.0, tam=300, estancia="flota", marco="polaroid", **_I),
    mg_en(C.descifra("ZYKOV", "EL FORSAKEN", "IDENTIDAD REAL", "Cold War"), "Parecía un aliado", 3.2, "descifra zykov",
          x=.66, y=.36),
    {**cita("ZYKOV · EL FORSAKEN", "«Amigos míos, lo lograron. Me trajeron a casa.»", ("lo liberó dijo esto|fin", .05), 7.0),
     "y": .12},   # a .18 cruzaba la máscara
    # p03b_0 = toma Atlas C3_contencion (Reckoning T2): video 3D + capa 2D anclada con el HUD del canal · p03b_1 = clips reales
    toma3d("C3_contencion"),
    fx_anclas("C3_contencion", C3_PIEZAS, marcas=["en black ops 6 lo tenían", "encerrado aquí|fin",
                                                  "contención de entidades oscuras", "S.A.M. lo torturaba",
                                                  "fabricara los potenciadores"]),
    pv("Escapó dentro de un robot Uber Klaus", "uber_klaus_forsaken", "Uber Klaus", dur=3.0, tam=300, **_I),
    mg_en(C.fallida("ELIMINADO PARA SIEMPRE", "El Forsaken · Reckoning"), "y lo mataron para siempre", 2.4, "fallida forsaken"),
    pv("Con sus restos fabricaron el Gorgofex", "gorgofex", "Gorgofex", dur=3.2, tam=320, **_D),
    caso("Convertido en material de laboratorio", "verdad", "El Forsaken", "Destino: un arma", dur=3.4),

    # ================= gracias 3 (Depredador)
    com("Depredador pensaba", "Ugwy99rHFSru6JJiQGN4AaABAg", dur=5.0, x=.34, y=.30),
    mg_en(C.contador(2, "SECRETOS", "LOS MEJORES · QUEDAN", desde=20), "Y los dos que faltan", 2.6, "contador dos", x=.70, y=.32),

    # ================= 2 · William Peck — cita (audio del juego, intel)
    puesto("Número dos. William Peck", 2, "William Peck", "COLD WAR → BLACK OPS 7"),
    pv("el agente del MI6", "peck", "William Peck", dur=3.2, tam=320, **_D),
    pv("arrojó a Samantha", "samantha", "Samantha", dur=2.6, tam=280, estancia="flota", marco="polaroid", x=.82, y=.62),
    ficha("robó las ojivas, y traicionó a todos", "Historial", "Ojivas robadas. *Traición total.*", "INTEL / MI6", dur=3.4, x=.25),
    pv("él y el doctor Strauss", "strauss", "Doctor Strauss", dur=3.0, tam=300, **_I),
    # ★ NUEVO R48: C.sensor — sensor de latidos con portal (4 apariciones; la 3.ª, el apagón, va ANTES de la cita)
    mg(C.sensor(**_SEN, sub="BLACK OPS 7", pasos=_ENTRA, pos=(.40, .50), pw=1060, ph=600), de=("él y el doctor Strauss", -.3), a=("nunca más se supo nada|fin", .5),
       marcas=["él y el doctor", ("doctor Strauss", .36), "saltan al Éter", "Strauss vuelve", "De Peck, nunca"], nombre="sensor 1",
       x=.5, y=.5),
    mg(C.sensor(**_SEN, sub="PRUEBA ANTERIOR", modo="registro",
                pasos=[("aparece", "Peck"), ("objeto", "pizza", "PIZZA DE STRAUSS"), ("aparece", "Strauss"), ("cruza", "pizza", "ESPÉCIMEN")]),
       de=("en una prueba anterior", -.2), a=("como espécimen|fin", 1.7),
       marcas=["Peck había usado", "la pizza de Strauss", "de Strauss como", ("como espécimen", .18)], nombre="sensor 2 registro",
       x=.5, y=.5),
    mg(C.sensor(**_SEN, sub="BLACK OPS 7", inicio=_ENTRA, pasos=[("aviso",), ("apaga",)], pos=(.5, .57), pw=1060, ph=580), de=(_Z, .05),
       a=(_Z, 12.75), marcas=[(_Z, 5.18), (_Z, 8.70)], nombre="sensor 3 apagón", x=.5, y=.5),
    cita("DOCTOR STRAUSS · INTEL", "«Sería una pena terrible que alguien apagara el proyector del portal… Uy.»",
         ("villano más odiado de los Zombies#2|fin", .05), 12.6),
    mg(C.sensor(**_SEN, sub="BLACK OPS 7", modo="emergencia", inicio=[("aparece", "Strauss"), ("perdido", "Peck")],
                pasos=[("cara", "Peck", "AGENTE DEL MI6"), ("rotulo", "DESTINO OFICIAL:", "DESCONOCIDO"),
                       ("destella", "ÚLTIMO REGISTRO: *PROYECTOR APAGADO*")]),
       de=("Su destino oficial", -.3), a=("Y el número uno", -.3),
       marcas=["Su destino oficial", ("Su destino oficial", .14), ("oficial: desconocido", .52), "apagó el proyector"],
       nombre="sensor 4 emergencia", x=.5, y=.5),

    # ================= 1 · Doctor Monty — Atlas C4 (bufanda)
    puesto("Y el número uno. El doctor Monty", 1, "Doctor Monty", "BLACK OPS III → BLACK OPS 6"),
    pv("el dios del mundo perfecto", "monty", "Doctor Monty", dur=3.2, tam=330, **_D),
    pv("el creador de la Caja Misteriosa", "mystery_box", "La Caja Misteriosa", dur=2.6, tam=280, **_I),
    pv("y de las GobbleGum", "gobblegum", "GobbleGum", dur=2.6, tam=260, **_D2),
    pv("Nikolai rompe la Llave de Invocación", "nikolai_p", "Nikolai", dur=2.8, tam=290, **_I),
    pv("Monty cae al Éter Oscuro", "monty_true", "Monty · su forma real", dur=3.0, tam=300, estancia="flota", marco="polaroid", **_D),
    mg_en(C.caso("a_medias", "Doctor Monty", "No muere: desterrado"), "No muere", 3.0, "caso monty", x=.72, y=.26),
    pv("Samantha encuentra, dentro del Éter", "samantha", "Samantha", dur=3.0, tam=300, estancia="flota", marco="polaroid", **_I),
    # p01b_0 hasta «catalogada» = toma Atlas C4_bufanda: Reckoning T1; ★ la foto de Monty con su bufanda cae en el escritorio,
    # escritorio rojo sobre la oficina ámbar; nada encima
    toma3d("C4_bufanda"),
    # desde «catalogada»: clip REAL del
    # escritorio con la ficha S.A.M. n.º 3 «Scarf… surely not for Maxis» (Gf4lSS1U6E0@343, cuadro mirado; beat de busquedas)
    # 3-dic (revisión, buscador C): globo.mp4 (1cJCIEVn5h0@161) FUERA: sangre del jugador en todos los cuadros de la bola
    mg_en(C.objetivo("Archivo S.A.M. n.º 3: bufanda", "Dueño original: desconocido", cabecera="RECKONING · T1"), "catalogada", 3.0,
          "objetivo ficha bufanda", x=.70, y=.82),
    pv("una bola de nieve", "bola_nieve", "La bola de nieve", dur=1.9, tam=320, **_D),   # 3-dic rev2 D; luego el clip 103 enseña la casa
    caso("Desterrado para siempre", "sin_resolver", "La bufanda de Monty", "¿Quién la guarda?", dur=3.4),

    # ================= cierre
    mg_en(C.sello("EXPEDIENTE CERRADO", "EXPEDIENTE 141"), "Expediente cerrado", 2.6, "sello cerrado", x=.33, y=.42),
    mg_en(C.objetivo("¿Cuál no conocías?", "Escríbelo en los comentarios"), "Cuál de estos finales", 3.4, "objetivo comentarios",
          x=.30, y=.82),
    pv("las veinte cosas eliminadas", "promo_eliminado", "Las 20 cosas eliminadas", dur=3.4, tam=300, **_D),
    mg_en(C.logro("Suscríbete", "Retírate, soldado"), "Suscríbete", 2.8, "logro suscribete", x=.5, y=.30),
]

PISTAS = [
    dict(sfx="cod_sello", en="Por una pizza", vol=.26),
    dict(sfx="cod_sello", en="Expediente ciento cuarenta y uno", vol=.30),
    dict(sfx="cod_puesto", en="Número veinte. Victor Zakhaev", vol=.24),
    dict(sfx="cod_puesto", en="Número diecinueve. George Romero", vol=.22),
    dict(sfx="cod_puesto", en="Número dieciocho. Oz", vol=.22),
    dict(sfx="cod_logro", en="Corregido, y gracias", vol=.22),
    dict(sfx="cod_puesto", en="Número diecisiete. Willard Wyler", vol=.22),
    dict(sfx="cod_puesto", en="Número dieciséis. Peter Straub", vol=.22),
    dict(sfx="cod_fallida", en="No le funcionó", vol=.22),
    dict(sfx="cod_puesto", en="Número quince. La familia", vol=.22),
    dict(sfx="cod_puesto", en="Número catorce. Wolfram Von List", vol=.22),
    dict(sfx="cod_puesto", en="Número trece. Yuri Zavoyski", vol=.22),
    dict(sfx="cod_puesto", en="Número doce. S.A.M.", vol=.22),
    dict(sfx="cod_fallida", en="Correr no te hace jefe final", vol=.22),
    dict(sfx="cod_puesto", en="Número once. Aleksandra Valentina", vol=.22),
    dict(sfx="cod_puesto", en="Número diez. El doctor Groph", vol=.22),
    dict(sfx="cod_puesto", en="Número nueve. Revati Modi", vol=.22),
    dict(sfx="cod_puesto", en="Número ocho. El Avogadro", vol=.22),
    dict(sfx="cod_puesto", en="Número siete. Brutus", vol=.22),
    dict(sfx="cod_logro", en="Las almas de la prisión quedan libres", vol=.20),
    dict(sfx="cod_puesto", en="Número seis. El Hombre Sombra", vol=.22),
    dict(sfx="cod_fallida", en="La llave se rompió", vol=.22),
    dict(sfx="cod_puesto", en="Número cinco. El Alcaide", vol=.22),
    dict(sfx="cod_logro", en="acabó de operador jugable", vol=.22),
    dict(sfx="cod_puesto", en="Número cuatro. Ludvig Maxis", vol=.22),
    dict(sfx="cod_fallida", en="la Tierra destruida", vol=.22),
    dict(sfx="cod_puesto", en="Número tres. El Forsaken", vol=.24),
    dict(sfx="cod_puesto", en="Número dos. William Peck", vol=.24),
    dict(sfx="cod_puesto", en="Y el número uno. El doctor Monty", vol=.26),
    dict(sfx="cod_sello", en="Expediente cerrado", vol=.28),
    # ---- C.sensor (apagón): clic y apagón DEBAJO del audio de Strauss (≤ .2; biblioteca: polilla_foco_short, informante_2027)
    dict(sfx="cod_clic", en=(_Z, 8.70), vol=.18),     # 3-dic (revisión): con el paso «apaga» del sensor (2.ª marca), no 3,5 s antes
    dict(sfx="cod_apagon", en=(_Z, 10.0), vol=.16),
    # ---- SONIDOS NOMBRADOS (regla 10): la voz los anuncia y se oyen en el hueco «post», a nivel de voz (sfx/s_*.mp3, −18 LUFS)
    dict(sfx="s_romero", en=("sentimental Escucha|fin", .1), vol=1.0, voz=True),
    # 3-dic (revisión #63): «Lo oíste toda la historia sin saberlo» → su radio real («Is anybody out there?», loPy9rXSdBY@260,78)
    dict(sfx="s_rugido", en=("su mismo rugido|fin", -.03), a=("Ocho años después", -.02), vol=.7, voz=True, sale=.12),  # 4-dic revisar-master: en el hueco           # 3-dic rev2 A: Zmb_director_angered (S0FRMcx-7A0@124,3)
    dict(sfx="s_straub_risa", en=("y se va riendo|fin", -.05), a=("Su segundo nombre", -.04), vol=.45, voz=True, sale=.1),  # 4-dic: sola en el hueco          # 3-dic rev2 A: W8DizqUcYw0@19,35
    dict(sfx="s_zykov_radio", en=("toda la historia sin saberlo|fin", -.2), a=("En las radios", -.02), vol=.8, voz=True, sale=.06),  # 4-dic: «there?» antes de «En»
    dict(sfx="s_vonlist", en=("las escribía él Escúchalo|fin", .1), vol=1.0, voz=True),
    dict(sfx="s_yuri", en=("le dejó una profecía Escucha|fin", .1), vol=1.0, voz=True),
    dict(sfx="s_modi", en=("para insultarlos Escucha|fin", .1), vol=1.0, voz=True),
    dict(sfx="s_avogadro", en=("director Pernell contesta esto|fin", .1), vol=1.0, voz=True),
    dict(sfx="s_brutus", en=("Él mismo lo había dicho|fin", .1), vol=1.0, voz=True),
    dict(sfx="s_monty", en=("Lo cuenta él mismo|fin", .1), vol=1.0, voz=True),
    dict(sfx="s_maxis", en=("Antes le dijo esto|fin", .1), vol=1.0, voz=True),
    dict(sfx="s_zykov", en=("lo liberó dijo esto|fin", .1), vol=1.0, voz=True),
    dict(sfx="s_peck", en=("villano más odiado de los Zombies#2|fin", .1), vol=1.0, voz=True),
]
