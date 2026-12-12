# -*- coding: utf-8 -*-
"""Capa de EFECTOS (opcional) del motor SECUENCIA: cámara dirigida, golpes, rótulos de énfasis y SFX de ElevenLabs anclados
a las palabras de la voz. Receta: docs/estilo_secuencia_fx.md · formato y tipos: nucleo/secuencia_fx.py.
Vacío = el video se arma como siempre. Ejemplos reales: videos/guason_fumado/efectos.py.
  python fab.py <v> fx --seco   (lista tiempos)    python fab.py <v> fx   (genera SFX + audio/fx.wav)    python fab.py <v> fx hoja
"""

import os
import mg_tes as T
import mg_estuche as E
import mg_cocina as K
ROJO_K = E.ROJO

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
TEMA_PEG = "gaming"     # colores: tes · wow · er · gaming · spyro · n64 · pokemon · cod · plasti (peg_estilos.TEMAS)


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
TEMA_MAPA = "wow"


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





# ---------------------------------------------------------------- Kuriox · kit COCINA plano (nucleo/mg_cocina.py, sobre mg_estuche)
def co(esc, de, a, marcas=(), nombre=None):
    """Escena del kit COCINA a cuadro entero; marcas = anclas de la voz."""
    return dict(tipo="pantalla", fn=K.fx(getattr(K, "esc_" + esc)), de=de, a=a, marcas=list(marcas), entra=.35, sale=.35,
                nombre=nombre or "cocina " + esc, ver=4.0)


def com(en, idc, dur=6.5, x=.30, y=.30):
    return peg(en, "com_" + idc, "", dur=dur, x=x, y=y, tam=760)


