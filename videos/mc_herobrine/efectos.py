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
TEMA_PEG = "wow"      # colores: tes · wow · er · gaming · spyro · n64 · pokemon · cod · plasti (peg_estilos.TEMAS)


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


# ================================================================================================ mc_herobrine (15-dic-2026)
# Mapped in Blocks (§C22): Atlas VOXEL ≥ 50 % (tomas abajo, bloque TOMAS) + interfaz del juego en 2D (nucleo/mg_mc.py, letra
# bitmap del juego) + sonidos ORIGINALES del juego en sfx/ (extraídos de assets; nada de C418/Lena Raine).
import json as _json
import mg_mc as MC

_AQUI = os.path.dirname(os.path.abspath(__file__))
import sys as _sys  # noqa: E402
_sys.path.insert(0, os.path.join(_AQUI, "atlas"))
from tiempos import w as _tw, TOTAL as _TOTAL  # noqa: E402  (v2: todo amarrado a las palabras del timeline)


def mc(fn, de, a, marcas=(), nombre="mg mc"):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=.5, y=.5, sale=.06, nombre=nombre, ver=1.0)


CAMARA = {}
FUNDIDO = {}
FX = [
    dict(tipo="abre", en=0, dur=.6),
    # ---------------------------------------------------------------- T1 gancho (0-37,9: Atlas) · 2D encima
    mc(MC.cara8(x=.80, y=.40, lado=380, titulo_="TWO WHITE SQUARES"), _tw("intro_1", "two") - 0.21, _tw("intro_2", "mojang") + 0.14, [_tw("intro_1", "white") + 0.03], "cara 8x8 ojos blancos"),
    mc(MC.contador(0, 33, "TIMES REMOVED", x=.84, y=.26, esc=14, color=MC.ROJO, dur_cuenta=3.2), _tw("intro_2", "more") - 0.1,
       _tw("intro_3", "there's") - 0.53, [], "contador removed intro"),   # 15-dic: antes paraba en 5 con «more than thirty»
    mc(MC.titulo("HEROBRINE", "the hidden history", y=.22, esc=10), _tw("intro_4", "of") + 0.16, _tw("intro_4", "forum") - 0.16, [], "titulo HEROBRINE"),
    mc(MC.toast("1 forum post", "2 pixels · 1 painting"), _tw("intro_4", "forum") - 0.16, _tw("ojos_0", "before") - 0.45, [], "toast 1 forum post"),
    # ---------------------------------------------------------------- ojos_0/1 (37,9-49,6: clips) · disco 13 y la captura
    mc(MC.titulo("JULY 30, 2010", y=.20, color=MC.AMARILLO), "On July 30th", ("the music disc", 1.5), [], "fecha jul 30"),
    mc(MC.ahora_suena("Now Playing: C418 - 13"), "music disc thirteen", ("to Minecraft|fin", .4), [], "now playing 13"),
    mc(MC.captura(os.path.join(_AQUI, "pantallas", "cueva_oscura.png"), ancho=1000), "a screenshot of a dark cave",
       ("into the corner|fin", 1.2), [], "captura cueva ojos"),
    # ---------------------------------------------------------------- T2 cueva (49,6-83: Atlas)
    mc(MC.titulo("AUG 1, 2010", y=.18, color=MC.AMARILLO, esc=7), _tw("ojos_3", "day") - 0.3, _tw("ojos_3", "something") + 0.12, [], "fecha aug 1"),
    mc(MC.foro("white eyes?", "minecraft forum", "Aug 1, 2010", "a pair of white pixels in the dark... only when the cave "
               "sounds play", x=.27, y=.70), _tw("ojos_3", "new") + 0.04, _tw("ojos_3", "sounds") - 0.02, [], "foro white eyes"),
    mc(MC.chat(["Cave noises"], x=1330, abajo=200), _tw("ojos_3", "when") - 0.12, _tw("ojos_4", "it") - 0.07, [], "subtitulo cave noises"),
    mc(MC.titulo("WHITE EYES", y=.20, esc=9), _tw("ojos_4", "it") - 0.07, _tw("ojos_4", "remembers") + 0.43, [], "nombre white eyes"),
    mc(MC.etiqueta("she", x=.5, y=.30, esc=7), _tw("ojos_4", "a") - 0.05, _tw("ojos_5", "a") - 0.09, [], "etiqueta she"),
    mc(MC.sello("RENDERING BUG", MC.AQUA, x=.5, y=.20, esc=8, giro=-6), _tw("ojos_5", "a") - 0.09, _tw("ojos_5", "seams") + 0.13, [], "sello rendering bug"),
    # ---------------------------------------------------------------- relato_0 (83-91,6: clips) · el correo a Notch
    mc(MC.titulo("AUG 19, 2010", y=.18, color=MC.AMARILLO, esc=7), "By August 19th", ("had a name#2|fin", .3), [], "fecha aug 19"),
    mc(MC.libro("Someone made a story about your brother. Herobrine.", "- a fan, to Notch"), "A fan wrote", 91.4,
       [], "libro carta a notch"),
    # ---------------------------------------------------------------- ojos_2 (T2) · la historia copiada de 4chan (v2)
    mc(MC.toast("4chan -> forum", "Jul 31, 2010", icono="item/paper.png"), "a story copied from 4chan",
       ("official forum|fin", 1.0), [], "toast 4chan copiada al foro"),
    mc(MC.ahora_suena("Now Playing: C418 - 13"), "listens to disc thirteen", ("watching him|fin", .4), [], "now playing 13 (relato)"),
    # ---------------------------------------------------------------- relato_1 (clips) · la versión del foro (v2)
    mc(MC.toast("Forum version", "he shoots arrows", icono="item/arrow.png"), "In one forum version", ("arrows at you|fin", .8),
       [], "toast version flechas"),
    # ---------------------------------------------------------------- T3 el relato (91,6-131: Atlas)
    mc(MC.toast("4chan · Aug 31, 2010", "the story spreads", icono="item/paper.png"), _tw("relato_2", "was") - 0.04, _tw("relato_2", "alone") - 0.06, [], "toast 4chan"),
    mc(MC.etiqueta("Player", x=.5, y=.26, esc=6), _tw("relato_2", "no"), _tw("relato_3", "he") - 0.05, [], "etiqueta player"),
    mc(MC.foro("Who is this guy?", "you", "Aug 31, 2010", "Saw someone in the fog. Default skin. No name.",
               borra=1.4, x=.28, y=.68), _tw("relato_7", "forums") - 0.04, _tw("relato_7", "a") - 0.04, [], "foro hilo se borra"),
    mc(MC.chat(["[Herobrine -> you] Stop."], x=60, abajo=170), _tw("relato_7", "called") + 0.02, _tw("relato_8", "to") - 0.04, [], "mensaje privado stop"),
    mc(MC.titulo("STOP.", y=.24, color=MC.ROJO, esc=12), _tw("relato_7", "stop") - 0.1, _tw("relato_8", "to") + 0.06, [], "STOP"),
    # ---------------------------------------------------------------- relato_7/8 (131-153: clips) · página muerta y fechas
    mc(MC.foro("Herobrine", "profile", "error", "This page does not exist.", x=.5, y=.40), "His profile leads",
       ("dead page|fin", .5), [], "perfil pagina muerta"),
    mc(MC.libro("I did, but he is no longer with us.", "- Notch"), "says I did", ("with us|fin", 1.0), [], "libro respuesta notch"),
    mc(MC.linea_tiempo([(.18, "AUG 13", "Alpha 1.1.0 released", MC.AQUA), (.42, "AUG 19", "story already around", MC.AMARILLO),
                        (.9, "~1 MONTH", "what the story claims", MC.ROJO)], titulo_="ONE DETAIL DOESN'T ADD UP"),
       "One detail", ("by the 19th|fin", 1.2), ["about a month", "released on August", "by the 19th"], "linea fechas"),
    # ---------------------------------------------------------------- stream (153-176,5: stream REAL) · Copeland
    mc(MC.toast("Brocraft · LIVE", "Copeland · Aug 30, 2010", icono="item/name_tag.png"), "a streamer called Copeland",
       ("Brocraft|fin", 2.0), [], "toast brocraft live"),
    mc(MC.foro("HEROBRINE ON STREAM", "Copeland", "Aug 30, 2010", "Skip to the last 2 minutes. He's real.", x=.5, y=.42),
       "On the forum he posted", ("He's real|fin", .4), [], "foro he's real"),
    # ---------------------------------------------------------------- T4 la casa (176,5-198,2: Atlas)
    mc(MC.foro("HEROBRINE ON STREAM", "Copeland", "Aug 30, 2010", "Skip to the last 2 minutes. He's real.", tacha=.5,
               sello_=("HOAX", MC.ROJO), x=.30, y=.64), _tw("stream_3", "moderators") + 0.08, _tw("stream_3", "already") - 0.1, [], "foro tachado hoax"),
    mc(MC.titulo("THE SECRET", y=.18, color=MC.AMARILLO, esc=8), _tw("stream_4", "the") - 0.03, _tw("stream_5", "copeland") - 0.57, [], "the secret"),
    mc(MC.toast("Retextured painting", "Copeland's trick", icono="painting/kebab.png"), _tw("stream_5", "retextured") - 0.13, _tw("stream_5", "hung") - 0.15, [], "toast retexture"),
    # ---------------------------------------------------------------- stream_6 (T4) · por qué un cuadro (v2)
    mc(MC.titulo("0 PAINTINGS", "in his whole world", y=.18, color=MC.AMARILLO, esc=8), "There were no paintings",
       ("was missing|fin", .3), [], "0 paintings"),
    mc(MC.toast("Doors: wood + iron", "already in his world", icono="item/iron_door.png"), "A door wouldn't work",
       ("wood and iron|fin", .8), [], "toast puertas"),
    # ---------------------------------------------------------------- stream_6/7 + notch (198,2-255,3: clips)
    mc(MC.contador(0, 1, "year of silence", x=.80, y=.30, esc=16, dur_cuenta=.8), "for almost a year", ("a year|fin", 2.2),
       [], "contador 1 año"),
    mc(MC.toast("Patimuss · LIVE", "same night", icono="item/name_tag.png"), "a second streamer Patimuss",
       ("next to a pool of lava|fin", .5), [], "toast patimuss"),
    mc(MC.toast("Retextured door", "Patimuss's trick", icono="item/oak_door.png"), "His Herobrine was", ("retextured door|fin", 1.6),
       [], "toast puerta"),
    # ---------------------------------------------------------------- him (clips) · la web «Him» (v2)
    mc(MC.toast("Him", "Copeland's website", icono="item/ender_eye.png"), "He also put up a website", ("simply Him|fin", 1.2),
       [], "toast web him"),
    mc(MC.captura(os.path.join(_AQUI, "pantallas", "him_web.png"), ojos=False, ancho=1000, y=.50), "On it a Steve face",
       ("eyes that moved|fin", .9), [], "web him: cara con ojos humanos (RECREACION Flow Nano Banana 3, §R36)"),
    mc(MC.etiqueta("RECREATION", x=.5, y=.86, esc=4), "On it a Steve face", ("eyes that moved|fin", .9), [], "rotulo recreacion"),
    mc(MC.revuelto("KAWE PU", "WAKE UP", titulo_="scrambled text, unscrambled", esc=10), "Under it a block",
       ("called Wake Up|fin", 1.0), ["Unscrambled"], "revuelto wake up"),
    mc(MC.toast("Official Discord", "a new sticker", icono="item/name_tag.png"), "a sticker of that face", ("Discord|fin", 1.2),
       [], "toast sticker discord"),
    mc(MC.chat(["<Notch> there's no white eyed creepy mob like that,", "<Notch> but I totally should add one now"]),
       "Notch wrote", ("add one now|fin", 1.4), ["Notch wrote", "but I totally"], "chat notch 1"),
    mc(MC.chat(["<Notch> It's not real.", "<Notch> But it might be soon!"]), "Two days later It's", ("be soon|fin", 1.0),
       ["It's not real", "But it might"], "chat notch 2"),
    mc(MC.titulo("OCTOBER 2010", "no plans of adding him", y=.18, color=MC.AMARILLO, esc=7), "By October he was saying",
       ("adding Herobrine|fin", .3), [], "oct 2010 no plans"),
    mc(MC.libro("Herobrine has never been part of Minecraft. I do not have a dead brother.", "- auto-reply"),
       "automatic reply", ("dead brother|fin", 1.0), [], "libro auto reply"),
    mc(MC.etiqueta("half brother · never met", x=.5, y=.30, esc=6), "He did have a half", ("never met|fin", .8), [],
       "etiqueta medio hermano"),
    # ---------------------------------------------------------------- notch_5-8 (clips) · Dinnerbone, 2012, 2014, la cuenta (v2)
    mc(MC.cartel(["We have no plans", "at all to add", "herobrine.", "- Dinnerbone"], madera="spruce", x=.30, y=.42),
       "Dinnerbone said", ("ever change|fin", .6), [], "cartel dinnerbone"),
    mc(MC.titulo("2012", "awesome · kind of scary", y=.18, color=MC.AMARILLO, esc=8), "In 2012 he admitted",
       ("own game|fin", .3), [], "2012 awesome scary"),
    mc(MC.libro("Only way to stop him is to ignore him.", "- Notch, 2014"), "Only way to stop him", ("ignore him|fin", 1.2),
       [], "libro notch 2014"),
    mc(MC.toast("The Herobrine account", "password resets: daily", icono="item/paper.png"), "the Herobrine account",
       ("every day|fin", .6), [], "toast cuenta herobrine"),
    # ---------------------------------------------------------------- mods (T6 Atlas) · «I Love You» (v2)
    mc(MC.titulo("DEC 10, 2010", "the first Herobrine mod", y=.18, color=MC.AMARILLO, esc=7), "On December 10th",
       ("mod came out|fin", .3), [], "fecha dec 10"),
    mc(MC.toast("Mod: I Love You", "summons Herobrine", icono="block/netherrack.png"), "It was called", ("I Love You|fin", 1.4),
       [], "toast mod i love you"),
    mc(MC.sello("LOST MOD", MC.GRIS, x=.72, y=.24, esc=9, giro=6), "The original mod is lost", ("lost today|fin", 1.0), [],
       "sello lost mod"),
    # ---------------------------------------------------------------- T5 los removidos (255,3-320,2: Atlas)
    mc(MC.titulo("MAY 31, 2011", y=.18, color=MC.AMARILLO, esc=7), _tw("removido_0", "may") - 0.17, _tw("removido_0", "for") - 0.03, [], "fecha may 31"),
    mc(MC.changelog([("Beta 1.6.6", "Removed Herobrine")], x=.30, y=.78, contador=False), _tw("removido_0", "beta") - 0.03, _tw("removido_1", "beta") - 0.16, [_tw("removido_0", "removed") - 0.01], "changelog 1.6.6"),
    mc(MC.cuenta_marcas("TIMES REMOVED", x=.86, y=.24), _tw("removido_0", "removed") - 0.21, _tw("removido_4", "herobrine") + 0.64, [_tw("removido_0", "removed") - 0.01, _tw("removido_1", "17") + 0.02, _tw("removido_1", "18") - 0.02, _tw("removido_1", "10") - 0.02, _tw("removido_4", "prerelease") + 0.04], "contador removed"),
    mc(MC.toast("Beta 1.7 · Beta 1.8", "Removed Herobrine"), _tw("removido_1", "17") - 0.08, _tw("removido_1", "version") - 0.2, [], "toast 1.7 1.8"),
    mc(MC.toast("1.0 · full release", "Removed Herobrine"), _tw("removido_1", "version") + 0.2, _tw("removido_1", "removed") + 0.22, [], "toast 1.0"),
    mc(MC.toast("C418 · composer", "Herobrine SFX: deleted", icono="item/music_disc_13.png"), "Even the composer joined in",
       ("quickly as possible|fin", .4), [], "toast c418"),
    mc(MC.sello("DELETED", MC.ROJO, x=.5, y=.30, esc=11, giro=-8), "and deleted them", ("quickly as possible|fin", .8), [],
       "sello deleted c418"),
    mc(MC.toast("Name Tag", "a new name, 2 years later", icono="item/name_tag.png"), "suggested a new name", ("Griddlebraf|fin", .2), [],
       "toast etiqueta de nombre"),
    mc(MC.titulo("GRIDDLEBRAF", "C418's new name for him", y=.22, color=MC.AQUA, esc=9), "Griddlebraf", ("Griddlebraf|fin", 1.6),
       [], "griddlebraf"),
    mc(MC.toast("1.2.5 pre-release · Mar 2012", "ghost entities removed"), _tw("removido_4", "prerelease") - 0.06, _tw("removido_4", "of") - 0.08, [], "toast prerelease"),
    mc(MC.titulo("LORD HEROBRINE", y=.20, color=MC.ROJO, esc=9), _tw("removido_4", "lord") - 0.12, _tw("removido_5", "the") - 0.1, [], "lord herobrine"),
    mc(MC.toast("Xbox 360 Edition", "Removed Herobrine", icono="item/redstone.png"), _tw("removido_5", "the"), _tw("removido_5", "scrolls") - 0.08, [], "toast xbox"),
    mc(MC.toast("Scrolls · another game", "removed him too", icono="item/paper.png"), _tw("removido_5", "scrolls") + 0.02, _tw("removido_7", "after") - 0.45, [], "toast scrolls"),
    mc(MC.changelog([("1.RV April Fools", "Digitalized Herobrine"), ("1.RV April Fools", "Removed Herobrine")], x=.30, y=.78,
                    contador=False), "One April Fools update", ("same changelog|fin", .4), ["digitalized", "removed him#4"],
       "changelog april fools"),
    mc(MC.contador(2020, 2023, "3 quiet years", x=.5, y=.30, esc=16, color=MC.BLANCO, dur_cuenta=3.0), _tw("removido_7", "1162") - 0.09, _tw("removido_7", "with") + 0.11,
       [_tw("removido_7", "for") - 0.09], "contador años de silencio"),
    mc(MC.toast("1.20 Trails & Tales", "Removed Herobrine", icono="item/cherry_sapling.png" if os.path.exists(
        os.path.join(MC.TEX, "item", "cherry_sapling.png")) else "block/cherry_sapling.png"), _tw("removido_7", "trails") - 0.03, _tw("removido_8", "that") - 0.11, [], "toast trails"),
    mc(MC.contador(5, 33, "official Java changelogs", x=.5, y=.30, esc=20, color=MC.ROJO, dur_cuenta=2.2), _tw("removido_8", "that") - 0.31, _tw("removido_8", "removed") - 0.57,
       [_tw("removido_8", "it") - 0.09], "contador 33"),
    mc(MC.toast("2026", "Removed baby Herobrine"), _tw("removido_8", "2026") - 0.03, _tw("removido_9", "as") - 0.57, [], "toast baby"),
    mc(MC.cartel(["We didn't really", "remove Herobrine,", "because he", "doesn't exist."], x=.28, y=.42), _tw("removido_9", "one") + 0.09, ("Doesn't exist", -.15), [],
       "cartel desarrollador"),
    # ---------------------------------------------------------------- oficial_0/1 (320,2-331,5: clips) · arte oficial
    mc(MC.titulo("DOESN'T EXIST.", y=.22, esc=9), "Doesn't exist", ("showing up|fin", .2), [], "doesn't exist"),
    mc(MC.captura(os.path.join(_AQUI, "pantallas", "wedding_weekend.png"), ojos=False, ancho=780, x=.30, y=.54), "In 2011 he appeared",
       ("weekend|fin", .3), [], "arte oficial wedding weekend (tumblr de Notch, ago-2011, web.archive.org)"),
    mc(MC.toast("Official art · Aug 2011", "Wedding Weekend", icono="item/written_book.png"), "official art", ("weekend|fin", .3),
       [], "toast arte oficial"),
    # ---------------------------------------------------------------- T6 MINECON y altar (331,5-352,9: Atlas)
    mc(MC.titulo("MINECON 2011", "Las Vegas", y=.18, color=MC.AMARILLO, esc=8), _tw("oficial_2", "minecon") + 0.04, _tw("oficial_2", "one") - 0.24, [], "minecon"),
    mc(MC.chat(["<?> How many Fable games are there?"], x=60, abajo=170), _tw("oficial_2", "question") - 0.1, _tw("oficial_2", "games", fin=True) + 1.2, [], "pregunta fable"),
    mc(MC.toast("Console loading tip", "4J removed him? not too sure", icono="block/grass_block_side.png"), "a loading tip",
       ("too sure|fin", .4), [], "toast loading tip"),
    mc(MC.toast("Skin Pack 1", "Herobrine skin, later removed", icono="item/name_tag.png"), "their very first skin pack",
       ("years later#3|fin", .3), [], "toast skin pack"),
    # ---------------------------------------------------------------- oficial_5-11 (clips) · FAQ, cabeza, encuesta, película (v2)
    mc(MC.redactado("Is Herobrine in this game too?", "                              ", esc=5), "The official FAQ",
       ("Redacted|fin", 1.2), ["The answer was", "Redacted"], "faq redacted"),
    mc(MC.toast("Player head · 2017", "now with a beard", icono="item/written_book.png"), "made a player head",
       ("got a beard|fin", .8), [], "toast cabeza barba"),
    mc(MC.encuesta("Is Herobrine real?", [("Believe", 63.7, MC.VERDE), ("Don't believe", 36.3, MC.ROJO)], esc=5, ancho=1100),
       "In 2024 a YouTube poll", ("still believed|fin", 1.0), ["two out of three", "still believed"], "encuesta 63.7"),
    mc(MC.chat(["<slicedlime> Herobrine has been removed."], x=60, abajo=170), "A Mojang developer replied",
       ("been removed|fin", 1.2), [], "chat slicedlime"),
    mc(MC.toast("A Minecraft Movie", "white eyes: left in (VFX)", icono="item/spyglass.png"), "Then came the movie",
       ("ran out of time|fin", .4), [], "toast pelicula"),
    mc(MC.chat(["<Jack Black> We don't know... I hope so."], x=60, abajo=170), "Jack Black was asked", ("I hope so|fin", 1.2),
       [], "chat jack black"),
    mc(MC.titulo("SOMEONE ELSE", "-> links to Herobrine", y=.20, color=MC.ROJO, esc=9), "Those two words",
       ("straight to Herobrine|fin", .6), [], "someone else link"),
    mc(MC.toast("Painting: Wasteland", "the rabbit's name: Herobrine", icono="painting/wasteland.png"), "the rabbit in one of them",
       ("named Herobrine|fin", 1.0), [], "toast wasteland"),
    # ---------------------------------------------------------------- hallado (352,9-375,1: stream REAL) · lost media
    mc(MC.sello("LOST MEDIA", MC.GRIS, x=.5, y=.30, esc=11), "the original streams were lost", ("actually watch it|fin", .3),
       [], "sello lost media"),
    mc(MC.titulo("JULY 15, 2024", "14 years later", y=.18, color=MC.AMARILLO, esc=7), "on July 15th 2024",
       ("streams resurfaced|fin", .6), [], "fecha 2024"),
    mc(MC.sello("FOUND", MC.VERDE, x=.72, y=.26, esc=10), "lost media", ("lost media|fin", 1.4), [], "sello found"),
    # ---------------------------------------------------------------- T7 la semilla (375,1-392,4: Atlas)
    mc(MC.chat(["Seed: 478868574082066804"], esc=7, x=60, abajo=170), _tw("hallado_2", "seed") - 0.08, _tw("hallado_3", "and"), [], "semilla"),
    mc(MC.toast("Alpha 1.0.16_02", "the right version", icono="block/grass_block_side.png"), _tw("hallado_3", "right") + 0.1, _tw("hallado_3", "stood") + 1.4, [], "toast alpha"),
    # ---------------------------------------------------------------- hallado_4/5 (T7/T9) · el launcher y el mundo de Copeland (v2)
    mc(MC.changelog([("Launcher · 2021", "removed Herobrine")], x=.30, y=.78, contador=False), "one fix read",
       ("Alpha version#2|fin", .6), ["removed Herobrine#3"], "changelog launcher"),
    mc(MC.toast("Copeland's world", "published · seed known", icono="block/oak_planks.png"), "He published it",
       ("half-built house#2|fin", .3), [], "toast mundo copeland"),
    # ---------------------------------------------------------------- cierre_0/1 (392,4-412: clips) · Jeb y Copeland
    mc(MC.cartel(["Is Herobrine real?", "Well,", "who knows?", "- Jeb, 2026"]), "Jeb answered", ("who knows|fin", 1.0), [],
       "cartel jeb"),
    mc(MC.libro("As soon as you make him canon, you can't make legends or rumors about him any more.", "- Copeland"),
       "Copeland thinks", ("any more|fin", .2), [], "libro copeland"),
    # ---------------------------------------------------------------- T8 cierre (412-438,75: Atlas)
    mc(MC.toast("1 forum post", "2 pixels · 1 painting"), _tw("cierre_2", "a") - 0.25, _tw("cierre_2", "him") + 0.09, [], "toast resumen"),
    mc(MC.contador(0, 15, "years of being removed", x=.80, y=.28, esc=14, dur_cuenta=1.4), _tw("cierre_2", "him") + 0.09, _tw("cierre_3", "if") + 0.04, [_tw("cierre_2", "for") + 0.07], "15 años"),
    mc(MC.boton("Subscribe", y=.70), _tw("cierre_3", "block") - 0.11, _tw("cierre_3", "the", 3) + 0.03, [_tw("cierre_3", "mapped") - 0.19, _tw("cierre_3", "and") - 0.11], "boton subscribe"),
    mc(MC.chat(["<you> the strangest thing I ever found in my world was..."], x=60, abajo=170), _tw("cierre_3", "us"), _tw("cierre_4", "and") - 0.15, [],
       "pregunta comentarios"),
    dict(tipo="cierra", en=_TOTAL - .8, dur=.7),
]
ROTULOS = []
SFX = {}
PISTAS = [
    dict(sfx="cueva1", en=_tw("ojos_3", "cave") - 0.08, vol=.55),
    dict(sfx="cueva2", en="the cave sounds played", vol=.8),        # la voz lo nombra: se OYE (§R17)
    dict(sfx="cueva3", en=_tw("ojos_5", "tiny") - 0.19, vol=.45),
    dict(sfx="toast_in", en=_tw("intro_4", "forum") - 0.16, vol=.5), dict(sfx="toast_in", en=_tw("relato_2", "was") - 0.04, vol=.5), dict(sfx="toast_in", en=_tw("stream_5", "retextured") - 0.13, vol=.5),
    dict(sfx="libro", en="A fan wrote", vol=.6), dict(sfx="libro", en="says I did", vol=.6),
    dict(sfx="libro", en="automatic reply", vol=.6), dict(sfx="libro", en="Copeland thinks", vol=.6),
    dict(sfx="clic", en=_tw("relato_7", "called") + 0.02, vol=.6), dict(sfx="clic", en=_tw("cierre_3", "and") - 0.11, vol=.7),
    dict(sfx="logro", en=_tw("removido_0", "removed") - 0.01, vol=.45), dict(sfx="orb", en=_tw("removido_1", "17") + 0.02, vol=.5), dict(sfx="orb", en=_tw("removido_1", "18") - 0.02, vol=.5),
    dict(sfx="orb", en=_tw("removido_1", "10") - 0.02, vol=.5), dict(sfx="orb", en=_tw("removido_4", "prerelease") + 0.04, vol=.5), dict(sfx="levelup", en=_tw("removido_8", "it") - 0.09, vol=.45),
    dict(sfx="fuego_prende", en=_tw("mods_2", "light") + .3, vol=.7), dict(sfx="fuego", en=_tw("mods_2", "light") + .7, vol=.45),
    dict(sfx="rompe", en=_tw("stream_3", "deleted") + 0.06, vol=.5),
    dict(sfx="pop", en=_tw("intro_1", "white") + 0.03, vol=.4),
]

# ---- TOMAS ATLAS 3D (atlas/tomas/_lista.json → atlas/render/<T>.mp4): capa de video ABAJO de todos los FX. Cada mp4 dura
# exacto su ventana; fundido .4 s en la entrada y la salida (las tomas no se tocan entre sí).
_RAIZ = os.path.dirname(os.path.dirname(_AQUI))
_LA = os.path.join(_AQUI, "atlas", "tomas", "_lista.json")
_TL = sorted(({"id": k, "de": v[0], "a": v[1], "mp4": os.path.join("videos", "mc_herobrine", "atlas", "render", k + ".mp4")}
              for k, v in _json.load(open(_LA, encoding="utf-8")).items()), key=lambda x: x["de"]) if os.path.exists(_LA) else []
TOMAS = []
for _i, _x in enumerate(_TL):
    _en = 0.0 if _x["de"] < .05 else .4
    _sa = 0.0 if _x["a"] > _TOTAL - .8 else .4
    TOMAS.append(dict(tipo="video", ruta=os.path.join(_RAIZ, _x["mp4"]), de=_x["de"], a=_x["a"], desde=0.0, entra=_en, sale=_sa,
                      nombre="toma 3D " + _x["id"]))
FX = TOMAS + FX
