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


# ================================================================================================ mc_mobs_secretos (27-dic-2026)
# Mapped in Blocks (§C22), primera LISTA: 13 puestos. Atlas VOXEL ≥ 50 % (bloque TOMAS al final) + interfaz del juego (mg_mc) + los
# sonidos ORIGINALES del juego (sonidos_demo.py → sfx/). Nada de C418/Lena Raine.
# Animaciones NUEVAS (§R48, nucleo/mg_mc_mobs.py): B.puesto (13 casillas con huevos) · B.onda (el archivo de sonido real como onda de
# bloques, a escala de su velocidad) · B.receta (mesa de crafteo de un sonido) · B.traduce (alfabeto de encantamientos).
import json as _json
import mg_mc as MC
import mg_mc_mobs as B

TEMA_PEG = "gaming"
_AQUI = os.path.dirname(os.path.abspath(__file__))
_TL_JSON = _json.load(open(os.path.join(_AQUI, "timeline.json"), encoding="utf-8")) if os.path.exists(os.path.join(_AQUI, "timeline.json")) else {"total": 720}
_TOTAL = _TL_JSON["total"]


def TOAST(*a, **k):
    k.setdefault("esc", 6)
    return MC.toast(*a, **k)


def mc(fn, de, a, marcas=(), nombre="mg mc"):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=.5, y=.5, sale=.06, nombre=nombre, ver=1.0)


ORDEN = ["phantom", "creeper", "strider", "zombie", "parrot", "iron_golem", "ghast", "creaking", "rabbit", "warden", "ravager", "axolotl", "enderman"]


def puesto(n, nombre, ancla, bloque="gold_block", dur=3.6):
    return dict(tipo="mg", fn=B.puesto(n, nombre, ORDEN, bloque), en=(ancla, -.05), dur=dur, marcas=[], x=.5, y=.5, sale=.06,
                nombre=f"puesto {n}", ver=1.0)


def sfx(n, en, vol=.6, mas=0.0):
    return dict(sfx=n, en=(en, mas) if mas else en, vol=vol)


# Demostraciones: el sonido ORIGINAL suena solo en la pausa del guion y su onda corre a la vez. Ancla = fin de la frase + .25 s
def demo(filas, sonidos, fin, dur, nombre, y=.80, lado=16, alto_b=4, vol=.95, **k):
    """filas de B.onda; sonidos = [(sfx, segundos tras el fin de la frase)] en el mismo orden de las filas."""
    fx = mc(B.onda(filas, y=y, lado=lado, alto_b=alto_b, **k), (fin, .05), (fin, dur), [(fin, s) for _, s in sonidos], "onda " + nombre)
    return fx, [dict(sfx=n, en=(fin, s), vol=vol) for n, s in sonidos]


