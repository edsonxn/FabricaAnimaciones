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
import peg_anim as _PA   # 10-dic: sin vitral ni estampilla en este video (partían caras y productos: revisión fx hoja)
_PA.MARCOS_TODOS = tuple(m for m in _PA.MARCOS_TODOS if m not in ("vitral", "estampilla"))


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
# mpm_ferrero (10-dic-2026). Datos: investigacion.md (cada uno con fuente). Clips: _metraje_a/_b.json → busquedas.json → fuentes.json.
# Coordenadas de los mapas: mapas/lugares.json → mapas/xy.json («Lugar@mapa»), generados con _mapa_base.py.
# MENOS TEXTO, MÁS VISUAL (usuario 25-nov): nada encima del 3D salvo el contador y la placa «RECONSTRUCCIÓN»; listas = P.pasos.
# Animaciones nuevas (R48): 38 capas (3D, bombon3d.py) · 39 P.calendario · 40 P.piramide · 41 P.patente.
CAMARA = {}
FUNDIDO = {}

from PIL import Image as _Im, ImageDraw as _Dr
import json as _json

_AQUI = os.path.dirname(os.path.abspath(__file__))
_XY = _json.load(open(os.path.join(_AQUI, "mapas", "xy.json"), encoding="utf-8"))
_FALTAN = []


def xy(lugar):
    return tuple(_XY[lugar][1:])


def _hay(slug):
    if os.path.exists(os.path.join(_PEG, slug + ".png")):
        return True
    _FALTAN.append(slug)
    return False


def pvs(en, slug, titulo, **kw):
    """pv() que no entra si falta la imagen (queda anotada en _FALTAN; `chequeo` la reporta como promesa sin cumplir)."""
    return pv(en, slug, titulo, **kw) if _hay(slug) else None


# ---- TOMAS ATLAS 3D en diorama (pedido del usuario 10-dic): atlas/tomas/_lista.json {toma: [inicio, fin]} + atlas/render/<toma>.mp4.
# Mientras no exista el mp4, la toma no entra y lo 2D de esa ventana se queda; si existe, sin_atlas() quita lo 2D que se encima.
_LA = os.path.join(_AQUI, "atlas", "tomas", "_lista.json")
_ATL = _json.load(open(_LA, encoding="utf-8")) if os.path.exists(_LA) else {}
_ATL = {n: r for n, r in _ATL.items() if os.path.exists(os.path.join(_AQUI, "atlas", "render", n + ".mp4"))}


def sin_atlas(toma, fx):
    return None if toma in _ATL else fx


ESTACIONES = [("Avellanas", "avellana"), ("Horno", "tostador"), ("Barquillo", "oblea"), ("Crema", "olla"), ("Corazón", "avellana"),
              ("Cierre", "cierre"), ("Primera capa", "cortina"), ("Baño final", "cortina"), ("Frío", "frio"), ("Revisión", "ojo"),
              ("Papel dorado", "dorado"), ("Caja", "caja")]


def plano(activa, de, a, marcas=(), sub=None):
    """FIRMA: plano de la línea a pantalla completa (estación activa o recorrido con marcas)."""
    return dict(tipo="pantalla", fn=P.plano(ESTACIONES, activa, "Así se hace un Ferrero Rocher", sub=sub, pieza="bombon"),
                de=de, a=a, marcas=list(marcas), entra=.4, sale=.4, nombre=f"plano {activa}", ver=3.0)


def est(n, nombre, frase, dur_plano=2.6):
    return [plano(n - 1, (frase, -.15), (frase, dur_plano), sub=f"Estación {n} de 12 · {nombre} · dibujo didáctico")]


def et(texto, sub, de, dur=2.6, x=.50, y=.20):
    return mg(P.etiqueta(texto, sub), de, (de, dur), x=x, y=y, nombre="etiqueta " + texto.lower()[:18])


def cf(valor, titulo, texto, de, a, y=.17, x=.42, **kw):
    """Cifra clave, CHICA y contra el borde (nunca al centro)."""
    return mg(P.cifra(valor, titulo=titulo, texto=texto, w=kw.pop("w", 900), h=kw.pop("h", 280), **kw), de, a, x=x, y=y,
              nombre="cifra " + texto.lower()[:16])


def ps(items, de, a, marcas, titulo=None, x=.50, y=.84, nombre="pasos"):
    return mg(P.pasos(items, titulo), de, a, marcas, x=x, y=y, nombre=nombre)


def _placa(titulo, sub, color):
    """Placa chica abajo a la izquierda: de dónde es el clip, o RECONSTRUCCIÓN en el 3D (cada imagen por identidad)."""
    f1, f2 = P.fuente("b", 26, "Bold Condensed"), P.fuente("b", 19, "SemiBold Condensed")
    w = max(300, min(620, int(15 * max(len(titulo), len(sub or "")) + 60)))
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


# ESCENAS 3D: nucleo/bombon3d.py (arcilla) → tres_d/<toma>.mp4. Mientras no exista el archivo, el FX no entra.
def tres_d(toma, de, a, desde=0.0):
    ruta = os.path.join(_AQUI, "tres_d", f"{toma}.mp4")
    if not os.path.exists(ruta):
        _FALTAN.append("3d:" + toma)
        return []
    return [dict(tipo="video", ruta=ruta, de=de, a=a, desde=desde, recorte=0.0, entra=.25, sale=.25, nombre=f"3d {toma}"),
            dict(tipo="mg", fn=_placa("RECONSTRUCCIÓN 3D", "con las patentes de la empresa · no es la planta", "ref"),
                 de=de, a=a, x=.20, y=.935, sale=.06, nombre="placa 3d " + toma, ver=1.0)]


