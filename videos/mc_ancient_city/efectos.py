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


# ================================================================================================ mc_ancient_city (31-dic-2026)
# Mapped in Blocks (§C22), 5.º video. Atlas VOXEL ≥ 50 % (bloque TOMAS al final) + interfaz del juego + sonidos ORIGINALES (sonidos_demo.py → sfx/).
# Nada de C418/Lena Raine. Animaciones NUEVAS (§R48): nucleo/mg_mc_ciudad.py (dial, horno, archivos, perdida, notas, codigo).
import json as _json
import mg_mc as MC
import mg_mc_mobs as B
import mg_mc_ciudad as C

TEMA_PEG = "gaming"
_AQUI = os.path.dirname(os.path.abspath(__file__))
_TL_JSON = _json.load(open(os.path.join(_AQUI, "timeline.json"), encoding="utf-8")) if os.path.exists(os.path.join(_AQUI, "timeline.json")) else {"total": 700}
_TOTAL = _TL_JSON["total"]
_PLANOS = os.path.join(_AQUI, "planos.json")


def _WIKI(n, claro=1.0):
    """captura de medios/wiki lista para MC.captura (aclarada con gamma)"""
    from PIL import Image
    im = Image.open(os.path.join(_AQUI, "medios", "wiki", n)).convert("RGB"); im = im.resize((1280, round(im.height * 1280 / im.width)), Image.LANCZOS)
    return im.point([int(255 * (v / 255) ** (1 / claro)) for v in range(256)] * 3).convert("RGBA")


def TOAST(*a, **k):
    k.setdefault("esc", 6)
    return MC.toast(*a, **k)


def mc(fn, de, a, marcas=(), nombre="mg mc"):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=.5, y=.5, sale=.06, nombre=nombre, ver=1.0)


def sfx(n, en, vol=.6, mas=0.0):
    return dict(sfx=n, en=(en, mas) if mas else en, vol=vol)


