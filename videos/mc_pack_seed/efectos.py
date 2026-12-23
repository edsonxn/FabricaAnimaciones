# -*- coding: utf-8 -*-
"""Capa de EFECTOS (opcional) del motor SECUENCIA: cámara dirigida, golpes, rótulos de énfasis y SFX de ElevenLabs anclados
a las palabras de la voz. Receta: docs/estilo_secuencia_fx.md · formato y tipos: nucleo/secuencia_fx.py.
Vacío = el video se arma como siempre. Ejemplos reales: videos/guason_fumado/efectos.py.
  python fab.py <v> fx --seco   (lista tiempos)    python fab.py <v> fx   (genera SFX + audio/fx.wav)    python fab.py <v> fx hoja
"""

import os
import mg_tes as T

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
TEMA_PEG = "gaming"      # colores: tes · wow · er · gaming · spyro · n64 · pokemon · cod · plasti (peg_estilos.TEMAS)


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


# ================================================================================================ mc_pack_seed (23-dic-2026)
# Mapped in Blocks (§C22): Atlas VOXEL ≥ 50 % (Gavilán mc-atlas, bloque TOMAS abajo; lista en atlas_plan.md, EN ESPERA del kit del
# Ajolote) + interfaz del juego en 2D (nucleo/mg_mc.py) + sonidos ORIGINALES del juego en sfx/ (nada de C418/Lena Raine).
# Animaciones NUEVAS (§R48, nucleo/mg_mc_semillas.py): S.busqueda (barra de BOINC con la ALARMA del último 5 %) · S.embudo (filtros
# 2^48 → 700 000 → 1) · S.casilla (la casilla vacía cuyo texto gris ES la semilla) · S.pasto (pasto girado → coordenada).
import json as _json
import mg_mc as MC
import mg_mc_semillas as S

TEMA_PEG = "gaming"
_AQUI = os.path.dirname(os.path.abspath(__file__))
_TL_JSON = _json.load(open(os.path.join(_AQUI, "timeline.json"), encoding="utf-8")) if os.path.exists(os.path.join(_AQUI, "timeline.json")) else {"total": 740}
_TOTAL = _TL_JSON["total"]


def _grande(f, esc):
    def g(*a, **k):
        k.setdefault("esc", esc)
        return f(*a, **k)
    return g


TOAST, FORO, CHAT = _grande(MC.toast, 6), _grande(MC.foro, 6), _grande(MC.chat, 6)


def mc(fn, de, a, marcas=(), nombre="mg mc"):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=.5, y=.5, sale=.06, nombre=nombre, ver=1.0)


