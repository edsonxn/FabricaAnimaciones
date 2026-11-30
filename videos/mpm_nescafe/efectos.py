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
# mpm_nescafe (30-nov-2026). Datos: investigacion.md (cada uno con fuente). Clips: metraje_fuentes.md / fuentes.json.
# Coordenadas: mapas/lugares.json (OpenStreetMap) → mapas/xy.json (clave «Lugar@sur_mx»).
# MENOS TEXTO, MÁS VISUAL (usuario 25-nov): listas = P.pasos (íconos animados) contra un borde; cifras solo las clave.
# R48: tres animaciones NUEVAS del kit mg_docu (ticket, balanza, embudo) en el bloque del negocio.
CAMARA = {}
FUNDIDO = {}

import json as _json
import mg_docu as D

_AQUI = os.path.dirname(os.path.abspath(__file__))
_XY = _json.load(open(os.path.join(_AQUI, "mapas", "xy.json"), encoding="utf-8"))


def xy(lugar):
    return tuple(_XY[lugar][1:])


def peg_ruta(slug):
    return os.path.join(_PEG, slug + ".png")


ESTACIONES = [("Grano verde", "grano"), ("Limpieza", "ojo"), ("Tostado", "tostador"), ("Molienda", "molino"),
              ("Extracción", "columna"), ("Concentrado", "evaporador"), ("Secado", "aspersion"), ("Envasado", "frasco")]


def plano(activa, de, a, marcas=(), sub=None):
    """FIRMA: plano de la línea a pantalla completa (estación activa o recorrido con marcas)."""
    return dict(tipo="pantalla", fn=P.plano(ESTACIONES, activa, "Así se hace el Nescafé", sub=sub, pieza="frasco"),
                de=de, a=a, marcas=list(marcas), entra=.4, sale=.4, nombre=f"plano {activa}", ver=3.0)


def est(n, nombre, frase, dur_plano=2.6):
    return [plano(n - 1, (frase, -.15), (frase, dur_plano), sub=f"Estación {n} de 8 · {nombre}")]


def cf(valor, titulo, texto, de, a, y=.17, x=.42, **kw):
    """Cifra clave, CHICA y contra el borde (nunca al centro)."""
    return mg(P.cifra(valor, titulo=titulo, texto=texto, w=kw.pop("w", 900), h=kw.pop("h", 280), **kw), de, a, x=x, y=y,
              nombre="cifra " + texto.lower()[:16])


def ps(items, de, a, marcas, titulo=None, x=.50, y=.84, nombre="pasos", w_item=190):
    return mg(P.pasos(items, titulo, w_item=w_item), de, a, marcas, x=x, y=y, nombre=nombre)


def docu(esc, de, a, marcas=(), nombre="docu"):
    """Animación del kit mg_docu a cuadro entero (adaptador D.fx)."""
    return dict(tipo="pantalla", fn=D.fx(esc), de=de, a=a, marcas=list(marcas), entra=.35, sale=.35, nombre=nombre, ver=4.0)


# ---------------------------------------------------------------- R48 · animaciones nuevas con datos reales
def _ticket(L, t, m):
    D.ticket(L, t, [("NESCAFÉ CLÁSICO 225 G", "$159.00"), ("  precio por kilo", "$706.67"),
                    ("NESCAFÉ CLÁSICO 400 G", "$225.00"), ("  precio por kilo", "$562.50")],
             ("POR KILO", "$562 a $707"), y0=110, t0=.2, paso=.5, titulo="EL SÚPER, HOY",
             pie="precios de Walmart México en línea, 30 de noviembre de 2026")
    return dict(fuente_txt="Fuente: walmart.com.mx (30-nov-2026)")


def _balanza1(L, t, m):
    D.balanza(L, t, dict(valor="$43", texto="1 kg · lo que dicen recibir", peso=43, icono=peg_ruta("cereza_robusta")),
              dict(valor="$562", texto="1 kg de Nescafé en el súper", peso=562, icono=peg_ruta("granos_solubles")),
              titulo="LA COMPARACIÓN TRAMPOSA")
    return dict(fuente_txt="Productores de Chiapas (23-nov-2026) · Walmart México (30-nov-2026)")


