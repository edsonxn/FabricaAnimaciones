# -*- coding: utf-8 -*-
"""Capa de EFECTOS (opcional) del motor SECUENCIA: cámara dirigida, golpes, rótulos de énfasis y SFX de ElevenLabs anclados
a las palabras de la voz. Receta: docs/estilo_secuencia_fx.md · formato y tipos: nucleo/secuencia_fx.py.
Vacío = el video se arma como siempre. Ejemplos reales: videos/guason_fumado/efectos.py.
  python fab.py <v> fx --seco   (lista tiempos)    python fab.py <v> fx   (genera SFX + audio/fx.wav)    python fab.py <v> fx hoja
"""

import os
import mg_tes as T
import mg_estuche as E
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




# ---------------------------------------------------------------- Kuriox · estilo PLANO de la goma (nucleo/mg_estuche.py)
def es(esc, de, a, marcas=(), nombre=None):
    """Escena del kit ESTUCHE a cuadro entero; marcas = anclas de la voz (segundos desde el inicio de la pantalla)."""
    return dict(tipo="pantalla", fn=E.fx(getattr(E, "esc_" + esc)), de=de, a=a, marcas=list(marcas), entra=.35, sale=.35,
                nombre=nombre or "estuche " + esc, ver=4.0)


def capi(de, a, marcas=(), nombre=None, **kw):
    """Portadilla del kit (E.cap): pieza, titulo, sub, entrada cae|gira|desliza|crece, fondo."""
    return dict(tipo="pantalla", fn=E.fx(E.cap(**kw)), de=de, a=a, marcas=list(marcas), entra=.35, sale=.35,
                nombre=nombre or "portadilla " + kw.get("pieza", ""), ver=4.0)


def com(en, idc, dur=6.5, x=.30, y=.30):
    return peg(en, "com_" + idc, "", dur=dur, x=x, y=y, tam=760)