R, T_, S = MC.rotulo, MC.titulo, MC.sello
CAMARA = {}
FUNDIDO = {}
FX = [
    # ---- gancho
    mc(R("NO HANDLE. NO BUTTON.", "1 of every 3 cities", "block/deepslate_bricks.png", y=.86), "It has no handle", ("only opens for one sound|fin", .2), [], "rotulo sin manija"),
    mc(T_("EATING", "opens the door", y=.20, color=MC.AMARILLO, esc=14), "That's you", ("That's you. Eating|fin", .8), [], "titulo eating"),
    mc(T_("WHO LIVED HERE?", "the files know", y=.20, esc=11), "who lived there", ("buried in the files|fin", .3), [], "titulo quien"),
    mc(B.receta([(0, "item/iron_door.png", "A DOOR"), (1, "item/golden_apple.png", "A KEY"), (3, "item/redstone.png", "A MACHINE"), (4, "item/name_tag.png", "A NAME")],
                "item/echo_shard.png", "ANCIENT CITY", x=.5, y=.44), "We found a door", ("and a name|fin", .5), ["a door, a key", "a key, a machine", "a machine, and a name", "a name. The name"], "receta gancho"),
    # ---- ciudad
    mc(R("Y = -51", "the floor, in every city", "item/compass_00.png", y=.86), "at the same depth", ("nothing else is born|fin", 0), [], "rotulo -51"),
    # 31-dic: fuera «contador 200»: la toma T2 ya trae «200+ BLOCKS» con su regla
    mc(R("STREETS OF WOOL", "wool swallows footsteps", "block/gray_wool.png", y=.86), "Wool swallows footsteps", ("hear them walk|fin", .1), [], "rotulo lana"),
    mc(B.onda([("block/sculk_shrieker/shriek2.ogg", 1, "SCULK SHRIEKER", "diamond_block")], y=.78, lado=18, alto_b=4), ("Because of this|fin", .05), ("Because of this|fin", 2.3), [("Because of this|fin", .25)], "onda grito"),
    mc(TOAST("Sculk shrieker", "set off: 1 of 4", icono="block/sculk_shrieker_top.png"), "Set it off once", ("takes notice|fin", .4), [], "toast 1 de 4"),
    mc(T_("4 OF 4", "it comes", y=.18, color=MC.ROJO, esc=15), "The fourth time", ("The fourth time, it comes|fin", 1.4), [], "titulo 4 de 4"),
    mc(S("SOUND KILLS YOU", MC.ROJO, x=.5, y=.24, esc=11, giro=-4), "Down here, sound is what kills you", ("Down here, sound is what kills you|fin", .7), [], "sello sonido"),
    # ---- marco
    # 31-dic fuera: la toma T3 ya dibuja 22 × 8 en 3D · mc(MC.escala([("WIDE", 22, "reinforced_deepslate_side"), ("TALL", 8, "reinforced_deepslate_side")], "THE FRAME", "blocks", y=.70, dur_paso=.7, ancho=1300), "Twenty-two blocks wide", ("the only road in|fin", .2), ["Twenty-two blocks", "eight blocks tall"], "escala marco"),
    mc(MC.changelog([("PISTONS", "can't push it"), ("WITHER", "can't destroy it"), ("DRAGON", "can't either")], x=.5, y=.84, esc=5, titulo_="REINFORCED DEEPSLATE", contador=False), "Pistons can't push it", ("Not even the dragon can|fin", .4), ["Pistons can't", "The wither can't", "Not even the dragon"], "lista marco"),
    mc(R("OVER A MINUTE, BY HAND", "and it drops nothing", "block/reinforced_deepslate_side.png", y=.86), "It takes more than a minute", ("gives you nothing|fin", .2), [], "rotulo minuto"),
    mc(MC.chat(["<Player1> thats a portal", "<Player2> flint and steel?", "<Player3> nothing happens"], esc=6, x=90, abajo=90), "That's a portal", ("and nothing happened|fin", .4), ["That's a portal", "tried to light it", "nothing happened"], "chat portal"),
    mc(C.perdida("mysterious_frame", y=.36), "It had no picture", ("Mysterious frame|fin", .9), ["only the purple", "Mysterious frame"], "textura perdida"),
    mc(R("sculk_portal", "found in Minecraft: China Edition", "block/sculk.png", y=.86), "there was a second one", ("called sculk portal|fin", .5), [], "rotulo sculk portal"),
    mc(MC.cartel(["ADDING", "MYSTERY"], "dark_oak", x=.5, y=.34, esc=16, tinta=MC.BLANCO), "doing its job", ("Adding mystery|fin", .7), ["Adding mystery"], "cartel misterio"),
    # ---- puerta
    mc(R("NOT A WALL", "under the wooden bridge", "block/piston_side.png", y=.86), "a piece of wall that isn't", ("that isn't a wall|fin", .3), [], "rotulo no pared"),
    mc(TOAST("Sculk sensor", "it listens through the floor", icono="block/sculk_sensor_top.png"), "there's a sensor", ("in front of that frame|fin", .1), [], "toast sensor"),
    mc(T_("3 VERSIONS, 3 LOCKS", None, y=.16, color=MC.AMARILLO, esc=11), "comes in three versions", ("a different lock|fin", .4), [], "titulo 3 cerraduras"),
    mc(R("LOCK 1: ANY NOISE", "open for 9 seconds", "item/leather_boots.png", y=.86), "any noise will do", ("closes behind you|fin", .1), [], "rotulo 1"),
    mc(R("LOCK 2: A LIGHT SWITCH", "one noise opens, the next one closes", "block/lever.png", y=.86), "works like a light switch", ("makes a sound|fin", .1), [], "rotulo 2"),
    mc(R("LOCK 3", "???", "item/golden_apple.png", y=.86, esc=12), "there's the third lock", ("the third lock|fin", .5), [], "rotulo 3"),
    # ---- llave
    mc(C.dial([(1, "FOOTSTEP", "item/leather_boots.png"), (8, "EAT OR DRINK", "item/golden_apple.png")], 8), "every action has a number", ("opens for an eight|fin", .6), ["A footstep is a one", "is an eight"], "dial"),
    mc(C.horno(), "Open it, and you'll find", ("Only an eight leaves a one|fin", .9), ["a wooden shovel", "twenty-four blocks", "a signal of seven", "subtracts seven", "leaves a one"], "horno"),
    mc(S("PASSWORD: SHOVEL", MC.VERDE, x=.5, y=.26, esc=10, giro=-4), "used a shovel", ("shovel as a password|fin", .7), [], "sello pala"),
    mc(TOAST("Chest, by the frame", "always the same item", icono="item/golden_apple.png"), "there's a chest", ("always holds the same thing|fin", .2), [], "toast cofre"),
    mc(T_("ONE GOLDEN APPLE", None, y=.18, color=MC.AMARILLO, esc=13), "One golden apple", ("One golden apple|fin", .9), [], "titulo manzana"),
    mc(R("GOLDEN CARROT > GOLDEN APPLE", "the food changed, the rule didn't", "item/golden_carrot.png", y=.86), "It was a golden carrot", ("changed the rule|fin", .2), [], "rotulo zanahoria"),
    # ---- cuarto
    mc(T_("HOMEWORK", None, y=.24, color=MC.AMARILLO, esc=16), "Homework", ("Homework|fin", .8), [], "titulo tarea"),
    mc(R("TARGET BLOCK", "what happens when something hits it", "block/target_top.png", y=.86), "has a target block", ("something hits it|fin", .1), [], "rotulo diana"),
    mc(R("LECTERN", "reads the page of a book", "block/lectern_top.png", y=.86), "Another one reads", ("on a lectern|fin", .2), [], "rotulo atril"),
    mc(R("LAMPS", "which blocks let the signal through", "block/redstone_lamp_on.png", y=.86), "this one is made of lamps", ("which ones don't|fin", .1), [], "rotulo lamparas"),
    mc(MC.cartel(["REDSTONE", "LESSON 1"], "dark_oak", x=.5, y=.30, esc=15, tinta=MC.BLANCO), "It's a classroom", ("how redstone works|fin", .3), [], "cartel salon"),
    # ---- casas
    mc(C.archivos(["barracks", "camp_1", "chamber_1", "ice_box_1", "sauna_1"], _PLANOS), "in the files, every ruin", ("Ice box. Sauna|fin", .8), ["Barracks. Camp", "Camp. Chamber", "Chamber. Ice box", "Ice box. Sauna", ("Sauna", 0)], "archivos"),
    mc(R("THE BATH", "candles all around the water", "item/white_candle.png", y=.86), "They had a bath", ("around the water|fin", .1), [], "rotulo sauna"),
    mc(R("THE BARRACKS", "somebody is still inside", "item/bone.png", y=.86), "They had barracks", ("a skull inside|fin", .3), [], "rotulo cuartel"),
    mc(R("THE FRIDGE", "stew, golden carrots, baked potatoes", "block/packed_ice.png", y=.86), "The chest inside has", ("baked potatoes|fin", .3), [], "rotulo nevera"),   # 31-dic: la comida ya sale flotando en la toma T11
    mc(MC.ahora_suena("a fridge with a doorbell", 6), "Two note blocks, hidden", ("has a doorbell|fin", .5), [], "suena timbre"),
    peg("a viewer called Keraun", "com_UgynnldniB3ywg2zlkh4AaABAg", "", dur=6.2, tam=1250, x=.40, y=.34),
    mc(MC.boton("SUBSCRIBE", y=.70, esc=8, ancho=170, t_luz=.5, t_clic=1.1), "win that bet, subscribe", ("win that bet, subscribe|fin", 1.3), [], "boton suscribir"),
    # ---- otros
    mc(R("SOUL FIRE", "every light in the city burns blue", "item/soul_lantern.png", y=.86), "Soul fire", ("and soul lanterns|fin", .4), [], "rotulo azul"),
    mc(R("NORMAL TORCHES", "only in some ruined halls", "block/torch.png", y=.86), "wooden beams, and normal torches", ("hold this place up|fin", 0), [], "rotulo antorcha"),
    mc(R("DARK OAK", "the wood of woodland mansions", "block/dark_oak_planks.png", y=.86), "The wood is dark oak", ("who lives in those|fin", .3), [], "rotulo roble"),
    mc(R("SIGN LANGUAGE", "so nobody makes a sound", "item/bell.png", y=.20), "invented a sign language", ("without making a sound|fin", .4), [], "rotulo señas"),   # 31-dic: el libro tapaba a los illagers hablando por señas (T12)
    # ---- portal
    mc(MC.linea_tiempo([(.17, "2022", "the frame", MC.BLANCO), (.83, "2026", "it opens", MC.AMARILLO)], x0=.14, x1=.86, y=.72, esc=7), "after four years of silence", ("It wasn't here|fin", .1), ["after four years", "finally turned it on"], "linea 2022-2026"),
    mc(MC.captura(_WIKI("MCD2_titulo_shirrako.png", 1.15), ojos=False, x=.77, y=.26, ancho=760), "It was in another game", ("Minecraft Dungeons Two|fin", .5), [], "foto dungeons ii"),   # 31-dic: el juego real, sobre T13
    mc(C.notas(y=.84, paso=.26), "a row of eight note blocks", ("the portal wakes up|fin", .3), ["from red to purple"], "ocho notas"),
    mc(T_("THE KEY WAS A SONG", None, y=.08, color=MC.AMARILLO, esc=11), "the key was a song", ("the key was a song|fin", .7), [], "titulo cancion"),
    mc(T_("SOUND KILLS YOU", "and it's the only way out", y=.33, esc=11), "And sound is also", ("the only way out|fin", -.6), [], "titulo sonido"),
    mc(MC.captura(_WIKI("MCD2_Sift_ambience_1.png"), ojos=False, x=.5, y=.49, ancho=900), "there's a whole dimension", ("where sculk comes from|fin", .4), [], "foto del sift"),   # 31-dic: captura oficial, sobre la recreación de T13
    mc(T_("THE SIFT", "where sculk comes from", y=.08, color=MC.AMARILLO, esc=13), "It's called the Sift", ("where sculk comes from|fin", .4), [], "titulo sift"),
    # ---- nombre
    mc(MC.etiqueta("Singer", y=.16, esc=12, opaco=215), "These are the singers", ("They're peaceful|fin", .4), [], "etiqueta singer"),
    mc(C.codigo(["sfx_mob_healthyWarden_idle.ogg", "sfx_mob_healthyWarden_sing_singleNoteF-"], "healthyWarden", "healthy warden", "THE SINGER'S OWN SOUND FILES", y=.21), "that name is in the files", ("It's healthy warden|fin", 1.0), ["It isn't singer", "It's healthy warden"], "codigo healthy warden"),
    mc(B.onda([("mob/warden/ambient_4.ogg", 1, "WARDEN", "diamond_block")], y=.80, lado=18, alto_b=4), ("It's healthy warden. Healthy|fin", .05), ("It's healthy warden. Healthy|fin", 3.0), [("It's healthy warden. Healthy|fin", .25)], "onda warden"),
    mc(S("A SICK ONE?", C.TURQUESA, x=.5, y=.22, esc=12, giro=-4), "A sick one", ("A sick one|fin", .8), [], "sello enfermo"),
    mc(R("THE RIFT", "mid-fight, the warden starts to sway", "item/echo_shard.png", y=.86), "And the warden, in the middle", ("starts to sway|fin", .6), [], "rotulo warden"),   # 31-dic: el libro tapaba el portal de T14
    mc(R("NEVER EXPLAINED", "Mojang left it in the files", "item/name_tag.png", y=.86), "Mojang has never explained", ("would find it|fin", .2), [], "rotulo sin explicar"),
    # ---- cara
    mc(MC.changelog([("26.4", "Added ice caves"), ("26.4", "Added icicles"), ("26.4", "Added chiseled soulshale")], x=.42, y=.44, esc=6, titulo_="DECEMBER 8, 2026", contador=False), "Hidden in the list of changes", ("find it, somewhere|fin", .3), ["Hidden in the list", "there was one block", "nothing to do with it"], "changelog soulshale"),
    mc(TOAST("Chiseled soulshale", "only in Ancient City chests", icono="block/deepslate_tiles.png"), "In the chests of the Ancient", ("chests of the Ancient City|fin", 1.0), [], "toast soulshale"),
    mc(T_("THE FACE OF A SINGER", None, y=.14, color=C.TURQUESA, esc=11), "It's the face of a singer", ("the face of a singer|fin", .9), [], "titulo cara"),
    mc(R("THE SIFT IS COMING", "announced for Minecraft, 2027", "item/echo_shard.png", y=.86), "Mojang has already announced", ("coming to Minecraft|fin", .5), [], "rotulo 2027"),
    # ---- cierre
    mc(R("EAT SOMETHING", "in front of the frame", "item/golden_apple.png", y=.86), "Walk up to the frame", ("And listen|fin", 1.4), [], "rotulo come"),
    mc(MC.chat(["<You> what was behind it?", "<You> what were they running from?"], esc=7, x=90, abajo=430), "tell us what you found", ("running from|fin", .5), ["tell us what you found", "And tell us what"], "chat pregunta"),
    mc(MC.boton("SUBSCRIBE", y=.70, esc=8, ancho=170, t_luz=.5, t_clic=1.1), "subscribe to Mapped", ("Mapped in Blocks|fin", .5), [], "boton suscribir 2"),
    mc(T_("DON'T RUN", None, y=.18, color=MC.ROJO, esc=13), "don't run", ("don't run|fin", 1.6), [], "titulo no corras"),
]