CAMARA = {}
FUNDIDO = {}
FX = [
    dict(tipo="abre", en=0, dur=.8),
    # ---------------- intro: el «cartón» del microondas, el error más caro y las promesas
    co("intro", 0.4, ("vigilando el fuego por ti|fin", .6),
       ["Mucha gente lo arranca", "el error más caro", "Hoy abrimos tu cocina", "Un tapón que", "Y una perilla"]),
    # ---------------- 1 · la mica (GANCHO: la mejor animación)
    co("microondas", "No es cartón", ("directo al túnel|fin", .3),
       ["Es mica", "tapa la boca de un túnel", "se quedan pegados", "aparecen chispas", "no la quites"], nombre="cocina microondas A"),
    co("microondas", "Por eso los fabricantes", ("se cambia|fin", .6),
       [("Por eso los fabricantes", -9), ("Por eso los fabricantes", -8), ("Por eso los fabricantes", -7),
        ("Por eso los fabricantes", -6), ("no la quites", 0)], nombre="cocina microondas B"),
    com("Mario nos preguntó", "UgzvDPfgHDehZ8ikkaB4AaABAg", dur=12.0),
    # ---------------- 2 · el tapón de la licuadora
    co("licuadora", "Pero ese tapón", ("sin pintar la cocina|fin", .3),
       [("Pero ese tapón", .1), "es un vasito medidor", "así echas el aceite", ("sin pintar la cocina|fin", 5), ("sin pintar la cocina|fin", 9)],
       nombre="cocina licuadora A"),
    co("licuadora", "El fabricante pide", ("con la sopa detrás|fin", .6),
       [("El fabricante pide", -8), ("El fabricante pide", -7), ("El fabricante pide", -6), ("El fabricante pide", .1),
        "para que el vapor salga"], nombre="cocina licuadora B"),
    # ---------------- 3 · la chaira
    co("chaira", "Pues la chaira casi no afila", ("afilador de verdad|fin", .5),
       ["casi no afila", "visto con microscopio", "La chaira lo endereza", "ya se gastó"]),
    com("Fernando nos avisó", "UgykUw6YdDmvRvCknbB4AaABAg", dur=15.5),
    # ---------------- 4 · el cajón de las verduras
    co("verduras", "Esa palanquita controla", ("abierto para la fruta|fin", .4),
       [("Esa palanquita controla", .1), "controla la humedad", "Cerrada, guarda", "Abierta, deja salir", "si guardas la manzana", "Lo ideal"]),
    # ---------------- suscripción a la mitad: el imán del refri
    co("suscribe", "Si ya fuiste a revisar", ("vigila el fuego|fin", .4), ["suscríbete a Kuriox", "todavía faltan seis"]),
    # ---------------- 5 · el triángulo
    co("triangulo", "Casi todos creemos", ("con reciclaje|fin", .5),
       [("Casi todos creemos", .1), "No. Ese número", "El uno es", "Sirve para separarlos", "en 2013"]),
    com("Alejandro nos dijo", "UgziAGJU4FVqGUO4obF4AaABAg", dur=14.0),
    # ---------------- 6 · el botón del frasco
    co("frasco", "Ese botón es un indicador", ("no te lo comas|fin", .8),
       [("Ese botón es un indicador", .1), "queda menos aire", "el botón sube", "no te lo comas"]),
    # ---------------- 7 · el agujerito del refri
    co("agujero", "Es un desagüe", ("debajo de los cajones|fin", .3),
       ["Es un desagüe", "se cubre de gotitas", "salen por un tubo", "se seca solo", "si ese agujero se tapa"]),
    # ---------------- 8 · las tijeras
    co("tijeras", "Es una herramienta extra", ("ya sabes para qué es|fin", .5),
       ["Es una herramienta extra", "para agarrar la tapa", "la muesca", "se separan en dos"]),
    # ---------------- 9 · el taponcito de la olla
    co("olla", "Pero en la tapa hay otra pieza", ("nunca quitarlo|fin", .4),
       [("Pero en la tapa hay otra pieza", .1), "un taponcito de goma", "hacen espuma", "empuja ese taponcito", "cambiarlo junto"]),
    com("Danielillo nos contó", "UgxzcsOO7e6lmuXSl6p4AaABAg", dur=15.0),
    # ---------------- 10 · la perilla y el termopar (lo mejor al final)
    co("perilla", "Mira junto a la llama", ("en calentarse|fin", .3),
       ["hay dos piezas", "el termopar produce", "esperar unos segundos", ("en calentarse|fin", 6), ("en calentarse|fin", 9)],
       nombre="cocina perilla A"),
    co("perilla", "La corriente se corta", ("sin que tú estés ahí|fin", .8),
       [("La corriente se corta", -12), ("La corriente se corta", -11), ("La corriente se corta", -10), ("La corriente se corta", -3.5),
        "la válvula se cierra"], nombre="cocina perilla B"),
    com("El Impostor nos contó", "UgykJodziAEdLLciEZJ4AaABAg", dur=10.5),
    com("Y Forkenskummel", "Ugyi-6YBfxCebxMmaIF4AaABAg", dur=6.0, x=.70),
    # ---------------- cierre
    co("resumen", "un cartón que es mineral", ("vigila el fuego#2|fin", .8),
       ["un cartón que es mineral", "un palo que no afila", "un triángulo que no recicla", "una perilla que vigila"]),
    com("Miguel nos escribió", "UgyHYetDQzRf0hJzRSR4AaABAg", dur=6.0),
    com("Y Rubén", "UgzPNGtoFuu0NJQrEAZ4AaABAg", dur=6.0, x=.70),
]
ROTULOS = [
    dict(texto="EN ESPAÑA: BATIDORA", en="como le dicen en España", dur=2.6, tam=90, color="amarillo", y=.2),
    dict(texto="¿DEFECTO?", en="cree que es un defecto", dur=2.4, tam=130, color="amarillo", y=.2),
    dict(texto="¿SOLO DISEÑO?", en="parte del diseño", dur=2.4, tam=120, color="amarillo", y=.2),
    dict(texto="¿COCINA VIEJA?", en="la cocina es vieja", dur=2.4, tam=120, color="amarillo", y=.2),
]
SFX = {
    "pop": ("Short cartoon pop, bubbly and light", 1),
    "chispas": ("Electric arcing sparks crackling inside a microwave oven, short", 2),
    "clic": ("Metal jar lid safety button popping, single click", 1),
    "silbido": ("Pressure cooker whistle hissing steam, short", 2),
    "vapor": ("Burst of steam escaping a valve, quick hiss", 1),
    "gas": ("Gas stove burner igniting with a whoosh and clicking igniter", 2),
    "sello": ("Rubber stamp hitting paper, comic thud", 1),
    "metal": ("Knife sliding along a honing steel, two quick strokes", 2),
}
PISTAS = [
    dict(sfx="sello", en="el error más caro", vol=.5),
    dict(sfx="chispas", en="aparecen chispas", vol=.5),
    dict(sfx="pop", en="es un vasito medidor", vol=.45),
    dict(sfx="vapor", en="para que el vapor salga", vol=.45),
    dict(sfx="metal", en="pasarle el cuchillo", vol=.5),
    dict(sfx="pop", en="suscríbete a Kuriox", vol=.45),
    dict(sfx="clic", en="para oír el clic", vol=.55),
    dict(sfx="clic", en="hace clic antes", vol=.55),
    dict(sfx="sello", en="no te lo comas", vol=.5),
    dict(sfx="silbido", en="la que silba", vol=.5),
    dict(sfx="vapor", en="el vapor escapa", vol=.5),
    dict(sfx="gas", en="Prendes el quemador", vol=.5),
    dict(sfx="sello", en="la válvula se cierra", vol=.5),
]