def _embudo(L, t, m):
    D.embudo(L, t, [("Cereza", 13.0), ("Café verde", 2.6), ("Nescafé", 1.0)], titulo="DEL CAFETAL AL FRASCO",
             t0=.3, paso=1.4)
    return dict(fuente_txt="Organización Internacional del Café: 2.6 kg de verde por kg de soluble · ~5 kg de cereza por kg de verde")


def _balanza2(L, t, m):
    D.balanza(L, t, dict(valor="~$150", texto="el grano de 1 kg de Nescafé", peso=150, icono=peg_ruta("cereza_robusta")),
              dict(valor="$562 a $707", texto="1 kg de Nescafé en el súper", peso=600, icono=peg_ruta("granos_solubles")),
              titulo="LA CUENTA CON EL GRANO")
    return dict(fuente_txt="2.6 kg de verde × ~57.5 $/kg (robusta en Londres, 27-nov-2026, dólar a 19.67)")


FX = [
    # ---------------------------------------------------------------- firma: contador (todo el video hasta el cierre)
    mg(P.contador_produccion(5500, "TAZAS", "DE NESCAFÉ EN EL MUNDO DESDE QUE EMPEZÓ ESTE VIDEO",
                             nota="según Nestlé: más de 5,500 tazas por segundo"),
       0, ("Y el contador de la esquina|fin", .6), x=.855, y=.085, nombre="contador tazas", ver=1.0),

    # ---------------------------------------------------------------- gancho
    pv("tuvo que salir a desmentir", "post_nestle", "Nestlé México, en sus redes", dur=4.2, x=.74, y=.50, tam=620),
    pv("El papel decía", "comunicado_falso", "El comunicado que circuló", dur=5.6, x=.27, y=.52, tam=560, entrada="sello"),
    mg(P.sellos(["FALSO"], pie=""), ("Era falso", -.1), ("Era falso", 2.0), x=.27, y=.50, nombre="sello falso 1"),
    cf(43, "PESOS POR KILO · LO QUE DICEN RECIBIR", "$43 EL KILO", ("les paga cuarenta y tres pesos", -.2),
       ("les paga cuarenta y tres pesos por kilo de café|fin", 1.0), y=.18),
    cf(560, "PESOS · EL KILO DE NESCAFÉ EN EL SÚPER", "MÁS DE $560", ("puede costar más de quinientos sesenta", -.2),
       ("quinientos sesenta pesos|fin", 1.0), y=.18, h=360),
    ps([("grano", "El cafetal"), ("tostador", "La fábrica"), ("frasco", "El frasco")], ("Del cafetal a la fábrica", -.1),
       ("a dónde se va la diferencia|fin", .4), ["Del cafetal", "a la fábrica", "al frasco"], nombre="pasos gancho"),

    # ---------------------------------------------------------------- el pleito
    mapa("sur_mx", [xy("Tapachula@sur_mx") + ("Tapachula · Soconusco", "meta", None)], ("marcharon en Tapachula", -.2),
         ("hace frontera con Guatemala|fin", .4), ["marcharon en Tapachula"], ventana=True, x=.72, y=.42),
    pv("se cultiva sobre todo café robusta", "cereza_robusta", "Café robusta", dur=4.0, x=.24, y=.52, tam=460),
    mg(P.barras("PRECIO POR KILO · PESOS (SEGÚN LOS PRODUCTORES)", [("Antes", 60), ("Ahora", 43), ("Producirlo cuesta", 45)], "",
                decimales=0, resalta=1, w=1150),
       ("Denuncian que el precio les bajó", -.1), ("dicen que venden con pérdida|fin", .6),
       ["de sesenta pesos", "a cuarenta y tres", "alrededor de cuarenta y cinco"], y=.70, nombre="barras precio"),
    mg(P.etiqueta("PIDEN $55 A $60", "y hablan de 165 mil familias"), ("Piden entre cincuenta y cinco", -.1),
       ("familias en juego|fin", .5), x=.50, y=.20, nombre="etiqueta piden"),
    cf(1, "DEL CAFÉ DE MÉXICO SALE DE CHIAPAS", "MÁS DE 1/3", ("es el primer productor de café del país", -.1),
       ("sale de ahí|fin", .6), y=.18, h=360),
    ps([("grano", "Café de México"), ("tarima", "Más volumen"), ("moneda", "Sobre Londres/NY")],
       ("Nestlé respondió", -.1), ("Londres y Nueva York|fin", .5),
       ["le dará prioridad al café mexicano", "comprará más que el año pasado", "pagará por encima"], nombre="pasos nestle"),
    mg(P.sellos(["¿CUÁNTO?"], pie=""), ("Lo que no dijo fue cuánto", -.1), ("Lo que no dijo fue cuánto|fin", 1.2), x=.50, y=.42,
       nombre="sello cuanto"),
    pv("la presidenta Claudia Sheinbaum", "sheinbaum", "Claudia Sheinbaum", dur=4.4, x=.74, y=.48, tam=480),
    mg(P.sellos(["SIN PRECIO"], pie=""), ("Y terminó sin precio", -.1), ("Y terminó sin precio", 2.0), x=.70, y=.40, nombre="sello sin precio"),
    mg(P.linea_tiempo("EL PLEITO, DÍA POR DÍA", [("23 NOV", "Marcha en Tapachula"), ("25 NOV", "Responde Nestlé"),
                                                 ("27 NOV", "Mesa sin acuerdo"), ("2 DIC", "Nueva reunión")], w=1500),
       ("La siguiente reunión es este miércoles", -.1), ("La siguiente reunión es este miércoles|fin", 2.2),
       [("La siguiente reunión", 0), ("La siguiente reunión", .4), ("La siguiente reunión", .8), ("La siguiente reunión", 1.2)],
       y=.74, nombre="linea pleito"),

    # ---------------------------------------------------------------- el comunicado falso
    pv("empezó a circular en redes", "post_imagen", "Lo que publicó Nestlé", dur=6.5, x=.72, y=.50, tam=660),
    mapa("sur_mx", [xy("Tegucigalpa@sur_mx") + ("Honduras", "meta", None)], ("traer de Honduras", -.2),
         ("de sus plantas en México|fin", .4), ["traer de Honduras"], ventana=True, x=.27, y=.42),
    mg(P.sellos(["FALSO"], pie=""), ("dijo que es falso", -.1), ("dijo que es falso", 2.0), x=.70, y=.40, nombre="sello falso 2"),
    ps([("grano", "¿El grano?"), ("frasco", "¿El frasco?")], ("la pregunta de fondo es justa", -.1),
       ("cuánto vale el frasco|fin", .8), ["cuánto vale el grano", "cuánto vale el frasco"], nombre="pasos pregunta"),

    # ---------------------------------------------------------------- suscripción
    pv("en Mil por Minuto desarmamos", "logo_mpm", "Mil por Minuto", dur=5.0, x=.76, y=.48, tam=460, estancia="quieta"),

    # ---------------------------------------------------------------- origen
    mg(P.linea_tiempo("NESCAFÉ", [("1930s", "Brasil: café de sobra"), ("1937", "La fórmula"), ("1938", "A la venta en Suiza"),
                                  ("1939", "Inglaterra, Francia, EE. UU.")], w=1500),
       ("Brasil tenía tanto café", -.1), ("salió a la venta en Suiza|fin", .6),
       ["Brasil tenía tanto café", "en 1937 dio con la fórmula", "salió a la venta en Suiza", ("salió a la venta en Suiza", .5)],
       y=.76, nombre="linea nescafe"),
    pv("El encargado fue un químico", "lata_nescafe", "Nescafé · lata antigua", dur=4.4, x=.76, y=.44, tam=440, marco="museo"),
    pv("El nombre juntaba dos palabras", "anuncio_es_1948", "Anuncio en español, 1948", dur=4.6, x=.25, y=.48, tam=560),
    pv("en la Segunda Guerra Mundial", "anuncio_1948", "Anuncio de 1948", dur=4.6, x=.75, y=.48, tam=560),
    mapa("sur_mx", [xy("Toluca@sur_mx") + ("Toluca", "inicio", None), xy("Santa Rita@sur_mx") + ("Veracruz · 2022", "meta", None)],
         ("el Nescafé se fabrica en Toluca", -.2), ("una segunda planta, en Veracruz|fin", .5),
         ["el Nescafé se fabrica en Toluca", "una segunda planta, en Veracruz"], ventana=True, x=.72, y=.42),

    # ---------------------------------------------------------------- el proceso (plano de línea, 8 estaciones)
    plano(None, ("Así se fabrica un frasco de Nescafé", -.1), ("Así se fabrica un frasco de Nescafé|fin", 2.4),
          marcas=[("Así se fabrica un frasco", .2 + .25 * i) for i in range(8)], sub="8 estaciones"),
    *est(1, "Grano verde", "Estación uno"),
    pv("una fruta roja, la cereza", "cereza_robusta", "La cereza", dur=3.6, x=.25, y=.50, tam=420),
    *est(2, "Limpieza", "Estación dos"),
    *est(3, "Tostado", "Estación tres"),
    *est(4, "Molienda", "Estación cuatro"),
    *est(5, "Extracción", "Estación cinco"),
    ps([("columna", "Columna 1"), ("columna", "Columna 2"), ("columna", "Columna 3")],
       ("sale de una columna y entra en la siguiente", -.4), ("sale de una columna y entra en la siguiente|fin", .8),
       ["sale de una columna", "y entra en la siguiente", ("y entra en la siguiente", .5)], nombre="pasos columnas"),
    ps([("evaporador", "Se atrapan"), ("frasco", "Vuelven al final")], ("se atrapan los aromas", -.1),
       ("justo antes de envasarlo|fin", .5), ["se atrapan los aromas", "se le devuelven al café"], nombre="pasos aromas"),
    *est(6, "Concentrado", "Estación seis"),
    *est(7, "Secado", "Estación siete"),
    ps([("aspersion", "Torre de aire"), ("frio", "Liofilizado")], ("El primero, el del Nescafé Clásico", -.2),
       ("El segundo camino", 3.0), ["El primero, el del Nescafé Clásico", "El segundo camino"], nombre="pasos dos caminos"),
    pv("se junta en granitos", "granos_solubles", "Granitos aglomerados", dur=4.0, x=.75, y=.48, tam=460),
    *est(8, "Envasado", "Estación ocho"),
    cf(60, "DE LA ENERGÍA DE LA PLANTA DE TOLUCA", "60 % DEL BAGAZO", ("se quema como combustible", -.1),
       ("energía de la planta|fin", .8), y=.18),

    # ---------------------------------------------------------------- trivia
    mg(P.trivia("¿Qué país produce más café robusta?", ["Brasil", "México", "Vietnam"]),
       ("Qué país produce más café robusta", -.1), ("Déjalo en los comentarios|fin", .6),
       ["A, Brasil", "B, México", "O C, Vietnam"], y=.48, nombre="trivia pregunta"),

    # ---------------------------------------------------------------- las plantas
    cf(340, "MILLONES DE DÓLARES · PLANTA DE VERACRUZ", "340 MILLONES USD", ("costó trescientos cuarenta millones", -.2),
       ("Se inauguró en julio de 2022|fin", .5), y=.18),
    mapa("sur_mx", [xy("Santa Rita@sur_mx") + ("Santa Rita, Veracruz · 2022", "meta", None)], ("en Santa Rita, en el municipio", -.2),
         ("en el municipio de Veracruz|fin", .8), ["en Santa Rita"], ventana=True, x=.72, y=.42),
    mg(P.etiqueta("N.º 1 DE NESTLÉ EN CAFÉ", "México, desde 2022"), ("México se volvió el país donde Nestlé", -.1),
       ("produce más café en todo el mundo|fin", .6), x=.50, y=.20, nombre="etiqueta n1"),
    cf(1600, "MILLONES DE PESOS · TOLUCA, 2013", "$1,600 MILLONES", ("Nestlé invirtió mil seiscientos millones", -.2),
       ("la fábrica de café soluble más grande del mundo|fin", .6), y=.18),

    # ---------------------------------------------------------------- el negocio (R48: ticket, balanza, embudo)
    docu(_ticket, ("En el súper, hoy", -.2), ("sale en unos quinientos sesenta|fin", .6), nombre="ticket super"),
    docu(_balanza1, ("Parece que alguien se queda", -.2), ("esa comparación hace trampa|fin", .6), nombre="balanza 1"),
    docu(_embudo, ("Para un kilo de café soluble", -.2), ("que alguien cortó a mano|fin", .8), nombre="embudo"),
    cf(57.5, "PESOS EL KILO DE VERDE · ROBUSTA EN LONDRES, 27-NOV", "~$57 EL KILO", ("Unos cincuenta y siete pesos", -.2),
       ("el kilo de café verde|fin", 1.0), y=.18, decimales=1),
    docu(_balanza2, ("el grano que lleva un kilo de Nescafé", -.2), ("Pero sigue siendo grande|fin", .8), nombre="balanza 2"),
    ps([("tostador", "Tostado"), ("columna", "Extracción"), ("aspersion", "Secado"), ("frasco", "Frasco y tapa"),
        ("camion", "Transporte"), ("moneda", "Ganancia")],
       ("en esa diferencia va todo lo demás", -.1), ("Y la ganancia|fin", .8),
       ["el tostado", "la extracción", "la torre de secado", "el frasco", "el camión", "Y la ganancia"], nombre="pasos diferencia"),
    mg(P.barras("ROBUSTA EN LONDRES · DÓLARES POR TONELADA", [("Inicio de noviembre", 3200), ("27 de noviembre", 2923)], "",
                decimales=0, resalta=1, w=1150),
       ("a principios de noviembre", -.3), ("En tres semanas bajó a menos de tres mil|fin", .8),
       ["a principios de noviembre", "En tres semanas bajó"], y=.72, nombre="barras robusta"),
    pv("quien lo siente primero es quien cortó la cereza", "cereza_robusta", "Quien corta la cereza", dur=4.0, x=.25, y=.48, tam=440),

    # ---------------------------------------------------------------- el mapa completo
    mapa("sur_mx", [xy("Tapachula@sur_mx") + ("Soconusco · los cafetales", "inicio", peg_ruta("cereza_robusta")),
                    xy("Santa Rita@sur_mx") + ("Santa Rita · planta de 2022", "paso", None),
                    xy("Toluca@sur_mx") + ("Toluca · planta de soluble", "paso", None),
                    xy("Tegucigalpa@sur_mx") + ("Honduras", "meta", None)],
         ("Hagamos el mapa completo", -.1), ("Un acuerdo que nunca existió|fin", .4),
         ["En Chiapas, en el Soconusco", "En Veracruz, en Santa Rita", "En el Estado de México, en Toluca", "Y en Honduras"],
         titulo="El Nescafé de México", sub="y de dónde salió el rumor", ajuste=.8, entrada="desenrolla"),

    # ---------------------------------------------------------------- cierre
    plano(None, ("piensa en todo lo que pasó", -.1), ("se vuelve a discutir|fin", .5),
          marcas=["piensa en todo lo que pasó", "Una cereza roja", "Un grano verde", ("Un grano verde", .5), "Un tambor de tostado",
                  "Columnas de agua caliente", "Una torre donde", ("Una torre donde", 1.0)], sub="del cafetal al frasco"),
    mg(P.trivia("¿Qué país produce más café robusta?", ["Brasil", "México", "Vietnam"], correcta=2, cabecera="TRIVIA · LA RESPUESTA"),
       ("La respuesta de la trivia", -.1), ("en robusta manda Vietnam|fin", .5),
       [("La respuesta de la trivia", 0), ("La respuesta de la trivia", .15), ("La respuesta de la trivia", .3), "la C."],
       y=.48, nombre="trivia respuesta"),
    mg(P.etiqueta("MÁS DE 3 MILLONES", "de tazas mientras veías"), "Y el contador de la esquina", ("Y el contador de la esquina", 7.0),
       x=.58, y=.24, nombre="etiqueta contador final"),
    mg(P.etiqueta("¿QUÉ MARCA SIGUE?", "dímelo en los comentarios"), "dime cuál en los comentarios", ("dime cuál en los comentarios|fin", .4),
       x=.50, y=.24, nombre="etiqueta siguiente"),
    pv("Y suscríbete a Mil por Minuto", "logo_mpm", "Suscríbete", dur=4.6, x=.50, y=.50, tam=520),
]

