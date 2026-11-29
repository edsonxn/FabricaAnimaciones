# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Las 20 cosas ELIMINADAS de los Zombies de Call of Duty» (SECUENCIA YT, Expediente 141, 29-nov-2026).
Plantilla: videos/cod_protagonistas/efectos.py (kit nucleo/mg_cod.py + peg_estilos/peg_anim/presenta, tema «cod»).
MG NUEVOS de este guion: `C.borrado` (ARCHIVO RECUPERADO con sello ELIMINADO/CANCELADO/…: cierra cada puesto) y `C.carpeta`
(explorador de archivos del juego: archivos de voz de Five, playlists de zm_blue, los nueve mapas del DLC 5).
Citas (post): lo que se OYE es sfx/s_*.mp3 (recortes medidos con _citas.py, Whisper) en PISTAS voz=True, al acabar la frase.
CAMARA = recortes por beat que quitan logos, números de otros videos y webcams de las esquinas (hojas revisadas 29-nov).
    python fab.py cod_zombies_eliminado fx --seco   tiempos      FAB_FX_FINAL=1 python fab.py cod_zombies_eliminado fx hoja
"""
import os

import mg_cod as C
import mg_wow as W
import peg_estilos as PE

TEMA = "cod"
FUNDIDO = {}

_FX, _FY = .75, .30            # fichas: arriba a la derecha
_AQUI = os.path.dirname(os.path.abspath(__file__))
_PEG = os.path.join(_AQUI, "pegatinas")
_MAP = os.path.join(_AQUI, "mapas")
TEMA_MAPA = "cod"


def P(slug):
    for e in (".png", ".jpg", ".webp"):
        r = os.path.join(_PEG, slug + e)
        if os.path.exists(r):
            return r
    return os.path.join(_PEG, slug + ".png")


def ficha(en, titulo, texto, tipo=None, dur=4.0, x=.27, y=.28, ancho=640):
    return dict(tipo="mg", fn=C.ficha(titulo, texto, tipo, ancho=ancho), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="ficha " + titulo, ver=1.2)


def peg(en, slug, titulo, dur=3.4, x=.17, y=.64, tam=380, giro=-5.0):
    return dict(tipo="mg", fn=C.pegatina(P(slug), titulo, tam, giro=giro), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina " + slug, ver=1.0)


def pv(en, slug, titulo, dur=3.6, x=.17, y=.62, tam=400, **anim):
    """Pegatina con marco + entrada + estancia + salida que rotan (catálogo 5-nov-2026)."""
    import peg_anim as PA
    return dict(tipo="mg", fn=PA.variado(P(slug), titulo, tam, tema=TEMA, **anim), en=en, dur=dur, x=x, y=y, sale=.06,
                nombre="pegatina " + slug, ver=1.0)


def pil(fotos, de, a, marcas, nombre, x=.50, y=.58, tam=300, marco="polaroid"):
    import peg_anim as PA
    return dict(tipo="mg", fn=PA.pila([(P(s), e) for s, e in fotos], tam, TEMA, marco), de=de, a=a, marcas=list(marcas),
                x=x, y=y, sale=.06, nombre="pegatina pila " + nombre, ver=2.0)


def sil(en, slug, nombre=None, sub=None, dur=4.2, lado="izq", alto=880, encuadre=(0, .62)):
    fn = PE.silueta(P(slug), nombre, sub, alto=alto, encuadre=encuadre, lado=lado, tema=TEMA)
    x, y = PE.pos_silueta(fn, lado)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.35, nombre="pegatina " + slug, ver=1.4)


def rel(en, slug, nombre=None, sub=None, dur=3.8, x=.77, y=.52, tam=440):
    return dict(tipo="mg", fn=PE.reliquia(P(slug), nombre, sub, tam, tema=TEMA), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="pegatina " + slug, ver=1.2)


def ban(en, slug, nombre=None, sub=None, foco=(.5, .3, 2.0), dur=4.0, y=.5, lado="der"):
    return dict(tipo="mg", fn=PE.banda(P(slug), nombre, sub, foco, lado=lado, tema=TEMA), en=en, dur=dur, x=.5, y=y, sale=.35,
                nombre="pegatina " + slug, ver=1.2)


def cam(en, slug, nombre=None, dur=3.2, x=.16, y=.66, tam=300, foco=(.5, .3, 1.6)):
    return dict(tipo="mg", fn=PE.camafeo(P(slug), nombre, tam, foco, tema=TEMA), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina " + slug, ver=1.0)


def leg(slug, titulo, lineas, de, a, marcas=(), sello=None, x=.78, y=.52, ancho=460, giro=3.5):
    return dict(tipo="mg", fn=PE.legajo(P(slug), titulo, lineas, sello=sello, ancho=ancho, giro=giro, tema=TEMA), de=de, a=a,
                marcas=list(marcas), x=x, y=y, sale=.35, nombre="pegatina " + slug, ver=1.2)


def aba(fotos, de, a, marcas, nombre, x=.30, y=.64, tam=280):
    return dict(tipo="mg", fn=PE.abanico([(P(s), e) for s, e in fotos], tam, tema=TEMA), de=de, a=a, marcas=list(marcas), x=x, y=y,
                sale=.35, nombre="pegatina " + nombre, ver=2.0)


def pant(slug, de, a, zoom=(1.0, 1.10), pan=(0, 0, 0, 0), oscuro=0.0):
    return dict(tipo="pantalla", fn=W.pantalla(P(slug), zoom, pan, oscuro=oscuro), de=de, a=a, entra=.4, sale=.4,
                nombre="pantalla " + slug, ver=2.0)


def puesto(en, n, titulo, sub, dur=4.2):
    return dict(tipo="mg", fn=C.puesto(n, titulo, sub, total=20), en=en, dur=dur, x=.5, y=.80, sale=.4, nombre=f"puesto {n}", ver=1.4)


def mg(fn, de, a, marcas, nombre, x=.5, y=.52):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


def mg_en(fn, en, dur, nombre, x=.5, y=.5):
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


def caso(en, estado, titulo, sub=None, dur=3.2, x=.72, y=.26):
    """Veredicto del expediente (MG propio de este guion): al cerrar cada puesto."""
    return mg_en(C.caso(estado, titulo, sub), en, dur, "caso " + titulo, x=x, y=y)


def zoom(de, a, cuanto=1.15, cx=0.0, cy=0.0):
    return dict(tipo="zoom", de=de, a=a, cuanto=cuanto, entra=.6, sale=.4, cx=cx, cy=cy)


def vid(n, de, a, desde=0.0, recorte=0.0):
    """Corte rápido con OTRO clip ya bajado (medios/scene-NNN.mp4) a cuadro entero (va PRIMERO en FX)."""
    return dict(tipo="video", ruta=os.path.join(_AQUI, "medios", f"scene-{n:03d}.mp4"), de=de, a=a, desde=desde,
                recorte=recorte, entra=.12, sale=.12, nombre=f"corte clip {n:03d}")


def mapa(slug, puntos, de, a, marcas, titulo=None, sub=None, ventana=False, x=.70, y=.42, **kw):
    import mg_mapa as MP
    ruta = next((os.path.join(_MAP, slug + e) for e in (".jpg", ".png") if os.path.exists(os.path.join(_MAP, slug + e))),
                os.path.join(_MAP, slug + ".jpg"))
    fn = MP.mapa(ruta, puntos, TEMA_MAPA, titulo=titulo, sub=sub, modo="ventana" if ventana else "pantalla", **kw)
    if ventana:
        return dict(tipo="mg", fn=fn, de=de, a=a, marcas=marcas, x=x, y=y, sale=.35, nombre="mapa " + slug, ver=3.0)
    fx = dict(tipo="pantalla", fn=fn, de=de, a=a, marcas=marcas, entra=.5, sale=.5, nombre="mapa " + slug, ver=4.0)
    if kw.get("entrada"):
        fx["entra"] = fx["sale"] = .05
    return fx


def _pres(fn, de, a, marcas, nombre):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=.5, y=.5, sale=.06, nombre=nombre, ver=4.0)


def _f(fotos):
    return [(P(s), n) for s, n in fotos]


def carr(fotos, de, a, marcas, titulo=None, marco="carta"):
    import presenta as PR
    return _pres(PR.carrusel(_f(fotos), tema=TEMA, marco=marco, titulo=titulo), de, a, marcas, "carrusel")


def tabl(fotos, hilos, de, a, marcas, titulo=None):
    import presenta as PR
    return _pres(PR.tablero(_f(fotos), hilos, titulo, TEMA), de, a, marcas, "tablero")


def vs(a_, b_, de, a, marcas, ganador=None, titulo=None):
    import presenta as PR
    return _pres(PR.versus(_f([a_])[0], _f([b_])[0], ganador, TEMA, titulo), de, a, marcas, "versus")


def muro(fotos, de, a, marcas, destaca=None, titulo=None):
    import presenta as PR
    return _pres(PR.muro(_f(fotos), tema=TEMA, destaca=destaca, titulo=titulo), de, a, marcas, "muro")






# ------------------------------------------------------------------ MG propios de este guion (29-nov-2026)
def com(en, cid, dur=6.4, x=.36, y=.30, giro=-2):
    """Comentario real del canal (pegatinas/com_<id>.png, ≤ 10 días, ninguno repetido)."""
    return peg(en, "com_" + cid, "", dur=dur, x=x, y=y, tam=760, giro=giro)


def borr(nombre, slug, juego, motivo, estado, de, a, marcas, x=.69, y=.30):
    """ARCHIVO RECUPERADO (MG nuevo `C.borrado`): marca 0 = sello del estado, marca 1 = motivo. Cierra cada puesto."""
    return dict(tipo="mg", fn=C.borrado(nombre, P(slug), juego, motivo, estado), de=de, a=a, marcas=list(marcas), x=x, y=y,
                sale=.35, nombre="MG borrado " + nombre, ver=2.6)


def carp(ruta, archivos, de, a, marcas, resalta=(), nota=None, cols=("ARCHIVO", "TAMAÑO", "ESTADO"), x=.5, y=.46, w=1120):
    """EXPLORADOR DE ARCHIVOS (MG nuevo `C.carpeta`): una fila por marca; solo nombres REALES de investigacion.md."""
    return dict(tipo="mg", fn=C.carpeta(ruta, archivos, resalta, nota, w=w, cols=cols), de=de, a=a, marcas=list(marcas), x=x, y=y,
                sale=.35, nombre="MG carpeta " + ruta, ver=3.0)


_D, _I = dict(x=.80, y=.62), dict(x=.18, y=.64)
_I2, _D2 = dict(x=.18, y=.64, tam=280), dict(x=.80, y=.62, tam=280)

CAMARA = {}   # los clips se recortan con guion.SECUENCIA["recorte_por"] (CAMARA solo mueve FOTOS, secuencia.py:755)

_MAPAS9 = [("zm_prototype", "Nacht", "listo"), ("zm_asylum", "Verrückt", "listo"), ("zm_sumpf", "Shi No Numa", "listo"),
           ("zm_factory", "Der Riese", "listo"), ("zm_theater", "Kino", "listo"), ("zm_pentagon", "Five", "listo"),
           ("zm_cosmodrome", "Ascension", "listo"), ("zm_temple", "Shangri-La", "listo"), ("zm_moon", "Moon", "listo")]

FX = [
    # ---------------- gancho (~25 s): un elemento nuevo cada 2-3 s
    mg_en(C.sello("CLASIFICADO", "EXPEDIENTE 141"), "Expediente ciento", 2.4, "sello", x=.33, y=.42),
    ficha("Asunto: lo que borraron", "Asunto", "Lo que *borraron* de los Zombies.", "INTEL / EXPEDIENTE 141", dur=3.0, x=.73),
    pv("Esto es Verrückt", "verruckt", "Verrückt", dur=2.4, tam=300, **_I),
    pv("mira el arma: es la Jet Gun", "jetgun", "Jet Gun · Black Ops 2", dur=2.8, tam=320, **_D),
    borr("Verrückt", "verruckt", "Black Ops 2 · motor nuevo", None, "cancelado", de="Verrückt rehecho en el motor",
         a=("No es lo único", -.05), marcas=["porque lo cancelaron"]),
    pv("Una motosierra que nunca", "sabertooth", "¿Una motosierra?", dur=2.4, tam=300, **_I),
    pv("Una Torre Eiffel encima", "eiffel", "¿París?", dur=2.4, tam=280, **_D),
    pv("Un modo de zombis entero", "c_bo1_ps4", "Black Ops · PS4", dur=2.6, tam=280, **_I),
    ficha("Todo esto está en los archivos", "Fuentes", "Archivos del juego, *versiones filtradas* y desarrolladores.",
          "INTEL / EXPEDIENTE 141", dur=4.2),
    mg_en(C.objetivo("Nada de esto lo jugaste", "Lo que nunca llegó a tu disco"), "Nada de lo que viene", 2.8, "objetivo nada",
          x=.30, y=.82),
    mg_en(C.contador(20, "COSAS", "ELIMINADAS DE LOS ZOMBIES"), "Veinte cosas eliminadas", 2.6, "contador veinte", x=.70, y=.30),

    # ---------------- 20 · Amm-O-Matic (post: Nikolai)
    puesto("Número veinte. La Amm-O-Matic", 20, "Amm-O-Matic", "WORLD AT WAR · SHI NO NUMA / DER RIESE"),
    pv("para Shi No Numa", "shi_no_numa", "Shi No Numa", dur=2.4, tam=280, **_I),
    pv("y Der Riese", "der_riese", "Der Riese", dur=2.4, tam=280, **_D),
    ficha("te rellenaba la munición", "Amm-O-Matic", "Un *Max Ammo*, pero de pago.", "INTEL / WORLD AT WAR", dur=3.4),
    rel("En los archivos quedó su textura", "ammomatic", "Fresh Lead", "Plomo fresco", dur=4.0),
    mg_en(C.radio("DIRECTOR DE ZOMBIES", "Ni él sabía que existía."), "y ni él sabía que existía", 2.6, "radio director", x=.5, y=.20),
    pv("Nikolai grabó su reacción", "nikolai", "Nikolai Belinski", dur=3.0, tam=320, **_I),
    mg_en(C.radio("NIKOLAI · ARCHIVO DE VOZ", "Escúchalo."), ("Escúchalo|fin", -.6), 1.7, "radio nikolai", x=.5, y=.20),
    borr("Amm-O-Matic", "ammomatic", "World at War · 2008", "Un Max Ammo de pago: nunca se instaló.", "sin_usar",
         de=("Escúchalo|fin", 1.6), a=("En el diecinueve", -.05), marcas=[("Escúchalo|fin", 2.1), ("Escúchalo|fin", 2.6)]),

    # ---------------- 19 · jingle de Juggernog (post)
    puesto("En el diecinueve, el jingle", 19, "El jingle de Juggernog", "WORLD AT WAR · VERRÜCKT"),
    pv("el jingle original de Juggernog", "juggernog", "Juggernog", dur=3.0, tam=300, **_D),
    pv("En los archivos de Verrückt", "verruckt", "Verrückt", dur=2.4, tam=280, **_I),
    mg(C.espejo("Dos jingles", ("Versión final", "Juggernog", ["La canción que conoces"], P("juggernog")),
                ("Archivos de Verrückt", "Primera versión", ["Otra melodía", "Otra letra"], P("verruckt")), "LA MISMA MÁQUINA"),
       de="con otra melodía y otra letra", a=("Y la letra parecía", -.05), marcas=["con otra melodía", "y otra letra"],
       nombre="espejo jingle", y=.50),
    ficha("un anuncio de autoayuda", "La letra", "«La vida es dura… *Endurécete*».", "INTEL / ARCHIVOS DE VERRÜCKT", dur=4.2, x=.73),
    mg_en(C.logro("Jingle recuperado", "Nunca sonó en ninguna máquina"), "Nunca sonó en ninguna", 2.6, "logro jingle", x=.5, y=.30),
    borr("Jingle original", "juggernog", "World at War · Verrückt", "Cambiado antes de salir.", "cambiado",
         de=("Hasta hoy|fin", 3.6), a=("Número dieciocho", -.05), marcas=[("Hasta hoy|fin", 4.2), ("Hasta hoy|fin", 4.8)]),

    # ---------------- 18 · Sabertooth
    puesto("Número dieciocho. La Sabertooth", 18, "Sabertooth", "BLACK OPS · ZOMBIES"),
    rel("una motosierra para los Zombies", "sabertooth", "Sabertooth", "Arma cuerpo a cuerpo", dur=3.6),
    mg_en(C.contador(999, "BALAS", "EN EL CARGADOR"), "Su cargador marcaba", 2.6, "contador 999", x=.30, y=.30),
    mg_en(C.contador(999000, "BALAS", "DE RESERVA"), "y la reserva, novecientos", 2.8, "contador 999000", x=.30, y=.30),
    pv("su versión del Pack-a-Punch", "pap", "Sabertooth 360", dur=3.0, tam=300, **_D),
    mg_en(C.fallida("NUNCA SALIÓ DE LA CAJA", "Sabertooth · Black Ops"), "Pero nunca salió de la caja", 2.4, "fallida sabertooth"),
    pv("Hoy solo la empuñas con mods", "mystery_box", "La caja · sin ella", dur=2.6, tam=280, **_I),
    borr("Sabertooth", "sabertooth", "Black Ops · 2010", "Modelo sin textura y animaciones en los archivos.", "eliminado",
         de="Una motosierra, en un juego", a=("En el diecisiete", -.05), marcas=["Y la tiraron", ("Y la tiraron", .6)]),

    # ---------------- 17 · Fire Sale de Samantha (post)
    puesto("En el diecisiete, la Fire Sale", 17, "Fire Sale de Samantha", "BLACK OPS · KINO DER TOTEN"),
    pv("Pero explicada por Samantha", "samantha", "Samantha Maxis", dur=3.0, tam=320, **_D),
    pv("En Kino der Toten", "kino", "Kino der Toten", dur=2.4, tam=280, **_I),
    rel("reparte cajas misteriosas", "firesale", "Fire Sale", "Cajas a 10 puntos", dur=3.6),
    mg_en(C.contador(10, "PUNTOS", "CADA CAJA"), "a diez puntos", 2.2, "contador 10", x=.30, y=.30),
    ficha("como en unos grandes almacenes", "Samantha", "Anunciando ofertas, *con risa y despedida*.", "INTEL / ARCHIVOS DE KINO",
          dur=3.6, x=.73),
    mg_en(C.radio("SAMANTHA · MEGAFONÍA", "Escucha cómo iba a sonar."), ("Escucha cómo iba|fin", -.4), 4.6, "radio samantha", x=.5, y=.20),
    borr("Fire Sale de Samantha", "samantha", "Black Ops · Kino der Toten", "Nunca sonó en el juego.", "sin_usar",
         de=("Escucha cómo iba|fin", 9.0), a=("Número dieciséis", -.05), marcas=[("Escucha cómo iba|fin", 9.6), ("Escucha cómo iba|fin", 10.2)]),

    # ---------------- 16 · Blackout
    puesto("Número dieciséis. Los jefes", 16, "Jefes de Blackout", "BLACK OPS 4 · BATTLE ROYALE"),
    pv("El Battle Royale de Black Ops 4", "blackout", "Blackout", dur=2.6, tam=280, **_I),
    pv("el Avogadro, el ente", "avogadro", "Avogadro", dur=2.8, tam=320, **_D),
    pv("y Brutus, el guardia", "brutus", "Brutus", dur=2.8, tam=320, **_I),
    pv("el autobús de TranZit", "bus", "El autobús de TranZit", dur=2.8, tam=300, **_D),
    borr("Jefes de Blackout", "avogadro", "Black Ops 4 · Blackout", "Solo se ven cargándolos con herramientas.", "eliminado",
         de="Nunca lo soltaron", a=("Antes del quince", -.05), marcas=["Nunca lo soltaron", ("Nunca lo soltaron", .6)]),

    # ---------------- crítica 1: @yeisontorresgamboa2118 (gracias) + @elcatpan7221 (contraburla)
    com("Antes del quince, dos comentarios", "UgzQosPZLyM1fYVeE914AaABAg", dur=5.6),
    com("Y elcatpan lo resumió", "Ugw1yNkGhDvCaL5mqmN4AaABAg", dur=4.2, x=.62, y=.34, giro=2),
    mg_en(C.contador(0, "DATOS", "EN TRES PALABRAS"), "Tres palabras, cero datos", 2.4, "contador cero", x=.30, y=.30),
    mg_en(C.logro("Gracias, Yeison", "La edición sigue"), "Gracias, Yeison", 2.4, "logro yeison", x=.5, y=.30),
    mg_en(C.objetivo("Practica contando", "Quedan 15 datos"), "para que practiques contando", 2.6, "objetivo contar", x=.30, y=.82),

    # ---------------- 15 · cohete de Revelations
    puesto("En el quince, el cohete", 15, "El cohete de Revelations", "BLACK OPS 3 · REVELATIONS"),
    pv("Revelations cerró la historia", "revelations", "Revelations", dur=2.6, tam=280, x=.84, y=.70),
    mg(C.consola("revelations · cadenas sin usar", ["rocket_panel_opened", "rocket_repaired", "summoning_key_packed",
                                                     "summoning_key_in_rocket"], resalta=(0, 1, 2, 3), nota="Nunca se usan"),
       de="abrir el panel del cohete", a=("Un paso entero", 1.0),
       marcas=["abrir el panel del cohete", "reparar el cohete", "guardar la Llave", "y meter la llave", ("y meter la llave", 1.6)],
       nombre="consola cohete", y=.48),
    rel("Lo único seguro es que la llave", "summoning_key", "Llave de Invocación", "Iba a viajar", dur=3.6, x=.22, y=.62),
    ficha("nadie sabe de qué mapa", "El cohete", "¿De qué mapa salía? *Nadie lo sabe*.", "INTEL / REVELATIONS", dur=3.2, x=.73),
    borr("El cohete", "summoning_key", "Black Ops 3 · Revelations", "Un paso del Easter egg, borrado.", "eliminado",
         de="Lo único seguro", a=("Número catorce", -.05), marcas=["Y se quedó en tierra", ("Y se quedó en tierra", .6)]),

    # ---------------- 14 · perros en Five (post: JFK)
    puesto("Número catorce. Perros", 14, "Perros infernales en Five", "BLACK OPS · FIVE"),
    pv("El mapa del Pentágono", "pentagono", "El Pentágono", dur=2.4, tam=280, **_D),
    aba([("jfk", "Kennedy"), ("nixon", "Nixon"), ("castro", "Castro"), ("mcnamara", "McNamara")], de="con Kennedy, Nixon",
        a=("Pero los cuatro", .9), marcas=["con Kennedy", "Nixon", "Castro", "y McNamara"], nombre="cuatro de five"),
    pv("nunca tuvo rondas de perros", "hellhound", "Perro infernal", dur=2.8, tam=320, **_D),
    pv("Nixon habla de su propio perro", "checkers", "Checkers · 1952", dur=3.0, tam=300, **_I),
    pv("también iba a estar la Wunderwaffe", "wunderwaffe", "¿Wunderwaffe DG-2?", dur=2.8, tam=320, **_D),
    carp("five/sound/vox/", [("vox_plr_0_kill_hellhound_0.wav", "Kennedy", "sin usar"), ("vox_plr_0_kill_hellhound_2.wav", "Kennedy", "sin usar")],
         de="Y Kennedy deja muy claro", a=("Escucha#2|fin", 6.0), marcas=["Y Kennedy deja", "lo que opina de los perros", ("Escucha#2|fin", 1.0)],
         resalta=(0, 1), nota="Perros que nunca llegaron", cols=("ARCHIVO", "VOZ", "ESTADO"), y=.30),
    borr("Perros en Five", "hellhound", "Black Ops · Five", "Las frases quedaron. Los perros, no.", "eliminado",
         de=("Escucha#2|fin", 6.4), a=("En el trece", -.05), marcas=[("Escucha#2|fin", 7.0), ("Escucha#2|fin", 7.6)]),

    # ---------------- 13 · Monty y el Hombre Sombra (post: Kaboom/Insta-Kill)
    puesto("En el trece, dos anunciadores", 13, "Monty y el Hombre Sombra", "BLACK OPS 3 · REVELATIONS"),
    pv("el doctor Monty", "monty", "Doctor Monty", dur=2.6, tam=320, **_I),
    pv("y el Hombre Sombra", "shadowman", "El Hombre Sombra", dur=2.6, tam=320, **_D),
    mg(C.balanza("Los potenciadores", [("Munición máxima", True, "Max Ammo"), ("Muerte instantánea", True, "Insta-Kill"),
                                       ("Liquidación", True, "Fire Sale")]),
       de="munición máxima", a=("Los dos villanos", .4), marcas=["munición máxima", "muerte instantánea", "liquidación"],
       nombre="balanza potenciadores", y=.55),
    ficha("la voz demoníaca de siempre", "El anunciador", "En el juego quedó *la voz de siempre*.", "INTEL / REVELATIONS", dur=3.2, x=.73),
    mg_en(C.radio("MONTY · HOMBRE SOMBRA", "Así sonaban."), ("Así sonaban|fin", -.3), 4.2, "radio anunciadores", x=.5, y=.20),
    borr("Anunciadores", "shadowman", "Black Ops 3 · Revelations", "Grabados y nunca usados.", "sin_usar",
         de=("Así sonaban|fin", 4.1), a=("Número doce", -.05), marcas=[("Así sonaban|fin", 4.6), ("Así sonaban|fin", 5.1)]),

    # ---------------- 12 · el Ingeniero
    puesto("Número doce. El Ingeniero", 12, "El Ingeniero", "BLACK OPS · CALL OF THE DEAD"),
    rel("Un zombi enorme", "engineer", "El Ingeniero", "Con llave inglesa", dur=3.8),
    pv("El jefe de Call of the Dead", "cotd", "Call of the Dead", dur=2.6, tam=280, **_I),
    pv("acabó siendo George Romero", "romero", "George A. Romero", dur=3.0, tam=320, **_D),
    mg_en(C.contador(22, "RONDA", "DEAD OPS ARCADE"), "a partir de la ronda", 2.4, "contador ronda 22", x=.30, y=.30),
    borr("El Ingeniero", "engineer", "Black Ops · 2010", "De jefe a minijuego.", "recortado",
         de="Un jefe de verdad", a=("En el once", -.05), marcas=["degradado a maquinita", ("degradado a maquinita", .6)]),

    # ---------------- 11 · Tessie (BO7)
    puesto("En el once, el choque", 11, "Tessie contra la pirámide", "BLACK OPS 7 · ASHES OF THE DAMNED"),
    pv("Black Ops 7", "c_bo7", "Black Ops 7", dur=2.4, tam=260, x=.16, y=.36),
    pv("Tessie, el autobús", "tessie", "Tessie", dur=2.8, tam=320, **_D),
    pv("Lo contó Kevin Drew", "kevin_drew", "Kevin Drew · Treyarch", dur=3.0, tam=300, **_I),
    mg(C.balanza("Por qué lo quitaron", [("Memoria del juego al límite", False, ""), ("Rehacer la cabaña de Lakewood", False, "")]),
       de="lo quitaron porque", a=("Tessie sobrevivió", -.05), marcas=["llevaba la memoria", "había que rehacer"], nombre="balanza tessie", y=.55),
    borr("El choque de Tessie", "tessie", "Black Ops 7 · Ashes of the Damned", "Por falta de memoria.", "eliminado",
         de="Tessie sobrevivió", a=("Un respiro antes", -.05), marcas=["Por falta de memoria", ("Por falta de memoria", .6)]),

    # ---------------- gracias 1: @blacknoirmitico, @user-Geo_INFNT, @SLBr-r6i, @eduardogutierrez642
    com("Un respiro antes del diez", "UgwKcw7jsGrbMDUzG_14AaABAg", dur=3.4, x=.34, y=.28),
    com("Geo, que es el video", "Ugysccdew_vVzRJLHzF4AaABAg", dur=3.0, x=.64, y=.40, giro=2),
    com("Y SLBr, que por esto", "UgyDTahzuCd2yOY2I8B4AaABAg", dur=4.6, x=.36, y=.34),
    mg_en(C.logro("Servicio esencial", "Expediente 141"), "a partir de hoy esto cuenta", 2.6, "logro servicio", x=.5, y=.30),
    com("Y Eduardo aclaró", "UgwrTBfLYzVeNEZNDPx4AaABAg", dur=7.0, x=.36, y=.30),
    mg_en(C.logro("Anotado, veterano", "World at War"), "Anotado, veterano", 2.4, "logro veterano", x=.5, y=.30),

    # ---------------- 10 · Zombie Defense (BO1 en PS4)
    puesto("Número diez. Un modo entero", 10, "El modo de defensa de torres", "BLACK OPS · PLAYSTATION 4"),
    pv("Cuando Black Ops 1 llegó a PlayStation", "c_bo1_ps4", "Black Ops · PS4", dur=2.6, tam=280, **_D),
    ficha("un modo de defensa de torres", "Modo oculto", "Cámara desde arriba, *torretas* y oleadas.", "INTEL / BLACK OPS", dur=3.6),
    mg_en(C.objetivo("Coloca las torretas", "Menú de selección terminado"), "Tiene hasta su menú", 2.8, "objetivo torretas", x=.30, y=.82),
    mg_en(C.contador(16, "AÑOS", "ESCONDIDO EN EL DISCO"), "Dieciséis años escondido", 2.6, "contador 16", x=.30, y=.30),
    borr("Defensa de torres", "c_bo1", "Black Ops · 2010", "Descubierto en julio de 2026.", "eliminado",
         de="y nadie lo había visto", a=("En el nueve", -.05), marcas=["y nadie lo había visto", ("y nadie lo había visto", .6)]),

    # ---------------- 9 · TranZit original
    puesto("En el nueve, el TranZit", 9, "TranZit original", "BLACK OPS 2 · MAKING OF"),
    pv("En el making of oficial", "c_bo2", "Black Ops 2 · making of", dur=2.6, tam=280, **_I),
    pv("se ve el pueblo de Town", "town", "Town", dur=2.6, tam=280, **_D),
    mg(C.espejo("Dos TranZit", ("Primera versión", "Making of", ["Menos niebla", "Mapa más grande", "Sin lava"], P("town")),
                ("Versión final", "2012", ["Niebla", "Lava", "Pies quemados"], P("tranzit")), "TUVIERON QUE CONDENSARLO"),
       de="El primer TranZit tenía", a=("El resultado ya lo conoces", 2.6), marcas=["El primer TranZit", "El resultado ya lo conoces"],
       nombre="espejo tranzit", y=.50),
    borr("TranZit original", "tranzit", "Black Ops 2 · 2012", "Condensado: llegó la lava.", "cambiado",
         de="y caminar quemándote", a=("Número ocho", -.05), marcas=["y caminar quemándote", ("y caminar quemándote", .6)]),

    # ---------------- 8 · Mob of the Dead más grande
    puesto("Número ocho. El Alcatraz", 8, "Mob of the Dead completo", "BLACK OPS 2 · ALCATRAZ"),
    pv("Mob of the Dead iba a ser", "mob", "Mob of the Dead", dur=2.6, tam=300, **_I),
    pv("una fuga en balsa", "alcatraz", "Alcatraz", dur=2.6, tam=300, **_D),
    mg(C.balanza("Lo que iba a tener", [("Fuga en balsa", False, ""), ("Tiburones y arpón", False, ""), ("Vagonetas de mina", False, ""),
                                         ("Góndola al tejado", True, "")]),
       de="una fuga en balsa", a=("En la versión alfa", -.05), marcas=["una fuga en balsa", "tiburones", "vagonetas", "y una góndola"],
       nombre="balanza mob", y=.55),
    ficha("En la versión alfa", "Versión alfa", "Una *silla eléctrica* y túneles de mina.", "INTEL / MOB OF THE DEAD", dur=3.4, x=.73),
    pv("una Tesla enorme", "blundergat", "Armas de los bocetos", dur=3.0, tam=300, **_I),
    pv("en Blood of the Dead", "blood_dead", "Blood of the Dead · 2018", dur=2.8, tam=300, **_D),
    borr("Mob of the Dead", "mob", "Black Ops 2 · 2013", "Una parte volvió. Los tiburones, no.", "recortado",
         de="Los tiburones, no", a=("En el siete", -.05), marcas=["Los tiburones, no", ("Los tiburones, no", .6)]),

    # ---------------- 7 · Zombies de MW 2019 (vetado)
    puesto("En el siete, el modo Zombies", 7, "Zombies de Modern Warfare", "MODERN WARFARE · 2019"),
    pv("Infinity Ward hizo un prototipo", "c_mw19", "Modern Warfare 2019", dur=2.6, tam=280, **_D),
    mg_en(C.contador(100, "ZOMBIS", "A LA VEZ"), "con cientos de zombis", 2.4, "contador cientos", x=.30, y=.30),
    mg_en(C.radio("DESARROLLADOR · INFINITY WARD", "«Los zombis no pertenecen a Modern Warfare»."), "les dijeron que los zombis",
          3.6, "radio veto", x=.5, y=.20),
    mg(C.linea("La regla", [("2019", "Modern Warfare", "Zombis vetados"), ("2023", "Modern Warfare 3", "Zombis")], h=400),
       de="Cuatro años después", a=("Nadie le avisó", -.05), marcas=["Cuatro años después", "salió con zombis"], nombre="linea regla", y=.60),
    borr("Zombies de MW", "c_mw19", "Modern Warfare · 2019", "Ganó Spec Ops.", "vetado",
         de="Nadie le avisó", a=("Número seis", -.05), marcas=["Nadie le avisó", ("Nadie le avisó", .6)]),

    # ---------------- 6 · habitaciones cerradas de BO4
    puesto("Número seis. Las habitaciones", 6, "Habitaciones cerradas", "BLACK OPS 4 · ZOMBIES"),
    pv(("Las habitaciones cerradas", .8), "c_bo4", "Black Ops 4", dur=2.4, tam=260, x=.16, y=.36),
    ficha("En el código se llaman", "En el código", "Salas *de la narrativa*.", "INTEL / BLACK OPS 4", dur=3.2, x=.73),
    pv("la de Voyage of Despair", "voyage", "Voyage of Despair", dur=2.8, tam=300, **_D),
    pv("La de Blood of the Dead", "blood_dead", "Blood of the Dead", dur=2.6, tam=280, **_I),
    pv("en el Alcatraz de Blackout", "blackout", "Blackout", dur=2.4, tam=260, **_D),
    borr("Las salas cerradas", "voyage", "Black Ops 4 · 2018", "Un Easter egg que nunca se terminó.", "cancelado",
         de="Todo apunta a un Easter egg", a=("En el cinco", -.05), marcas=["que nunca se terminó", ("que nunca se terminó", .6)]),

    # ---------------- 5 · zm_blue
    puesto("En el cinco, el mapa de Caos", 5, "zm_blue", "BLACK OPS 4 · CAOS"),
    pv("terminó en Ancient Evil", "ancient_evil", "Ancient Evil", dur=2.6, tam=300, **_I),
    carp("playlists.json", [("zm_orange", "Ancient Evil", "en uso"), ("zm_blue", "?", "sin salir")],
         de="en las listas de partidas", a=("En el código quedó", -.05), marcas=["en las listas de partidas", "con el nombre interno"],
         resalta=(1,), cols=("NOMBRE INTERNO", "MAPA", "ESTADO"), y=.42),
    carp("zm_blue · cadenas", [("earth_throne_room_waterfall", "", "sin usar")],
         de="una sala del trono", a=("Y el arma que iba", .4), marcas=["una sala del trono"], resalta=(0,), cols=("CADENA", "", "ESTADO"), y=.38),
    ficha("el Ojo de Apofis", "Ojo de Apofis", "Acabó en *Blackout* y en el multijugador.", "INTEL / BLACK OPS 4", dur=3.6, x=.73),
    borr("zm_blue", "ancient_evil", "Black Ops 4 · Caos", "El arma sí salió. Sin mapa.", "cancelado",
         de="El mapa nunca salió", a=("Número cuatro", -.05), marcas=["El arma sí", "Sin mapa"]),

    # ---------------- 4 · Operation Requiem
    puesto("Número cuatro. Operation", 4, "Operation Requiem", "COLD WAR · OUTBREAK"),
    pv("la primera versión de Outbreak", "outbreak", "Outbreak", dur=2.6, tam=300, **_D),
    pv("en los montes Urales", "urales", "Montes Urales", dur=2.6, tam=300, **_I),
    ficha("En una versión de desarrollo", "Versión de desarrollo", "El menú con *su nombre* y una Der Wunderfizz.", "INTEL / COLD WAR",
          dur=3.6, x=.73),
    mg(C.linea("Un mapa, cinco trozos", [("1", "Golova", ""), ("2", "Ruka", ""), ("3", "Duga", ""), ("4", "Sanatorium", ""),
                                          ("5", "Alpine", "")], h=400),
       de="Golova, Ruka", a=("Un mapa vivo", 1.6), marcas=["Golova", "Ruka", "Duga", "Sanatorium", "y Alpine"], nombre="linea outbreak",
       y=.62),
    borr("Operation Requiem", "outbreak", "Cold War · 2020", "Partido en cinco mapas.", "cambiado",
         de="cortado en trozos", a=("Antes del podio", -.05), marcas=["cortado en trozos", ("cortado en trozos", .5)], y=.55),

    # ---------------- crítica 2: @syphonfilterseductiongamep9304
    com("Antes del podio, una corrección", "UgyqImYUxyOFp1M6P9N4AaABAg", dur=6.6),
    borr("Blundergat morada", "blundergat", "Mapa custom de Alcatraz", "Existe. En un mod.", "custom",
         de="Entonces existe", a=("Y viene al caso", .4), marcas=["Como mi Ferrari", "en un mod"], x=.66, y=.34),
    mg_en(C.objetivo("El podio", "Existió · nunca llegó a tu disco"), "porque el podio va justo", 3.0, "objetivo podio", x=.30, y=.82),

    # ---------------- 3 · París (post: Blundell)
    puesto("Número tres. París", 3, "París", "WORLD AT WAR · PACK DE MAPAS 4"),
    pv("la Torre Eiffel, con un", "eiffel", "Torre Eiffel", dur=2.8, tam=320, **_D),
    pv("las catacumbas", "catacumbas", "Catacumbas de París", dur=2.8, tam=300, **_I),
    mg_en(C.fallida("CANCELADO", "Para terminar Black Ops 1"), "Se canceló para terminar", 2.4, "fallida paris"),
    pv("acabó en otro mapa: Moon", "moon", "Moon", dur=2.6, tam=300, **_D),
    mg(C.espejo("El pack de París", ("Idea", "Costa", ["Una costa"], P("eiffel")), ("Black Ops 1", "El de la costa helada", ["Call of the Dead"], P("cotd")),
                "TERMINÓ EN BLACK OPS 1"),
       de="Las otras dos ideas", a=("y el del teatro", -.05), marcas=["una costa", "el de la costa helada"], nombre="espejo costa", y=.50),
    pv("y el del teatro", "kino", "Kino der Toten", dur=2.6, tam=280, **_I),
    pv("la foto de un zombi con la Torre", "der_riese", "La pista en Der Riese", dur=3.0, tam=300, **_D),
    mg_en(C.radio("DIRECTOR DE ZOMBIES", "Lo contó así."), ("lo contó así|fin", -.4), 3.6, "radio blundell", x=.5, y=.20),
    borr("París", "eiffel", "World at War · 2009", "Cancelado para terminar Black Ops 1.", "cancelado",
         de=("lo contó así|fin", 4.6), a=("En el dos", -.05), marcas=[("lo contó así|fin", 5.2), ("lo contó así|fin", 5.8)]),

    # ---------------- 2 · Origins original
    puesto("En el dos, el Origins", 2, "El Origins original", "BLACK OPS 2 · ORIGINS"),
    pv("Antes de la excavación", "origins", "Origins", dur=2.6, tam=300, **_I),
    mg(C.balanza("El primer Origins", [("Un cementerio", True, ""), ("Iglesia con generador", True, ""), ("Cámaras inundadas", True, ""),
                                        ("Robots gigantes", False, "")]),
       de="un cementerio", a=("Se saltaba al zepelín", -.05), marcas=["un cementerio", "una iglesia", "y cámaras subterráneas"],
       nombre="balanza origins", y=.55),
    pv("con un traje de Panzer", "panzer", "Panzer Soldat", dur=2.8, tam=320, **_D),
    ficha("Se saltaba al zepelín", "El zepelín", "Con un *teletransportador*.", "INTEL / ORIGINS", dur=3.0, x=.73),
    borr("El pueblo francés", "origins", "Black Ops 2 · 2013", "Borrado para poner robots.", "cambiado",
         de="Un pueblo entero, borrado", a=("Y el número uno", -.05), marcas=["para poner robots", ("para poner robots", .6)]),

    # ---------------- 1 · DLC 5 de Black Ops 2
    puesto("Y el número uno", 1, "El DLC 5 de Black Ops 2", "BLACK OPS 2 · PACK DE MAPAS 5"),
    pv("El quinto pack de mapas", "c_bo2", "Black Ops 2", dur=2.4, tam=260, x=.16, y=.36),
    carp("dlc5/maps/", _MAPAS9, de="Nueve mapas clásicos", a=("Se canceló#2", -.05),
         marcas=["Nueve mapas", "los cuatro de World at War", ("los cuatro de World at War", .5), ("los cuatro de World at War", 1.0),
                 ("los cuatro de World at War", 1.5), "y los cinco de Black Ops", ("y los cinco de Black Ops", .5),
                 ("y los cinco de Black Ops", 1.0), "hasta la Luna"],
         cols=("ARCHIVO", "MAPA", "ESTADO"), y=.48, w=1000),
    mg_en(C.fallida("CANCELADO", "DLC 5 · Black Ops 2"), "Se canceló. Durante años", 2.2, "fallida dlc5"),
    mg(C.linea("El mito", [("2013", "10 de julio", "Versión terminada"), ("2017", "Black Ops 3", "Zombies Chronicles"),
                            ("2024", "Diciembre", "Se filtra y se juega")], h=400),
       de="Hasta que en diciembre", a=("Ahí está Verrückt", -.05), marcas=["Hasta que en diciembre", "la versión del diez", "y se pudo jugar"],
       nombre="linea dlc5", y=.30),
    pv("Ahí está Verrückt, con la Jet Gun", "jetgun", "Verrückt · Jet Gun", dur=2.8, tam=300, **_D),
    pv("con la Ballista en la pared", "ballista", "Nacht · Ballista", dur=2.8, tam=300, **_I),
    pv("Shi No Numa, con su pantano", "shi_no_numa", "Shi No Numa", dur=2.4, tam=280, **_D),
    pv("La caja de Der Riese", "mystery_box", "Der Riese · la caja", dur=2.4, tam=280, **_I),
    pv("Five, con un arma dibujada", "five", "Five", dur=2.6, tam=280, **_D),
    pv("Y Moon, con el HUD", "moon", "Moon · HUD de Black Ops 2", dur=2.6, tam=300, **_I),
    rel("la vendieron como Zombies Chronicles", "z_chronicles", "Zombies Chronicles", "Black Ops 3 · 2017", dur=3.4, x=.22, y=.56),
    borr("DLC 5", "c_bo2", "Black Ops 2 · 2013", "Hecho en un disco desde 2013.", "cancelado",
         de="Pero ya estaba hecha", a=("Expediente cerrado", -.05), marcas=["En un disco#3", ("En un disco#3", .6)]),

    # ---------------- cierre: pregunta de @urielromero5532 + promo interna al final
    mg_en(C.sello("CERRADO", "EXPEDIENTE 141"), "Expediente cerrado", 1.6, "sello cerrado", x=.33, y=.42),
    mg_en(C.contador(20, "COSAS", "QUE NUNCA LLEGASTE A JUGAR"), "Veinte cosas que existieron", 2.8, "contador cierre", x=.70, y=.30),
    com("Uriel recuerda haber jugado", "UgzoADkcnhqfvlyVctx4AaABAg", dur=8.0),
    pv("empezando con una Kar98", "kar98", "Kar98k", dur=2.6, tam=300, **_D),
    mg_en(C.objetivo("¿Alguien lo reconoce?", "Escríbelo en los comentarios"), "Alguien lo reconoce", 3.2, "objetivo uriel", x=.30, y=.82),
    pv("los veinte efectos Mandela", "c_waw", "20 efectos Mandela de los Zombies", dur=3.4, tam=320, **_D),
    mg_en(C.logro("Suscríbete", "Retírate, soldado"), "Suscríbete", 2.8, "logro suscribete", x=.5, y=.30),
]

PISTAS = [
    dict(sfx="cod_sello", en="Expediente ciento", vol=.30),
    dict(sfx="cod_fallida", en="porque lo cancelaron", vol=.22),
    dict(sfx="cod_puesto", en="Número veinte. La Amm-O-Matic", vol=.24),
    dict(sfx="cod_puesto", en="Número dieciocho. La Sabertooth", vol=.22),
    dict(sfx="cod_fallida", en="Pero nunca salió de la caja", vol=.22),
    dict(sfx="cod_puesto", en="Número dieciséis. Los jefes", vol=.22),
    dict(sfx="cod_logro", en="Gracias, Yeison", vol=.22),
    dict(sfx="cod_puesto", en="Número catorce. Perros", vol=.22),
    dict(sfx="cod_puesto", en="Número doce. El Ingeniero", vol=.22),
    dict(sfx="cod_logro", en="Anotado, veterano", vol=.22),
    dict(sfx="cod_puesto", en="Número diez. Un modo entero", vol=.22),
    dict(sfx="cod_puesto", en="Número ocho. El Alcatraz", vol=.22),
    dict(sfx="cod_puesto", en="Número seis. Las habitaciones", vol=.22),
    dict(sfx="cod_puesto", en="Número cuatro. Operation", vol=.22),
    dict(sfx="cod_puesto", en="Número tres. París", vol=.24),
    dict(sfx="cod_fallida", en="Se canceló para terminar", vol=.22),
    dict(sfx="cod_puesto", en="Y el número uno", vol=.26),
    dict(sfx="cod_fallida", en="Se canceló. Durante años", vol=.22),
    dict(sfx="cod_sello", en="Expediente cerrado", vol=.28),
    # ---- SONIDOS NOMBRADOS (regla 31-oct-2026): la voz los anuncia y se oyen en el hueco (post), a nivel de voz
    dict(sfx="s_nikolai", en=("Escúchalo|fin", .1), vol=1.0, voz=True),
    dict(sfx="s_jugg", en=("Hasta hoy|fin", .1), vol=1.0, voz=True),
    dict(sfx="s_firesale_jingle", en=("Y suena una musiquita|fin", .02), vol=.55),   # «suena una musiquita» se OYE (XSFpEr9lWBM 0:00)
    dict(sfx="s_firesale", en=("Escucha cómo iba|fin", .1), vol=1.0, voz=True),
    dict(sfx="s_jfk", en=("Escucha#2|fin", .1), vol=1.0, voz=True),
    dict(sfx="s_kaboom", en=("Así sonaban|fin", .1), vol=1.0, voz=True),
    dict(sfx="s_blundell", en=("lo contó así|fin", .1), vol=1.0, voz=True),
]