# placas de los clips que NO son de la línea de Rocher (se llenan con lo que trajo el metraje)
_PLACAS = {
    "i-46J2c3nbw": ("FERRERO · ALBA, ITALIA", "visita de Marcello Ascani, 2026", "real"),
    "TNl9diGdyPo": ("FERRERO · PLANTAS DE EE.UU.", "otras líneas de la empresa · Business Insider", "ref"),
    "10h1-OgwpmU": ("FERRERO · BRANTFORD, CANADÁ", "otra planta de la empresa", "ref"),
}
_fp = os.path.join(_AQUI, "fuentes.json")
_fu = _json.load(open(_fp, encoding="utf-8")) if os.path.exists(_fp) else {}
_EXJ = _json.load(open(os.path.join(_AQUI, "_extra.json"), encoding="utf-8")) if os.path.exists(os.path.join(_AQUI, "_extra.json")) else {}
_SIN_PLACA = {f"scene-{int(b):03d}" for b in _EXJ if str(b).isdigit()}   # beats armados con pedazos: placa por pedazo
_REF = [dict(tipo="mg", fn=_placa(*_PLACAS[v["video"]]), de=k, a=k + ":fin", x=.18, y=.935, sale=.06, nombre="placa " + k, ver=1.0)
        for k, v in sorted(_fu.items()) if k.startswith("scene-") and v.get("video") in _PLACAS and k not in _SIN_PLACA]

# 24 millones al día en Alba en plena temporada (The Guardian, 2015) ÷ 86 400 s = 277,8 por segundo
ESTRELLA_CONTADOR = 24e6 / 86400
REPARTO = [39 / 9] * 9 + [61 / 3] * 3        # 61 % de las ventas en oct-dic (The Guardian 2015); el resto, parejo (didáctico)