_P = [sfx("demo_comer", ("one sound. This one|fin", .15), .95), sfx("demo_grito", ("Because of this|fin", .2), .95), sfx("demo_sale", ("it comes|fin", .2), .95),
      sfx("demo_puerta", ("a piston door|fin", .3), .95), sfx("cofre", ("One golden apple|fin", .25), .8), sfx("demo_comer_abre", ("and the wall opens|fin", .1), .95),
      sfx("demo_timbre", ("by the entrance|fin", .1), .95), sfx("demo_warden", ("It's healthy warden. Healthy|fin", .2), .95), sfx("demo_comer_abre", ("And listen|fin", .1), .95),
      sfx("demo_final", ("don't run|fin", .15), .95)]
PISTAS = _P + [
    sfx("pasos_lana", "nobody would hear them walk", .5), sfx("sensor", "there's a sensor", .32),
    sfx("sensor", "A footstep is a one", .33), sfx("sensor", "is an eight", .33), sfx("piedra", "a wooden shovel", .5), sfx("piedra", "twenty-four blocks", .5),
    sfx("orb", "leaves a one", .5), sfx("toast_in", "there's a chest", .45), sfx("toast_in", "Set it off once", .45), sfx("libro", "A group of illagers", .5),
    sfx("libro", "And the warden, in the middle", .5), sfx("ocho_notas", "from red to purple", .5), sfx("portal_abre", "the portal wakes up", .3),
    sfx("clic", "win that bet, subscribe", .7, .9), sfx("clic", "subscribe to Mapped", .7, 1.1), sfx("clic", "Barracks. Camp", .4), sfx("clic", "Ice box. Sauna", .4),
    sfx("rompe", "It had no picture", .5), sfx("pop", "That's a portal", .5), sfx("levelup", "It's healthy warden", .35),
]