CAMARA = {}
FUNDIDO = {}
FX = [
    dict(tipo="abre", en=0, dur=.8),
    # ---------------- gancho: la goma de dos colores que rompe la hoja (escena nueva 14)
    es("gancho", 0.5, "doce útiles escolares", [("Toda la vida pensaste", -.3), "lijaba el papel", "llovieron confesiones"]),
    # ---------------- intro: el estuche entero y las 4 promesas
    es("estuche", "doce útiles escolares", ("famoso de todos|fin", .4),
       ["doce útiles escolares", "nunca tuvo plomo", "bolígrafo", "pintura blanca", "monumento gigante"]),
    # ---------------- lápiz
    es("lapiz", "Mina de plomo", ("Ni uno solo|fin", .8), ["Mina de plomo", "nunca ha tenido plomo", "Ni uno solo"]),
    pv("Borrowdale", "borrowdale", "Borrowdale, Inglaterra", dur=9.0, x=.74, y=.40, tam=520),
    es("linea_tiempo", "Lo vieron gris", ("significa escribir|fin", .6),
       [("Lo vieron gris", .2), "moldes de las balas", "demostrara que esa", "le pusieron el nombre"]),
    pv("un químico", "scheele", "Carl Wilhelm Scheele", dur=4.0, x=.17, y=.60, tam=380),
    es("grafito", ("es primo del diamante", -1.2), ("siglo dieciséis#2|fin", .6),
       [("es primo del diamante", -1.0), "diamante", "pintura de afuera"]),
    # ---------------- goma redonda (pedido de Ninguno)
    com("Ninguno, así firma", "UgygSi1rLhhbN4a7aW94AaABAg", dur=10.0),
    es("goma_maquina", "La máquina de escribir", ("nombre más grande|fin", .6),
       ["goma para máquina", "borrar una sola letra", "cepillito", "no estabas loco"]),
    # ---------------- pan → caucho
    es("pan", "Con pan", ("se borraba el grafito|fin", .5), ["Migajón"], nombre="estuche pan A"),
    com("Miguelito nos escribió", "UgyoROj6IzlaE0PpqMl4AaABAg", dur=7.0),
    com("Y a Francisco", "UgyB058tSNcjqE-sYoh4AaABAg", dur=9.5, x=.70),
    pv("Joseph Priestley", "priestley", "Joseph Priestley · 1770", dur=4.5, x=.74, y=.42, tam=480),
    es("pan", ("Por eso en inglés", -.2), ("ni siquiera era suya|fin", .6),
       [("Por eso en inglés", -6), "rubber", "con calor", "Charles Goodyear"], nombre="estuche pan B"),
    pv("Charles Goodyear", "goodyear", "Charles Goodyear · 1839", dur=4.5, x=.14, y=.30, tam=400),
    com("Y Drakonolus", "Ugy5FzmE7mZmm1UoK4V4AaABAg", dur=6.0),
    es("lija", "Borrar con la parte azul", ("La mesa también|fin", 1.0), ["la mancha sí se va", "La mesa también"]),
    # ---------------- suscripción a la mitad (escena nueva 15)
    es("suscribe", "Si estos datos", ("Y ahora sí, el borrador", 0), ["suscríbete", "abrimos las cosas", "qué tienen dentro"]),
    # ---------------- borratintas
    es("borratintas", "Tal vez lo tuviste", ("corregías encima|fin", .6),
       ["Pasabas la punta blanca", "Esa punta llevaba", "El sulfito le cambia", "la otra punta escribía"]),
    com("Ragveliz nos escribió", "UgwbCyBl2kck7AJuWEd4AaABAg", dur=13.5),
    com("Feth se enteró", "UgzLppEtJ-BVGT3tKNl4AaABAg", dur=8.0, x=.70),
    com("Y Heromir", "UgzwTs93pSh0o5dTThN4AaABAg", dur=12.0),
    # ---------------- bolígrafo
    es("bic", "Ahora toma un bolígrafo", ("qué hiciste hoy|fin", .8),
       ["El primero está en la tapa", "norma internacional", "El segundo está", "en un avión", "cuando mordías"]),
    # ---------------- lápiz amarillo
    capi("Volvamos al lápiz", "En 1890", [("Volvamos al lápiz", .4), "Por qué casi todos"], pieza="lapiz", kw=dict(banda=(40, 40, 40)),
         titulo="OTRO SECRETO", sub="¿por qué casi todos son amarillos?", entrada="gira", fondo="sol", esc=1.8),
    es("amarillo", "En 1890", ("más de un siglo|fin", .8),
       ["En 1890", "Unos dicen", "lo copiaron", "disfrazado de lujo"]),
    # ---------------- gis
    pv("acantilados blancos de Dover", "dover", "Acantilados de Dover", dur=4.5, x=.72, y=.40, tam=560),
    capi("Ahora pasa al pizarrón", "La tiza de verdad", [("Ahora pasa al pizarrón", .4), "en México"], pieza="gis", esc=2.4,
         titulo="¿TIZA O GIS?", sub="el mismo palito, dos nombres", entrada="cae", fondo="plano"),
    es("gis", "La tiza de verdad", ("Y le atinan|fin", .8),
       [("La tiza de verdad", .3), "Pero el palito", "Es yeso", "viene del latín", "Y le atinan"]),
    # ---------------- pizarrón
    es("pizarron", "Se llama pizarra", ("Nadie lo vio|fin", .8),
       ["roca negra", "blackboard", "Verde.", "refleja menos", "Teresa, lo que está"]),
    com("Y aquí entra Teresa", "UgxWO-Qp-TAHbz1zbol4AaABAg", dur=6.0, x=.70, y=.32),
    # ---------------- Crayola
    capi("Ahora abre la caja", "En 1903", [("Ahora abre la caja", .4), "sin saberlo"], pieza="crayon", kw=dict(col=ROJO_K), esc=2.0,
         ang=-60, titulo="UN NOMBRE EN FRANCÉS", sub="y lo tuviste sin saberlo", entrada="desliza", fondo="sol"),
    pv("Binney y Smith", "binney", "Crayola · 1903", dur=7.0, x=.74, y=.30, tam=440),
    es("crayola", "Juntó dos palabras", ("ley de la física|fin", .8),
       ["craie", "ola, de oleaginosa", "tiza aceitosa", "cera de parafina", "huele a fresa"]),
    com("Diego recuerda", "UgxIk55k2xISD2mU0qd4AaABAg", dur=7.0, x=.70, y=.32),
    # ---------------- pupitre
    capi("Si te tocó un pupitre", "Era para el tintero", [("Si te tocó un pupitre", .4), "no era para el vaso"], pieza="pupitre",
         esc=1.5, ang=0, titulo="¿Y ESE AGUJERO?", sub="no era para el vaso", entrada="crece", fondo="plano"),
    es("pupitre", "Era para el tintero", ("la niña de adelante|fin", 1.0),
       ["Era para el tintero", "plumilla", "Con el bolígrafo", "la trenza"]),
    com("EspejuelosRotos dice", "UgyMoMkcgYIi44S_gUV4AaABAg", dur=6.5),
    com("Y Electricbassist", "Ugz1KMgLjl0Bp57Cj854AaABAg", dur=6.0, x=.70),
    # ---------------- corrector líquido
    capi("Y llegamos al corrector", "Bette Nesmith Graham", [("Y llegamos al corrector", .4), "Lo inventó una secretaria"],
         pieza="corrector", esc=2.2, ang=8, titulo="EL CORRECTOR LÍQUIDO", sub="lo inventó una secretaria", entrada="cae", fondo="mesa"),
    pv("Bette Nesmith Graham", "bette", "Bette Nesmith Graham", dur=8.0, x=.74, y=.42, tam=360),
    es("liquid_paper", "Bette también pintaba", ("tapando errores|fin", .8),
       ["Pintan encima", "Mistake Out", "Liquid Paper", "cuarenta y siete millones", "Michael Nesmith"]),
    pv("Guitarrista de The Monkees", "monkees", "The Monkees", dur=4.5, x=.14, y=.45, tam=480),
    # ---------------- clip
    es("clip", "El clip. El de alambre", ("Solo hay un problema|fin", .6),
       ["El clip. El de alambre", "un clip gigante"], nombre="estuche clip A"),
    pv("Johan Vaaler", "vaaler", "Johan Vaaler", dur=4.5, x=.74, y=.42, tam=420),
    es("clip", "Vaaler sí patentó", ("quién lo inventó#2|fin", .6),
       [("Vaaler sí patentó", -5), ("Vaaler sí patentó", -4), ("Vaaler sí patentó", .2)], nombre="estuche clip B"),
    es("solapa", "de dónde salió el mito", ("tiene la forma del clip", -.3),
       ["Segunda Guerra Mundial", "los noruegos empezaron", "estamos unidos", "meter en problemas", "orgullo nacional"]),
    es("clip", ("tiene la forma del clip", -.3), ("no inventó#2|fin", 1.0),
       [-20, -19, -18, -17, ("tiene la forma del clip", .0)], nombre="estuche clip C"),
    com("KBni nos reclamó", "UgyKrXyJxZLLC7gIk3V4AaABAg", dur=16.5),
    # ---------------- cierre: el estuche se guarda con sus secretos (escena nueva 17)
    es("cierre", "Así que la próxima vez", 898.0, ["un lápiz sin plomo", "una goma que antes", "un bolígrafo con agujeros",
       "un gis de yeso", "un clip con el monumento", "cuál de estos útiles", "suscríbete#2", "Nos vemos"]),
]
ROTULOS = [
    dict(texto="¡NO ERA PLOMO!", en="Era carbono", tam=130, color="amarillo", y=.2),
    dict(texto="¡SÍ HABÍA UN APARATO!", en="sí había un aparato", dur=2.8, tam=120, color="amarillo", y=.2),
    dict(texto="1770", en="El cambio llegó", dur=3.0, tam=170, color="amarillo", y=.22),
    dict(texto="…MÁS O MENOS", en="Más o menos", dur=2.2, tam=120, color="amarillo", y=.2),
    dict(texto="¡ERA MAESTRA!", en="había sido maestra", dur=2.5, tam=120, color="amarillo", y=.2),
    dict(texto="¡SALVAVIDAS!", en="deja pasar el aire", tam=120, color="amarillo", y=.84),
]
SFX = {
    "pop": ("Short cartoon pop, bubbly and light", 1),
    "lapiz": ("Pencil scribbling quickly on paper", 2),
    "maquina": ("Old manual typewriter typing a few keys and a carriage bell ding", 3),
    "borrar": ("Rubber eraser rubbing on paper, quick strokes", 2),
    "sello": ("Rubber stamp hitting paper, comic thud", 1),
    "caja": ("Cash register cha-ching", 2),
    "metal": ("Thin metal wire bending and springing, small boing", 2),
}
PISTAS = [
    dict(sfx="pop", en="doce útiles escolares", vol=.5),
    dict(sfx="lapiz", en="Lo vieron gris", vol=.45),
    dict(sfx="maquina", en="La máquina de escribir", vol=.5),
    dict(sfx="borrar", en="borrar una sola letra", vol=.5),
    dict(sfx="borrar", en="Migajón", vol=.45),
    dict(sfx="borrar", en="la mancha sí se va", vol=.5),
    dict(sfx="sello", en="cuando mordías", vol=.5),
    dict(sfx="pop", en="lo copiaron", vol=.45),
    dict(sfx="sello", en="Y le atinan", vol=.5),
    dict(sfx="lapiz", en="Juntó dos palabras", vol=.4),
    dict(sfx="caja", en="cuarenta y siete millones", vol=.5),
    dict(sfx="metal", en="El clip. El de alambre", vol=.5),
    dict(sfx="sello", en="tiene la forma del clip", vol=.55),
]