FX = [
    # ---------------------------------------------------------------- firma: contador (todo el video hasta el cierre)
    mg(P.contador_produccion(ESTRELLA_CONTADOR, "ROCHER", "SALIERON DE UNA SOLA PLANTA, EN PLENA TEMPORADA, DESDE QUE EMPEZÓ ESTE VIDEO",
                             nota="24 millones al día en Alba en temporada alta entre los segundos del día"),
       0, ("esa planta sacó más de doscientos mil Rocher|fin", .6), x=.855, y=.085, nombre="contador rocher", ver=1.0),

    # ---------------------------------------------------------------- gancho
    *tres_d("capas_g", 0, ("Y adentro, una avellana entera|fin", .15)),
    mg(P.calendario(REPARTO, pausa=(5, 6, 7), nota="Alemania"), ("De cada diez Ferrero Rocher", -.1),
       ("la propia empresa lo saca de las tiendas|fin", .5), ["De cada diez Ferrero Rocher", "seis se venden en los últimos",
                                                             "cuando llega el verano"], y=.64, nombre="calendario gancho"),
    ps([("camara", "Cámaras", "x"), ("celular", "Celulares", "x"), ("libreta", "Libretas", "x")], ("casi nunca deja entrar cámaras", -.2),
       ("Ni una libreta|fin", .3), ["casi nunca deja entrar cámaras", "Ni celulares", "Ni una libreta"], titulo="Planta de Alba", nombre="pasos sin camaras"),
    ps([("patente", "Patentes"), ("caja", "Etiqueta"), ("personas", "Testigos")], ("sus patentes", -.2),
       ("lo que contaron los pocos que entraron|fin", .2), ["sus patentes", "su etiqueta", "lo que contaron los pocos"], nombre="pasos fuentes"),
    *tres_d("tostador", ("Un horno de treinta y cinco metros", -.1), ("Un horno de treinta y cinco metros|fin", .1), desde=4.0),
    *tres_d("placa", ("Una hoja de barquillo llena de medias esferas", -.1), ("Una hoja de barquillo llena de medias esferas|fin", .1), desde=6.0),
    sin_atlas("at_gancho", cf(25, "AVELLANAS DEL MUNDO", "1 DE CADA 4", ("Una de cada cuatro avellanas del mundo", -.1),
       ("Una de cada cuatro avellanas del mundo|fin", .4), y=.80)),
    sin_atlas("at_gancho", pvs(("Y un gobierno entero investigando", -.1), "rekabet_logo", "Turquía investiga", dur=3.4, x=.76, y=.45, tam=420)),
    plano(None, ("Abrimos el papel dorado", -.1), ("Y mira la esquina", -.1), sub="12 estaciones, de la avellana a la caja"),
    et("MIRA LA ESQUINA", None, "Y mira la esquina", dur=2.8, x=.58, y=.24),

    # ---------------------------------------------------------------- origen
    sin_atlas("at_alba", mapa("italia", [xy("Alba@italia") + ("Alba, Piamonte · 1946", "meta", None)], "Todo empieza en Alba",
         ("un pueblo del norte de Italia, en 1946|fin", .2), ["Todo empieza en Alba"], ventana=True, x=.30, y=.40, entrada="foco")),
    sin_atlas("at_alba", ps([("grano", "Cacao: un lujo")], ("el cacao es un lujo", -.4), ("el cacao es un lujo|fin", 1.2), ["el cacao es un lujo"],
       x=.74, y=.82, nombre="pasos cacao")),
    pvs("Un pastelero, Pietro Ferrero", "pietro_ferrero", "Pietro Ferrero", dur=4.6, x=.86, y=.50, tam=440),
    sin_atlas("at_alba", pvs("lo que sobra son avellanas", "avellana", "Avellanas del Piamonte", dur=3.2, x=.26, y=.46, tam=420)),
    sin_atlas("at_alba", ps([("avellana", "Avellana"), ("grano", "Cacao"), ("caja", "Barra dulce")], ("Mezcla avellana con un poco de cacao", -.1),
       ("una barra de pasta dulce|fin", .3), ["Mezcla avellana", "con un poco de cacao", "una barra de pasta dulce"], nombre="pasos pasta")),
    pvs("un personaje del carnaval", "gianduja_cara", "Gianduja · carnaval del Piamonte", dur=3.6, x=.74, y=.46, tam=420, marco="polaroid"),
    ps([("dorado", "Papel brillante")], ("la envuelve en papel de aluminio", -.2), ("la envuelve en papel de aluminio|fin", 1.0),
       ["la envuelve en papel de aluminio"], x=.26, y=.82, nombre="pasos papel"),
    *tres_d("dorado", ("Guarda ese detalle del papel brillante", -.1), ("Su hijo Michele", -.15), desde=.2),   # clip 14 malo (revisión)
    et("GUARDA ESTE DATO", "el papel brillante", "Guarda ese detalle del papel brillante", dur=2.6, y=.22),
    pvs("Su hijo Michele", "michele_ferrero", "Michele Ferrero", dur=4.4, x=.52, y=.66, tam=380, marco="polaroid"),
    mg(P.linea_tiempo("DE ALBA AL MUNDO", [("1946", "Pasta de avellana"), ("1964", "Nutella"), ("1982", "Ferrero Rocher")]),
       ("en 1964 sale el primer frasco", -.2), ("significa roca|fin", .4), ["en 1964 sale el primer frasco", ("en 1964 sale", .2),
                                                                           "Y en 1982 llega a las tiendas"], y=.82, nombre="linea origen"),
    pvs("el primer frasco de Nutella", "nutella_frasco", "Nutella · 1964", dur=3.0, x=.74, y=.40, tam=400),
    pvs("los chocolates Kinder", "kinder_barra", "Kinder", dur=3.6, x=.20, y=.40, tam=360, marco="polaroid"),
    pvs("los Tic Tac", "tic_tac", "Tic Tac", dur=3.2, x=.42, y=.40, tam=300),
    pvs("el huevo Kinder Sorpresa", "kinder_sorpresa", "Kinder Sorpresa", dur=3.0, x=.64, y=.40, tam=320),
    pvs("la esfera dorada", "rocher", "Ferrero Rocher · 1982", dur=5.2, x=.74, y=.38, tam=520),
    et("ROCHER: ROCA", "en francés", "significa roca", dur=2.6, x=.32, y=.22),
    pvs("la gruta de Lourdes", "lourdes_gruta", "Gruta de Lourdes, Francia", dur=4.4, x=.72, y=.46, tam=520),
    sin_atlas("at_lourdes", mg(P.sellos(["SE CUENTA"], pie="VERSIÓN NO OFICIAL"), ("Se cuenta que el nombre", -.1), ("Se cuenta que el nombre", 2.6),
       x=.24, y=.36, nombre="sello se cuenta")),
    pvs("Michele era tan devoto", "michele_ferrero", "Michele Ferrero (1925-2015)", dur=4.0, x=.26, y=.46, tam=440),
    et("14 DE FEBRERO", "San Valentín · 2015", "Un 14 de febrero", dur=3.6, y=.22),
    pil([("pietro_ferrero", "Pietro"), ("michele_ferrero", "Michele"), ("giovanni_ferrero", "Giovanni")],
        ("La empresa sigue siendo de la familia", -.1), ("Giovanni Ferrero. Antes de entrar", .2),
        ["La empresa sigue siendo de la familia", "Nunca ha salido a la bolsa", "Y arriba de todo está su hijo"], "familia", x=.70, y=.50)
    if all(_hay(s) for s in ("pietro_ferrero", "michele_ferrero", "giovanni_ferrero")) else None,

    # ---------------------------------------------------------------- suscripción
    pvs("casi nadie de los que ven Mil por Minuto", "logo_mpm", "Mil por Minuto", dur=4.0, x=.84, y=.80, tam=380),
    mg(P.etiqueta("SUSCRÍBETE", "es gratis"), "suscríbete. Es gratis", ("abrir la siguiente fábrica|fin", .3), x=.50, y=.80,
       nombre="etiqueta suscribete"),
    pvs("Ponte la cofia", "cofia", "La cofia", dur=3.0, x=.74, y=.44, tam=420),
    sin_atlas("at_planta", mg(P.sellos(["SIN RELOJ", "SIN ANILLOS", "SIN CELULAR"], pie="REGLAS DE PLANTA"), ("Sin reloj", -.1), ("y sin celular|fin", .6),
       x=.34, y=.40, nombre="sellos planta")),

    # ---------------------------------------------------------------- la línea: estaciones 1-6
    *est(1, "Avellanas", "Estación uno: las avellanas"),
    ps([("avellana", "Chica", "x"), ("avellana", "Justa"), ("avellana", "Grande", "x")], ("separarlas por tamaño", -.3),
       ("el bocado ya no cruje igual|fin", .3), ["separarlas por tamaño", "La del centro tiene que medir", "Si es más grande"],
       titulo="Calibre", nombre="pasos calibre"),
    *est(2, "Horno", "Estación dos: el horno"),
    *tres_d("tostador", ("Estación dos: el horno", 2.5), ("Haz la cuenta", -.1), desde=0.0),
    dict(tipo="pantalla", fn=P.plano(ESTACIONES, 1, "Así se hace un Ferrero Rocher", sub="Estación 2 de 12 · Horno · 35 metros", pieza="bombon"),
         de=("Haz la cuenta", -.15), a=("lista para durar fresca en la caja|fin", .2), entra=.3, sale=.4, nombre="plano horno largo", ver=3.0),   # clips 28-29 malos
    mg(P.cuenta(["35 METROS DE HORNO", "A 1 METRO POR MINUTO"], "UNOS 35 MINUTOS ADENTRO", titulo="LA CUENTA"), ("Haz la cuenta", -.1),
       ("treinta y cinco minutos ahí dentro|fin", .8), ["Haz la cuenta", ("Haz la cuenta", .5), "treinta y cinco minutos ahí dentro"],
       x=.30, y=.46, nombre="cuenta horno"),
    # (pasos tostado fuera: se encimaba con «plano horno largo», que ya cubre esa frase)
    ps([("avellana", "Enteras: al centro"), ("molino", "Picadas o molidas")], ("Las avellanas enteras más parejas", -.1),
       ("terminan picadas o molidas|fin", .4), ["Las avellanas enteras más parejas", "Las demás terminan"], nombre="pasos enteras"),
    *est(3, "Barquillo", "Estación tres: el barquillo"),
    et("EL TRUCO", None, "aquí está el truco", dur=2.6, y=.22),
    mg(P.patente("PATENTE EP 1433384 · 2002"), ("En una patente de la empresa se ve", -.1), ("Como una caja de huevos, pero de oblea", 1.6),
       ["la masa se hornea en una placa", "y sale una hoja crujiente", "Como una caja de huevos"], x=.50, y=.52, nombre="patente",
       ver=3.0),
    *est(4, "Crema", "Estación cuatro: la crema"),
    *tres_d("placa", ("Estación cuatro: la crema", 2.5), ("Y aquí hay un problema de ingeniería", -.1), desde=1.2),
    ps([("agua", "Agua", "x"), ("oblea", "Oblea blanda", "x")], ("el barquillo odia la humedad", -.2), ("la oblea estaría blanda|fin", .2),
       ["el barquillo odia la humedad", "la oblea estaría blanda"], nombre="pasos humedad"),
    ps([("olla", "Crema casi sin agua"), ("cortina", "Orillas con chocolate")], ("Por eso la crema es grasa", -.1),
       ("se sellan con chocolate|fin", .4), ["Por eso la crema es grasa", "las orillas se sellan"], nombre="pasos sellado"),
    et("PATENTE DE 1981", "crema sin agua, orillas selladas", "Otra patente de la empresa", dur=3.6, y=.22),
    *est(5, "Corazón", "Estación cinco: el corazón"),
    *tres_d("placa", ("Estación cinco: el corazón", 2.5), ("Estación seis", -.1), desde=5.6),
    *est(6, "Cierre", "Estación seis"),
    *tres_d("cierre", ("Estación seis", 2.5), ("Se recorta lo que sobra, y quedan las bolas|fin", .3)),

    # ---------------------------------------------------------------- trivia
    mg(P.trivia("¿Cuántas personas trabajan a la vez en la línea principal de Rocher en Alba?", ["64", "640", "1,200"]),
       ("Pregunta rápida", -.1), ("antes de que te la diga|fin", .6), ["sesenta y cuatro", "seiscientas cuarenta", "mil doscientas"],
       y=.48, nombre="trivia pregunta"),

    # ---------------------------------------------------------------- la línea: estaciones 7-12
    *est(7, "Primera capa", "Estación siete: la primera capa"),
    *tres_d("bano", ("Estación siete: la primera capa", 2.5), ("Estación ocho", -.1), desde=1.6),
    *est(8, "Baño final", "Estación ocho"),
    *tres_d("bano", ("Estación ocho", 2.5), ("Y ese chocolate también lo controla", -.1), desde=7.2),
    pvs("abrió su propia fábrica de chocolate en 2024", "bloomington_planta", "Bloomington, Illinois · 2024", dur=4.6, x=.74, y=.58, tam=440),
    *est(9, "Frío", "Estación nueve"),
    *est(10, "Revisión", "Estación diez: la revisión"),
    cf(2000, "CATADORES CERTIFICADOS EN LA EMPRESA", "+2,000", ("más de dos mil catadores", -.2), ("exactamente como debe|fin", .3), y=.80),
    *est(11, "Papel dorado", "Estación once: el papel dorado"),
    *tres_d("dorado", ("Estación once: el papel dorado", 2.5), ("¿Te acuerdas del papel de aluminio", -.1), desde=.6),
    mg(P.linea_tiempo("EL PAPEL QUE BRILLA", [("1946", "Papel de aluminio"), ("1982", "Papel dorado")], w=1100),
       ("¿Te acuerdas del papel de aluminio", -.1), ("que brille antes de que lo pruebes|fin", .4),
       ["¿Te acuerdas del papel de aluminio", "Es el mismo instinto"], y=.82, nombre="linea papel"),
    *est(12, "Caja", "Estación doce: la caja"),
    pvs("La de dieciséis", "rocher_caja16", "Caja de 16", dur=3.4, x=.22, y=.48, tam=380),
    pvs("la pirámide de Navidad", "rocher_piramide", "La de Navidad", dur=3.6, x=.74, y=.48, tam=440),
    et("SE VENDE CON LA VISTA", None, "este bombón se vende con la vista", dur=2.8, y=.22),
    cf(12.5, "LO QUE PESA UN FERRERO ROCHER", "12.5 GRAMOS", ("pesa doce gramos y medio", -.3), ("más de la cuarta parte es avellana", -.5),
       decimales=1, y=.80),
    mg(P.barras("UN ROCHER · GRAMOS", [("Todo el bombón", 12.5), ("Avellana", 3.5)], " g", decimales=1, resalta=1, w=1000),
       ("más de la cuarta parte es avellana", -.2), ("unos tres gramos y medio|fin", .8), ["más de la cuarta parte", "unos tres gramos y medio"],
       y=.80, nombre="barras avellana"),
    ps([("avellana", "1"), ("avellana", "2"), ("avellana", "3"), ("avellana", "Y más")], ("más de tres avellanas en total", -.6),
       ("más de tres avellanas en total|fin", 1.0), ["más de tres avellanas", ("más de tres avellanas", .3), ("más de tres avellanas", .6),
                                                    ("más de tres avellanas", .9)], nombre="pasos tres avellanas"),
    mg(P.piramide(6, [("24,000,000", "AL DÍA · PLENA TEMPORADA · 2015"), ("16,700", "POR MINUTO"), ("17 VECES", "MIL POR MINUTO SE QUEDA CORTO")]),
       ("Ahora, la escala", -.1), ("se quedaría corto casi diecisiete veces|fin", 1.0),
       ["Ahora, la escala", "hasta veinticuatro millones al día", "unos dieciséis mil setecientos por minuto", "casi diecisiete veces"],
       x=.50, y=.52, nombre="piramide escala", ver=3.0),
    mg(P.barras("PIEZAS AL DÍA EN ALBA · MILLONES", [("2015 · plena temporada", 24), ("2024 · en total", 12)], "", decimales=0, resalta=0,
                w=1100), ("En otra visita, en 2024", -.1), ("son millones, todos los días|fin", .4), ["En otra visita", "doce millones de piezas"],
       y=.80, nombre="barras visitas"),
    et("¿CUÁNTOS? AL FINAL", None, "Cuánta, exactamente, te lo digo al final", dur=2.8, y=.22),

    # ---------------------------------------------------------------- temporada
    pvs("Porque el Rocher casi no se compra para uno", "rocher", "Se regala", dur=4.0, x=.74, y=.46, tam=460),
    mg(P.calendario(REPARTO, pct_txt="61 %"), ("Por eso seis de cada diez", -.1), ("entre octubre y diciembre|fin", .6),
       ["Por eso seis de cada diez", "entre octubre y diciembre"], y=.66, nombre="calendario ventas"),
    mg(P.calendario(REPARTO, altos=(), pausa=(5, 6, 7), nota="Alemania"), ("Y luego está el verano", -.1), ("su pausa de verano|fin", .6),
       ["Y luego está el verano", ("Y luego está el verano", .3), "el Rocher desaparece de los anaqueles"], y=.66, nombre="calendario pausa"),
    pvs("el calor puede cambiar el sabor", "termometro_calor", "El calor", dur=3.4, x=.24, y=.44, tam=380, marco="polaroid"),
    pvs("en el camión o en la bodega", "camion_refrigerado", "Sin frío garantizado", dur=3.6, x=.74, y=.44, tam=440),
    et("MEJOR NO VENDERLO", None, "Prefieren no venderlo a venderlo derretido", dur=3.0, y=.22),
    ps([("frio", "Fin de agosto")], ("Regresa a finales de agosto", -.2), ("la pone el termómetro|fin", .5),
       ["Regresa a finales de agosto"], x=.24, y=.82, nombre="pasos regresa"),
    et("1993 · REINO UNIDO", "la fiesta del embajador", "En Reino Unido, en 1993", dur=3.6, y=.22),
    et("DE LOS MEJORES ANUNCIOS", "de la televisión británica", "entre los mejores anuncios", dur=3.4, y=.22),
    pvs("nada menos que Luis Miguel", "luis_miguel_cara", "Luis Miguel", dur=4.6, x=.74, y=.46, tam=460),
    ps([("caja", "Parece caro"), ("moneda", "Cabe en el carrito")], ("un regalo que parece caro", -.2), ("el carrito del súper|fin", .4),
       ["un regalo que parece caro", "cabe en el carrito"], nombre="pasos regalo"),

    # ---------------------------------------------------------------- la avellana
    ps([("avellana", "Esta empresa"), ("avellana", "El resto", "x"), ("avellana", "El resto", "x"), ("avellana", "El resto", "x")],
       ("una de cada cuatro avellanas que se cosechan", -.3), ("se cosechan en el mundo|fin", .6),
       ["una de cada cuatro avellanas", ("una de cada cuatro avellanas", .25), ("una de cada cuatro avellanas", .5),
        ("una de cada cuatro avellanas", .75)], titulo="1 de cada 4", nombre="pasos una de cuatro"),
    sin_atlas("at_turquia", mapa("turquia", [xy("Samsun@turquia") + ("Samsun", "paso", None), xy("Ordu@turquia") + ("Ordu", "paso", None),
                     xy("Giresun@turquia") + ("Giresun · capital de la avellana", "meta", None), xy("Trabzon@turquia") + ("Trabzon", "paso", None)],
         ("Y la mayoría sale de un solo país", -.1), ("Cuando un comprador es tan grande", -.2),
         ["un solo país: Turquía", "Negro se produce", ("Negro se produce", .8), ("Negro se produce", 1.6)],
         titulo="Costa del Mar Negro", sub="~6 de cada 10 avellanas del planeta", ajuste=.85, entrada="desenrolla")),
    sin_atlas("at_turquia", pvs("la autoridad de competencia de Turquía", "rekabet_logo", "Autoridad de competencia · Turquía", dur=4.0, x=.74, y=.42, tam=440)),
    mg(P.linea_tiempo("EL CASO EN TURQUÍA", [("2022", "Abre la investigación"), ("2024", "Cierra con condiciones")], w=1100),
       ("En 2022, la autoridad", -.1), ("El caso se cerró en 2024 con condiciones|fin", .6), ["En 2022, la autoridad", "El caso se cerró en 2024"],
       y=.82, nombre="linea turquia"),
    ps([("moneda", "Precio de referencia"), ("tarima", "Tope de compra")], ("la empresa no puede pagar menos", -.1),
       ("cien mil toneladas por temporada|fin", .2), ["no puede pagar menos", "no puede comprar más"], nombre="pasos condiciones"),
    cf(100000, "TOPE DE COMPRA POR TEMPORADA", "100,000 TONELADAS", ("no puede comprar más de cien mil", -.1),
       ("cien mil toneladas por temporada|fin", 1.0), y=.20),
    et("2019", "reportajes en Turquía", "Y hay una parte más incómoda", dur=3.4, y=.22),
    pvs("se alió con la Organización", "oit_logo", "Organización Internacional del Trabajo", dur=4.2, x=.50, y=.72, tam=380),
    cf(97, "AVELLANAS RASTREABLES HASTA EL AGRICULTOR · SEGÚN LA EMPRESA", "97 %", ("el noventa y siete por ciento", -.2),
       ("hasta el agricultor que las cosechó|fin", .6), y=.80),
    et("2014", "compra una procesadora turca", "compró una procesadora de avellana", dur=3.2, y=.22),
    cf(4000, "HECTÁREAS DE AVELLANO PROPIAS EN CHILE", "+4,000 HECTÁREAS", ("más de cuatro mil hectáreas", -.2),
       ("más de cuatro mil hectáreas|fin", 1.0), y=.80),
    ps([("frio", "Heladas 2025"), ("moneda", "Precio al doble")], ("después de unas heladas en Turquía", -.2), ("se duplicó en unos meses|fin", .5),
       ["después de unas heladas", "se duplicó en unos meses"], nombre="pasos heladas"),
    peg(("un espectador nos escribió", -.2), "com_Ugw07WmpkID243H_EOd4AaABAg", "", dur=7.0, x=.32, y=.34, tam=760)
    if _hay("com_Ugw07WmpkID243H_EOd4AaABAg") else None,
    et("UN PRECIO Y UN CONTRATO", None, "fue por un precio y un contrato", dur=2.6, y=.80),

    # ---------------------------------------------------------------- el negocio
    et("EL DINERO", None, "Ahora, el dinero", dur=2.4, y=.82),
    pvs("el grupo Ferrero facturó", "ferrero_logo", "Grupo Ferrero", dur=3.6, x=.74, y=.42, tam=420),
    cf(19300, "FACTURACIÓN · SEP-2024 A AGO-2025", "19,300 MILLONES DE EUROS", ("el grupo Ferrero facturó", -.1),
       ("trescientos millones de euros|fin", .8), y=.20),
    ps([("personas", "48,697 empleados"), ("planta", "36 plantas")], ("Tiene casi cuarenta y nueve mil empleados", -.1),
       ("Y eso es solo una parte", -.1), ["casi cuarenta y nueve mil empleados", "y treinta y seis plantas"], nombre="pasos tamano"),
    mg(P.barras("FACTURACIÓN · MILLONES DE EUROS", [("Grupo · 36 plantas", 19300), ("Todo · 64 plantas", 22300)], "", decimales=0,
                resalta=1, w=1200), ("Arriba hay otra empresa de la familia", -.1), ("sesenta y cuatro plantas|fin", .6),
       ["Arriba hay otra empresa", "sumando, son veintidós mil"], y=.80, nombre="barras holding"),
    pvs("de un solo hombre", "giovanni_ferrero", "Giovanni Ferrero", dur=5.0, x=.74, y=.46, tam=500, marco="polaroid"),
    cf(48000, "FORTUNA DE GIOVANNI FERRERO · DÓLARES", "~$48,000 MILLONES", ("Su fortuna ronda", -.1), ("más ricos de Italia|fin", .5),
       prefijo="$", y=.80, x=.40),
    mg(P.linea_tiempo("LO QUE HA COMPRADO", [("2018", "Dulces de Nestlé EE.UU."), ("2019", "Galletas de Kellogg"),
                                              ("2025", "Cereales WK Kellogg")]),
       ("En 2018 se quedó con los dulces", -.1), ("tres mil cien millones|fin", .6),
       ["En 2018 se quedó con los dulces", "En 2019, con las galletas", "Y en 2025, con los cereales"], y=.82, nombre="linea compras"),
    pvs("los dulces de Nestlé en Estados Unidos", "butterfinger", "Dulces de Nestlé EE.UU.", dur=3.6, x=.22, y=.40, tam=360),
    pvs("con las galletas de Kellogg", "keebler", "Galletas Keebler", dur=3.4, x=.50, y=.40, tam=360),
    pvs("con los cereales de WK Kellogg", "wk_kellogg", "WK Kellogg", dur=3.6, x=.78, y=.40, tam=360),
    et("3.ª DULCERA DE EE.UU.", None, "la tercera dulcera más grande", dur=3.2, y=.22),
    cf(30, "DEL MERCADO DE CHOCOLATES EN MÉXICO · SEGÚN LA EMPRESA", "~30 %", ("treinta por ciento del mercado", -.2),
       ("del mercado de chocolates|fin", 1.2), y=.20),
    mapa("mundo", [xy("Iturbide@mundo") + ("San José Iturbide, Gto.", "meta", None)], "Tiene una planta en San José Iturbide",
         ("desde hace más de diez años|fin", .3), ["Tiene una planta en San José Iturbide"], ventana=True, x=.28, y=.40, entrada="mesa"),
    pvs("desde hace más de diez años", "iturbide_planta", "Planta de Guanajuato", dur=3.4, x=.74, y=.44, tam=460),
    ps([("frasco", "Nutella"), ("caja", "Kinder")], ("Ahí hace Kinder y Nutella", -.1), ("toneladas al año|fin", .4),
       ["Ahí hace Kinder", "y Nutella"], titulo="+35,000 t al año", nombre="pasos iturbide"),
    mg(P.sellos(["IMPORTADO"], pie="FERRERO ROCHER EN MÉXICO"), ("Pero no Rocher", -.1), ("viene importado|fin", 1.0), x=.74, y=.38,
       nombre="sello importado"),
    pvs("Una caja grande de treinta y dos piezas", "rocher_caja32", "Caja de 32", dur=4.0, x=.74, y=.44, tam=460),
    mg(P.cuenta(["CAJA DE 32 PIEZAS: ~$390", "÷ 32 = ~$12 POR BOMBÓN", "ENTRE 12.5 GRAMOS CADA UNO"], "CASI $1,000 EL KILO", titulo="LA CUENTA"),
       ("sale en unos trescientos noventa pesos", -.2), ("casi mil pesos el kilo|fin", 1.0),
       ["sale en unos trescientos noventa pesos", "Más o menos doce pesos por bombón", "Doce pesos por doce gramos", "casi mil pesos el kilo"],
       x=.30, y=.46, nombre="cuenta precio"),

    # ---------------------------------------------------------------- mitos
    et("MITOS VS. DATOS", None, "Vamos a separarlos con datos", dur=2.6, y=.82),
    mg(P.sellos(["7 CAPAS: NO"], pie="NADIE EN LA EMPRESA DA ESE NÚMERO"), ("Nadie en la empresa da ese número", -.1),
       ("Nadie en la empresa da ese número|fin", .4), x=.50, y=.40, nombre="sello siete capas"),
    *tres_d("capas", ("Lo que sí se puede contar son cinco partes", -.2), ("el baño final de chocolate con leche#2|fin", .4)),
    mg(P.ingredientes(["chocolate con leche", "avellanas", "azúcar", "aceite de palma", "harina de trigo", "suero de leche",
                       "cacao magro", "emulsionantes", "gasificante", "sal", "vainillina"], resalta=(3,)),
       ("¿lleva aceite de palma", -.1), ("está en la lista de ingredientes|fin", .8), ["Sí, está en la lista", ("Sí, está en la lista", .4)],
       x=.30, y=.48, nombre="ingredientes palma"),
    pvs("¿la avellana del centro siempre es entera", "avellana", "Una entera", dur=3.6, x=.74, y=.46, tam=420),
    plano(0, ("Por eso las separan por medida", -.1), ("desde la primera estación|fin", .3), sub="Estación 1 de 12 · Avellanas"),
    mg(P.sellos(["IMITACIÓN"], pie="CHINA · GANÓ FERRERO EN 2008"), ("En China, la empresa pasó", -.1), ("y ganó en 2008|fin", .6),
       x=.70, y=.38, nombre="sello imitacion"),
    cf(300000, "ROCHER FALSOS EN UNA FÁBRICA · CHINA, 2017", "300,000", ("trescientos mil Rocher falsos", -.3),
       ("trescientos mil Rocher falsos|fin", 1.0), y=.80),
    et("SOLO ALGUNOS PAÍSES", "como Alemania", "La pausa de verano es de algunos países", dur=3.6, y=.22),

    # ---------------------------------------------------------------- mapa completo
    mapa("mundo", [xy("Alba@mundo") + ("Alba · la planta más grande", "inicio", os.path.join(_PEG, "alba_planta.png")
                                       if os.path.exists(os.path.join(_PEG, "alba_planta.png")) else None),
                   xy("Belsk@mundo") + ("Polonia · también hace Rocher", "paso", None),
                   xy("Brantford@mundo") + ("Brantford, Canadá · Rocher para Norteamérica", "paso", None),
                   xy("Giresun@mundo") + ("Turquía · avellanas", "paso", None),
                   xy("Chile@mundo") + ("Chile · fincas propias", "paso", None),
                   xy("Bloomington@mundo") + ("Illinois · fábrica de chocolate", "paso", None),
                   xy("Iturbide@mundo") + ("Guanajuato · Kinder y Nutella", "meta", None)],
         ("Hagamos el mapa completo", -.1), ("justo a tiempo para diciembre|fin", .3),
         ["En Italia, en Alba", "En Polonia", "y en Canadá", "En Turquía, en la costa", "Y en Chile, sus propias", "En Illinois",
          "Y en Guanajuato"], titulo="Dónde se hace un Ferrero Rocher", sub="y de dónde viene lo que lleva", ajuste=.85, entrada="pliegue"),

    # ---------------------------------------------------------------- cierre
    plano(None, ("piensa en todo lo que pasó", -.1), ("La respuesta de la trivia", -.3),
          marcas=["piensa en todo lo que pasó", "Una avellana que viajó", "Media hora en un horno", "Una hoja de barquillo",
                  ("Una hoja de barquillo", .7), ("Una hoja de barquillo", 1.3), "que se cerró como caja", "Dos baños de chocolate",
                  ("Dos baños de chocolate", .6), ("Dos baños de chocolate", 1.1), "Y un papel dorado", ("Y un papel dorado", 1.4)],
          sub="De la avellana a la caja dorada"),
    mg(P.trivia("¿Cuántas personas trabajan a la vez en la línea principal de Rocher en Alba?", ["64", "640", "1,200"], correcta=0,
                cabecera="TRIVIA · LA RESPUESTA"),
       ("La respuesta de la trivia", -.1), ("para revisar, no para fabricar|fin", .6),
       [("La respuesta de la trivia", 0), ("La respuesta de la trivia", .15), ("La respuesta de la trivia", .3), "la A."],
       y=.48, nombre="trivia respuesta"),
    mg(P.etiqueta("MÁS DE 200,000", "Rocher mientras veías"), "Y el contador de la esquina", ("más de doscientos mil Rocher|fin", .6),
       x=.58, y=.24, nombre="etiqueta contador final"),
    mg(P.etiqueta("¿QUÉ MARCA SIGUE?", "dímelo en los comentarios"), "dime cuál en los comentarios", ("dime cuál en los comentarios|fin", .4),
       x=.50, y=.24, nombre="etiqueta siguiente"),
    pvs("Y suscríbete a Mil por Minuto", "logo_mpm", "Suscríbete", dur=4.6, x=.50, y=.50, tam=520),
] + _REF

