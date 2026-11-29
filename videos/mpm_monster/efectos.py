# -*- coding: utf-8 -*-
"""Capa de EFECTOS (opcional) del motor SECUENCIA: cámara dirigida, golpes, rótulos de énfasis y SFX de ElevenLabs anclados
a las palabras de la voz. Receta: docs/estilo_secuencia_fx.md · formato y tipos: nucleo/secuencia_fx.py.
Vacío = el video se arma como siempre. Ejemplos reales: videos/guason_fumado/efectos.py.
  python fab.py <v> fx --seco   (lista tiempos)    python fab.py <v> fx   (genera SFX + audio/fx.wav)    python fab.py <v> fx hoja
"""

import os
import mg_tes as T
import mg_planta as P

# PEGATINAS — REGLA FIJA DEL CANAL (el usuario, 18-oct-2026): cada personaje, criatura, objeto o prenda que nombre la voz lleva su
# imagen REAL como pegatina animada, ADEMÁS de clips, apoyos y MG (~4 por minuto). Imágenes en pegatinas/<slug>.png (Warcraft:
# API de Wowpedia en Fandom); abajo a la izquierda, en fila (x .13/.30/.47) si la voz enumera; tarjetas a la derecha (x=.72).
# Receta: docs/estilo_secuencia_yt.md § PEGATINAS · ejemplo: videos/wow_curiosidades_reinos_este/efectos.py
_PEG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pegatinas")


def peg(en, slug, titulo, dur=4.0, x=.17, y=.62, tam=400):
    return dict(tipo="mg", fn=T.pegatina(os.path.join(_PEG, slug + ".png"), titulo, tam), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina " + slug, ver=1.0)
# Tamaños variados (18-oct-2026): ~1 de cada 5 GRANDE, media pantalla (x=.25 o .75, y=.50, tam 600-760), del lado contrario a la tarjeta.
# REGLA DE ORO (30-oct-2026): las reglas SUMAN, lo que dice la voz SE VE, ningún clip de otro juego, MG desde el gancho y ≥ 1 de cada 3
# pegatinas en estilo no estándar (`nucleo/peg_estilos.py`: silueta, reliquia, banda, camafeo, legajo, abanico; temas tes/wow/er/gaming).
# Lista: docs/estilo_secuencia_yt.md § REGLA DE ORO · ejemplo: videos/tes_secretos_40/efectos.py · `python fab.py <v> chequeo` antes de `video`.
# CATÁLOGO DE ANIMACIONES (el usuario, 5-nov-2026, TODOS los canales: «muchas más formas para que no se sientan repetidas»):
# usa pv() en vez de peg() para la mayoría: cada pegatina sale con otra combinación de MARCO + ENTRADA + ESTANCIA + SALIDA
# (`nucleo/peg_anim.py`: polaroid que cae, carta que se voltea, tinta, cristal roto, tijera, ventana, ceniza, glitch…) y el
# rotador del video NUNCA repite la misma dos veces seguidas. Fija una parte si el guion lo pide: pv(..., entrada="sello").
# pil() = pila de fotos que se reparte con las marcas de la voz. Tabla: docs/estilo_secuencia_yt.md § CATÁLOGO DE ANIMACIONES.
TEMA_PEG = "planta"      # colores: tes · wow · er · gaming · spyro · n64 · pokemon · cod · plasti (peg_estilos.TEMAS)


def pv(en, slug, titulo, dur=4.0, x=.17, y=.62, tam=400, **anim):
    import peg_anim as PA
    fn = PA.variado(os.path.join(_PEG, slug + ".png"), titulo, tam, tema=TEMA_PEG, **anim)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.06, nombre="pegatina " + slug, ver=1.0)


def filav(en, items, y=.64, tam=340, dur=4.6):
    """Fila de pegatinas variadas; items = [(slug, titulo, ancla o None = la misma)]."""
    xs = (.12, .29, .46, .63, .80)
    return [pv(a or en, s, t, dur=dur, x=xs[i], y=y, tam=tam) for i, (s, t, a) in enumerate(items)]


def pil(fotos, de, a, marcas, nombre, x=.50, y=.58, tam=300, marco="polaroid"):
    """Pila de fotos que se reparte (una por marca de la voz); fotos = [(slug, etiqueta)]."""
    import peg_anim as PA
    return dict(tipo="mg", fn=PA.pila([(os.path.join(_PEG, s + ".png"), e) for s, e in fotos], tam, TEMA_PEG, marco), de=de, a=a,
                marcas=list(marcas), x=x, y=y, sale=.06, nombre="pegatina pila " + nombre, ver=2.0)


# VARIAS IMÁGENES A LA VEZ (el usuario, 5-nov-2026, TODOS los canales: «nuevas formas de presentar pegatinas, imágenes y
# mapas»): `nucleo/presenta.py`. Cuando la voz ORDENA (tier list, podio), COMPARA (versus), ENUMERA (carrusel, muro) o
# RELACIONA (tablero con hilo rojo). Una marca de la voz por imagen; fondo transparente (el clip sigue debajo).
# fotos = [(slug, "Nombre")]; tier: items = [(slug, "Nombre", "S")]. Tabla: docs/estilo_secuencia_yt.md § PRESENTACIONES.
def _pres(fn, de, a, marcas, nombre):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=.5, y=.5, sale=.06, nombre=nombre, ver=4.0)


def _f(fotos):
    return [(os.path.join(_PEG, s + ".png"), n) for s, n in fotos]


def tier(items, de, a, marcas, titulo=None, filas=("S", "A", "B", "C", "D")):
    import presenta as PR
    return _pres(PR.tierlist([(os.path.join(_PEG, s + ".png"), n, f) for s, n, f in items], filas, titulo, TEMA_PEG), de, a, marcas, "tier list")


def carr(fotos, de, a, marcas, titulo=None, marco="carta"):
    import presenta as PR
    return _pres(PR.carrusel(_f(fotos), tema=TEMA_PEG, marco=marco, titulo=titulo), de, a, marcas, "carrusel")


def tabl(fotos, hilos, de, a, marcas, titulo=None):
    import presenta as PR
    return _pres(PR.tablero(_f(fotos), hilos, titulo, TEMA_PEG), de, a, marcas, "tablero")


def vs(a_, b_, de, a, marcas, ganador=None, titulo=None):
    import presenta as PR
    return _pres(PR.versus(_f([a_])[0], _f([b_])[0], ganador, TEMA_PEG, titulo), de, a, marcas, "versus")