CAMARA = {}
FUNDIDO = {}
FX = [
    dict(tipo="abre", en=0, dur=.6),
    # ---------------------------------------------------------------- intro (T1 gancho: pack.png se levanta · T2 islas-mundo)
    mc(TOAST("pack.png", "128 x 128 pixels", icono="block/grass_block_side.png"), "It's the default icon of the game",
       ("for years|fin", .4), [], "toast pack.png"),
    mc(MC.cifra(2 ** 48, "POSSIBLE WORLDS", y=.30, dur_cuenta=1.8), "two hundred eighty-one trillion worlds",
       ("worlds, one by one|fin", .6), ["two hundred eighty-one trillion worlds"], "cifra 2^48"),      # §11.5: cifra 1 de 2
    mc(MC.titulo("SEED HUNTERS", "the worlds behind Minecraft's famous pictures", y=.20, esc=10), "This is the hidden history",
       ("worlds behind them|fin", .8), [], "titulo SEED HUNTERS"),
    # ---------------------------------------------------------------- imagenes (T3: galería de 4 marcos)
    mc(MC.linea_tiempo([(.12, "AUG 2010", "Herobrine", MC.GRIS), (.38, "OCT 2010", "Skull on Fire", MC.ROJO),
                        (.62, "NOV 2010", "pack.png", MC.VERDE), (.88, "2011", "title screen", MC.AQUA)], titulo_="FOUR FAMOUS PICTURES"),
       "Between 2010 and 2011", ("became famous|fin", 1.4), ["Between 2010", "became famous"], "linea 4 imagenes"),
    mc(TOAST("4chan · /x/", "Aug 31, 2010", icono="item/writable_book.png"), "On August 31st, 2010", ("in the fog|fin", .3), [],
       "toast 4chan"),
    mc(TOAST("Alpha 1.2.2", "a new file: pack.png", icono="block/grass_block_side.png"), "In November, Alpha 1.2.2",
       ("The hill with the waterfall|fin", .3), [], "toast alpha 1.2.2"),
    mc(MC.titulo("1 WORLD = 1 NUMBER", "the seed", y=.20, color=MC.AMARILLO, esc=10), "every Minecraft world comes from one number",
       ("written these seeds down|fin", .4), [], "titulo seed"),
    mc(FORO("Minecraft@Home", "Notch & Dinnerbone", "2020", "They didn't have or remember anything.", x=.5, y=.42),
       "Notch and Dinnerbone both tried to help", ("Neither of them had kept anything|fin", 1.0), [], "foro notch dinnerbone"),
    # ---------------------------------------------------------------- dificil (T4 columnas de colinas · T5 servidor/nubes/pasto)
    mc(MC.titulo("64 BITS → 48", "what the random generator really uses", y=.20, esc=9), "a seed is a number with sixty-four bits",
       ("forty-eight of them|fin", .8), [], "titulo 64 a 48"),
    mc(MC.titulo("281,474,976,710,656", "possible old worlds", y=.22, color=MC.AMARILLO, esc=7), "That still leaves two to the",
       ("possible worlds|fin", .8), [], "titulo 2^48"),
    mc(TOAST("65,536 seeds", "the same world · 2 by chance", icono="block/grass_block_side.png"), "sixty-five thousand five hundred",
       ("come up by chance|fin", .6), [], "toast 65536"),
    mc(CHAT(["Clouds drift"], x=1330, abajo=200), "Clouds in Minecraft drift", ("give away a coordinate|fin", .3), [], "subtitulo nubes"),
    # 23-dic: la cuadrícula S.pasto tapaba los 5 bloques de pasto de la T5 (153,7-184,9), que ya cuentan el giro → solo la coordenada, abajo
    mc(MC.rotulo("X 61.48  Y 75  Z -68.73", "a few blades of grass give away where you stand", "item/compass_00.png", y=.90),
       "a few blades of grass", ("exactly where you're standing|fin", .6), [], "pasto coordenada"),
    mc(TOAST("Text seed", "only 4,294,967,296 worlds", icono="item/writable_book.png"), "If the seed was typed as a word",
       ("come from text|fin", .6), [], "toast text seed"),
    # ---------------------------------------------------------------- panorama (T6: el cubo del panorama se despliega)
    mc(TOAST("SalC1 · Jan 2020", "find the world in pack.png", icono="item/filled_map.png"), "a YouTuber called SalC1",
       ("in pack dot png|fin", .5), [], "toast salc1"),
    mc(MC.titulo("TITLE SCREEN PANORAMA", "Beta 1.8 · 2011", y=.18, esc=8), "the other famous picture: the title screen",
       ("the title screen#2|fin", 1.4), [], "titulo panorama"),
    mc(MC.titulo("MINECRAFT@HOME", "BOINC · lend your graphics card", y=.20, color=MC.AQUA, esc=8), "they launched a project called",
       ("lend their graphics card to science|fin", .6), [], "titulo minecraft@home"),
    mc(MC.contador(0, 231, "GRAPHICS CARDS", x=.80, y=.28, esc=14, dur_cuenta=1.2), "Two hundred thirty-one graphics cards",
       ("the number behind the panorama|fin", .4), [], "contador 231 gpu"),
    mc(MC.escala([("Total processing", 93 * 24, "stone"), ("Real time", 24, "gold_block")], "PROCESSING TIME", "hours"),
       "about ninety-three days of processing", ("into twenty-four hours|fin", 1.0), ["ninety-three days", "twenty-four hours"],
       "escala 93 dias"),
    mc(S.f3_punto(61, 75, -69), "The view was standing at",
       ("in Beta 1.7.3|fin", .5), [], "F3 panorama"),
    mc(TOAST("Dinnerbone", "the menu was going to be seed 100", icono="item/writable_book.png"), "Dinnerbone later revealed",
       ("on seed one hundred|fin", .6), [], "toast seed 100"),
    # ---------------------------------------------------------------- pack (T7 cámara→colina · T8 mazmorra/playa · T9 la alarma)
    mc(TOAST("Camera: 49, 0", "Hill: 116, -31", icono="item/compass_00.png"), "Not at the hill, but about seventy-five",
       ("minus thirty-one|fin", .8), [], "toast camara colina"),
    mc(MC.sello("BUG IN THEIR CODE", MC.ROJO, x=.5, y=.30, esc=9, giro=-6), "It was a bug in their own code",
       ("in their own code|fin", 1.0), [], "sello bug"),
    mc(MC.cifra(3700, "VOLUNTEERS", bloque="emerald_block", y=.30, dur_cuenta=1.2), "about three thousand seven hundred volunteers",
       ("in three days|fin", .6), ["three thousand"], "cifra 3700"),                   # §11.5: cifra 2 de 2
    mc(S.embudo([(2 ** 48, "POSSIBLE WORLDS", "stone"), (700000, "PASSED THE BEACH TEST", "sand"), (1, "MATCHED THE HILL", "gold_block")],
                "THE PACK.PNG SEARCH"), "It left just under seven hundred thousand candidates",
       ("one world in seventy-eight million|fin", .8), ["It left just", "Each candidate", "seventy-eight million"], "embudo filtros"),
    mc(S.busqueda(), "For three days, nothing matched", ("in the last five percent of the search|fin", 1.2),
       ["For three days", "the alarm went off"], "busqueda alarma"),
    mc(MC.rotulo("SEPT 5, 2020 - 04:04 UTC", "the alarm goes off", "item/clock_00.png", y=.13), "on September 5th, 2020",
       ("the alarm went off|fin", .8), [], "fecha alarma"),
    mc(TOAST("The pig", "can't be recreated", icono="item/porkchop.png"), "the pig", ("animals don't depend on the seed|fin", .6), [],
       "toast cerdo"),
    # ---------------------------------------------------------------- cuadro (T10: el cuadro se vuelve ventana)
    mc(MC.rotulo("KRISTOFFER ZETTERSTRAND", "the painter kept his 2010 screenshot", "item/painting.png"), "He still had his original",
       ("sent it to them|fin", .6), [], "rotulo zetterstrand"),
    mc(MC.titulo("SEPT 10, 2020", "Kminster beats the team", y=.18, color=MC.AMARILLO, esc=8), "On September 10th, 2020",
       ("before the team could|fin", .8), [], "fecha skull"),
    # ---------------------------------------------------------------- herobrine (T11: hojas una a una)
    mc(MC.titulo("2 BIG TREES · 8 SMALL", "and the shape of their leaves", y=.18, esc=8), "two big trees, eight small ones",
       ("the shape of their leaves|fin", .8), [], "titulo arboles"),
    mc(TOAST("RTX 2070 Super", "~10 hours per chunk position", icono="block/redstone_block.png"), "Kminster ran the trees",
       ("every possible chunk position|fin", .6), [], "toast gpu herobrine"),
    mc(MC.sello("1 LEAF READ WRONG", MC.ROJO, x=.5, y=.30, esc=9, giro=-6), "One single leaf had been read wrong",
       ("read wrong|fin", 1.0), [], "sello hoja"),
    mc(MC.rotulo("JAN 16, 2021", "Herobrine's world: Alpha 1.0.16", "item/filled_map.png"), "On January 16th, 2021",
       ("in Alpha 1.0.16|fin", .8), [], "fecha herobrine"),
    peg("One viewer, Redman", "com_UgzZN9DyokI9x2h_reR4AaABAg", "", tam=1000, x=.34, y=.32, dur=7.5),
    # ---------------------------------------------------------------- tradicion (T12 2011→1.18 · T15 Trial Chamber)
    mc(MC.linea_tiempo([(.10, "2020", "1.13 - 1.16", MC.GRIS), (.30, "OCT 2021", "1.18 = 2011 seed", MC.AMARILLO),
                        (.52, "2022", "1.19 · thewildupdate", MC.VERDE), (.74, "NOV 2025", "14 hours", MC.AQUA),
                        (.92, "DEC 2026", "1.17 · 5 years", MC.ROJO)], titulo_="THE PANORAMA TRADITION"),
       "After that, cracking every new title screen", ("panoramas from 1.13 to 1.16 had all been found|fin", .8),
       ["After that", "By the last day"], "linea tradicion"),
    mc(FORO("@JasperBoerstra", "Jappa · Mojang", "Oct 23, 2021", "a nice homage ... how much Minecraft has changed", x=.5, y=.42),
       "A Mojang artist, Jappa", ("how much Minecraft has changed|fin", .8), [], "tuit jappa"),
    mc(MC.rotulo("thewildupdate", "the seed of the 1.19 panorama: just text", "item/name_tag.png", y=.20), "Its seed was a typed phrase",
       ("less than one second|fin", .6), [], "semilla texto 1.19"),
    mc(MC.contador(0, 14, "HOURS", x=.80, y=.28, esc=14, dur_cuenta=1.0), "just fourteen hours after it appeared",
       ("A new record|fin", .8), [], "contador 14 h"),
    mc(MC.sello("THROWN AWAY", MC.ROJO, x=.5, y=.30, esc=10, giro=-6), "the finder threw it away",
       ("confirmed in December 2026|fin", .4), [], "sello 1.17"),
    mc(MC.titulo("TRAILER 2011 → 8K", "all 18 scenes, real worlds", y=.18, esc=8), "for the official trailer's fifteenth",
       ("in their real worlds|fin", .8), [], "titulo trailer 8k"),
    mc(TOAST("Pale Garden · 1.21.4", "fell after 1+ year", icono="block/pale_oak_log.png"), "The Pale Garden panorama",
       ("colors of the biomes|fin", .5), [], "toast pale garden"),
    mc(TOAST("Bedrock = lower half", "Java = the rest", icono="block/bedrock.png"), "So the hunters now split every search",
       ("give away the rest|fin", .5), [], "toast bedrock java"),
    mc(TOAST("Story Mode · 2023", "found from an in-game map", icono="item/filled_map.png"), "In 2023, they found the seed",
       ("an in-game map|fin", .5), [], "toast story mode"),
    # ---------------------------------------------------------------- vacia (T13 cueva de hielo · casilla 2D)
    mc(MC.titulo("~320 KM", "from spawn", y=.20, color=MC.AQUA, esc=10), "about three hundred twenty kilometers",
       ("from spawn|fin", 1.2), [], "titulo 320 km"),
    mc(S.casilla(final="= THE SEED OF THE 26.4 PANORAMA"), "But the seed wasn't a number",
       ("by mistake|fin", .6), ["Leave blank for a random seed", "That's the gray hint text"], "casilla vacia"),
    mc(FORO("Minecraft Forum", "BigAlanM", "2014", "Leave blank for a random seed - nice ice biome", x=.5, y=.42),
       "A player had already shared that exact seed", ("a nice place for ice|fin", .8), [], "foro 2014"),
    mc(TOAST("Bedrock example seed", "= the pack.png seed", icono="block/grass_block_side.png"), "On Bedrock Edition",
       ("The seed of pack dot png|fin", 1.2), [], "toast bedrock pack"),
    # ---------------------------------------------------------------- cierre (T14 colina ↔ sabana)
    mc(MC.boton("Subscribe", y=.70), "subscribe to Mapped in Blocks", ("first world you ever played|fin", .3), ["subscribe", "And tell us"],
       "boton subscribe"),
    mc(CHAT(["<you> my first seed was..."], x=60, abajo=170), "And tell us in the comments",
       ("first world you ever played|fin", 1.2), [], "pregunta comentarios"),
    mc(TOAST("Last video", "Far Lands: 12.5 M blocks", icono="item/compass_00.png"), "our last video walks",
       ("broken edge of the world|fin", .8), [], "toast far lands"),
    dict(tipo="cierra", en=_TOTAL - .8, dur=.7),
]
# §11.5: pared de bloques que tapa el cambio clip → Atlas en 4 cambios de capítulo (segundos = ventanas de atlas_plan.md)
for _c, _b in ((55.9, ("grass_block_top", "dirt", "stone")), (221.6, ("stone", "cobblestone")), (402.8, ("oak_planks", "dirt")),
               (640.8, ("snow", "packed_ice", "blue_ice"))):
    FX.append(dict(tipo="mg", fn=MC.corte(_b), de=_c - .4, a=_c + .4, marcas=[], x=.5, y=.5, sale=0, nombre="corte bloques", ver=1.0))
