# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «5 atrocidades del Zampaheces que AYUDASTE a cometer» (SECUENCIA YT, Runa Caída, 18-dic-2026).
Molde: videos/er_bayle_atrocidades/efectos.py (ayudantes, tomas del Atlas y VENTANAS idénticos).
Reglas: docs/estilo_secuencia_yt.md § REGLA DE ORO y § Runa Caída · docs/estilo_atlas3d.md (Atlas 20-30 %, cargado al inicio).
- FICHAS = citas es-ES VERIFICADAS ([EG], dossier.md); erratas del juego tal cual. Diálogos del Zampaheces, Trasno y Roderika:
  ES no verificado → `top` ARRIBA en paráfrasis, sin comillas.
- MG NUEVOS (R48, kit mg_er): tregua_rota (p5_3-p5_6) · firma_sillas (p2b_1-p2b_2) · ritual_cinco (p1_5-p1_6). Del kit con
  datos nuevos: dos_muertes (p2c_0; antes Maliketh). Dentro de las tomas del Atlas: solo bandas abajo y tarjetas.
- Comentarios: 10 en la voz, 8 tarjetas com_ (José Luis y Demoledor van como cartas del abanico de la fila, §R77: sin bloques).
  Revisión: hoja de fx con FAB_FX_FINAL=1 (previews/fx_NN.jpg, MÍRALAS TODAS)