CAMARA = {}
FUNDIDO = {}
_D = [
    demo([("random/explode1.ogg", 1, "EXPLOSION", "orange_concrete")], [("demo_explosion", .25)], "the sound of an explosion|fin", 2.5, "explosion", y=.72, lado=20),
    demo([("random/explode1.ogg", .70, "EXPLOSION, IN THE GAME", "red_concrete")], [("demo_explosion_lenta", .2)], "every time a creeper goes off|fin", 2.9, "explosion lenta"),
    demo([("mob/zombie/say3.ogg", 1, "ZOMBIE", "lime_concrete")], [("demo_zombie", .25)], "ever heard in the dark|fin", 2.35, "zombie", y=.72, lado=20),
    demo([("mob/villager/idle2.ogg", 1, "VILLAGER", "brown_concrete")], [("demo_aldeano", .15)], "That hmm is him too|fin", 1.95, "aldeano"),
    demo([("mob/parrot/idle6.ogg", 1, "PARROT", "red_concrete")], [("demo_loro", .4)], "One of its normal sounds is a word|fin", 2.2, "loro hello", y=.72, lado=20),
    demo([("mob/ghast/moan6.ogg", 1, "GHAST", "white_concrete")], [("demo_ghast", .3)], "sound like someone crying|fin", 2.6, "ghast"),
    demo([("mob/ghast/affectionate_scream.ogg", 1, "NEVER USED", "pink_concrete")], [("demo_ghast_afecto", .3)], "The file is called affectionate scream|fin", 2.4, "ghast afecto", y=.72, lado=20),
    demo([("mob/ravager/death1.ogg", 1, "RAVAGER", "gray_concrete")], [("demo_ravager", .25)], "This is a ravager|fin", 2.3, "ravager"),
    demo([("mob/pillager/death1.ogg", 1, "PILLAGER", "white_concrete"), ("mob/pillager/death1.ogg", .70, "THE SAME PILLAGER", "red_concrete")],
         [("demo_pillager", .3), ("demo_pillager_lento", 1.9)], "slowed down to seventy percent|fin", 4.2, "pillager lento", alto_b=3),
    demo([("mob/villager/no3.ogg", 1, "VILLAGER", "brown_concrete"), ("mob/villager/no3.ogg", .65, "SLOWED", "orange_concrete")],
         [("demo_aldeano_no", .2), ("silencio", 1.15)], "This is a villager, refusing a trade|fin", 2.1, "aldeano lento", alto_b=3),
    demo([("mob/ravager/idle5.ogg", 1, "RAVAGER, BREATHING", "gray_concrete")], [("demo_ravager_respira", .35)], "this is the ravager breathing|fin", 2.5, "ravager respira"),
    demo([("mob/endermen/idle4.ogg", 1, "ENDERMAN", "purple_concrete")], [("demo_enderman", .15)], "carrying a block of grass|fin", 2.0, "enderman", y=.72, lado=20),
]
FX = [
    dict(tipo="abre", en=0, dur=.4),
    # ---------------------------------------------------------------- 13 phantom (T1 gancho: imagen limpia, sin panel en el grito)
    mc(MC.rotulo("HIS OWN BABY SON", "Samuel Åberg, sound designer", "item/bell.png", y=.17), "he used recordings of his own baby son",
       ("screaming#1|fin", 1.0), [], "rotulo bebe"),
    mc(TOAST("3 nights without sleep", "Phantoms spawn", icono="item/phantom_membrane.png"), "stay up for three nights", ("is a crying baby|fin", .4), [], "toast 3 noches"),
    puesto(13, "The Phantom", "And that's only number thirteen", dur=3.0),
    mc(MC.titulo("13 MOBS", "and what they are hiding", y=.24, color=MC.AMARILLO, esc=14), "These are thirteen mobs", ("hiding behind them|fin", .3), [], "titulo 13 mobs"),
    # ---------------------------------------------------------------- 12 creeper (T2)
    puesto(12, "The Creeper", "Number twelve"),
    mc(MC.rotulo("GUNSHOTS, SLOWED DOWN", "Daniel Rosenfeld, first composer", "item/gunpowder.png", y=.86), "So he took gunshots", ("slowed them down|fin", .5), [], "rotulo disparos"),
    mc(B.onda([("random/fuse.ogg", 1, "TNT FUSE", "red_concrete"), ("random/fuse.ogg", .5, "CREEPER HISS", "lime_concrete")], y=.80, lado=16, alto_b=3),
       "It's the fuse of a block", ("played at half speed|fin", 1.1), ["the fuse of a block", "played at half speed"], "onda mecha"),
    mc(TOAST("Jeb, on the creeper", "would not be added today", icono="item/writable_book.png"), "probably wouldn't be added anymore", ("what players build|fin", .4), [], "toast jeb"),
    mc(B.receta([(3, "item/gunpowder.png", "A BURNING FUSE"), (4, "item/iron_nugget.png", "A GUNSHOT")], "item/creeper_spawn_egg.png", "THE CREEPER", x=.5, y=.42),
       "So the most famous monster", ("followed by a gun|fin", 1.0), ["is a burning fuse", "followed by a gun", ("followed by a gun|fin", .1)], "receta creeper"),
    # ---------------------------------------------------------------- 11 strider (T3)
    puesto(11, "The Strider", "Number eleven", "netherrack"),
    mc(MC.rotulo("REMOVED: TOO SAD", "Brandon Pearce, developer", "item/strider_spawn_egg.png", y=.86), "The developer who made it", ("took it out|fin", .6), [], "rotulo strider"),
    mc(TOAST("No reward. No quest.", "Players do it anyway", icono="item/lava_bucket.png"), "just to keep their striders warm", ("never asks them to|fin", .5), [], "toast lava"),
    # ---------------------------------------------------------------- 10 zombie (T4)
    puesto(10, "The Zombie", "Number ten"),
    mc(MC.rotulo("RECORDED WITH THE FLU", "voice: Daniel Rosenfeld", "item/rotten_flesh.png"), "Rosenfeld had a horrible flu", ("his throat was destroyed|fin", 1.2), [], "rotulo gripe"),
    mc(MC.titulo("HUNTING HIMSELF", "zombie and villager: one voice", y=.14, color=MC.ROJO, esc=11), "it's the same man on both sides", ("hunting himself|fin", .6), [], "titulo mismo"),
    # ---------------------------------------------------------------- 9 parrot (T5)
    puesto(9, "The Parrot", "Number nine", "jungle_planks"),
    mc(TOAST("Cookies tamed parrots", "until players complained", icono="item/cookie.png"), "you tamed them by feeding them cookies", ("poison for real parrots|fin", .4), [], "toast galleta"),
    mc(MC.chat(["<Parrot> hello"], esc=8, x=110, abajo=520), "It's saying hello", ("saying hello|fin", 1.1), [], "chat hello"),
    # ---------------------------------------------------------------- 8 iron golem (T6)
    puesto(8, "The Iron Golem", "Number eight", "iron_block"),
    mc(MC.rotulo("CASTLE IN THE SKY", "Hayao Miyazaki, 1986", "block/poppy.png", y=.86), "It's a tribute to Castle in the Sky", ("Hayao Miyazaki|fin", 1.0), [], "rotulo laputa"),
    # ---------------------------------------------------------------- 7 ghast (T7)
    puesto(7, "The Ghast", "Number seven", "quartz_block_side"),
    mc(MC.rotulo("ROSENFELD'S CAT", "woken up next to a microphone", "item/cat_spawn_egg.png", y=.86), "It's Rosenfeld's cat", ("strange habit|fin", -1.35), [], "rotulo gato"),
    # ---------------------------------------------------------------- 6 creaking (T8)
    puesto(6, "The Creaking", "Number six", "pale_oak_planks"),
    mc(B.receta([(0, "item/stick.png", "TWIGS"), (1, "block/pale_oak_leaves.png", "DEAD LEAVES"), (2, "block/oak_planks.png", "AN OLD CHAIR"),
                 (4, "item/bone_meal.png", "TEETH"), (7, "item/bone.png", "KNUCKLES")], "item/creaking_spawn_egg.png", "THE CREAKING", x=.205, y=.29, esc=4),
       "There's wood in there", ("part of what you hear is a person|fin", .8),
       ["Twigs, dead leaves", "dead leaves", "an old chair", "he also recorded teeth", "of his own knuckles", "part of what you hear is a person"], "receta creaking"),
    # ---------------------------------------------------------------- 5 toast (T9)
    puesto(5, "Toast", "Number five", "white_wool"),
    mc(MC.etiqueta("Toast", y=.20, esc=12), "Toast, and its fur changes", ("its fur changes|fin", .8), [], "etiqueta Toast"),
    mc(MC.foro("r/Minecraft", "a player, for his girlfriend", "June 2014", "Her rabbit went missing this week. Could he be in the game?", x=.69, y=.40, esc=5),
       "In June 2014, a player wrote to Mojang", ("had gone missing|fin", .1), [], "foro toast"),
    mc(TOAST("Toast was added", "by Ryan Holtz, Mojang", icono="item/name_tag.png"), "And a developer, Ryan Holtz", ("Ryan Holtz, did it|fin", .1), [], "toast holtz"),
    mc(B.onda([("mob/rabbit/bunnymurder.ogg", 1, "RABBIT, DYING", "pink_concrete")], y=.76, lado=20, alto_b=4), "in the game's files, the sound of a rabbit",
       ("in the same mood|fin", .3), [("is called bunnymurder|fin", .05)], "onda bunnymurder"),
    # ---------------------------------------------------------------- 4 warden (T10)
    puesto(4, "The Warden", "Number four", "sculk"),
    mc(MC.contador(0, 175, "DESIGNS FOR ONE MONSTER", x=.80, y=.24, esc=16, dur_cuenta=1.2), "Mojang went through a hundred seventy-five", ("to get this monster right|fin", .4), [], "contador 175"),
    mc(TOAST("First prototype", "a cow", icono="item/cow_spawn_egg.png"), "in the dark was a cow", ("lights flicker around it|fin", .2), [], "toast vaca"),
    mc(MC.sello("WORKS AS INTENDED", MC.AMARILLO, x=.5, y=.26, esc=10, giro=-5), "it works as intended", ("it works as intended|fin", 1.1), [], "sello WAI"),
    # ---------------------------------------------------------------- 3 ravager (T11)
    puesto(3, "The Ravager", "Number three", "deepslate_bricks"),
    mc(B.receta([(3, "item/pillager_spawn_egg.png", "PILLAGER"), (4, "item/villager_spawn_egg.png", "VILLAGER"), (5, "item/evoker_spawn_egg.png", "EVOKER")],
                "item/ravager_spawn_egg.png", "THE RAVAGER", x=.5, y=.40), "Mojang never explained", ("We'd rather not know|fin", .5),
       [("Mojang never explained", .3), ("Mojang never explained", .85), ("Mojang never explained", 1.4), "is made from"], "receta ravager"),   # sobre el clip: en T11 tapaba el viaje de las voces
    # ---------------------------------------------------------------- 2 axolotl (T12)
    puesto(2, "The Axolotl", "Number two", "tube_coral_block"),
    mc(MC.rotulo("1 IN 1,200", "blue axolotl, when breeding", "item/axolotl_bucket.png"), "One chance in one thousand two hundred", ("It's a count|fin", .4), [], "rotulo 1 en 1200"),
    mc(MC.cifra(1200, "LEFT IN THE WILD", bloque="light_blue_concrete", y=.24, dur_cuenta=1.2), "only about one thousand two hundred of them", ("In the whole world|fin", .6),
       ["one thousand two hundred of them"], "cifra 1200"),
    mc(MC.rotulo("XOCHIMILCO", "Mexico City", "item/filled_map.png", y=.86), "Their last home is the canals", ("in Mexico City|fin", .9), [], "rotulo Xochimilco"),
    mc(B.traduce(["THE AXOLOTLS", "ARE NOT WHAT", "THEY SEEM"], "MINECRAFT LAUNCHER - UPDATE NOTES"), "someone hid a line in the alphabet", ("are not what they seem|fin", 1.0),
       ["Translated, it says"], "traduce axolotl"),
    # ---------------------------------------------------------------- 1 enderman (T13, T14)
    puesto(1, "The Enderman", "Number one", "end_stone", dur=3.0),
    mc(MC.libro("This well-kept secret is that they are trying to bring about the collapse to all dimensions", "Minecraft Game Design", esc=6, x=.76),
       "But an official Minecraft book", ("a well-kept secret|fin", 1.3), [], "libro secreto"),
    mc(MC.titulo("ONE BLOCK AT A TIME", None, y=.11, color=MC.AMARILLO, esc=11), "one at a time", ("one at a time|fin", 1.2), [], "titulo de uno en uno"),
    mc(MC.sello("PROGRESS", MC.ROJO, x=.5, y=.26, esc=15, giro=-6), "It was progress", ("It was progress|fin", 1.0), [], "sello progreso"),
    # ---------------------------------------------------------------- cierre
    mc(MC.boton("Subscribe", y=.70), "subscribe to Mapped in Blocks", ("subscribe to Mapped in Blocks|fin", .4), ["subscribe", ("subscribe", .7)], "boton subscribe"),
    dict(tipo="cierra", en=_TOTAL - .8, dur=.7),
] + [d for d, _ in _D]
ROTULOS = []
SFX = {}
PISTAS = [
    sfx("demo_phantom", ("Listen to this|fin"), 1.0, .2),
    sfx("toast_in", "stay up for three nights", .45), sfx("demo_mecha_lenta", "You know the hiss", .30), sfx("demo_mecha", "the fuse of a block", .30),
    sfx("demo_mecha_lenta", "played at half speed", .35), sfx("toast_in", "probably wouldn't be added anymore", .45),
    sfx("strider_frio", "starts to shiver", .45), sfx("lava", "dig little pools of lava", .4), sfx("puerta", "breaks down a door", .5),
    sfx("loro_come", "one cookie kills a parrot", .6), sfx("golem", "Sometimes a golem stops", .5), sfx("demo_creaking", "it sounds like this|fin", 1.0, .2),
    sfx("pop", "Twigs, dead leaves", .5), sfx("pop", "dead leaves", .5), sfx("pop", "an old chair", .5), sfx("pop", "he also recorded teeth", .5), sfx("pop", "of his own knuckles", .5),
    sfx("pop", "is a burning fuse", .5), sfx("pop", "followed by a gun", .5), sfx("levelup", "followed by a gun|fin", .35, .1),
    sfx("conejo", "write the word Toast", .5), sfx("toast_in", "And a developer, Ryan Holtz", .45), sfx("bunnymurder", "is called bunnymurder|fin", .6, .05),
    sfx("toast_in", "in the dark was a cow", .45), sfx("demo_warden", "and to the heart|fin", 1.0, .1),
    sfx("demo_evoker", "There's an evoker in there too|fin", .7, .05), sfx("ajolote", "Number two", .5, 1.2), sfx("orb", "Translated, it says", .4),
    sfx("libro", "But an official Minecraft book", .5), sfx("ender_portal", "leaves it over there", .5), sfx("rompe", "one at a time", .5), sfx("clic", "subscribe", .7, .7),
] + [p for _, ps in _D for p in ps if p["sfx"] != "silencio"] \
  + [sfx("piedra", "Number " + n, .5, .2) for n in "twelve eleven ten nine eight seven six five four three two one".split()]