def podi(tres, de, a, marcas, titulo=None):
    import presenta as PR
    return _pres(PR.podio(_f(tres), titulo, TEMA_PEG), de, a, marcas, "podio")


def muro(fotos, de, a, marcas, destaca=None, titulo=None):
    import presenta as PR
    return _pres(PR.muro(_f(fotos), tema=TEMA_PEG, destaca=destaca, titulo=titulo), de, a, marcas, "muro")


# COMENTARIO REAL de quien pidió el tema o corrigió algo (27-oct-2026): `python fab.py yt comentario <v> <canal> <id>` y
# peg(en, "com_<id>", "", tam=760, x=.30, y=.30). Receta: docs/estilo_secuencia_yt.md § COMENTARIOS.


# MOTION GRAPHICS NUEVOS (el usuario, 19-oct-2026; Warcraft, Tamriel y Runa): donde el guion tenga una relación, una
# transformación, una serie, una tríada o una causa → efecto, PROPÓN y programa 2-4 MG propios de ESTE guion en el kit del canal
# (mg_wow / mg_tes / mg_er), además de pegatinas y fichas. NUEVOS y DIFERENTES cada vez (no repetir los ya hechos): que muestren
# mejor esa idea o escena. Nivel de referencia: mg_er.hilos «Los seguidores de Miquella».
# Receta: docs/estilo_secuencia_yt.md § MOTION GRAPHICS NUEVOS · ejemplo: videos/er_miquella_atrocidades/efectos.py


# PANTALLA COMPLETA (el usuario, 18-oct-2026): donde el clip no enseña lo que la curiosidad necesita ver, imagen REAL a cuadro
# entero con zoom/paneo lento (pantallas/<slug>.jpg), DEBAJO de tarjetas y pegatinas. Solo donde de verdad hace falta.
_PAN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pantallas")


def pant(slug, de, a, zoom=(1.0, 1.10), pan=(0, 0, 0, 0), oscuro=0.0):
    import mg_wow as M
    return dict(tipo="pantalla", fn=M.pantalla(os.path.join(_PAN, slug + ".jpg"), zoom, pan, oscuro=oscuro), de=de, a=a,
                entra=.5, sale=.5, nombre="pantalla " + slug, ver=2.0)


# MAPAS REALES CON RUTA (el usuario, 23-oct-2026; Warcraft, Runa Caída, Tamriel y Crónicas del gaming): cuando la voz cuente una
# misión (dónde empieza, por dónde vas, dónde acaba) o un lugar que el espectador querría saber DÓNDE está, el mapa REAL del juego
# (mapas/<slug>.jpg|png, de la wiki; coordenadas con `python nucleo/mg_mapa.py rejilla mapas/<slug>.jpg`) con la ruta que se traza
# con las marcas de la voz. Pantalla completa para rutas; `ventana=True` (3-5 s, sobre el clip) para «está aquí». 1-4 por video.
# TEMA_MAPA: "wow" Warcraft · "er" Runa Caída · "tes" Tamriel · "gaming"/"zelda" o uno nuevo con la interfaz de ESE juego.
# Receta: docs/estilo_secuencia_yt.md § MAPAS REALES CON RUTA.
_MAP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mapas")
TEMA_MAPA = "planta"


# Ampliación 5-nov-2026: entrada="desenrolla"|"pliegue"|"mesa"|"foco" (cómo aparece el mapa; rota entre mapas del video),
# territorios=[dict(poli=[(x, y), …], nombre=…, en=j)] (región que se extiende) y tipo "poder" en un punto (ondas).
def mapa(slug, puntos, de, a, marcas, titulo=None, sub=None, ventana=False, x=.70, y=.42, tema=None, **kw):
    import mg_mapa as MP
    if kw.get("entrada"):
        fx = mapa.__wrapped__(slug, puntos, de, a, marcas, titulo, sub, ventana, x, y, tema, **kw)
        fx["entra"] = fx["sale"] = .05
        return fx
    return mapa.__wrapped__(slug, puntos, de, a, marcas, titulo, sub, ventana, x, y, tema, **kw)


def _mapa_fx(slug, puntos, de, a, marcas, titulo=None, sub=None, ventana=False, x=.70, y=.42, tema=None, **kw):
    import mg_mapa as MP
    ruta = next((os.path.join(_MAP, slug + e) for e in (".jpg", ".png") if os.path.exists(os.path.join(_MAP, slug + e))),
                os.path.join(_MAP, slug + ".jpg"))
    fn = MP.mapa(ruta, puntos, tema or TEMA_MAPA, titulo=titulo, sub=sub, modo="ventana" if ventana else "pantalla", **kw)
    if ventana:
        return dict(tipo="mg", fn=fn, de=de, a=a, marcas=marcas, x=x, y=y, sale=.35, nombre="mapa " + slug, ver=3.0)
    return dict(tipo="pantalla", fn=fn, de=de, a=a, marcas=marcas, entra=.5, sale=.5, nombre="mapa " + slug, ver=4.0)


mapa.__wrapped__ = _mapa_fx


def mg(fn, de, a, marcas=(), x=.5, y=.5, nombre="mg", ver=2.0, sale=.06):
    """MG de mg_planta con ventana de voz (de/a = anclas o (ancla, s))."""
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=sale, nombre=nombre, ver=ver)




# ======================================================================================================================
# mpm_monster (29-nov-2026). Datos: investigacion.md (cada uno con fuente). Clips: metraje.md / fuentes.json.
# Coordenadas de los mapas: mapas/lugares.json (OpenStreetMap) → mapas/xy.json (clave «Lugar@mapa»).
# MENOS TEXTO, MÁS VISUAL (usuario 25-nov): nada encima del 3D salvo el contador; listas = P.pasos (íconos animados) contra un
# borde; cifras solo las clave, chicas y arriba/abajo. «→», «×», «−», «≈» no se usan en textos (Bahnschrift).
CAMARA = {}
FUNDIDO = {}

from PIL import Image as _Im, ImageDraw as _Dr
import json as _json

_AQUI = os.path.dirname(os.path.abspath(__file__))
_XY = _json.load(open(os.path.join(_AQUI, "mapas", "xy.json"), encoding="utf-8"))


def xy(lugar):
    return tuple(_XY[lugar][1:])