"""
import json
import os

import mg_er as E
import mg_tes as T
import peg_estilos as PE

_AQUI = os.path.dirname(os.path.abspath(__file__))
_PEG = os.path.join(_AQUI, "pegatinas")
_PAN = os.path.join(_AQUI, "pantallas")
_MAP = os.path.join(_AQUI, "mapas")
_FX, _FY = .70, .32     # fichas: arriba a la derecha
TEMA_MAPA = "er"
TEMA = "er"

CAMARA = {}
FUNDIDO = {}

_P = lambda s: os.path.join(_PAN, s + ".jpg")
_G = lambda s: os.path.join(_PEG, s + ".png")
FALTAN = []             # pantallas pedidas que aún no existen (se cubren con su alternativa)


def _ATLAS(prefijo):
    """¿ya existe el final de una toma del Atlas que empiece por `prefijo`? (entonces su mapa 2D de reserva se retira)"""
    d = os.path.join(_AQUI, "atlas", "final")
    return os.path.isdir(d) and any(f.startswith(prefijo) and f.endswith(".mp4") for f in os.listdir(d))


def _hay(slug):
    return os.path.exists(_P(slug))


def pto(xy, nombre, foto=None, tipo=None):
    return (xy[0], xy[1], nombre, tipo, foto) if foto else (xy[0], xy[1], nombre, tipo)


CON_CARA = {"marika", "marika_reina", "melina", "miquella", "malenia", "radahn", "radagon", "messmer", "mohg", "morgott",
            "godfrey", "godrick", "ranni", "rykard", "midra", "rennala", "bayle", "zampaheces", "roderika", "trasno", "gideon",
            "millicent", "parches", "sellen", "nepheli"}


def peg(en, slug, titulo, dur=4.0, x=.17, y=.62, tam=400, **fijo):
    """Pegatina con animación de presentación variada (nucleo/peg_anim.py, regla del 5-nov-2026); los comentarios, tarjeta fija."""
    if slug.startswith("com_"):
        return dict(tipo="mg", fn=T.pegatina(_G(slug), titulo, tam), en=en, dur=dur, x=x, y=y, sale=.3,
                    nombre="pegatina " + slug, ver=1.0)
    import peg_anim as PA
    if (slug.endswith("_cara") or slug in CON_CARA) and "marco" not in fijo:   # vitral y cristal tapan la cara (25-nov)
        rec = PA.es_recorte(_G(slug))
        rot = PA.rotador(PA._video_de(_G(slug)), TEMA)
        fijo["marco"] = rot._saca("marco" + ("R" if rec else ""), [m for m in PA.MARCOS_TODOS if rec or m != "aura"],
                                  lambda o: o not in ("cristal", "vitral"), ult="marco")
    return dict(tipo="mg", fn=PA.variado(_G(slug), titulo, tam, tema=TEMA, **fijo), en=en, dur=dur, x=x, y=y, sale=.06,
                nombre="pegatina " + slug, ver=1.0)


def grande(en, slug, titulo, lado="izq", dur=4.6, tam=600, y=.48, **fijo):
    return peg(en, slug, titulo, dur=dur, x=.25 if lado == "izq" else .75, y=y, tam=tam, **fijo)


def com(en, cid, dur=6.0, x=.28, y=.32, tam=760):
    """Tarjeta del comentario REAL (nucleo/comentarios.tarjeta → pegatinas/com_<id>.png)."""
    return peg(en, "com_" + cid, "", dur=dur, x=x, y=y, tam=tam)


def rel(en, slug, nombre=None, sub=None, dur=4.5, x=.24, y=.44, tam=500):
    """Objeto flotando sobre un círculo de runas."""
    return dict(tipo="mg", fn=PE.reliquia(_G(slug), nombre, sub, tam, tema=TEMA), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="reliquia " + slug, ver=1.2)


def cam(en, slug, nombre=None, dur=3.8, x=.16, y=.66, tam=300, foco=(.5, .2, 2.0)):
    """Medallón para las menciones rápidas."""
    return dict(tipo="mg", fn=PE.camafeo(_G(slug), nombre, tam, foco, tema=TEMA), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="camafeo " + slug, ver=1.0)


def aba(fotos, de, a, marcas, nombre, x=.50, y=.58, tam=290):
    """Cartas que se abren en abanico cuando la voz enumera. fotos = [(slug, etiqueta ≤ 12 letras)]."""
    return dict(tipo="mg", fn=PE.abanico([(_G(s), t) for s, t in fotos], tam, tema=TEMA), de=de, a=a, marcas=list(marcas),
                x=x, y=y, sale=.35, nombre="abanico " + nombre, ver=2.0)


def ficha(en, nombre, texto, tipo=None, icono=None, dur=6.0, a=None, y=None):
    """Ficha del inventario con la cita VERIFICADA. Sin `y`, se baja lo justo para que su borde de arriba quede ≥ 4 %."""
    fn = E.descripcion(nombre, texto, tipo=tipo, icono=_G(icono) if icono else None)
    if y is None:
        y = _FY
        try:
            y = max(_FY, (fn(30.0, 60.0, []).shape[0] / 2 + 46) / 1080)
        except Exception:            # stubs de _anclas.py
            pass
    d = dict(tipo="mg", fn=fn, en=en, x=_FX, y=y, sale=.35, nombre="ficha " + nombre, ver=1.6)
    if a:
        d.pop("en")
        d.update(de=en, a=a)
    else:
        d["dur"] = dur
    return d


def puesto(en, arriba, titulo, dur=3.4):
    return dict(tipo="mg", fn=E.puesto(arriba, titulo), en=en, dur=dur, y=.80, sale=.45, nombre="puesto " + titulo, ver=1.4)


def _opaco(fn):
    """§R72 (16-dic, promesas 30 y 73): el panel de mg_er sale al 84 % (alfa 215); aquí se lleva a 100 % para que el clip de
    debajo no se transparente. Las letras ya eran opacas; el fundido de entrada y salida se conserva."""
    import numpy as np

    def g(dt, dur, marcas):
        im = fn(dt, dur, marcas)
        a = im[..., 3].astype(np.float32) * (255 / 215)
        im[..., 3] = np.minimum(a, 255).astype(np.uint8)
        return im
    return g


def mg(fn, de, a, marcas, nombre, y=.50, x=.5, opaco=False):
    return dict(tipo="mg", fn=_opaco(fn) if opaco else fn, de=de, a=a, marcas=marcas, x=x, y=y, sale=.4, nombre="MG " + nombre,
                ver=5.0)


def vid(slug, de, a, desde=0.0):
    """Corte de un clip EXTRA (medios/<slug>.mp4) a cuadro entero sobre el beat, para que la frase
    se vea justo cuando la voz la dice sin mover los beats (promesas 28, 47, 50, 69). Van DEBAJO de MG y pegatinas."""
    return dict(tipo="video", ruta=os.path.join(_AQUI, "medios", slug + ".mp4"), de=de, a=a, desde=desde, entra=.12, sale=.12,
                nombre="corte " + slug)


def foto(en, slug, titulo, dur=5.0, x=.24, y=.55, tam=520):
    """Captura REAL del juego de pantallas/<slug>.jpg como tarjeta animada (cuando el Atlas tapa el clip)."""
    import peg_anim as PA
    return dict(tipo="mg", fn=PA.variado(_P(slug), titulo, tam, tema=TEMA), en=en, dur=dur, x=x, y=y, sale=.06,
                nombre="foto " + slug, ver=1.0)


def ban_p(de, a, arriba, titulo, nombre):
    """Rótulo `puesto` abajo con inicio y fin anclados."""
    return mg(E.puesto(arriba, titulo), de, a, [], nombre, y=.80)


def top(de, a, arriba, titulo, nombre):
    """Rótulo `puesto` ARRIBA (y=.10): diálogos que solo existen en inglés, PARAFRASEADOS (nunca entre comillas)."""
    return mg(E.puesto(arriba, titulo), de, a, [], "arriba " + nombre, y=.10)


def mapa(slug, puntos, de, a, marcas, titulo=None, sub=None, ventana=False, x=.70, y=.42, **kw):
    import mg_mapa as MP
    ruta = next((os.path.join(_MAP, slug + e) for e in (".jpg", ".png") if os.path.exists(os.path.join(_MAP, slug + e))),
                os.path.join(_MAP, slug + ".jpg"))
    fn = MP.mapa(ruta, puntos, TEMA_MAPA, titulo=titulo, sub=sub, modo="ventana" if ventana else "pantalla", **kw)
    if ventana:
        return dict(tipo="mg", fn=fn, de=de, a=a, marcas=marcas, x=x, y=y, sale=.35, nombre="mapa " + (titulo or slug), ver=3.0)
    return dict(tipo="pantalla", fn=fn, de=de, a=a, marcas=marcas, entra=.5, sale=.5, nombre="mapa " + (titulo or slug), ver=4.0)


# VARIAS IMÁGENES A LA VEZ (nucleo/presenta.py): máx. 1 de cada por video.
def _pres(fn, de, a, marcas, nombre):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=.5, y=.5, sale=.06, nombre=nombre, ver=4.0)


def _f(fotos):
    return [(_G(s), n) for s, n in fotos]


def carr(fotos, de, a, marcas, titulo=None, marco="carta"):
    import presenta as PR
    return _pres(PR.carrusel(_f(fotos), tema=TEMA, marco=marco, titulo=titulo), de, a, marcas, "carrusel")


# Lugares: sin mapas 2D de reserva; los lugares los lleva el Atlas (sesión «atlas-zampaheces», Gavilán).

# Comentarios (guion.py, cabecera; tarjetas en pegatinas/com_<id>.png). Cada uno UNA vez, cuando la voz lo lee (§R74).
C_JOSE, C_BRIAN, C_RICH = "UgzGcxTT-Kn-7WiAhAZ4AaABAg", "Ugzpxy-BEYSrA_RMqzp4AaABAg", "UgyvmtyKuzTrP_3wLjt4AaABAg"
C_OKAMI, C_CESAR, C_SCARLET = "UgzCXT3hRIKs9YhaL5B4AaABAg", "UgxqAn9pqB_3rIrUAKN4AaABAg", "Ugz97qcbvRpL8TUu1Ud4AaABAg"
C_CARLOS, C_JOSELUIS = "Ugx6Vh6x-5s15CiGb1J4AaABAg", "Ugym4cwk5JtNniXYaS94AaABAg"
C_DEMOLEDOR, C_WOLF = "UgxXPqbxIEE-nfRQbf14AaABAg", "UgwA8JFzR6mt1shnOdB4AaABAg"
# §R77 (lecciones 16-dic): nada de BLOQUES de tarjetas. En cierre_0 la voz lee a José Luis, Demoledor y Wolf seguidos →
# UNA tarjeta (Wolf, la del remate) y los otros dos van como cartas de su pedido (Parches / Sellen) en el abanico.

PISTAS = []

# Citas es-ES VERIFICADAS ([EG], dossier.md); erratas del juego tal cual («Leyndlel», «deseraría», «quevio»).
# Diálogos del Zampaheces, Trasno y Roderika: ES NO VERIFICADO → la voz traduce y el rótulo `top` los PARAFRASEA sin comillas.
T_LLAVE = ("*Asquerosa llave recibida del Zampaheces.* Abre la puerta de la prisión que parece haber en las alcantarillas del "
           "subsuelo de Leyndlel, la capital del Reino.")
T_MALDICION = ("Maldición aparecida en un cuerpo eliminado y profanado por el Zampaheces. Se trata de una plaga que afecta a los "
               "cuernos de los augurios. *El Zampaheces cultiva la maldición del semillero en los cadáveres.*")
T_MILOS = ("Siniestro espadón hecho a partir de la columna vertebral de un gigante. […] *Milos era pequeño para ser un gigante*, "
           "por lo que se consideraba que estaba mancillado y que era terriblemente grotesco.")
T_MASCARA = ("Máscara de hierro que los prisioneros condenados se ven forzados a llevar. La usa Trasno Terrible, un granuja. "
             "La máscara volvió a Trasno mucho más amenazante y le ayudó a conseguir lo que quería. *No obstante, también es un "
             "reflejo de su vacío.*")
T_RUNA = ("*Si la Orden se profana al completo, la profanación ya no será tal* y por cada maldición habrá una bendición maldita.")
T_CASCO = ("Casco deformado que recuerda a un augurio con los cuernos cortados. […] *El corazón de un augurio atrapado en un "
           "cuerpo humano; no podría haber una existencia más cruel.* ¿Qué importa, pues, si la maldición puede con todo?")
T_ARMADURA = ("Su pesado medallón en forma de sol representa tanto a la guía quevio en su momento como *al Círculo al que esta "
              "un día conducirá*.")

FX = [
    # ================================================================ GANCHO (0-42) · la horca y el cuarto cerrado
    ban_p(("Lo viste en el primer minuto", -.1), ("Un hombre colgado", -.2), "Lo viste en el primer minuto",
          "Antes de crear a tu personaje", "primer minuto"),
    ban_p(("Un hombre colgado", -.1), ("La cinemática lo presenta", -.2), "Un hombre colgado de una cadena",
          "A contraluz · en una horca", "horca"),
    ban_p(("La cinemática lo presenta", -.1), ("Y casi nadie se acuerda", -.2), "La cinemática lo presenta",
          "El repugnante", "repugnante"),   # dentro de T1: abajo (arriba va la cabecera del Atlas)
    ban_p(("rodeado de cadáveres", -.2), ("No puede. Hay algo", -.1), "En la Mesa Redonda", "Rodeado de cadáveres · y no te ataca",
          "no ataca"),
    ban_p(("No puede. Hay algo", -.1), ("Hoy, cinco atrocidades", -.3), "Hay algo que lo detiene",
          "Y se lo quitas tú · con tus propias manos", "detiene"),

    # ---- introb · las cinco y José Manuel (el pedido que faltaba)
    puesto(("Hoy, cinco atrocidades", 0), "Cinco atrocidades", "Del Zampaheces", dur=3.6),
    # 54,6-68,4 = cola del T1 de Gavilán («alguien más… con sus propias manos»: flechas a la Mesa + títere «Tú»)
    com(("Y José Manuel lo mandó", -.2), C_JOSE, dur=8.0),
    ban_p(("el pedido que faltaba fue el tuyo", -.3), ("Empezamos donde empieza todo", -.3), "José Manuel",
          "El pedido que faltaba · y la culpa también", "jose"),
    puesto(("Empezamos donde empieza todo", 0), "Empezamos", "Donde estaba quieto", dur=3.6),

    # ================================================================ N.º 5 · LA TREGUA QUE ROMPISTE (93-288)
    puesto(("Número cinco", -.1), "Número cinco", "La tregua que rompiste", dur=3.8),
    ban_p(("hay una puerta que no se abre", -.1), ("Detrás hay una biblioteca", -.3), "Una puerta que no se abre",
          "Hasta que tocas una gracia en la Meseta Altus", "puerta"),
    ban_p(("Encima de ellos, un fantasma rojo", -.1), ("Casi todo el mundo se va", -.3), "Un fantasma rojo",
          "Sentado sobre los cadáveres", "fantasma"),
    top(("Te pedí que no me molestaras", -.1), ("Da gracias a la paz", -.2), "Lo que te dice",
        "Te pedí que no me molestaras", "paz"),
    # MG NUEVO tregua_rota · p5_3 «Da gracias» → p5_6 «Espera» (MG_NUEVOS), antes de T3 (179,7)
    # 18-dic: abajo (arriba tapaba la cabecera «Leyndell» de T3)
    ban_p(("Has sentido la maldición", .4), ("Ahora ve y libera mi carne", -.2), "La huele en ti",
          "Mi semillero está maduro · y esperando", "huele"),
    ban_p(("Ahora ve y libera mi carne", -.1), ("Un respiro breve", -.3), "Lo que te pide",
          "Libera mi carne · en la prisión de las alcantarillas", "carne"),   # dentro de T3: abajo
    ban_p(("Y la pausa la terminaste tú", -.1), ("Te da una llave", -.3), "La pausa la terminaste tú",
          "Con un objeto que ni habías leído", "pausa"),

    # ---- p5b · la llave, Roderika y Brian
    rel(("Te da una llave", -.2), "llave_alcantarillas", "Llave de la prisión de las alcantarillas", "Te la da él",
        dur=4.6, x=.22, y=.48),
    ficha(("Su descripción empieza con una palabra", -.2), "Llave de la prisión de las alcantarillas", T_LLAVE, tipo="Llave",
          icono="llave_alcantarillas", a=("Y aquí viene lo que casi nadie", -.3)),
    grande(("En la misma Mesa Redonda está Roderika", -.2), "roderika", "Roderika", lado="izq", dur=5.0, tam=480),
    top(("Oigo los aullidos", -.1), ("Lo dice ella", -.3), "Roderika lo oye",
        "Aullidos de espíritus · peor que el injerto", "aullidos"),
    ban_p(("Lo dice ella", -.1), ("Brian nos escribió", -.3), "Para Roderika", "Es peor que el taller de injertos", "injerto"),
    com(("Brian nos escribió", -.1), C_BRIAN, dur=9.0),
    ban_p(("Roderika te lo dijo en voz alta", -.2), ("Número cuatro", -.4), "Brian", "Aquí no hace falta leer · y aun así",
          "brian"),

    # ================================================================ N.º 4 · LA FIRMA (288-483)
    puesto(("Número cuatro", -.1), "Número cuatro", "La firma", dur=3.4),
    # p4_1-p4_3 = toma T4 del Atlas (las sillas sobre el mapa)
    ficha(("La descripción de la Maldición lo cuenta", -.2), "Maldición del semillero", T_MALDICION, tipo="Objeto clave",
          icono="maldicion_semillero", a=("Cultiva. No dice que los mata", .3)),
    ban_p(("Cultiva. No dice que los mata", -.1), ("Hasta su nombre lo delata", -.3), "Cultiva",
          "Un cadáver es tierra · la maldición, lo que siembra", "cultiva"),
    ban_p(("Hasta su nombre lo delata", -.1), ("comparte su primer carácter", -.2), "En japonés",
          "忌まわしき糞喰い · el abominable comeheces", "nombre jp"),
    ban_p(("comparte su primer carácter", -.2), ("Ahora, el detalle", -.4), "忌 · el mismo de los augurios",
          "忌み子 · los nacidos malditos", "kanji"),

    # ---- p4b · la copia de la Mansión fortificada, Elphael y Rich
    ban_p(("justo en la sala que equivale", -.2), ("El fantasma de la Mesa Redonda está sentado", -.2),
          "La sala gemela de su cuarto", "Un cadáver atado a una silla", "gemela"),
    ban_p(("El fantasma de la Mesa Redonda está sentado", -.1), ("Y hay dos más en Elphael", -.3), "Como si no se hubiera movido",
          "Sentado en la copia de su crimen", "copia"),
    cam(("El Árbol Hierático de Miquella", -.2), "miquella", "Miquella", dur=4.0, x=.84, y=.40, foco=(.32, .57, 2.0)),
    ban_p(("Esas dos maldiciones están ahí", -.1), ("Y tú las recoges", -.3), "Están ahí lo liberes o no",
          "Ya había pasado antes de conocerte", "antes"),
    ban_p(("Y tú las recoges", -.1), ("Rich nos escribió", -.3), "Y tú las recoges",
          "Le devuelves la cosecha al granjero", "cosecha"),
    com(("Rich nos escribió", -.1), C_RICH, dur=8.0),
    ban_p(("la palabra del día", -.2), ("Número tres", -.4), "La palabra del día",
          "Semillero · donde se siembra algo para que crezca", "rich"),

    # ================================================================ N.º 3 · SAL DE TU CÁRCEL (483-702)
    puesto(("Número tres", -.1), "Número tres", "Sal de tu cárcel", dur=3.6),
    ban_p(("Con la llave en la mano", -.2), ("Un laberinto", -.3), "Con su llave en la mano",
          "Al Subsuelo de los marginados", "subsuelo"),
    ban_p(("Dentro está su cuerpo", -.1), ("Sácame", -.2), "Su cuerpo, el de verdad", "Dándose cabezazos contra la pared",
          "cuerpo"),
    top(("Sácame", -.1), ("Hasta aquí no hay nada", -.3), "Lo que grita",
        "Tengo que comer más · profanar más · por generaciones", "grita"),
    ban_p(("Y la opción de liberarlo", -.2), ("Y si la eliges", -.3), "La opción no se llama abrir",
          "Se llama «¡Sal de tu cárcel!»", "opcion"),
    top(("Ya llevo aquí bastante tiempo", -.1), ("Te lo dijo. Antes de salir", -.3), "Su plan, con calma",
        "Malditos ellos · sus hijos · y los hijos de sus hijos", "plan"),
    ban_p(("Te lo dijo. Antes de salir", -.1), ("Y tú le abriste|fin", .8), "Te leyó su plan", "Y tú le abriste", "abriste"),

    # ---- p3b · la celda vacía, el mensaje, las invocaciones y la Espada de Milos
    peg(("Y Roderika se ha dado cuenta", -.2), "roderika", "Roderika", dur=4.4, x=.82, y=.40),
    top(("Ya no oigo las voces", -.1), ("En su sitio ha dejado", -.3), "Roderika", "Ya no oigo a los espíritus · que no pase nada malo",
        "voces"),
    top(("En su sitio ha dejado un mensaje", -.1), ("Y lo peor no es eso", -.3), "El mensaje",
        "Tú eres el siguiente · ven al foso de la muralla", "mensaje"),
    foto(("Contra Mohg, en la Catedral", -.2), "catedral_desamparados", "Catedral de los Desamparados", dur=4.4, x=.24, y=.55,
         tam=500),
    foto(("Y contra Morgott, en la Alcoba", -.2), "alcoba_reina", "Alcoba de la reina", dur=4.6, x=.76, y=.55, tam=500),
    grande(("Contra Morgott, el rey de los augurios", -.3), "morgott", "Morgott, el Rey de los Augurios", lado="izq", dur=5.0,
           tam=500),
    ban_p(("tienes al asesino", -.2), ("Si lo matas cuando te invade", -.3), "Cubriéndote la espalda",
          "El que quiere que todos nazcan malditos", "espalda"),
    ficha(("La Espada de Milos", -.2), "Espada de Milos", T_MILOS, tipo="Espadón", icono="espada_milos",
          a=("Hasta su arma está hecha", .3)),
    ban_p(("Hasta su arma está hecha", -.1), ("Okami nos escribió", -.3), "Hasta su arma",
          "Hecha de alguien a quien despreciaron", "milos"),

    # ---- p3c · Okami y César (la burla)
    com(("Okami nos escribió", -.1), C_OKAMI, dur=8.0),
    cam(("que Millicent solo tiene", -.2), "millicent", "Millicent", dur=3.6, x=.84, y=.40),
    ban_p(("Okami, el Zampaheces también invade", -.2), ("Y César nos escribió", -.3), "Okami",
          "Él al menos avisa · por escrito y con dirección", "okami"),
    com(("Y César nos escribió", -.1), C_CESAR, dur=8.0, x=.72),
    ban_p(("César, el orden es al revés", -.2), ("Y ahora, el foso", -.3), "César, el orden es al revés",
          "Un saludo · de parte de tu fan", "cesar"),
    ban_p(("Y ahora, el foso", -.1), ("Número dos", -.4), "El foso de la muralla", "Te espera alguien a quien le compraste la cena",
          "cena"),

    # ================================================================ N.º 2 · EL QUE VENDÍA GAMBONES (702-921)
    puesto(("Número dos", -.1), "Número dos", "El que vendía gambones", dur=3.8),
    aba([("gambones", "Gambón"), ("cangrejos", "Cangrejo")], ("Te vende Gambones cocidos", -.2), ("Le dicen el Granuja", -.2),
        ["Gambones cocidos", "Cangrejos cocidos"], "marisco", x=.26, y=.56),
    grande(("su nombre es Trasno Terrible", -.3), "trasno", "Trasno Terrible", lado="der", dur=5.0, tam=500),
    ban_p(("Es un ladrón, un preso", -.1), ("Si le compras gambones", -.3), "Ladrón · preso · tramposo",
          "Y de los más queridos del juego", "querido"),
    ban_p(("Si le compras gambones, Trasno se muda", -.1), ("Y si le preguntas", -.3), "Si le compras gambones",
          "Se muda al foso de la muralla de Leyndell", "se muda"),
    top(("Has oído hablar del Zampaheces", -.1), ("Y luego sigue", -.3), "Trasno te avisa",
        "Estuve en su misma cárcel · mantente lejos", "aviso"),
    top(("Me quedé clavado en el sitio", -.1), ("Trasno lo vio", -.3), "Trasno lo vio",
        "Clavado en el sitio · mientras se lo hacía a mi amigo", "amigo"),
    ban_p(("Y te lo cuenta para que tú", -.2), ("Si ya lo habías liberado", -.3), "Te lo cuenta",
          "Para que no cometas su error", "error"),

    # ---- p2b · el foso
    top(("lo he vuelto a ver aquí", -.2), ("Te vas", -.2), "Trasno, asustado", "Lo he vuelto a ver · anda por aquí", "rondando"),
    # MG NUEVO firma_sillas · p2b_1 «Te vas» → p2b_2 (MG_NUEVOS): las sillas de la capital, el Volcán, Elphael… y Trasno
    top(("Bien merecido me lo tengo", -.1), ("Ayúdame, amigo", -.3), "Trasno", "Me lo tengo merecido · un final apropiado",
        "merecido"),
    top(("Ayúdame, amigo", -.1), ("En japonés la frase es otra", -.3), "Trasno", "Déjame morir · no quiero que me maldigan",
        "morir"),
    ban_p(("En japonés la frase es otra", -.1), ("Un ladrón que sabe", -.3), "En japonés",
          "今度こそ、真っ当に産まれたい · esta vez, nacer como es debido", "trasno jp"),
    ficha(("y su máscara, la Máscara de hierro", -.2), "Máscara de hierro de granuja", T_MASCARA, tipo="Casco",
          icono="mascara_trasno", a=("Ahora cuenta", -.3)),
    rel(("De su cuerpo sale una Maldición", -.2), "maldicion_semillero", "Maldición del semillero", "La de Trasno", dur=3.8,
        x=.22, y=.46),

    # ---- p2c · las cuentas y Scarlet
    mg(E.dos_muertes(izq=("Si no le compras gambones", "hasta acabar con el Zampaheces", "Trasno sobrevive"),
                     der=("Si se los compras", "y le abres la celda", "Trasno, atado a una silla"),
                     remate="La diferencia fue tu cena", titulo="Ahora cuenta"),
       ("Ahora cuenta", -.1), ("Y la maldición que sale de su cuerpo", -.2),
       ["Ahora cuenta", "El Zampaheces salió porque", "después de que Trasno te pidiera"], "cuentas", y=.48, opaco=True),
    ban_p(("Al Zampaheces. Es una de las cinco", -.2), ("Scarlet nos escribió", -.3), "Le das el alma de tu amigo",
          "Al hombre que lo mató", "alma"),
    com(("Scarlet nos escribió", -.1), C_SCARLET, dur=7.0),
    ban_p(("Y que conste", -.1), ("Número uno", -.4), "Scarlet", "A ti el Profeta te da las gracias · a Trasno, gambones",
          "scarlet"),

    # ================================================================ N.º 1 · TÚ ERES EL ZAMPAHECES (921-1035)
    puesto(("Número uno", -.1), "Número uno", "Tú eres el Zampaheces", dur=3.8),
    ban_p(("te invade ahí mismo, en el foso", -.2), ("Ya no te desprecia", -.2), "Te invade en el foso",
          "Si lo vences, vuelve a su cuarto", "invade"),
    top(("Rechazaste mi bendición", -.2), ("Tú eres yo", -.2), "Ahora te mira distinto",
        "Nadie lo había conseguido · tú eres, de hecho, yo", "tu eres"),
    ban_p(("Para él no eres un enemigo", -.1), ("Y te pide algo", -.3), "No eres un enemigo",
          "Eres el único que puede terminar su trabajo", "trabajo"),
    top(("Dame tu bendición", -.1), ("Vuelves a la celda", -.3), "Lo que te pide",
        "Profana mi carne · una y otra vez", "bendicion"),
    ban_p(("Vuelves a la celda", -.1), ("Ahora está sentado", -.2), "Vuelves a la celda", "Ya no se da cabezazos", "celda"),
    ban_p(("Ahora está sentado", -.1), ("Y la única opción", -.3), "Sentado · atado a una silla",
          "Como Trasno · como su firma", "silla"),
    # MG NUEVO ritual_cinco · p1_5 → p1_6 (MG_NUEVOS)
    com(("Carlos nos escribió", -.1), C_CARLOS, dur=7.5),
    ban_p(("Carlos, tienes razón", -.1), ("Antes de la última parte", -.4), "Carlos, tienes razón",
          "El menos inocente lleva tu nombre", "carlos"),

    # ================================================================ LA FILA (1035-1077) · votación y suscripción
    aba([("parches", "Parches"), ("sellen", "Sellen")], ("José Luis espera a Parches", -.2), ("Y Wolf espera", -.2),
        ["José Luis espera a Parches", "Demoledor nos recuerda"], "fila", x=.30, y=.56),
    com(("Y Wolf espera atrocidades", -.1), C_WOLF, dur=7.0, x=.72),
    aba([("parches", "Parches"), ("sellen", "Sellen"), ("rennala", "Rennala")], ("Dinos en los comentarios", -.1),
        ("Y si este video te hizo mirar", -.2), ["quién va ahora: Parches", "Sellen o", "Rennala"], "votacion", x=.50, y=.56),
    puesto(("Y si este video te hizo mirar", -.1), "Suscríbete", "Mil novecientos · faltan cien para los dos mil", dur=6.0),

    # ================================================================ LA RUNA Y LA ÚLTIMA LÍNEA (1077-1230)
    rel(("y te deja la Runa reparadora", -.2), "runa_reparadora", "Runa reparadora de la Maldición de los Caídos",
        "Te la deja él", dur=5.0, x=.22, y=.48),
    ficha(("Si la Orden se profana al completo", -.2), "Runa reparadora de la Maldición de los Caídos", T_RUNA,
          tipo="Runa", icono="runa_reparadora", a=("Si todo está maldito", .2)),
    ban_p(("Si todo está maldito", -.1), ("Y ya te había hecho las cuentas", -.3), "Si todo está maldito",
          "Nada lo está", "nada"),
    top(("He matado a incontables", -.1), ("Necios podridos", -.3), "Sus cuentas",
        "Cientos renacerán malditos · miles · decenas de miles", "cuentas zampa"),
    top(("Necios podridos", -.1), ("En japonés, esa última palabra", -.3), "Su última palabra",
        "Mi destino era el más grande · el más brillante", "destino"),
    ban_p(("En japonés, esa última palabra", -.1), ("Él también se sentía guiado", -.1), "En japonés no dice destino",
          "Dice guía · la de la Guía de la Gracia", "guia"),
    ficha(("El Casco de augurio dice", -.2), "Casco de augurio", T_CASCO, tipo="Casco", icono="casco_augurio",
          a=("Y la Armadura de augurio", -.2)),
    ficha(("Y la Armadura de augurio", -.1), "Armadura de augurio", T_ARMADURA, tipo="Armadura", icono="armadura_augurio",
          a=("El Círculo al que conduce", .4)),
    ban_p(("El Círculo al que conduce", -.1), ("Y en la Mesa Redonda, Roderika", -.3), "El Círculo al que conduce",
          "Es el que reparas tú · con su runa", "circulo"),
    peg(("Y en la Mesa Redonda, Roderika", -.2), "roderika", "Roderika", dur=4.6, x=.82, y=.40),
    top(("Casi estoy segura", -.1), ("Si te gustan los secretos", -.3), "Roderika",
        "Los espíritus escaparon · ¿tuviste algo que ver?", "escaparon"),
    ban_p(("en Crónicas de Tamriel", -.3), ("Tú le abriste la celda#2", -.3), "Nuestro canal hermano",
          "Crónicas de Tamriel · Skyrim", "tamriel"),
    ban_p(("Tú le abriste la celda#2", -.1), ("Tú eres, de hecho, yo#2", -.2), "Tú le abriste · tú las llevaste",
          "Tú las usaste", "final"),
]

# ---------------------------------------------------------------- MG NUEVOS (R48; mg_er, 18-dic-2026)
MG_NUEVOS = [
    # p5_3 → p5_6: la tregua que lo ata y que tú rompes con una maldición en la bolsa
    mg(E.tregua_rota(icono=_G("zampaheces"), objeto=_G("maldicion_semillero")),
       ("Da gracias a la paz", -.2), ("Espera. Has sentido", .3),
       ["Da gracias a la paz", "Y entonces llegas tú", "Una Maldición del semillero", "Y en cuanto entras"],
       "mg tregua rota", y=.50, opaco=True),
    # p2b_1 → p2b_2: la firma (lugares REALES del dossier; las de Elphael son dos; Leyndell ×2) y Trasno en su silla
    mg(E.firma_sillas([("Mansión fortificada", "atado · Leyndell", True), ("Muralla de la capital", "sentado · Leyndell", False),
                       ("Mansión del Volcán", "sentado", False), ("Elphael", "dos · sentados", False),
                       ("Foso de la muralla", "Trasno · atado", True)],
                      remate="La misma silla · la misma firma", titulo="El que te vendía la cena"),
       ("Te vas. Descansas", -.2), ("Bien merecido me lo tengo", -.3),
       ["Te vas", "Descansas", "Vuelves. Y Trasno", ("Vuelves. Y Trasno", .5), "Trasno está atado", "La misma firma"],
       "mg firma sillas", y=.50, opaco=True),
    # p1_5 → p1_6: el ritual, cinco veces, y el desdoble «tú eres yo»
    mg(E.ritual_cinco(n=5), ("Y la única opción que te da", -.2), ("Carlos nos escribió", -.3),
       ["Una vez", "Sales", "Vuelves a entrar", "Otra vez#3", "Cinco veces", "ahora lo haces tú",
        "Por eso te necesitaba"], "mg ritual cinco", y=.50, opaco=True),
]
FX += MG_NUEVOS

# cortes de clip EXTRA (medios/extra_*.mp4) para que la frase se vea en su segundo: DEBAJO de todo lo demás
CORTES = []

# 18-dic · revisión de promesas (§R33/§R34): lo que la voz nombra DENTRO de las tomas Atlas, como captura real a un lado
# (el centro de la toma queda libre; capturas sacadas de nuestros clips con los subtítulos recortados)
FX += [
    foto(("La cinemática lo presenta", 0), "cinematica_horca", "El repugnante", dur=4.4, x=.80, y=.46, tam=470),
    foto(("está sentado en el suelo", -.1), "cuarto_fantasma", "Un cuarto cerrado", dur=3.4, x=.80, y=.46, tam=470),
    peg(("siembra algo en los cadáveres", -.1), "maldicion_semillero", "Lo que siembra", dur=4.0, x=.82, y=.46, tam=380),
    foto(("La Mesa Redonda es el refugio", -.1), "mesa_redonda", "La Mesa Redonda", dur=4.2, x=.80, y=.46, tam=470),
    foto(("junto al estudio de Gideon", -.1), "puerta_gideon", "Junto a Gideon", dur=3.8, x=.80, y=.44, tam=470),
    foto(("Detrás hay una biblioteca", -.1), "biblioteca_mesa", "La biblioteca", dur=2.8, x=.80, y=.44, tam=470),
    foto(("En la Mansión del Volcán", -.1), "mansion_volcan", "Mansión del Volcán", dur=2.6, x=.80, y=.44, tam=450),
    foto(("En Elphael, el tutor", -.1), "elphael", "Elphael", dur=2.8, x=.80, y=.44, tam=450),
    foto(("Es una copia de la Mansión fortificada", -.1), "mansion_fortificada", "Mansión fortificada", dur=4.0, x=.80, y=.44, tam=470),
    foto(("Y hay dos más en Elphael", -.1), "elphael", "Elphael", dur=2.6, x=.80, y=.44, tam=450),
    foto(("al Subsuelo de los marginados", -.1), "subsuelo", "Subsuelo de los marginados", dur=3.2, x=.80, y=.44, tam=470),
    foto(("el cuarto está vacío", -.2), "cuarto_vacio", "El cuarto, vacío", dur=4.0, x=.78, y=.42, tam=470),
]

FX = [d for d in FX if d]
# ---------------------------------------------------------------- TOMAS 3D del Kit Atlas (atlas/final/<n>.mp4 = render + HUD)
_LUGARES = {"T1_gancho": "Mesa Redonda", "T2_puerta": "Mesa Redonda / Meseta Altus", "T3_bajo": "Leyndell / alcantarillas",
            "T4_firma": "Mansión fortificada / Mansión del Volcán / Elphael", "T5_copia": "Mansión fortificada / Elphael",
            "T6_celda": "Subsuelo de los marginados", "T7_trasno": "Cabaña del marisquero / foso de la muralla"}   # chequeo «lo nombrado se ve»
_LISTA = os.path.join(_AQUI, "atlas", "tomas", "_lista.json")
_TOMAS = json.load(open(_LISTA, encoding="utf-8")) if os.path.exists(_LISTA) else {}
_ORD = sorted(_TOMAS.items(), key=lambda kv: kv[1][0])


def _fundido(i):
    n, (t0, t1) = _ORD[i]
    entra = sale = .4
    if i and _ORD[i - 1][1][1] > t0 - .05:
        entra = 0
    if i + 1 < len(_ORD) and _ORD[i + 1][1][0] < t1 + .05:
        sale = 0
    return entra, sale


# U13 (3-dic, lote 2): VENTANAS de clip real dentro de una toma (atlas/tomas/_ventanas.json, lo escribe atlas/tomas.py).
_VENT = os.path.join(_AQUI, "atlas", "tomas", "_ventanas.json")
VENTANAS = json.load(open(_VENT, encoding="utf-8")) if os.path.exists(_VENT) else {}
_FV = .3                                                    # fundido toma ↔ clip en cada ventana


def _piezas(i):
    """la toma i partida por sus ventanas: [(p0, p1, entra, sale)]; desde = p0 − t0."""
    n, (t0, t1) = _ORD[i]
    e0, s0 = _fundido(i)
    out, p0 = [], t0
    for a, b, *_ in sorted(VENTANAS.get(n, [])):
        if a > p0 + .05:
            out.append([p0, a])
        p0 = max(p0, b)
    if t1 > p0 + .05:
        out.append([p0, t1])
    return [(p0, p1, e0 if abs(p0 - t0) < 1e-6 else _FV, s0 if abs(p1 - t1) < 1e-6 else _FV) for p0, p1 in out]


TOMAS = [dict(tipo="video", ruta=os.path.join(_AQUI, "atlas", "final", n + ".mp4"), de=p0, a=p1, desde=round(p0 - t0, 3),
              entra=ea, sale=sa, nombre=f"toma 3D {n}{'' if k == 0 else f' (sigue {k})'} {_LUGARES.get(n, '')}".strip())
         for i, (n, (t0, t1)) in enumerate(_ORD) if os.path.exists(os.path.join(_AQUI, "atlas", "final", n + ".mp4"))
         for k, (p0, p1, ea, sa) in enumerate(_piezas(i))]
FX = TOMAS + CORTES + FX   # las tomas van debajo de las pegatinas/MG que caigan encima

# SFX de las tomas Atlas (atlas/render/<toma>_sfx.json = [[s LOCAL de la toma, ruta, vol]]; Gavilán, 18-dic; trato de wow_16dic)
for _nm, (_t0, _t1) in _ORD:
    _js = os.path.join(_AQUI, "atlas", "render", _nm + "_sfx.json")
    if not os.path.exists(_js):
        continue
    for _t, _ruta, _v in json.load(open(_js, encoding="utf-8")):
        _nom = f"{_nm}_{os.path.splitext(os.path.basename(_ruta))[0]}"
        _mp3 = os.path.join(_AQUI, "sfx", _nom + ".mp3")
        if not os.path.exists(_mp3) and os.path.exists(_ruta):
            import subprocess as _sp
            _sp.run(["ffmpeg", "-v", "error", "-y", "-i", _ruta, "-ar", "44100", _mp3])
        if os.path.exists(_mp3):
            PISTAS.append(dict(sfx=_nom, en=round(_t0 + _t, 3), vol=round(_v * .6, 2)))

if FALTAN:
    print("efectos.py: pantallas que aún no existen (cubiertas con su alternativa):", " ".join(sorted(set(FALTAN))))
