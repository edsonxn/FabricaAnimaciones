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
TEMA_PEG = "gaming"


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


# ================================================================================================ mc_farlands (19-dic-2026)
# Mapped in Blocks (§C22): Atlas VOXEL ≥ 50 % (Gavilán mc-atlas, bloque TOMAS abajo) + interfaz del juego en 2D (nucleo/mg_mc.py)
# + sonidos ORIGINALES del juego en sfx/ (extraídos de assets; nada de C418/Lena Raine). Anclas = palabras de la voz.
# Animaciones NUEVAS (§R48): MC.f3 (coordenadas que tiemblan) · MC.splash (texto del menú que late) · MC.viaje (barra de 12,5 M
# con Steve + Wolfie) · MC.bits (entero de 32 bits que se atora) · MC.args_java (argumentos de Java que se escriben).
import json as _json
import mg_mc as MC

_AQUI = os.path.dirname(os.path.abspath(__file__))
_TL_JSON = _json.load(open(os.path.join(_AQUI, "timeline.json"), encoding="utf-8")) if os.path.exists(os.path.join(_AQUI, "timeline.json")) else {"total": 600}
_TOTAL = _TL_JSON["total"]


def mc(fn, de, a, marcas=(), nombre="mg mc"):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=.5, y=.5, sale=.06, nombre=nombre, ver=1.0)