ROTULOS = []
SFX = {}
PISTAS = [
    dict(sfx="agua", en="A grassy hill, a waterfall", vol=.5),        # la voz lo nombra: se OYE (§R17)
    dict(sfx="cerdo", en="a little pig", vol=.7),
    dict(sfx="toast_in", en="It's the default icon of the game", vol=.5),
    dict(sfx="libro", en="Notch and Dinnerbone both tried to help", vol=.5),
    dict(sfx="pasto", en="Even the grass betrays you", vol=.6),
    dict(sfx="clic", en="If the seed was typed as a word", vol=.6),
    dict(sfx="toast_in", en="a YouTuber called SalC1", vol=.5),
    dict(sfx="levelup", en="less than a day later", vol=.45),
    dict(sfx="cueva", en="thinking it had scrambled", vol=.5),
    dict(sfx="agua", en="along the beach and under the water", vol=.5),
    dict(sfx="orb", en="the alarm went off", vol=.6), dict(sfx="logro", en="The seed was in the last five percent", vol=.55),
    dict(sfx="cerdo", en="the pig", vol=.7),
    dict(sfx="pop", en="One single leaf had been read wrong", vol=.5),
    dict(sfx="logro", en="Kminster finally cracked it", vol=.5),
    dict(sfx="clic", en="Its seed was a typed phrase", vol=.6),
    dict(sfx="clic", en="Leave blank for a random seed", vol=.6),
    dict(sfx="clic", en="And tell us in the comments", vol=.7),
] + [dict(sfx="grava", en=_c - .1, vol=.5) for _c in (55.9, 221.6, 402.8, 640.8)]   # §11.5: grava al caer la pared