TOMAS = []
for _n, (_t0, _t1) in sorted(_ATL.items(), key=lambda kv: kv[1][0]):
    TOMAS.append(dict(tipo="video", ruta=os.path.join(_AQUI, "atlas", "render", _n + ".mp4"), de=_t0, a=_t1, desde=0.0,
                      entra=.25, sale=.35, nombre="toma atlas " + _n))
FX = TOMAS + FX

# ---- beats armados con varios planos (revisión de medios, 10-dic): medios/_extra/ + _extra.json
_EX = os.path.join(_AQUI, "_extra.json")
if os.path.exists(_EX):
    for _b, _ps in _json.load(open(_EX, encoding="utf-8")).items():
        if not str(_b).isdigit():
            continue
        for _p in _ps:
            _r = os.path.join(_AQUI, "medios", "_extra", _p["archivo"])
            if os.path.exists(_r):
                _sid = f"scene-{int(_b):03d}"
                FX.insert(0, dict(tipo="video", ruta=_r, de=(_sid, float(_p["desde_beat"])), a=(_sid, float(_p["desde_beat"]) + float(_p["dura"])),
                                  desde=0.0, entra=0.0, sale=0.0, nombre="pedazo " + _p["archivo"]))
                _vid = _p.get("url", "")[-11:]
                if _vid in _PLACAS:
                    FX.append(dict(tipo="mg", fn=_placa(*_PLACAS[_vid]), de=(_sid, float(_p["desde_beat"])), a=(_sid, float(_p["desde_beat"]) + float(_p["dura"])),
                                   x=.18, y=.935, sale=.06, nombre="placa " + _p["archivo"], ver=1.0))