# ---- cortes de bloques al entrar a 4 puestos (cambio de capítulo; los demás entran con su placa)
for _e, _b in (("p10", ("mossy_cobblestone", "stone", "deepslate")), ("p7", ("netherrack", "soul_sand", "magma")), ("p4", ("deepslate", "sculk", "deepslate")), ("p1", ("end_stone", "obsidian", "end_stone"))):
    _c = [e["frases"][0]["t0"] for e in _TL_JSON.get("escenas", []) if e["id"] == _e]
    if _c:
        _c = _c[0] - .2
        FX.append(dict(tipo="mg", fn=MC.corte(_b), de=_c - .4, a=_c + .4, marcas=[], x=.5, y=.5, sale=0, nombre="corte bloques", ver=1.0))
        PISTAS.append(dict(sfx="grava", en=_c - .1, vol=.45))
# ---- TOMAS ATLAS 3D (atlas/tomas/_lista.json → atlas/render/<T>.mp4): capa de video ABAJO de todos los FX (copia de mc_farlands).
_RAIZ = os.path.dirname(os.path.dirname(_AQUI))
_LA = os.path.join(_AQUI, "atlas", "tomas", "_lista.json")
_TL = sorted(({"id": k, "de": v[0], "a": v[1], "mp4": os.path.join("videos", "mc_mobs_secretos", "atlas", "render", k + ".mp4")}
              for k, v in _json.load(open(_LA, encoding="utf-8")).items()), key=lambda x: x["de"]) if os.path.exists(_LA) else []