CAMARA = {}
FUNDIDO = {}
FX = [
    dict(tipo="abre", en=0, dur=.6),
    # ---------------------------------------------------------------- intro (T1 Atlas: el muro al oeste)
    mc(MC.f3(0, 12550821, dur_cuenta=2.6), "after twelve and a half million blocks", ("stops making sense|fin", 1.2),
       ["after twelve"], "F3 cuenta al borde"),
    mc(MC.toast("Notch · 2011", "\"nobody will\"", icono="item/writable_book.png"), "the man who created the game",
       ("He was wrong|fin", .5), [], "toast notch nobody"),
    mc(MC.contador(0, 14, "and a half years walking", x=.80, y=.28, esc=14, dur_cuenta=1.4), "He arrived fourteen and a half",
       ("on the way|fin", .3), [], "contador 14 años"),
    mc(MC.toast("$500,000+", "raised for charity", icono="item/emerald.png"), "raised more than half a million",
       ("on the way|fin", .6), [], "toast medio millon"),
    mc(MC.toast("Java 26.3", "the bug is back", icono="block/command_block_front.png"), "Mojang quietly put",
       ("into the game|fin", .5), [], "toast 26.3 bug back"),
    mc(MC.titulo("THE FAR LANDS", "the broken edge of Minecraft", y=.22, esc=10), "the hidden history of the Far Lands",
       ("edge of Minecraft|fin", .8), [], "titulo FAR LANDS"),
    # ---------------------------------------------------------------- ruido (clips + T2/T3/T4 Atlas)
    mc(MC.titulo("INFDEV · MARCH 2010", "the terrain rewrite", y=.18, color=MC.AMARILLO, esc=7), "Since a rewrite in March 2010",
       ("during Infdev|fin", .8), [], "fecha infdev"),
    mc(MC.contador(0, 16, "OCTAVES OF NOISE", x=.80, y=.30, esc=16, dur_cuenta=1.2), "Sixteen layers of it",
       ("stacked on top of each other|fin", .5), [], "contador 16 octaves"),
    mc(MC.titulo("STONE  OR  AIR?", y=.22, esc=10), "stone, or air", ("stone, or air|fin", 1.4), [], "stone or air"),
    mc(MC.bits(dur_llenar=3.0), "squeezes them into whole numbers", ("stretched in one direction forever|fin", .3),
       ["squeezes them", "hits that ceiling"], "bits 32 se atoran"),
    mc(MC.titulo("THE EDGE", "the Swiss Cheese Wall", y=.18, esc=10), "The result is the Edge", ("Swiss Cheese Wall|fin", 1.0),
       [], "titulo THE EDGE"),
    mc(MC.titulo("CORNER FAR LANDS", "the Stack · 5-7 layers", y=.18, esc=8), "That's the Corner Far Lands",
       ("height limit|fin", .3), [], "titulo corner"),
    mc(MC.toast("Some layers", "completely flooded", icono="block/stone.png"), "Some are dry", ("completely flooded|fin", .8),
       [], "toast capas inundadas"),
    mc(MC.titulo("THE ABYSS", "all 3 directions break", y=.18, color=MC.ROJO, esc=9), "It's called the Abyss",
       ("impossible to reach|fin", .6), [], "titulo abyss"),
    mc(MC.linea_tiempo([(.15, "FEB 2010", "solid stone past 33.5 M", MC.GRIS), (.50, "MAR 27, 2010", "the true Far Lands", MC.AMARILLO),
                        (.86, "SEP 2011", "pushed out of reach", MC.ROJO)], titulo_="INFDEV TO BETA"),
       "The true Far Lands first appeared", ("thirty-three million blocks|fin", 1.0), ["first appeared", "Before it", "solid stone"],
       "linea infdev"),
    # ---------------------------------------------------------------- raro (clips + T5/T6 Atlas)
    mc(MC.chat(["Rain falls"], x=1330, abajo=200), "rain falls black", ("instead of blue|fin", .6), [], "subtitulo rain"),
    mc(MC.titulo("BLACK RAIN", y=.20, color=MC.BLANCO, esc=9), "rain falls black", ("instead of blue|fin", .4), [], "black rain"),
    mc(MC.chat(["Thunder roars"], x=1330, abajo=200), "Lightning strikes the top", ("start fires|fin", .3), [], "subtitulo thunder"),
    mc(MC.chat(["Squid swims"], x=1330, abajo=200), "squid are everywhere", ("squid are everywhere|fin", 1.4), [], "subtitulo squid"),
    mc(MC.toast("Lag", "falling sand + gravel", icono="block/sand.png"), "It's thousands of blocks of sand",
       ("at the same time|fin", .6), [], "toast lag arena"),
    mc(MC.f3(16700000, 16777216, dur_cuenta=1.6), "At about sixteen point eight million", ("starts repeating|fin", .8),
       ["sixteen point eight"], "F3 16.7M"),
    mc(MC.toast("16,777,216", "the spawn chunk repeats", icono="block/grass_block_side.png"), "the spawn chunk starts repeating",
       ("starts repeating|fin", 1.4), [], "toast spawn repite"),
    mc(MC.titulo("32,000,000", "no blocks · no mobs · no light", y=.18, color=MC.ROJO, esc=9), "At thirty-two million",
       ("light stops working|fin", .6), [], "titulo 32M"),
    mc(MC.titulo("FARTHER LANDS", "~1,004,065,924 blocks", y=.18, esc=9), "one billion blocks out",
       ("the Farther Lands|fin", 1.0), [], "titulo farther lands"),
    mc(MC.toast("Nether = 1/8 scale", "1,568,853 blocks there", icono="block/obsidian.png"), "The Nether is eight times smaller",
       ("takes you straight to the Far Lands|fin", .4), [], "toast nether atajo"),
    mc(MC.sello("CRASH", MC.ROJO, x=.5, y=.30, esc=14), "the game crashes", ("the game crashes|fin", 1.2), [], "sello crash"),
    # ---------------------------------------------------------------- notch (clips) · el blog
    mc(MC.titulo("MARCH 9, 2011", "The Word of Notch · blog", y=.18, color=MC.AMARILLO, esc=7), "In March 2011, he wrote",
       ("terrain generation|fin", .6), [], "fecha blog notch"),
    mc(MC.libro("It'll just get buggier and buggier the further out you are.", "- Notch, 2011"), "no hard limit either",
       ("further out you are|fin", .8), [], "libro buggier"),
    mc(MC.toast("Notch's prediction", "fall into ground blocks", icono="block/stone.png"), "predicted the physics would break",
       ("into ground blocks|fin", .6), [], "toast prediccion"),
    mc(MC.libro("My gut feeling is that nobody ever has so far, and nobody will.", "- Notch, 2011"), "My gut feeling",
       ("very long time|fin", .3), [], "libro nobody will"),
    mc(MC.cartel(["Besides, the bugs", "add mystery and", "charisma to the", "Far Lands."], x=.30, y=.42), "Besides, the bugs",
       ("charisma to the Far Lands|fin", 1.0), [], "cartel charisma"),
    # ---------------------------------------------------------------- kurt (clips + T7 Atlas)
    mc(MC.titulo("FAR LANDS OR BUST", "KurtJMac · March 7, 2011", y=.18, color=MC.AMARILLO, esc=8), "a series called Far Lands or Bust",
       ("Far Lands or Bust|fin", 2.0), [], "titulo FLoB"),
    mc(MC.toast("Episode 11", "heading WEST · no mods", icono="item/compass_00.png"), "in episode eleven",
       ("No cheats|fin", .6), [], "toast oeste"),
    mc(MC.contador(0, 800, "HOURS OF WALKING", x=.80, y=.28, esc=14, dur_cuenta=1.5), "takes around eight hundred hours",
       ("did the math|fin", .6), [], "contador 800 h"),
    mc(MC.toast("Child's Play", "and many other causes", icono="item/emerald.png"), "First for Child's Play",
       ("other causes|fin", .8), [], "toast childs play"),
    # ---------------------------------------------------------------- quitadas (T8 Atlas + clips)
    mc(MC.titulo("BETA 1.8", "the Adventure Update · Sep 2011", y=.18, esc=9), "In September 2011, Beta 1.8",
       ("terrain generator|fin", .5), [], "titulo beta 1.8"),
    mc(MC.titulo("53,905,378,859,432,519", "blocks away", y=.22, color=MC.AMARILLO, esc=6), "fifty-three quadrillion blocks away",
       ("reach them without mods|fin", .6), [], "53 cuatrillones"),
    mc(MC.splash("Check out the far lands!", y=.36), "added a brand new splash text", ("Check out the far lands|fin", 1.6),
       ["Check out the far lands"], "splash check out"),
    mc(MC.sello("BY ACCIDENT", MC.AMARILLO, x=.5, y=.30, esc=12), "fixed the bug by accident", ("fixed the bug by accident|fin", 1.0), [],
       "sello by accident"),
    mc(MC.foro("@notch", "Notch", "Jul 30, 2011", "How about we just rename the \"far lands\" to \"the end\" instead?", x=.5, y=.42),
       "Notch had tweeted", ("the end instead|fin", 1.8), [], "tuit the end"),
    mc(MC.toast("Beta 1.7.3", "frozen. never updated", icono="item/clock_00.png"), "He froze his game in Beta 1.7.3",
       ("never left it|fin", .6), [], "toast 1.7.3 congelado"),
    mc(MC.titulo("WORLD BORDER", "29,999,984 blocks", y=.18, color=MC.AQUA, esc=9), "a proper world border",
       ("broken one|fin", .5), [], "titulo world border"),
    mc(MC.toast("Pocket Edition", "until Bedrock 1.17.30", icono="block/bedrock.png"), "On Pocket Edition",
       ("ocean and bedrock|fin", .5), [], "toast pocket"),
    mc(MC.titulo("SKYGRID", "single blocks in the air", y=.20, esc=9), "Some even had a skygrid", ("could see|fin", .6), [],
       "titulo skygrid"),
    # ---------------------------------------------------------------- llegada (clips + T9 Atlas)
    # llegada_1 (sin toma Atlas): el temblor = otro error de precisión; F3 que tiembla y salta de bloque en bloque
    mc(MC.toast("Precision bug", "jitter doubles with distance", icono="item/compass_00.png"), "It's a different precision bug",
       ("again and again with distance|fin", .8), [], "toast precision"),
    mc(MC.f3(8387900, 8388608, dur_cuenta=2.2), "Past eight million", ("a full block at a time|fin", .8), [], "F3 jitter 8.39M"),
    mc(MC.viaje([(4194304, "2020 · jitter x2"), (8388608, "8.39 M · 1 full block")], y=.66),
       "In episode four hundred seventy", ("charity walk in a video game|fin", .4),
       ["four point one nine million", "In 2024, Guinness"], "viaje jitter"),
    mc(MC.toast("Guinness World Record", "most money · charity walk", icono="item/gold_ingot.png"), "Guinness World Records",
       ("in a video game|fin", .8), [], "toast guinness"),
    mc(MC.toast("KilloCrazyMan · 2020", "Notch donated $6,000", icono="item/emerald.png"), "a player called KilloCrazyMan",
       ("six thousand dollars|fin", .6), [], "toast killocrazyman"),
    mc(MC.foro("@notch", "Notch", "Jun 20, 2020", "Turns out I was wrong about nobody ever walking to farlands!", x=.5, y=.42),
       "Notch tweeted", ("walking to farlands|fin", 1.4), [], "tuit notch wrong"),
    mc(MC.f3(12550700, 12550825, dur_cuenta=2.0), "Kurt pressed F3", ("standing on the Far Lands|fin", .8), ["Kurt pressed F3"],
       "F3 llegada"),
    mc(MC.titulo("OCTOBER 4, 2025", "live on stream", y=.18, color=MC.AMARILLO, esc=8), "on Saturday, October 4th",
       ("live on stream|fin", 1.4), [], "fecha llegada"),
    mc(MC.contador(0, 853, "EPISODES", x=.80, y=.28, esc=14, dur_cuenta=1.0), "Eight hundred fifty-three episodes",
       "About a month later", ["Eight hundred fifty-three"], "contador 853"),
    mc(MC.splash("One does not simply walk to the Far Lands", y=.36, esc=5), "Mojang added a new splash text",
       ("One does not simply walk to the Far Lands|fin", 1.4), ["One does not"], "splash one does not"),
    mc(MC.libro("We said it wasn't possible.... Turns out we were wrong!", "- Mojang, 2026"), "In their own words",
       ("we were wrong|fin", 1.0), [], "libro mojang wrong"),
    # ---------------------------------------------------------------- regreso (clips + T10 Atlas)
    mc(MC.toast("Minecraft: Story Mode", "a house in the Far Lands", icono="item/writable_book.png"), "In Minecraft: Story Mode",
       ("built right in the Far Lands|fin", .3), [], "toast story mode"),
    mc(MC.toast("Smash Bros. Ultimate", "Journey to the Far Lands", icono="item/filled_map.png"), "Super Smash Bros",
       ("Journey to the Far Lands|fin", 1.0), [], "toast smash"),
    mc(MC.titulo("JAVA 26.3 PRE-RELEASE 1", "September 2026", y=.18, color=MC.AMARILLO, esc=7), "something strange showed up",
       ("Pre-Release 1|fin", 1.0), [], "titulo 26.3"),
    mc(MC.sello("NOT IN THE PATCH NOTES", MC.ROJO, x=.5, y=.30, esc=8, giro=-6), "It wasn't in the patch notes",
       ("found it on their own|fin", .4), [], "sello patch notes"),
    mc(MC.args_java("-DMC_DEBUG_ENABLED -DMC_DEBUG_ENABLE_FARLANDS"), "There's no button for it",
       ("special Java arguments|fin", 1.2), ["special Java"], "args java"),
    mc(MC.contador(0, 15, "YEARS LATER", x=.80, y=.28, esc=14, dur_cuenta=1.2), "Fifteen years after",
       ("on purpose|fin", .8), [], "contador 15 años"),
    # ---------------------------------------------------------------- cierre (clips + T11 Atlas)
    peg("Speaking of long walks", "com_UgwDu-XTT9qqicLR67V4AaABAg", "", tam=760, x=.30, y=.30, dur=7.5),
    mc(MC.boton("Subscribe", y=.70), "subscribe to Mapped in Blocks", ("in a single world|fin", .3), ["subscribe", "And tell us"],
       "boton subscribe"),
    mc(MC.chat(["<you> the farthest I ever walked was..."], x=60, abajo=170), "And tell us in the comments",
       ("in a single world|fin", 1.2), [], "pregunta comentarios"),
    mc(MC.toast("Last video", "Herobrine: removed 33 times"), "our last video tracks down", ("thirty-three times|fin", .8), [],
       "toast herobrine"),
    dict(tipo="cierra", en=_TOTAL - .8, dur=.7),
]
ROTULOS = []
SFX = {}
PISTAS = [
    dict(sfx="agua", en="waterfalls pouring", vol=.55),                 # la voz lo nombra: se OYE (§R17)
    dict(sfx="toast_in", en="the man who created the game", vol=.5), dict(sfx="toast_in", en="raised more than half a million", vol=.5),
    dict(sfx="toast_in", en="Mojang quietly put", vol=.5),
    dict(sfx="lluvia", en="rain falls black", vol=.7), dict(sfx="trueno", en="Lightning strikes the top", vol=.6),
    dict(sfx="calamar", en="squid are everywhere", vol=.7), dict(sfx="grava", en="sand and gravel", vol=.8),
    dict(sfx="portal", en="step through a portal", vol=.6), dict(sfx="rompe", en="the game crashes", vol=.7),
    dict(sfx="libro", en="no hard limit either", vol=.6), dict(sfx="libro", en="My gut feeling", vol=.6),
    dict(sfx="lobo", en="His wolf, Wolfie", vol=.7),
    dict(sfx="pasto", en="He would walk west", vol=.6),
    dict(sfx="pop", en="fixed the bug by accident", vol=.5), dict(sfx="pop", en="the game crashes", vol=.4),
    dict(sfx="levelup", en="Guinness World Records", vol=.45), dict(sfx="logro", en="He was standing on the Far Lands", vol=.5),
    dict(sfx="lava", en="sea of lava", vol=.6),
    dict(sfx="clic", en="And tell us in the comments", vol=.7),
]