FX = [f for f in FX if f]
if _FALTAN:
    print("efectos: faltan", sorted(set(_FALTAN)))

ROTULOS = []
SFX = {
    "papel": ("Crinkling gold foil candy wrapper being unwrapped slowly, crisp metallic paper crackle, close", 3),
    "cruje": ("Biting into a crispy wafer chocolate, a single clean crunch, close", 2),
    "golpe_metal": ("Heavy industrial metal clank, a factory machine stamping once, short", 2),
    "maquina": ("Confectionery factory ambience, conveyor belts and machines humming softly, steady loop", 10),
    "horno": ("Large industrial oven roaring with hot air, low steady rumble", 6),
    "caja": ("Cash register ka-ching, bright and short", 2),
    "sello": ("Rubber stamp hitting paper hard, single thud", 1),
    "campanas": ("Soft Christmas sleigh bells shimmer, short and warm", 3),
}
PISTAS = [dict(sfx="papel", en=("Un papel que cruje", -.1), vol=.80), dict(sfx="papel", en=("Abrimos el papel dorado", -.05), vol=.65),
          dict(sfx="cruje", en=("el bocado ya no cruje igual", .6), vol=.70), dict(sfx="papel", en=("Cada pieza se envuelve", .2), vol=.45)]
PISTAS += [dict(sfx="golpe_metal", en=f"Estación {n}", vol=.40) for n in
           ("uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "once", "doce")]
PISTAS += [dict(sfx="maquina", de="Estación uno: las avellanas", a=("Pregunta rápida", -.3), vol=.09),
           dict(sfx="maquina", de="Estación siete: la primera capa", a=("Ahora, la escala", -.3), vol=.09),
           dict(sfx="horno", en=("Un tostador de treinta y cinco metros", -.2), vol=.25),
           dict(sfx="campanas", en="Navidad, básicamente", vol=.30), dict(sfx="campanas", en="justo a tiempo para diciembre", vol=.30),
           dict(sfx="caja", en="diecinueve mil trescientos millones", vol=.28), dict(sfx="caja", en="cuarenta y ocho mil millones", vol=.28),
           dict(sfx="caja", en="trescientos noventa pesos", vol=.28),
           dict(sfx="sello", en="Nadie en la empresa da ese número", vol=.40), dict(sfx="sello", en="Pero no Rocher", vol=.40),
           dict(sfx="sello", en="Se cuenta que el nombre", vol=.32)]