TOMAS = []
for _i, _x in enumerate(_TL):
    if _x["id"] != "T1" and _x["de"] < 1.0:
        raise SystemExit(f"_lista.json: {_x['id']} arranca en {_x['de']} s; debe ir en su ventana del video (atlas_plan.md)")
    if os.environ.get("FAB_SIN_ATLAS") and not os.path.exists(os.path.join(_RAIZ, _x["mp4"])):
        continue   # solo para la hoja de FX antes de que existan los mp4; el render real sigue exigiéndolos
    # tomas pegadas (T13→T14): corte directo; con fundido se asomaba el clip de abajo (27-dic)
    _en = 0.0 if _x["de"] < .05 or (_i and _x["de"] - _TL[_i-1]["a"] < .05) else .4
    _sa = 0.0 if _x["a"] > _TOTAL - .8 or (_i + 1 < len(_TL) and _TL[_i+1]["de"] - _x["a"] < .05) else .4
    TOMAS.append(dict(tipo="video", ruta=os.path.join(_RAIZ, _x["mp4"]), de=_x["de"], a=_x["a"], desde=0.0, entra=_en, sale=_sa,
                      nombre="toma 3D " + _x["id"]))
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
    _js = os.path.join(_AQUI, "atlas", "tomas", _x["id"] + "_sfx.json")
    if not os.path.exists(_js):
        continue
    for _t, _r, _v in _json.load(open(_js, encoding="utf-8")):
        _s = _x["de"] + _t
        if any(a <= _s <= b for a, b in _SOLO):
            continue
        _nom = "3d_" + "_".join(os.path.splitext(_r)[0].replace("\\", "/").split("/")[-2:])
        _mp3 = os.path.join(_AQUI, "sfx", _nom + ".mp3")
        if not os.path.exists(_mp3):
            _sp.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(_RAIZ, _r), "-ar", "44100", _mp3], check=True)
        PISTAS.append(dict(sfx=_nom, en=round(_s, 3), vol=round(_v * .55, 2)))