FX = [f for f in FX if f]


# ---------------------------------------------------------------- placas de origen (cada clip por identidad; «ref» = no es Nestlé)
import json as _json
from PIL import Image as _Im, ImageDraw as _Dr
_AQUI = os.path.dirname(os.path.abspath(__file__))


def _placa(titulo, sub, color):
    """Placa chica abajo a la izquierda: de qué planta / archivo es el clip."""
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


_PLACAS = {
    "4G5LcVUcWAg": ("EQUIPO DE REFERENCIA", "planta de café soluble de otra marca · no es Nestlé", "ref"),
    "XalLlIaLnVU": ("NESTLÉ · REINO UNIDO", "planta de Nescafé", "real"),
    "UuvYtkUHmOg": ("NESTLÉ · REINO UNIDO", "congelado a −50 °C (liofilizado)", "real"),
    "Xn7mQmqvwiY": ("NESTLÉ TOLUCA", "planta de café soluble · Estado de México", "real"),
    "CODP6l6Rw6c": ("NESTLÉ TOLUCA", "planta de café soluble · Estado de México", "real"),
    "skficNV4xrw": ("NESTLÉ TOLUCA", "recepción del grano · video de Copal", "real"),
    "fM05YUb5y-0": ("NESTLÉ VERACRUZ", "planta de Santa Rita · 2022", "real"),
    "piEU2gZaL5Q": ("VIETNAM", "cafetales de robusta · CNBC", "real"),
    "19MEPDMmLNY": ("TRANSPORTE DE CAFÉ", "imagen de referencia", "ref"),
    "_j5U-PZQdgI": ("GRÁFICA DE 2024", "referencia · no es el precio de hoy", "ref"),
    "_3_BwtiV1xM": ("ARCHIVO", "frascos de Nescafé a través de los años", "real"),
    "TjMUT431ino": ("CHIAPAS · 2025", "evento de Nestlé con productores", "real"),
    "ie-prxXbIFY": ("CAFÉ MEXICANO", "archivo y cafetales · History", "real"),
}
_fu = _json.load(open(os.path.join(_AQUI, "fuentes.json"), encoding="utf-8")) if os.path.exists(os.path.join(_AQUI, "fuentes.json")) else {}
_SIN_PLACA = {"scene-040", "scene-070", "scene-071", "scene-072", "scene-073", "scene-074", "scene-075", "scene-076", "scene-079",
              "scene-080", "scene-088", "scene-089", "scene-090", "scene-091", "scene-094", "scene-095", "scene-096", "scene-097",
              "scene-036", "scene-039", "scene-042", "scene-044", "scene-047", "scene-052", "scene-054", "scene-059", "scene-081",
              "scene-082", "scene-092", "scene-018", "scene-077"}   # bajo planos de estación, balanza 2, pasos y mapa (revisión de hojas fx, 30-nov)