# ---- cortes de bloques en 4 cambios de capítulo
for _e, _b in (("puerta", ("deepslate_tiles", "deepslate", "gray_wool")), ("cuarto", ("deepslate", "polished_andesite", "deepslate")), ("portal", ("deepslate", "sculk", "deepslate")), ("cara", ("packed_ice", "deepslate", "sculk"))):
    _c = [e["frases"][0]["t0"] for e in _TL_JSON.get("escenas", []) if e["id"] == _e]
    if _c:
        _c = _c[0] - .2
        FX.append(dict(tipo="mg", fn=MC.corte(_b), de=_c - .4, a=_c + .4, marcas=[], x=.5, y=.5, sale=0, nombre="corte bloques", ver=1.0))
        PISTAS.append(dict(sfx="grava", en=_c - .1, vol=.45))

# ---- TOMAS ATLAS 3D: atlas/final/_lista.json {"T1": [de, a], …} (segundos del video) + atlas/final/T1.mp4 + T1_sfx.json. Capa de ABAJO.
_RAIZ = os.path.dirname(os.path.dirname(_AQUI))
_AT = os.path.join(_AQUI, "atlas", "final")
_LA = os.path.join(_AT, "_lista.json")
_TL = sorted(({"id": k, "de": v[0], "a": v[1], "mp4": os.path.join(_AT, k + ".mp4")} for k, v in _json.load(open(_LA, encoding="utf-8")).items()),
             key=lambda x: x["de"]) if os.path.exists(_LA) else []