ESTACIONES = [("Bobina", "bobina"), ("Copa", "prensa"), ("Estirado", "estirado"), ("Pintura", "impresion"), ("Cuello", "cuello"),
              ("Sabor", "matraz"), ("Mezcla", "tanque"), ("Gas", "co2"), ("Llenado", "llenadora"), ("Engargolado", "tapa"),
              ("Código", "laser")]


def plano(activa, de, a, marcas=(), sub=None):
    """FIRMA: plano de la línea a pantalla completa (estación activa o recorrido con marcas)."""
    return dict(tipo="pantalla", fn=P.plano(ESTACIONES, activa, "Así se hace una lata de Monster", sub=sub, pieza="lata"),
                de=de, a=a, marcas=list(marcas), entra=.4, sale=.4, nombre=f"plano {activa}", ver=3.0)


def est(n, nombre, frase, dur_plano=2.6):
    """Estación N: solo el PLANO de la línea (sin tarjeta de texto: menos texto)."""
    return [plano(n - 1, (frase, -.15), (frase, dur_plano), sub=f"Estación {n} de 11 · {nombre}")]


def et(texto, sub, de, dur=2.6, x=.50, y=.20):
    return mg(P.etiqueta(texto, sub), de, (de, dur), x=x, y=y, nombre="etiqueta " + texto.lower()[:18])


def cf(valor, titulo, texto, de, a, y=.17, x=.42, **kw):
    """Cifra clave, CHICA y contra el borde (nunca al centro)."""
    return mg(P.cifra(valor, titulo=titulo, texto=texto, w=kw.pop("w", 900), h=kw.pop("h", 280), **kw), de, a, x=x, y=y,
              nombre="cifra " + texto.lower()[:16])


def ps(items, de, a, marcas, titulo=None, x=.50, y=.84, nombre="pasos"):
    """Fila de íconos animados (reemplaza a P.cuenta)."""
    return mg(P.pasos(items, titulo), de, a, marcas, x=x, y=y, nombre=nombre)


def _placa(titulo, sub, color):
    """Placa chica abajo a la izquierda: de qué planta / archivo es el clip (cada imagen por identidad)."""
    f1, f2 = P.fuente("b", 26, "Bold Condensed"), P.fuente("b", 19, "SemiBold Condensed")
    w = max(300, min(600, int(15 * max(len(titulo), len(sub or "")) + 60)))
    h = 64 if sub else 46

    def fn(dt, dur, marcas):
        im = _Im.new("RGBA", (w, h), (0, 0, 0, 0))
        d = _Dr.Draw(im)
        d.rounded_rectangle((0, 0, w - 1, h - 1), 6, fill=(15, 18, 22, 190))
        if color == "ref":
            P._franjas(d, 6, 8, 22, h - 8, 255, paso=7)
            col = P.AMARILLO
        else:
            d.rectangle((6, 8, 22, h - 8), fill=P.NARANJA + (255,))
            col = P.NARANJA
        P._txt(d, (34, 22 if sub else h / 2), titulo, f1, col, "lm")
        if sub:
            P._txt(d, (34, 46), sub, f2, P.HUESO, "lm", 230)
        return P._bgra(im, min(P._eo(dt / .4), max(0.0, (dur - dt) / .4)))
    return fn