# ---- TOMAS ATLAS 3D (atlas/tomas/_lista.json → atlas/render/<T>.mp4): capa de video ABAJO de todos los FX (copia de mc_herobrine).
_RAIZ = os.path.dirname(os.path.dirname(_AQUI))
_LA = os.path.join(_AQUI, "atlas", "tomas", "_lista.json")
_TL = sorted(({"id": k, "de": v[0], "a": v[1], "mp4": os.path.join("videos", "mc_farlands", "atlas", "render", k + ".mp4")}
              for k, v in _json.load(open(_LA, encoding="utf-8")).items()), key=lambda x: x["de"]) if os.path.exists(_LA) else []
TOMAS = []
for _i, _x in enumerate(_TL):
    if os.environ.get("FAB_SIN_ATLAS") and not os.path.exists(os.path.join(_RAIZ, _x["mp4"])):
        continue   # solo para la hoja de FX antes de que existan los mp4; el render real sigue exigiéndolos
    _en = 0.0 if _x["de"] < .05 else .4
    _sa = 0.0 if _x["a"] > _TOTAL - .8 else .4
    TOMAS.append(dict(tipo="video", ruta=os.path.join(_RAIZ, _x["mp4"]), de=_x["de"], a=_x["a"], desde=0.0, entra=_en, sale=_sa,
                      nombre="toma 3D " + _x["id"]))
FX = TOMAS + FX