TOMAS = []
for _i, _x in enumerate(_TL):
    if os.environ.get("FAB_SIN_ATLAS") and not os.path.exists(_x["mp4"]):
        continue
    _en = 0.0 if _x["de"] < .05 or (_i and _x["de"] - _TL[_i-1]["a"] < .05) else .4
    _sa = 0.0 if _x["a"] > _TOTAL - .8 or (_i + 1 < len(_TL) and _TL[_i+1]["de"] - _x["a"] < .05) else .4
    TOMAS.append(dict(tipo="video", ruta=_x["mp4"], de=_x["de"], a=_x["a"], desde=0.0, entra=_en, sale=_sa, nombre="toma 3D " + _x["id"]))
FX = TOMAS + FX

# ---- SONIDO DE LAS TOMAS 3D (atlas/tomas/<T>_sfx.json, segundos dentro de la toma), por debajo de la voz. Los sonidos «demo_*»
# (los que la voz manda escuchar) van SOLOS: lo de la toma que caiga encima se calla.
import subprocess as _sp
def _dur(f):
    return float(_sp.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], text=True))
def _resuelve():
    from secuencia_fx import Capa, _norm as _n
    c = Capa.__new__(Capa); c.bs = []; c.por_id = {}
    c.pal = [(_n(w["w"]), w["s"], w["e"]) for e in _TL_JSON.get("escenas", []) for fr in e["frases"] for w in fr["words"]]
    c.pal = [q for q in c.pal if q[0]]
    return c.ancla