def _garra_666():
    """Pantalla propia del mito 666 (beat 114): garra → tres «ו» (= 6 cada una) → juntas suman 18; 666 se escribe תרס״ו."""
    W, H = 1920, 1080
    fondo = _Im.new("RGBA", (W, H), P.ACERO + (255,))
    dd = _Dr.Draw(fondo)
    for r in range(900, 0, -30):                      # viñeta verde muy suave al centro-izquierda
        k = int(28 * (1 - r / 900))
        dd.ellipse((520 - r, 540 - r, 520 + r, 540 + r), fill=(15 + k // 3, 18 + k, 22 + k // 4, 255))
    logo = _Im.open(os.path.join(_PEG, "monster_logo.png")).convert("RGBA")
    logo.thumbnail((560, 620))
    heb = P.ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 190)
    heb2 = P.ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 96)
    fnum = P.fuente("b", 64, "Bold Condensed")
    ftit = P.fuente("b", 40, "Bold Condensed")
    VERDE_M = (124, 255, 42)
    xs = [1080, 1330, 1580]

    def fn(dt, dur, marcas):
        im = fondo.copy()
        d = _Dr.Draw(im)
        a0 = P._eo(dt / .5)
        P._txt(d, (90, 100), "¿LA GARRA DICE 666?", ftit, P.BLANCO, "lm", 255 * a0, track=2)
        lg = logo.copy()
        if a0 < 1:
            lg.putalpha(lg.split()[3].point(lambda v: int(v * a0)))
        im.alpha_composite(lg, (520 - lg.width // 2, 560 - lg.height // 2))
        t1 = marcas[0] if marcas else 1.0              # «cada garra es una letra hebrea»
        for i, x in enumerate(xs):
            k = P._eo((dt - t1 - i * .35) / .35)
            if k <= 0:
                continue
            P._txt(d, (x, 420 + 30 * (1 - P._reb((dt - t1 - i * .35) / .45))), "ו", heb, VERDE_M, "mm", 255 * k)
            P._txt(d, (x, 590), "= 6", fnum, P.BLANCO, "mm", 255 * k, stroke=3)
        t2 = marcas[1] if len(marcas) > 1 else 3.0     # «tres letras juntas no forman ese número»
        k2 = P._eo((dt - t2) / .4)
        if k2 > 0:
            P._txt(d, (1330, 760), "6 + 6 + 6 = 18", fnum, P.AMARILLO, "mm", 255 * k2, stroke=3)
        k3 = P._eo((dt - t2 - 1.2) / .4)
        if k3 > 0:
            P._txt(d, (1150, 900), "666 =", fnum, P.BLANCO, "rm", 255 * k3, stroke=3)
            P._txt(d, (1190, 900), "ו״סרת", heb2, VERDE_M, "lm", 255 * k3)   # תרס״ו (invertido: PIL dibuja de izq. a der.)
        return P._bgra(im, min(1.0, max(0.0, (dur - dt) / .35)) if dt > .1 else P._eo(dt / .1))
    return fn


_PLACAS = {
    "0cqQoIaKqEE": ("FÁBRICA DE LATAS · CROWN", "fabricante de latas · no es de Monster", "ref"),
    "nR4Apa78alE": ("FÁBRICA DE TAPAS · CROWN", "fabricante de tapas · no es de Monster", "ref"),
    "W5ZW0KUfZyI": ("FÁBRICA DE LATAS · ARDAGH", "fabricante de latas · no es de Monster", "ref"),
    "0HoPmhMAKSg": ("FÁBRICA DE LATAS · BALL", "fabricante de latas · no es de Monster", "ref"),
    "ucOBq_no96o": ("FÁBRICA DE LATAS · BALL", "fabricante de latas · no es de Monster", "ref"),
    "lsQebQyORhA": ("FÁBRICA DE LATAS · BALL ARGENTINA", "fabricante de latas · no es de Monster", "ref"),
    "e2skhLkgwCU": ("LÍNEA QUE LLENA MONSTER · EE.UU.", "Nightly Business Report, 2014", "real"),
    "uwsBtxZGets": ("EQUIPO DE REFERENCIA", "envasadora de energéticas, Alemania · no es Monster", "ref"),
    "8ZwRrEQsJK4": ("EQUIPO DE REFERENCIA", "envasadora de energéticas, Alemania · no es Monster", "ref"),
    "-VOLuhRqsNQ": ("EQUIPO DE REFERENCIA", "planta de bebidas energéticas · marca no identificada", "ref"),
    "0v-_c3ZVR1Y": ("COCA-COLA HBC · IRLANDA DEL NORTE", "envasa Monster para Europa", "real"),
    "qOv7hG7VLkU": ("ARCHIVO · 1985", "anuncio de Hansen's", "real"),
    "ILOHaKRjZYg": ("PROFECO · MÉXICO", "estudio de calidad, 2020", "real"),
    "Wxs9Gf6pcPY": ("OXXO · MÉXICO", "2022", "real"),
    "9QuE1qUc23s": ("PLANTA DE CAFEÍNA · CHINA", "imágenes de CCTV, 2024", "real"),
    "MMt_o6jtbAo": ("ARCHIVO · 1984", "anuncio de jugo de manzana Hansen's", "real"),
    "bgY5pozbocc": ("ARCHIVO", "anuncio de Hansen's Natural Soda", "real"),
    "KJ5LJsetvUA": ("ANIMACIÓN · BALL", "así se estira una lata · no es de Monster", "ref"),
    "CrN37Wrnsrs": ("EQUIPO DE REFERENCIA", "llenadora y engargoladora · no es Monster", "ref"),
    "FwVkxS3GWnM": ("COCA-COLA EUROPACIFIC · ALEMANIA", "embotelladora de Coca-Cola", "real"),
    "XQD8XdCAFRI": ("COCA-COLA · MÉXICO", "camiones de reparto, 2014", "real"),
}
_fp = os.path.join(_AQUI, "fuentes.json")
_fu = _json.load(open(_fp, encoding="utf-8")) if os.path.exists(_fp) else {}
_SIN_PLACA = {"scene-049", "scene-050", "scene-123", "scene-124", "scene-128", "scene-129"}   # bajo mapa de Irlanda, mapa del Atlántico y plano del cierre
_REF = [dict(tipo="mg", fn=_placa(*_PLACAS[v["video"]]), de=k, a=k + ":fin", x=.18, y=.935, sale=.06, nombre="placa " + k, ver=1.0)
        for k, v in sorted(_fu.items()) if k.startswith("scene-") and v.get("video") in _PLACAS and k not in _SIN_PLACA]


# ESCENAS 3D: nucleo/fabrica3d.py --producto lata → tres_d/<toma>.mp4 (general 13 s, embutido 14 s, tapadora 9 s arcilla;
# valvulas 16 s realista). Mientras no exista el archivo, el FX no entra.
def tres_d(toma, de, a, desde=0.0):
    ruta = os.path.join(_AQUI, "tres_d", f"{toma}.mp4")
    if not os.path.exists(ruta):
        return None
    return dict(tipo="video", ruta=ruta, de=de, a=a, desde=desde, recorte=0.0, entra=.25, sale=.25, nombre=f"3d {toma}")


# 958.955 M cajas de 192 oz (12 latas de 16 oz) en 2025 (10-K) entre los segundos del año ≈ 364.9 latas de 473 ml por segundo
ESTRELLA_CONTADOR = 958.955e6 * 12 / (365 * 24 * 3600)

FX = [
    # ---------------------------------------------------------------- firma: contador (todo el video hasta el cierre)
    mg(P.contador_produccion(ESTRELLA_CONTADOR, "LATAS", "VENDIDAS POR MONSTER EN EL MUNDO DESDE QUE EMPEZÓ ESTE VIDEO",
                             nota="equivalentes de 473 ml · 958.96 millones de cajas en 2025 entre los segundos del año"),
       0, ("Y el contador de la esquina|fin", .6), x=.855, y=.085, nombre="contador latas", ver=1.0),

    # ---------------------------------------------------------------- gancho
    pv("Una lata negra", "monster_lata", "La lata negra", dur=3.0, x=.76, y=.52, tam=520),
    pv("Tres garras verdes", "monster_logo", "Tres garras", dur=2.6, x=.24, y=.40, tam=420),
    cf(11500, "LATAS EQUIVALENTES VENDIDAS EN 2025", "11,500 MILLONES", ("esta marca vendió el equivalente", -.1),
       ("Unas trescientas sesenta y cinco", -.1)),
    cf(365, "LATAS POR SEGUNDO · TODO EL MUNDO", "~365 POR SEGUNDO", ("Unas trescientas sesenta y cinco", -.1),
       ("Y aquí viene lo raro", -.1)),
    ps([("matraz", "El sabor: Monster"), ("llenadora", "El llenado: otros")], ("Monster no llena la mayoría", -.1),
       ("Muchos de ellos, en fábricas|fin", .3), ["Monster no llena la mayoría", "El resto lo hacen otros"], nombre="pasos quien"),
    pv("Muchos de ellos, en fábricas", "tccc_logo", "Fábricas de Coca-Cola", dur=3.0, x=.78, y=.45, tam=420),
    ps([("bobina", "Aluminio"), ("prensa", "Prensa"), ("llenadora", "Carrusel"), ("polvo", "Polvo blanco")],
       ("Para que llegue a tu mano", -.1), ("en plantas químicas|fin", .4),
       ["un rollo de aluminio", "una prensa que convierte", "un carrusel que llena", "un polvo blanco"], nombre="pasos intro"),
    ps([("corazon", "Cardiólogos")], ("hablan los cardiólogos", -.3), ("Ya llegaremos a eso, con datos|fin", .3), ["hablan los cardiólogos"],
       x=.20, y=.80, nombre="pasos corazon intro"),
    plano(None, ("Así que hoy abrimos la lata", -.1), ("Y qué hay dentro|fin", .2), sub="11 estaciones, del rollo de aluminio al camión"),
    et("MIRA LA ESQUINA", None, "Mira la esquina de tu pantalla", dur=2.6, x=.58, y=.22),

    # ---------------------------------------------------------------- origen
    mapa("eeuu_oeste", [xy("Norwalk@eeuu_oeste") + ("Sur de California · 1935", "meta", None)], "En 1935, en el sur de California",
         ("vendían jugos frescos|fin", .2), ["En 1935, en el sur de California"], ventana=True, x=.30, y=.40, entrada="foco"),
    mg(P.sellos(["QUEBRÓ 1988"]), ("la empresa de los Hansen quebró", -.2), ("la empresa de los Hansen quebró|fin", 1.6),
       x=.74, y=.36, nombre="sello quiebra"),
    pv("Rodney Sacks", "rodney_sacks", "Rodney Sacks", dur=4.2, x=.26, y=.52, tam=440),
    pv("Hilton Schlosberg", "hilton_schlosberg", "Hilton Schlosberg", dur=3.8, x=.74, y=.52, tam=440),
    cf(14, "POR EL NEGOCIO DE HANSEN'S · 1992", "$14 MILLONES", ("por unos catorce millones", -.2), ("por unos catorce millones|fin", .8),
       prefijo="$"),
    pv("Monster Energy", "monster_lata", "Monster Energy · 2002", dur=4.0, x=.76, y=.50, tam=560),
    pv("McLean Design", "monster_logo", "Una M de garras", dur=4.6, x=.26, y=.42, tam=460),
    mg(P.barras("VENTAS · MILLONES DE DÓLARES", [("2003", 50), ("2011", 1700)], "", decimales=0, resalta=1, w=1100),
       ("En 2003, la empresa vendía", -.1), ("mil setecientos millones|fin", .8), ["En 2003", "En 2011"], y=.80, nombre="barras ventas"),
    et("MONSTER BEVERAGE", "desde 2012", "Desde entonces se llama Monster Beverage", dur=3.0, y=.22),
    cf(2000000, "$1,000 DE 1994, 30 AÑOS DESPUÉS", "$2 MILLONES", ("Mil dólares en acciones", -.1),
       ("treinta años después|fin", 1.0), prefijo="$"),

    # ---------------------------------------------------------------- suscripción
    pv("en Mil por Minuto desarmamos", "logo_mpm", "Mil por Minuto", dur=4.4, x=.50, y=.50, tam=520),
    mg(P.etiqueta("SUSCRÍBETE", "es gratis"), "suscríbete. Es gratis", ("todavía no lo está|fin", .3), x=.50, y=.80,
       nombre="etiqueta suscribete"),

    # ---------------------------------------------------------------- la lata: estaciones 1-5
    *est(1, "Bobina", "Estación uno: la bobina"),
    cf(7, "UNA BOBINA DE ALUMINIO", "~7 TONELADAS", ("casi siete toneladas", -.3), ("casi siete toneladas|fin", 1.2), y=.84),
    *est(2, "Copa", "Estación dos: la copa"),
    *est(3, "Estirado", "Estación tres: el estirado"),
    tres_d("embutido", ("Un punzón empuja la copa", -.1), ("De una sola pieza|fin", .3), desde=1.0),
    cf(400, "LATAS POR MINUTO · UNA SOLA MÁQUINA", "320 A 400", ("entre trescientas veinte y cuatrocientas", -.2),
       ("una al lado de la otra|fin", .3), y=.84),
    *est(4, "Pintura", "Estación cuatro: la pintura"),
    ps([("impresion", "Afuera: colores"), ("lata", "Adentro: barniz"), ("freidora", "Al horno")], ("Por dentro también se pinta", -.1),
       ("todo se hornea|fin", .4), ["Por dentro también se pinta", "lleva un barniz", "todo se hornea"], nombre="pasos pintura"),
    *est(5, "Cuello", "Estación cinco: el cuello"),
    ps([("cuello", "Pestaña"), ("tapa", "Abraza la tapa"), ("ojo", "Sin fugas")], ("Esa pestaña es importante", -.1),
       ("para ver que no tenga fugas|fin", .3), ["Esa pestaña es importante", "la que abrace la tapa", "cada lata se prueba"],
       nombre="pasos cuello"),
    mg(P.barras("PESO DE UNA LATA · GRAMOS", [("1970", 21), ("Hoy", 13)], "", decimales=0, resalta=1, w=1000),
       ("Hoy una lata pesa", -.1), ("una sola empresa, Ball", -.1), ["Hoy una lata pesa", "En 1970"], y=.80, nombre="barras peso"),
    cf(100, "LATAS AL DÍA · SOLO BALL", "100 MILLONES", ("una sola empresa, Ball", -.1), ("cien millones de latas al día|fin", .8)),

    # ---------------------------------------------------------------- trivia
    mg(P.trivia("¿Qué tiene más cafeína?", ["Una lata grande de Monster", "Un café de filtro grande", "Tienen lo mismo"]),
       ("¿Qué tiene más cafeína", -.1), ("Déjalo en los comentarios|fin", .8),
       ["una lata grande de Monster", "un café de filtro grande", "tienen lo mismo"], y=.48, nombre="trivia pregunta"),

    # ---------------------------------------------------------------- lo de adentro: estaciones 6-11
    *est(6, "Sabor", "Estación seis: el sabor"),
    mapa("irlanda", [xy("Athy@irlanda") + ("Athy, Kildare · ex planta de Coca-Cola", "meta", None)], ("Y la planta de Irlanda", -.1),
         ("Monster se mudó ahí|fin", .3), ["está en Athy"], titulo="Athy, Irlanda", sub="Donde Monster hace el sabor para Europa",
         ajuste=.8, entrada="pliegue"),
    mg(P.linea_tiempo("ATHY, IRLANDA", [("2018", "Cierra Coca-Cola"), ("2019", "Llega Monster")], w=1100),
       ("Coca-Cola la cerró en 2018", -.1), ("Desde ahí sale el sabor", -.1), ["Coca-Cola la cerró en 2018", "Monster se mudó ahí"],
       y=.82, nombre="linea athy"),
    ps([("matraz", "California"), ("matraz", "Irlanda")], ("Monster tiene su propia empresa de sabores", -.1),
       ("en California y en Irlanda|fin", .6), ["en California", "y en Irlanda"], titulo="Sabores de Monster", nombre="pasos sabores"),
    *est(7, "Mezcla", "Estación siete: la mezcla"),
    ps([("matraz", "Concentrado"), ("agua", "Agua"), ("polvo", "Azúcar")], ("el concentrado se mezcla", -.1),
       ("en una proporción exacta|fin", .4), ["el concentrado se mezcla", "con agua tratada", "azúcar y los demás"], nombre="pasos mezcla"),
    *est(8, "Gas", "Estación ocho: el gas"),
    *est(9, "Llenado", "Estación nueve: el llenado"),
    tres_d("general", ("Las latas vacías entran", -.1), ("Cada lata queda pegada", -.1), desde=1.0),
    tres_d("valvulas", ("Cada lata queda pegada", -.1), ("mientras la rueda da la vuelta|fin", .3)),
    cf(2200, "LAS LLENADORAS MÁS RÁPIDAS", "+2,200 POR MINUTO", ("Las llenadoras más rápidas", .3),
       ("Más de treinta y seis por segundo", -.1)),
    cf(36, "POR SEGUNDO · EN UNA SOLA MÁQUINA", "+36 POR SEGUNDO", ("Más de treinta y seis por segundo", -.1),
       ("en una sola máquina|fin", .6)),
    *est(10, "Engargolado", "Estación diez: el engargolado"),
    tres_d("tapadora", ("Apenas sale del carrusel", -.1), ("con el borde de la tapa|fin", .3)),
    pv("Se llama doble engargolado", "tapa_lata", "Doble engargolado", dur=4.0, x=.78, y=.48, tam=440),
    *est(11, "Código", "Estación once: el código y la salida"),
    ps([("laser", "Lote y fecha"), ("caja", "Paquetes"), ("tarima", "Tarimas"), ("camion", "Camiones")], ("Un láser le marca", -.1),
       ("suben a los camiones|fin", .4), ["Un láser le marca", "las latas se agrupan", "los paquetes en tarimas", "las tarimas suben"],
       nombre="pasos salida"),
    pv("Son embotelladores de la red de Coca-Cola", "tccc_logo", "La red de Coca-Cola", dur=3.6, x=.78, y=.45, tam=420),

    # ---------------------------------------------------------------- dentro de la lata
    pv("¿qué hay dentro de la lata", "monster_lata", "473 ml · EE.UU.", dur=3.6, x=.76, y=.50, tam=540),
    cf(160, "MG DE CAFEÍNA · LATA DE 473 ML (EE.UU.)", "160 MG", ("ciento sesenta miligramos de cafeína", -.3),
       ("cincuenta y cuatro gramos de azúcar", -.2), y=.84),
    cf(54, "GRAMOS DE AZÚCAR · LA MISMA LATA", "54 G", ("cincuenta y cuatro gramos de azúcar", -.2),
       ("cincuenta y cuatro gramos de azúcar|fin", 1.0), y=.84),
    pv("suele ser un polvo blanco", "cafeina_polvo", "Cafeína en polvo", dur=4.0, x=.76, y=.50, tam=500),
    pv("hecho en plantas químicas", "cafeina_molecula_clara", "C8H10N4O2", dur=3.4, x=.24, y=.40, tam=380),
    carr([("taurina_molecula_clara", "Taurina"), ("ginseng", "Ginseng"), ("guarana", "Guaraná")], ("su mezcla energética", -.1),
         ("vitaminas del grupo B|fin", .5), ["taurina", "ginseng", "guaraná"]),
    pv("Una norma de 2012", "nom218", "NOM-218 · 2012", dur=4.4, x=.76, y=.50, tam=520),
    mg(P.barras("CAFEÍNA · MG POR CADA 100 ML", [("Tope en México", 33), ("Monster de EE.UU.", 33.8)], "", decimales=1, resalta=1, w=1100),
       ("la fórmula de Estados Unidos trae", -.1), ("por un pelito|fin", .8), ["Una norma de 2012", "la fórmula de Estados Unidos trae"],
       y=.80, nombre="barras tope"),
    ps([("lata", "Máximo al día"), ("nino", "Menores de 12", "x"), ("copa", "Con alcohol", "x")], ("cuántas latas al día", -.2),
       ("ni mezclada con alcohol|fin", .5), ["cuántas latas al día", "niños menores de doce", "ni mezclada con alcohol"],
       nombre="pasos advertencias"),
    pv("contiene cafeína, evitar en niños", "sello_cafeina2", "NOM-051 · desde 2020", dur=3.6, x=.80, y=.35, tam=420),

    # ---------------------------------------------------------------- el corazón (tono sobrio; Anais: solo el clip de noticiero)
    pv("el tema que prometí", "electrocardiograma", "El corazón", dur=3.0, x=.76, y=.48, tam=480),
    ps([("presion", "Presión"), ("ecg", "Ritmo")], ("Su presión subió", -.2), ("en el electrocardiograma|fin", .5),
       ["Su presión subió", "el ritmo del corazón cambió"], titulo="Casi 1 litro en 1 hora · 2019", x=.30, y=.16, nombre="pasos estudio"),
    ps([("lata", "La bebida"), ("polvo", "Solo cafeína")], ("Otro estudio comparó", -.1), ("tal vez no es solo la cafeína|fin", .4),
       ["Otro estudio comparó", "la misma cantidad de cafeína sola"], titulo="Más efecto con la bebida",
       x=.30, y=.16, nombre="pasos estudio 2"),
    cf(7, "PARO CARDIACO · CLÍNICA MAYO 2024", "7 DE 144", ("Siete habían tomado", -.3),
       ("poco antes|fin", .8)),
    cf(200, "NACEN CON UN PROBLEMA DEL CORAZÓN", "1 DE CADA 200", ("alrededor de una de cada doscientas", -.2),
       ("la mayoría no lo sabe|fin", .6)),
    pv("llegó al Senado de Estados Unidos", "senado_eeuu", "Senado de EE.UU.", dur=3.0, x=.24, y=.45, tam=420),
    pv("los diputados aprobaron", "camara_diputados_mx", "Diputados · México, 2025", dur=4.0, x=.76, y=.45, tam=460),
    ps([("nino", "Menores de 18", "x")], ("prohibir la venta de estas bebidas", -.1), ("menores de dieciocho años|fin", .6),
       ["prohibir la venta de estas bebidas"], x=.24, y=.62, nombre="pasos prohibicion"),
    ps([("presion", "Presión"), ("ecg", "Ritmo"), ("corazon", "Corazón oculto"), ("copa", "Con alcohol")],
       ("El dato, sin exagerar", -.1), ("Pero tampoco es agua|fin", .3),
       ["sube la presión", "altera el ritmo", "un problema cardiaco oculto", "en mezclarla con alcohol"], titulo="El dato",
       nombre="pasos dato"),

    # ---------------------------------------------------------------- el negocio
    et("EL NEGOCIO", None, "Ahora, el negocio", dur=2.4, y=.82),
    pv("Coca-Cola y Monster anunciaron", "tccc_logo", "Coca-Cola", dur=3.6, x=.26, y=.42, tam=420),
    pv(("Coca-Cola y Monster anunciaron", .5), "monster_logo", "Monster", dur=3.1, x=.74, y=.42, tam=380),
    cf(2150, "17 % DE MONSTER · 2015", "$2,150 MILLONES", ("Coca-Cola pagó unos dos mil", -.1),
       ("Y luego intercambiaron marcas|fin", .3), prefijo="$"),
    pv("como NOS y Burn", "nos_lata", "NOS", dur=4.0, x=.20, y=.55, tam=380),
    pv("y Burn", "burn_lata", "Burn", dur=3.6, x=.40, y=.55, tam=380),
    pv("Incluida la marca con la que empezó todo", "hansens_lata", "Hansen's · hoy de Coca-Cola", dur=4.4, x=.76, y=.50, tam=480),
    cf(21, "DE MONSTER ES DE COCA-COLA", "~21 %", ("alrededor del veintiuno por ciento", -.2), ("una de cada cinco acciones|fin", .6)),
    ps([("camion", "Camiones"), ("tarima", "Bodegas"), ("lata", "Refrigeradores")], ("Fue la red", -.1),
       ("en todo el mundo|fin", .4), ["los camiones", "las bodegas", "y los refrigeradores"], nombre="pasos red"),
    pv("Arca Continental", "arca_logo", "Arca Continental", dur=3.6, x=.24, y=.48, tam=400),
    pv("y Coca-Cola FEMSA", "kof_logo", "Coca-Cola FEMSA", dur=3.6, x=.76, y=.48, tam=400),
    cf(8294, "VENTAS 2025 · DÓLARES", "$8,294 MILLONES", ("Monster vendió ocho mil", -.1), ("ochenta y siete mil millones", -.2),
       prefijo="$"),
    cf(87000, "LO QUE VALE LA EMPRESA · DÓLARES", "~$87,000 MILLONES", ("ochenta y siete mil millones", -.2),
       ("ochenta y siete mil millones|fin", .8), prefijo="$"),
    ps([("lata", "Una lata grande"), ("moneda", "~70 centavos")], ("Por cada lata grande que se vende", -.1),
       ("unos setenta centavos de dólar|fin", .5), ["Por cada lata grande", "unos setenta centavos"], nombre="pasos centavos"),
    ps([("bobina", "Aluminio")], ("es el precio del aluminio", -.3), ("es el precio del aluminio|fin", 1.0), ["es el precio del aluminio"],
       x=.24, y=.82, nombre="pasos aluminio"),
    cf(570, "PATROCINIOS Y MARKETING", "$570 MILLONES", ("unos quinientos setenta millones", -.2),
       ("los deportes extremos|fin", .3), prefijo="$"),
    pv("la UFC", "ufc_logo", "UFC", dur=3.0, x=.20, y=.60, tam=340),
    pv("MotoGP", "motogp_logo_clara", "MotoGP", dur=3.0, x=.40, y=.60, tam=340),
    pv("con la marca de Call of Duty", "monster_cod", "Monster × Call of Duty".replace("×", "y"), dur=4.0, x=.76, y=.50, tam=480),
    cf(650, "LATAS CON LA MARCA DE CALL OF DUTY · 3 MESES DE 2025", "650 MILLONES", ("seiscientos cincuenta millones de latas", -.2),
       ("la marca de Call of Duty|fin", .6), y=.84),
    pv("una marca llamada Bang", "bang_lata", "Bang", dur=4.4, x=.76, y=.50, tam=480),
    cf(293, "JURADO CONTRA BANG · 2022", "$293 MILLONES", ("un jurado ordenó a Bang", -.1),
       ("noventa y tres millones de dólares|fin", .8), prefijo="$"),
    mg(P.sellos(["QUEBRÓ"]), "Bang quebró", ("Bang quebró", 1.6), x=.74, y=.36, nombre="sello bang"),
    cf(362, "MONSTER COMPRA BANG · 2023", "$362 MILLONES", ("Monster compró lo que quedaba", -.1),
       ("Incluida su planta de Phoenix", -.1), prefijo="$"),
    pv("Incluida su planta de Phoenix", "phoenix_planta", "Phoenix, Arizona", dur=4.0, x=.76, y=.50, tam=520),
    mapa("eeuu_oeste", [xy("Phoenix@eeuu_oeste") + ("Phoenix · ex planta de Bang", "meta", None)],
         "una de las pocas fábricas propias", ("la fábrica de su rival|fin", .4), ["una de las pocas fábricas propias"],
         ventana=True, x=.28, y=.40, entrada="mesa"),

    # ---------------------------------------------------------------- mitos
    et("MITOS VS. DATOS", None, "Vamos a separarlos con datos", dur=2.6, y=.82),
    pv("el logo dice seis, seis, seis", "monster_logo", "¿666?", dur=4.6, x=.76, y=.48, tam=480),
    dict(tipo="pantalla", fn=_garra_666(), de=("No. El rumor dice", -.5), a=("no forman ese número en hebreo|fin", .4),
         marcas=["cada garra es una letra hebrea", "tres letras juntas"], entra=.25, sale=.3, nombre="garra 666", ver=3.0),
    pv("se descubrió en la bilis de un buey", "buey", "Un buey · 1827", dur=4.4, x=.76, y=.50, tam=480),
    pv("se fabrica en laboratorio", "taurina_molecula_clara", "Taurina de laboratorio", dur=3.4, x=.24, y=.42, tam=400),
    mg(P.sellos(["FALSO"]), ("Tampoco. La taurina", -.1), ("se fabrica en laboratorio|fin", .3), x=.50, y=.82, nombre="sello toros"),
    pv("con la palabra Monster", "monster_logo", "¿La palabra Monster?", dur=3.2, x=.24, y=.42, tam=360),
    pv("Vermonster", "vermonster", "Vermonster · Vermont", dur=4.6, x=.76, y=.50, tam=480),
    et("SE QUEDÓ EL NOMBRE", None, "la cerveza siguió llamándose", dur=3.0, y=.22),

    # ---------------------------------------------------------------- mapa completo
    mapa("atlantico", [xy("Corona@atlantico") + ("Corona · oficinas y sabores", "inicio", os.path.join(_PEG, "corona_sede.png")),
                       xy("Phoenix@atlantico") + ("Phoenix · ex planta de Bang", "paso", os.path.join(_PEG, "phoenix_planta.png")),
                       xy("Athy@atlantico") + ("Athy · sabor para Europa", "paso", None),
                       xy("Monterrey@atlantico") + ("México · camiones de Coca-Cola", "meta", None)],
         ("Hagamos el mapa completo", -.1), ("rumbo al refrigerador de la tienda|fin", .5),
         ["En California, en Corona", "En Arizona, en Phoenix", "En Irlanda, en Athy", "En México sale en los camiones"],
         titulo="Dónde se hace Monster", sub="Sabor propio; el llenado, de otros", ajuste=.8, entrada="desenrolla"),
    cf(130, "PAÍSES DONDE SE VENDE", "+130 PAÍSES", ("Una marca vendida en más de ciento treinta", -.1),
       ("casi todo lo demás|fin", .6), y=.84),

    # ---------------------------------------------------------------- cierre
    plano(None, ("piensa en todo lo que pasó", -.1), ("sin una gota de soldadura|fin", .5),
          marcas=["piensa en todo lo que pasó", "Un rollo de aluminio", "Un disco que se estiró", ("Un disco que se estiró", .6),
                  ("Un disco que se estiró", 1.1), ("Un disco que se estiró", 1.5), "Un sabor que salió", ("Un sabor que salió", 1.2),
                  ("Un carrusel que no", -.4), "Un carrusel que no", "Y una tapa que se cerró"], sub="Del rollo de aluminio al camión"),
    mg(P.trivia("¿Qué tiene más cafeína?", ["Una lata grande de Monster", "Un café de filtro grande", "Tienen lo mismo"],
                correcta=1, cabecera="TRIVIA · LA RESPUESTA"),
       ("La respuesta de la trivia", -.1), ("Un café de filtro grande de cafetería trae", 1.6),
       [("La respuesta de la trivia", 0), ("La respuesta de la trivia", .15), ("La respuesta de la trivia", .3), "la B."],
       y=.48, nombre="trivia respuesta"),
    mg(P.barras("CAFEÍNA · MG", [("Café de filtro grande", 310), ("Lata grande de Monster", 160)], "", decimales=0, resalta=0, w=1100),
       ("Un café de filtro grande de cafetería trae", 1.6), ("Casi el doble que la lata|fin", .5),
       ["Un café de filtro grande de cafetería trae", "Casi el doble"], y=.80, nombre="barras cafe"),
    pv("Un café de filtro grande de cafetería trae", "cafe_filtro", "Café de cafetería", dur=4.0, x=.76, y=.40, tam=440),
    mg(P.etiqueta("MÁS DE 300,000", "latas mientras veías"), "Y el contador de la esquina", ("más de trescientas mil latas|fin", .6),
       x=.58, y=.24, nombre="etiqueta contador final"),
    mg(P.etiqueta("¿QUÉ MARCA SIGUE?", "dímelo en los comentarios"), "dime cuál en los comentarios", ("dime cuál en los comentarios|fin", .4),
       x=.50, y=.24, nombre="etiqueta siguiente"),
    pv("Y suscríbete a Mil por Minuto", "logo_mpm", "Suscríbete", dur=4.6, x=.50, y=.50, tam=520),
] + _REF

FX = [f for f in FX if f]

ROTULOS = []
SFX = {
    "abrir_lata": ("Opening an aluminum soda can: sharp metal pop of the tab, then a crisp carbonation hiss, close and clean", 3),
    "golpe_metal": ("Heavy industrial metal clank, a factory press stamping once, short", 2),
    "maquina": ("Canning plant ambience, aluminum cans rattling on conveyor belts and machines humming, steady loop", 10),
    "servir": ("Energy drink poured from a can into a glass, fizzing carbonation bubbles, close", 4),
    "caja": ("Cash register ka-ching, bright and short", 2),
    "sello": ("Rubber stamp hitting paper hard, single thud", 1),
    "latido": ("Two slow heartbeats, deep and clean, medical", 2),
}
PISTAS = [dict(sfx="abrir_lata", en=("ese sonido cuando la abres|fin", -.05), vol=.75), dict(sfx="abrir_lata", en=("cuando abres la lata suena|fin", -.05), vol=.70)]
PISTAS += [dict(sfx="golpe_metal", en=f"Estación {n}", vol=.45) for n in
           ("uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "once")]
PISTAS += [dict(sfx="maquina", de="Estación uno: la bobina", a=("Vamos con una pregunta", -.3), vol=.10),
           dict(sfx="maquina", de="Estación seis: el sabor", a=("Ahora sí: ¿qué hay dentro", -.3), vol=.10),
           dict(sfx="servir", en="La bebida se carbonata", vol=.30),
           dict(sfx="latido", en="el tema que prometí: el corazón", vol=.35),
           dict(sfx="caja", en="dos mil ciento cincuenta millones", vol=.30), dict(sfx="caja", en="ocho mil doscientos noventa", vol=.28),
           dict(sfx="caja", en="trescientos sesenta y dos millones", vol=.28),
           dict(sfx="sello", en="Bang quebró", vol=.40), dict(sfx="sello", en="No. El rumor dice", vol=.40),
           dict(sfx="sello", en="Tampoco. La taurina", vol=.40), dict(sfx="sello", en="la empresa de los Hansen quebró", vol=.35)]