# ---- TOMAS ATLAS 3D (atlas/tomas/_lista.json → atlas/render/<T>.mp4): capa de video ABAJO de todos los FX (copia de mc_farlands).
_RAIZ = os.path.dirname(os.path.dirname(_AQUI))
_LA = os.path.join(_AQUI, "atlas", "tomas", "_lista.json")
_TL = sorted(({"id": k, "de": v[0], "a": v[1], "mp4": os.path.join("videos", "mc_pack_seed", "atlas", "render", k + ".mp4")}
              for k, v in _json.load(open(_LA, encoding="utf-8")).items()), key=lambda x: x["de"]) if os.path.exists(_LA) else []
TOMAS = []
for _i, _x in enumerate(_TL):
    if _x["id"] != "T1" and _x["de"] < 1.0:   # 23-dic: entrega.py escribió T6 = [0, 49.17] (tiempo de la toma, no del video)
        raise SystemExit(f"_lista.json: {_x['id']} arranca en {_x['de']} s; debe ir en su ventana del video (atlas_plan.md)")
    if os.environ.get("FAB_SIN_ATLAS") and not os.path.exists(os.path.join(_RAIZ, _x["mp4"])):
        continue   # solo para la hoja de FX antes de que existan los mp4; el render real sigue exigiéndolos
    _en = 0.0 if _x["de"] < .05 else .4
    _sa = 0.0 if _x["a"] > _TOTAL - .8 else .4
    TOMAS.append(dict(tipo="video", ruta=os.path.join(_RAIZ, _x["mp4"]), de=_x["de"], a=_x["a"], desde=0.0, entra=_en, sale=_sa,
                      nombre="toma 3D " + _x["id"]))
FX = TOMAS + FX