_SOLO = []
for p in PISTAS:
    if p["sfx"].startswith("demo_") and _TL_JSON.get("escenas"):
        _s = _resuelve()(p["en"]); _SOLO.append((_s - .5, _s + _dur(os.path.join(_AQUI, "sfx", p["sfx"] + ".mp3")) + .1))
        p["voz"] = True                                       # a nivel de voz y con la música agachada (§R17: se tiene que oír)
for _x in _TL:
    _js = os.path.join(_AT, _x["id"] + "_sfx.json")
    if not os.path.exists(_js):
        continue
    for _t, _r, _v in _json.load(open(_js, encoding="utf-8")):
        _s = _x["de"] + _t
        if any(a <= _s <= b for a, b in _SOLO):
            continue
        if not os.path.exists(os.path.join(_RAIZ, _r)):
            print("efectos.py: falta el sonido", _r); continue
        _nom = "3d_" + "_".join(os.path.splitext(_r)[0].replace("\\", "/").split("/")[-2:])
        _mp3 = os.path.join(_AQUI, "sfx", _nom + ".mp3")
        if not os.path.exists(_mp3):
            _sp.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(_RAIZ, _r), "-ar", "44100", _mp3], check=True)
        PISTAS.append(dict(sfx=_nom, en=round(_s, 3), vol=round(_v * .55, 2)))

# ---- SONIDOS QUE SE ENCIMABAN A LA VOZ (31-dic): _bajas.json = [[segundo, sonido, factor], …], medido con _nivel_fx.py
_BJ = os.path.join(_AQUI, "_bajas.json")
if os.path.exists(_BJ):
    for _t, _n, _f in _json.load(open(_BJ, encoding="utf-8")):
        for _p in PISTAS:
            if _p["sfx"] == _n and isinstance(_p["en"], (int, float)) and abs(_p["en"] - _t) < .06:
                _p["vol"] = round(_p["vol"] * _f, 3); break