FX += [dict(tipo="mg", fn=_placa(*_PLACAS[v["video"]]), de=k, a=k + ":fin", x=.18, y=.935, sale=.06, nombre="placa " + k, ver=1.0)
       for k, v in sorted(_fu.items()) if k.startswith("scene-") and isinstance(v, dict) and v.get("video") in _PLACAS and k not in _SIN_PLACA]

ROTULOS = []
SFX = {
    "golpe_metal": ("Heavy industrial metal clank, a factory machine stamping once, short", 2),
    "planta": ("Coffee factory ambience: big roasting drums rumbling, steam hissing, conveyor belts and machines humming, steady loop", 10),
    "tostado": ("Coffee beans tumbling and crackling inside a hot rotating roasting drum, close", 5),
    "caja": ("Cash register ka-ching, bright and short", 2),
    "sello": ("Rubber stamp hitting paper hard, single thud", 1),
    "ticket": ("Thermal receipt printer printing a long supermarket ticket, fast buzzing, then paper tear", 5),
    "balanza": ("Old metal balance scale tipping with a creak and a soft clank as the pans settle", 3),
}
PISTAS = [dict(sfx="golpe_metal", en=f"Estación {n}", vol=.42) for n in
          ("uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho")]
PISTAS += [dict(sfx="planta", de="Estación uno: el grano verde", a=("Una pregunta, y la respuesta", -.3), vol=.10),
           dict(sfx="tostado", en=("En grandes tambores que giran", -.2), vol=.35),
           dict(sfx="sello", en="Era falso", vol=.40), dict(sfx="sello", en="dijo que es falso", vol=.40),
           dict(sfx="sello", en="Lo que no dijo fue cuánto", vol=.35), dict(sfx="sello", en="Y terminó sin precio", vol=.35),
           dict(sfx="ticket", en=("En el súper, hoy", .1), vol=.32),
           dict(sfx="balanza", en=("Parece que alguien se queda", .9), vol=.40),
           dict(sfx="balanza", en=("el grano que lleva un kilo de Nescafé", .9), vol=.38),
           dict(sfx="caja", en="costó trescientos cuarenta millones", vol=.28),
           dict(sfx="caja", en="mil seiscientos millones de pesos", vol=.28)]
