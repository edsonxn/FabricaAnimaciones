# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «15 tesoros ESCONDIDOS de Skyrim que NUNCA encontraste» (SECUENCIA YT, Crónicas de Tamriel, 9-dic-2026).
REGLA DE ORO (tes_secretos_40) + receta de tes_haces_mal: pegatinas `pv()` variadas, peg_estilos (reliquia, camafeo, abanico,
legajo), presentaciones (carrusel), mapas 2D con coordenadas UESP (`_coords_uesp.py`) SOLO del 4 al 1 (el Kit Atlas va del
gancho al 5, ≤ 30 % y nada en el último 30 %, RGC §R64) y 5 MG NUEVOS de este video (R48), en nucleo/mg_tes.py:
  ficha_oculta (10 · Espina sangrienta) · diario (8 · Diario del minero) · cerradura (5 · gemas de Kagrumez) ·
  bendicion (3 · arco del príncipe ciervo) · cortina (1 · la gruta con y sin la espada).
Ventanas del Atlas (atlas_plan.md): aquí solo van cosas chicas en los bordes; lo grande va fuera de ellas.
    python fab.py tes_tesoros_escondidos fx --seco      FAB_FX_FINAL=1 python fab.py tes_tesoros_escondidos fx hoja
"""
import os

import mg_tes as T
import peg_estilos as PE

CAMARA = {}
FUNDIDO = {}

_AQUI = os.path.dirname(os.path.abspath(__file__))
_FX, _FY = .76, .30
_PEG = os.path.join(_AQUI, "pegatinas")
_MAP = os.path.join(_AQUI, "mapas")
TEMA_PEG = "tes"
TEMA_MAPA = "tes"


def P(slug):
    return os.path.join(_PEG, slug + ".png")


# ---------------------------------------------------------------- helpers (de tes_haces_mal)
def pv(en, slug, titulo, dur=4.0, x=.17, y=.62, tam=400, **anim):
    import peg_anim as PA
    fn = PA.variado(P(slug), titulo, tam, tema=TEMA_PEG, **anim)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.06, nombre="pegatina " + slug, ver=1.0)


def _pres(fn, de, a, marcas, nombre):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=.5, y=.5, sale=.06, nombre=nombre, ver=4.0)


def _f(fotos):
    return [(P(s), n) for s, n in fotos]


def carr(fotos, de, a, marcas, titulo=None, marco="carta"):
    import presenta as PR
    return _pres(PR.carrusel(_f(fotos), tema=TEMA_PEG, marco=marco, titulo=titulo), de, a, marcas, "carrusel")


def ficha(en, nombre, efecto, origen=None, dur=4.5, rojo=False, x=_FX, y=_FY):
    return dict(tipo="mg", fn=T.objeto(nombre, efecto, origen=origen, rojo=rojo), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="ficha " + nombre, ver=1.2)


def rel(en, slug, nombre=None, sub=None, dur=4.0, x=.24, y=.52, tam=460):
    return dict(tipo="mg", fn=PE.reliquia(P(slug), nombre, sub, tam), en=en, dur=dur, x=x, y=y, sale=.35, nombre="pegatina " + slug, ver=1.2)


def cam(en, slug, nombre=None, dur=3.0, x=.16, y=.70, tam=280, foco=(.5, .25, 1.6)):
    return dict(tipo="mg", fn=PE.camafeo(P(slug), nombre, tam, foco), en=en, dur=dur, x=x, y=y, sale=.3, nombre="pegatina " + slug, ver=1.0)


def aba(fotos, de, a, marcas, nombre, x=.30, y=.66, tam=300):
    return dict(tipo="mg", fn=PE.abanico([(P(s), e) for s, e in fotos], tam), de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.35,
                nombre="pegatina " + nombre, ver=2.0)


def leg(slug, titulo, lineas, de, a, marcas, sello=None, x=.74, y=.50, ancho=560, giro=3.5):
    """Expediente de pergamino (peg_estilos.legajo): retrato en sepia, datos a mano y sello con la voz."""
    return dict(tipo="mg", fn=PE.legajo(P(slug), titulo, lineas, sello=sello, ancho=ancho, giro=giro), de=de, a=a,
                marcas=list(marcas), x=x, y=y, sale=.35, nombre="legajo " + slug, ver=2.0)


def mis(en, arriba, titulo, dur=3.0, y=.30):
    return dict(tipo="mg", fn=T.mision(arriba, titulo), en=en, dur=dur, y=y, sale=.4, nombre="MG misión " + titulo, ver=1.4)


def com(en, cid, dur=6.0, x=.30, y=.30, tam=760):
    return dict(tipo="mg", fn=T.pegatina(P("com_" + cid), "", tam, giro=-3.0), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina com_" + cid, ver=1.0)


def aviso(en, n, titulo, dur=3.2):
    return dict(tipo="mg", fn=T.mision(f"Tesoro escondido · número {n}", titulo), en=en, dur=dur, y=.13, sale=.4,
                nombre="aviso " + titulo, ver=1.4)


def mg(fn, de, a, marcas, nombre, y=.52, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


def mapa(img, titulo, puntos, de, a, marcas, sub, ventana=False, x=.70, y=.42, sin_sub=False, **kw):
    import mg_mapa as MP
    fn = MP.mapa(os.path.join(_MAP, img), puntos, TEMA_MAPA, titulo=titulo, sub=None if sin_sub else sub, modo="ventana" if ventana else "pantalla", **kw)
    if ventana:
        return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.35, nombre="mapa " + sub, ver=3.0)
    e = .05 if kw.get("entrada") else .5
    return dict(tipo="pantalla", fn=fn, de=de, a=a, marcas=list(marcas), entra=e, sale=e, nombre="mapa " + sub, ver=4.0)


def pt(xy, nombre, tipo, foto=None):
    return (xy[0], xy[1], nombre, tipo) + ((P(foto),) if foto else ())


# ---------------------------------------------------------------- coordenadas UESP (mapas/skyrim.jpg, `_coords_uesp.py`, error 0,035)
FALKREATH, MORTHAL, PUENTE_DRAGON, KJENSTAG = (.434, .753), (.404, .311), (.261, .264), (.448, .295)
GRUTA_HINCHADO, COSTA_LUGUBRE, MAPA_VIII = (.414, .610), (.812, .242), (.828, .254)
CAMPAMENTO_TORMENTA, HIBERNALIA, SOLEDAD = (.464, .260), (.729, .208), (.342, .202)
ARBOLES_KARTH = (.262, .282)            # «al pie de uno de cinco árboles al sur del puente» (UESP, Treasure Map VIII)

# ---------------------------------------------------------------- comentarios (≤ 10 días, ninguno usado antes; R46 + ESTADO.md)
C_JAVIER, C_JUANCARLOS, C_FABRIZIO = "UgxgbITXVuf4WbGpJX94AaABAg", "UgzA2haUqm758r3BX9l4AaABAg", "Ugxu9bnMOeJmatA_0pF4AaABAg"
C_MANYA, C_DANTE, C_MARCO = "UgypWl9mHQivGB3k_QV4AaABAg", "UgyCye1v1Fhg8HhvfrR4AaABAg", "UgyreuWIJ5if5EHEkNh4AaABAg"
C_RINA, C_EDA, C_JUANPE = "Ugy0ar1W8T1QAZ2ONKN4AaABAg", "UgzVVN7bJ0ObOS4Xmbh4AaABAg", "UgyPscOlWJmSo0uGa_F4AaABAg"
C_TITO, C_STAMPIDA, C_PACHO = "UgzxmXUCwMJYIUJxuRt4AaABAg", "UgyfngBaahGLRCr3UOt4AaABAg", "UgwJm3FABO_nYfT-lGt4AaABAg"
ORO, ROJO, AZUL, VERDE = (214, 186, 120), (178, 52, 40), (110, 150, 200), (120, 170, 110)

FX = [
    # ================= GANCHO (0-37,5; Atlas at_gancho 17,1-36,5)
    pv("una choza junto al camino", "pinewatch", "Guarda Pineda", dur=3.8, x=.78, y=.56, tam=420, marco="carta"),
    mis("Ahí abajo hay un botón", "Ubicación sin marcar", "El mapa no la marca", dur=3.4, y=.30),
    pv("la espada del último superviviente", "hoja_juramento_diag", "Hoja del juramento", dur=3.6, x=.78, y=.58, tam=520, marco="pergamino"),

    # ================= 15 · GUARDA PINEDA (Atlas at_p15 41,0-49,6)
    aviso("Número quince", 15, "Guarda Pineda", dur=2.9),
    mis("Púlsalo, y la estantería", "Botón oculto", "La estantería se abre", dur=3.2, y=.28),
    cam("Su jefa, Rigel Brazo Fuerte", "rigel", "Rigel Brazo Fuerte", dur=3.4, x=.16, y=.70),
    ficha("lleva la llave de la sala del tesoro", "Llave de la sala del tesoro", "Cerradura *Maestro* · dardos y lanzas",
          "La lleva Rigel", dur=4.0),
    aba([("lingote_oro", "Lingotes de oro"), ("mena_ebano", "Mena de ébano"), ("molde_plata", "Molde de plata curioso")],
        "lingotes de oro y de plata", ("Y en una carta", -.2), ["lingotes de oro", "mena de ébano", "el Molde de plata curioso"],
        "botín Pineda", x=.30, y=.64),
    leg("misiva_padre", "Carta de su padre", ["«¡Usa esos brazos recios", "que tienes, chica!»", "«¡Y deja de mandarme dinero!»"],
        "Y en una carta", ("La única bandida", 2.6), ["su padre le contesta", "Y deja de mandarme dinero", "La única bandida"],
        sello=("DEVUELTO", 2), x=.72, y=.52),

    # ================= 14 · AZOTE DE TROLS (Atlas at_p14 101,6-110,6)
    aviso("Número catorce", 14, "Azote de trols", dur=3.2),
    ficha("un cadáver con nombre", "Frofnir Azote de Trols", "Cazador de trols · *muerto* entre sus huesos", "Cadáver con nombre",
          dur=4.0, rojo=True),
    pv("Lleva un martillo de guerra de acero", "azote_trols", "Azote de trols", dur=4.2, x=.22, y=.56, tam=440),
    ficha("Quema con quince puntos de fuego", "Azote de trols", "Quema *15* puntos de fuego · *solo* a los trols",
          "Su encantamiento", dur=4.4),
    pv("Y los trols, que no leyeron", "trol", "Trol", dur=3.6, x=.80, y=.58, tam=400, entrada="vuela"),
    com("Javier nos contó", C_JAVIER, dur=6.5, x=.32, y=.34, tam=780),
    ficha("Javier, estos dos no lo son", "Consejo para Javier", "Contra trols: *lleva fuego*", "Azote de trols", dur=3.6),

    # ================= CRÍTICA 1 · @fabrizio917 (agradece) + @rinakawaii4023 (critica)
    com("Fabrizio dice que lo que más", C_FABRIZIO, dur=6.4, x=.32, y=.34, tam=760),
    mis("Considérate elevado, Fabrizio", "Habilidad aumentada", "Fabrizio · elevado", dur=3.2, y=.72),
    com("Rina escribió que dejar", C_RINA, dur=7.0, x=.68, y=.34, tam=760),
    mis("Lo que hagas con él", "Objetivo nuevo", "Usa tu miligramo", dur=3.6, y=.72),

    # ================= 13 · LOS COFRES HUNDIDOS DEL MARTILLO DEL MAR (Atlas 185,1-192,7 + 199,7-209,5)
    aviso("Número trece", 13, "Los cofres hundidos del Martillo del Mar", dur=3.6),
    pv("En el camarote, un esqueleto", "brinehammer", "Naufragio del Martillo del Mar", dur=4.0, x=.78, y=.56, tam=420),
    ficha("Junto a una roca sumergida", "Cofre sumergido", "Cerradura *Experta* · lleno de botín", "Mar adentro, al norte", dur=4.2),
    rel("con el libro «Sithis»", "libro_sithis", "«Sithis»", "Libro de Alteración", dur=4.4, x=.24, y=.52),

    # ================= 12 · EL TESORO DEL MUERTO (Atlas at_p12 234,4-251,9)
    aviso("Número doce", 12, "El tesoro del muerto", dur=3.2),
    carr([("dead_man", "Un esqueleto"), ("lingote_oro", "Seis lingotes de oro"), ("libro_mendigo", "«Mendigo» · Carterismo")],
         "Bajo una bandera", ("Alguien enterró su tesoro", -.2), ["hay un esqueleto", "seis lingotes de oro", "el libro «Mendigo»"],
         titulo="Bajo la bandera"),
    mis("y se murió encima", "Objetivo fallido", "Volver por el tesoro", dur=3.4, y=.30),
    com("Juan Carlos dice que es nuevo", C_JUANCARLOS, dur=6.2, x=.32, y=.34, tam=760),

    # ================= 11 · LORENZO EL AFORTUNADO (Atlas 287,0-295,1 + 308,2-314,3)
    aviso("Número once", 11, "Lorenzo el afortunado", dur=3.3),
    pv("Dentro está Lorenzo", "choza_lorenzo", "La choza de Lorenzo", dur=4.0, x=.80, y=.58, tam=420, marco="carta"),
    aba([("mapa_ix", "Mapa IX"), ("doncella_argoniana", "«La sensual doncella argoniana»")],
        "En el bolsillo lleva", ("El mapa te manda", -.2), ["el Mapa del tesoro nueve", "La sensual doncella argoniana"],
        "bolsillo Lorenzo", x=.28, y=.62),
    ficha("ese cofre no aparece", "Cofre del Mapa IX", "*No existe* hasta que recoges el mapa", "Cascada · Hondonada del Timón Roto",
          dur=4.6, rojo=True),
    pv("Lorenzo el afortunado: un árbol", "lorenzo", "Lorenzo el afortunado", dur=3.6, x=.74, y=.56, tam=560, marco="polaroid"),

    # ================= 10 · PUNTA DE LA ARPÍA (Atlas at_p10 341,5-354,6)
    aviso("Número diez", 10, "El botín de Punta de la Arpía", dur=3.4),
    pv("ahí están Gracia de depredador", "gracia_depredador", "Gracia de depredador", dur=3.6, x=.20, y=.60, tam=380),
    ficha("unas botas que apagan tus pasos", "Gracia de depredador", "Tus pasos *no hacen ruido*", "Botas únicas", dur=4.0),
    mis("Luego ve hacia la izquierda", "Ruta", "Colina a la izquierda · salta", dur=3.6, y=.30),
    # ★ NUEVO (R48) · la ficha que miente
    mg(T.ficha_oculta("Espina sangrienta", ["Atrapa el alma del objetivo · 3 s", "Daño 5 · Valor 183"], "Drena salud",
                      origen="Daga de acero única",
                      sello="NO LO DICE"),
       "En la mano de una bruja muerta", ("Una daga que miente", -.1), ["drena salud", "aunque su descripción no lo diga"],
       "ficha que miente", y=.40, x=.66),
    cam("Y era de una bruja", "cuervo_sombrio", "Cuervo sombrío", dur=3.2, x=.18, y=.70),

    # ================= 9 · EL LABERINTO DE SHALIDOR (Atlas at_p9 394,4-404,6)
    aviso("Número nueve", 9, "El Laberinto de Shalidor", dur=3.3),
    leg("laberinto_shalidor", "La nota del calcinado",
        ["«Entra dos veces, sal solo una»", "Alteración, luego Destrucción", "Ilusión, luego Restauración", "«Intenta ser conjurado»"],
        "Dentro hay un cadáver calcinado", ("Cada muro lleva el sigilo", -.1),
        ["Entra dos veces", "La alteración te llevará", "Solo la ilusión", "No conjures", "No es poesía"],
        sello=("ES LA SOLUCIÓN", 4), x=.72, y=.50),
    mg(T.cadena("El orden del laberinto", [("Alteración", None), ("Destrucción", None), ("Ilusión", None), ("Restauración", None),
                                           ("Conjuración", P("dremora"))]),
       "Cada muro lleva el sigilo", ("El premio es la Diadema", -.2),
       ["Cada muro lleva el sigilo", "se abre con un hechizo", "en ese orden", "En la última prueba", "un dremora", "sus atronachs"],
       "orden escuelas", y=.48),
    rel("El premio es la Diadema de sabio", "diadema_sabio", "Diadema de sabio", "-5 % de magia · cinco escuelas", dur=5.0, x=.75, y=.52),
    com("Dante es novato con los mods", C_DANTE, dur=6.4, x=.30, y=.20, tam=760),

    # ================= CRÍTICA 2 · @edatronash1903
    com("Y Edatronash escribió", C_EDA, dur=7.0, x=.32, y=.34, tam=780),
    pv("Lo volví a mirar", "encantador", "Encantador arcano", dur=3.6, x=.80, y=.58, tam=400),
    ficha("el juego da la misma experiencia", "Experiencia al encantar", "*La misma* por objeto · no importan valor, efecto ni alma",
          "Encantamiento", dur=5.6, x=.30),
    pv("un chicle con un billete grande", "gran_gema", "Gema de alma grande", dur=4.2, x=.78, y=.56, tam=380, entrada="vuela"),

    # ================= 8 · LA MINA DE LA POSIBILIDAD FUGAZ (Atlas at_p8 510,0-518,5)
    aviso("Número ocho", 8, "La Mina de la Posibilidad Fugaz", dur=3.4),
    rel("El diario es de Hadrir", "diario_minero", "Diario del minero", "Hadrir y Bern", dur=3.8, x=.24, y=.52),
    cam("Bern nunca se largó", "bern", "Bern", dur=3.6, x=.84, y=.70, foco=(.56, .60, 1.7)),
    # ★ NUEVO (R48) · el diario que se resalta → corte de la mina
    mg(T.diario("Diario del minero", ["«Solo un poco más, Hadrir».", "«Estamos muy cerca, Hadrir».",
                                     "«Bern, si encuentras esto, esperaba más de ti»."],
                final=("Detrás del agua · tres vetas de oro", 3)),
       "Y Bern insistía", ("Bern nunca se largó", -.6),
       ["Solo un poco más", "Estamos muy cerca", "Bern, si encuentras esto", "Ahora sube a la repisa"], "diario minero", y=.50),
    mis("Bern nunca se largó", "Misterio resuelto", "Bern encontró el oro", dur=3.6, y=.30),
    com("Manyacds no sabe cómo llegó", C_MANYA, dur=6.4, x=.32, y=.34, tam=760),

    # ================= 7 · EL HACHA DETRÁS DEL TRONO (Atlas at_p7 589,6-602,0)
    aviso("Número siete", 7, "El hacha detrás del trono", dur=3.3),
    cam("Lo matas, abres su cofre", "gathrik", "Señor de la guerra Gathrik", dur=3.4, x=.16, y=.70, foco=(.41, .17, 2.6)),
    pv("Ahí está el Hacha de combate", "hacha_alma", "Hacha de alma exaltada", dur=4.4, x=.22, y=.56, tam=440),
    mg(T.receta("Desencantar", [(P("hacha_alma"), "Hacha de alma exaltada"), (P("encantador"), "Encantador arcano")],
                (P("gran_gema"), "Encantamiento doble"), "FUEGO + ATRAPAR ALMAS"),
       "Y si la desencantas", ("Un señor de la guerra", -.1), ["Y si la desencantas", "aprendes ese encantamiento", "para tus propias armas"],
       "desencantar hacha", y=.46),

    # ================= 6 · LA GRANJA QUE BORRARON (Atlas at_p6 639,5-653,3)
    aviso("Número seis", 6, "La granja que borraron del juego", dur=3.4),
    ficha("En el editor del juego", "Granja Barleydark", "Nombre en el editor · *nunca se terminó*", "Lugar sin nombre en el mapa",
          dur=4.8),
    pv("Gira los pilares", "ruinas_pilares", "Pilares: serpiente, ballena, águila", dur=4.0, x=.78, y=.56, tam=420),
    mg(T.contadores("Si tiras de la palanca mal", [("Días del juego de espera", 30, None, 0)], remate=("Y VUELVES A INTENTARLO", 1)),
       "Pero si te equivocas", ("Una granja sin casa", -.1), ["treinta días del juego", "para volver a intentarlo"], "espera palanca",
       y=.40, x=.30),
    mis("Lo único que terminaron fue el cofre", "Granja Barleydark", "Construido: un cofre", dur=3.6, y=.30),
    com("Marco dice que pasan los años", C_MARCO, dur=6.4, x=.32, y=.34, tam=760),

    # ================= CRÍTICA 3 · @juanpexlou2581
    com("Juan Pe escribió", C_JUANPE, dur=5.4, x=.32, y=.34, tam=760),
    ficha("un sistema que Bethesda llamó Radiant AI", "Radiant AI", "La IA de guardias, tenderos y bandidos · *2011*", "Skyrim",
          dur=4.6, x=.70),
    pv("te mete a la cárcel por un tenedor", "guardia", "Guardia", dur=3.8, x=.80, y=.58, tam=400, entrada="vuela"),

    # ================= 5 · EL ARCO NEGRO ENANO DEL DESTINO (Atlas at_p5 732,6-746,5; la cerradura va fuera del Atlas)
    aviso("Número cinco", 5, "El Arco negro enano del destino", dur=3.4),
    # ★ NUEVO (R48) · cerradura de 4 de 5
    mg(T.cerradura("La puerta de Kagrumez", P("gema_resonancia"), n=5, necesarias=4,
                   pasos=[(2, "Saqueador muerto · 2 gemas", 0), (2, "Repartidas por media isla · 2", 1)], arenas=3,
                   remate=("LA PUERTA CEDE", 3)),
       "Para abrirla necesitas", ("Dentro, diamantes", -.1),
       ["Dos las lleva", "Las otras", "Cada combinación de gemas", "Tres arenas después"], "cerradura Kagrumez", y=.50),
    pv("y el arco", "arco_destino", "Arco negro enano del destino", dur=3.8, x=.22, y=.54, tam=500, marco="pergamino"),
    ficha("cada flecha tiene la mitad", "Arco negro enano del destino", "*50 %* robar salud · *50 %* aguante · *50 %* magia",
          "Cada flecha, por separado", dur=5.0),
    leg("raleth", "Raleth Eldri", ["Encontró la puerta", "Muerto en su tienda", "Su saqueador: muerto dentro", "Con dos gemas encima"],
        "Raleth Eldri, el que encontró", ("Número cuatro", -.4),
        ["Raleth Eldri", "Él está muerto", "Su saqueador", "Con dos gemas"], sello=("FALLIDO", 3), x=.72, y=.50),

    # ================= 4 · EL MAPA DEL TESORO VIII (último 30 %: mapa 2D, sin Atlas)
    aviso("Número cuatro", 4, "El mapa que te cruza medio Skyrim", dur=3.4),
    aba([("cazadores_horker", "Cazadores"), ("horker", "Horker vivo")],
        "hay dos cazadores muertos", ("Uno de los cazadores", -.2), ["dos cazadores muertos", "y un horker vivo"],
        "costa helada", x=.30, y=.64),
    rel("lleva el Mapa del tesoro ocho", "mapa_viii", "Mapa del tesoro VIII", "En un cazador", dur=3.6, x=.24, y=.52),
    mapa("skyrim.jpg", "Mapa del tesoro VIII",
         [pt(MAPA_VIII, "Costa de Hibernalia · cazadores", "inicio", "cazadores_horker"), (.70, .18), (.52, .17), (.38, .20),
          pt(PUENTE_DRAGON, "Puente del Dragón", "meta", "puente_dragon")],
         "Y el mapa te manda", ("La llave está en un morral", .2), ["al otro extremo del norte", "a Puente del Dragón", "en Haafingar"],
         "De la costa a Puente del Dragón"),
    ficha("La llave está en un morral", "Cofre del Mapa VIII", "Llave: al pie de *1 de 5* árboles · cofre *Maestro* bajo el río Karth",
          "Puente del Dragón", dur=6.0),
    pv("Ganaron los horkers", "horker", "El que sobrevivió", dur=4.2, x=.22, y=.50, tam=440, marco="polaroid"),

    # ================= CAMPAÑA (7 590 subs → 10 000; 86,6 % de vistas de no suscritos)
    mg(T.rejilla("De cada diez que nos ven", n=10, encendidas=9, remate=("NO ESTÁN SUSCRITOS", 1), cols=10),
       "Un momento", ("Somos siete mil", -.2), ["Casi nueve de cada diez", "no están suscritas"], "campaña rejilla", y=.42),
    mg(T.contadores("Crónicas de Tamriel", [("Somos", 7590, None, 0), ("La meta", 10000, 0, 1)]),
       "Somos siete mil quinientos", ("Si hoy te llevas", -.2), ["Somos siete mil quinientos", "camino de diez mil", "camino de diez mil|fin"],
       "campaña contador", y=.40),
    mis("suscribirte es gratis", "Suscribirse", "No necesita llave", dur=4.4, y=.72),

    # ================= 3 · EL ARCO QUE NO ESTÁ A LA VENTA (último 30 %)
    aviso("Número tres", 3, "El arco que no está a la venta", dur=3.4),
    pv("hay un puesto comercial en ruinas", "puesto_ruinas", "Puesto comercial en ruinas", dur=3.8, x=.78, y=.56, tam=420),
    mg(T.agenda("Horario de Falas Selvayn", [(0, 5, "En el puesto", ORO)], retrato=P("falas_cara"),
                remate=("DE DÍA, VACÍO", 1)),
       "Entre la medianoche", ("Es un arco que crece", -.2), ["Entre la medianoche", "un mercader dunmer"], "agenda Falas", y=.48),
    # ★ NUEVO (R48) · la bendición que crece
    mg(T.bendicion("Bendición del príncipe ciervo", P("arco_ciervo"), por=20, paso=5, ini=5, tope=25),
       "Es un arco que crece", ("El príncipe ciervo es Hircine", -.1), ["y cinco más por cada veinte", "hasta veinticinco"],
       "bendición arco", y=.50),
    cam("El príncipe ciervo es Hircine", "hircine", "Hircine", dur=3.6, x=.16, y=.70),
    mg(T.bifurcacion("Cómo sacarle el arco a Falas", "Falas no lo vende · y es esencial",
                     [(P("falas_cara"), "Con Dirección errónea", ["Se lo robas"]),
                      (P("arco_ciervo"), "Sin la ventaja", ["Le metes un arma", "Se la equipa", "Suelta el arco y lo compras"])],
                     elige=1, sello="REQUIERE VENTAJA", tacha_foto=True),
       "Con la ventaja de Carterismo", ("Un mercader que abre", -.1), ["Dirección errónea", "Sin ella"], "dos caminos Falas", y=.48),
    mis("Falas, eso no es una tienda", "Puesto comercial en ruinas", "Abierto de 0:00 a 5:00", dur=3.6, y=.30),
    com("Y Pacholeny pidió", C_PACHO, dur=6.2, x=.32, y=.34, tam=760),

    # ================= 2 · EL FANTASMA DE LAS RUINAS DE KJENSTAG
    aviso("Número dos", 2, "El fantasma de Kjenstag", dur=3.4),
    mapa("skyrim.jpg", "Al este de Morthal", [pt(KJENSTAG, "Ruinas de Kjenstag", "meta", "kjenstag")],
         "Hjaal, al este de Morthal", ("Si llegas de noche", -.1), ["hay unas ruinas con un sarcófago"], "Al este de Morthal",
         ventana=True, ancho=1100, x=.66, y=.46, sin_sub=True),
    ficha("entre las ocho y las cinco", "Fantasma de Kjenstag", "Sale de *20:00* a *5:00* · no ataca: *síguelo*",
          "Ruinas de Kjenstag", dur=5.2, x=.30),
    mapa("skyrim.jpg", "Síguelo", [pt(KJENSTAG, "Ruinas de Kjenstag", "inicio", "kjenstag"),
                                   pt(CAMPAMENTO_TORMENTA, "Túmulo sin marcar · Capas de la Tormenta", "meta", "tumulo_fantasma")],
         "Te lleva a un túmulo", ("un draugr momificado", -.2), ["túmulo sin marcar", "junto al campamento"], "Junto al campamento de los Capas"),
    aba([("draugr", "Draugr"), ("tumulo_fantasma", "Túmulo sin marcar")],
        "un draugr momificado", ("Pero si encuentras", -.2), ["un draugr momificado", "una joya y un escudo"], "tumba saqueada",
        x=.30, y=.64),
    mis("y abres la trampilla", "Si llegas antes", "El fantasma ya no aparece", dur=3.8, y=.30),
    rel("una armadura nórdica antigua completa", "armadura_nordica", "Armadura nórdica antigua", "Completa · de sus cenizas",
        dur=4.6, x=.80, y=.52),
    com("Stampida pidió", C_STAMPIDA, dur=6.4, x=.32, y=.34, tam=760),

    # ================= 1 · LA HOJA DEL JURAMENTO DE BOLAR
    aviso("Y el número uno. La Hoja", 1, "La Hoja del juramento de Bolar", dur=4.2),
    mapa("skyrim.jpg", "Al norte de Falkreath",
         [pt(FALKREATH, "Falkreath", "inicio"), pt(GRUTA_HINCHADO, "Gruta del Hombre Hinchado", "meta", "gruta_hinchado")],
         "En Falkreath, al norte", ("una estatua de Talos", -.1), ["al norte de la ciudad", "la Gruta del Hombre Hinchado"],
         "Al norte de Falkreath", ventana=True, ancho=1100, x=.66, y=.46, sin_sub=True),
    cam("una estatua de Talos", "bolar_talos", "Talos", dur=3.2, x=.16, y=.70, foco=(.45, .14, 2.4)),
    rel("una katana akaviri", "hoja_juramento_diag", "Hoja del juramento de Bolar", "Katana akaviri", dur=4.4, x=.74, y=.52, tam=620),
    leg("escrito_bolar", "Escrito de Bolar", ["«Yo, Acilius Bolar,", "último de los Cuchillas", "superviviente al ataque",
                                              "al templo del Soberano", "de las Nubes…»"],
        "Quien lea esto debe saber", ("El templo del Soberano", -.2),
        ["Acilius Bolar", "último de los Cuchillas", "me he refugiado aquí", "Los Thalmor han venido", "Si eres digno"],
        sello=("EL ÚLTIMO", 1), x=.72, y=.50),
    cam("Los Thalmor han venido", "thalmor", "Thalmor", dur=3.4, x=.16, y=.70),
    pv("El templo del Soberano de las Nubes es", "soberano_nubes", "Templo del Soberano de las Nubes", dur=4.6, x=.78, y=.56, tam=440,
       marco="carta"),
    ficha("La espada vale más de mil", "Hoja del juramento de Bolar",
          "Valor: *más de 1000* · *-25* de aguante por golpe · espanta a los débiles *30 s*", "Katana akaviri única", dur=6.0),
    # ★ NUEVO (R48) · las dos versiones de la gruta
    mg(T.cortina("La misma gruta", P("bolar_talos_ancho"), P("bolar_talos_ancho"),
                 ["Antes de la misión · la espada está", "Durante Emboscada nocturna · no está"], aspa=(.5, .86), ancho=1250),
       "El problema: casi todos llegan", ("Si ya empezaste la misión", -.1), ["la gruta cambia entera", "y la espada no está"],
       "gruta dos versiones", y=.50),
    cam("solo queda matar a Sinding", "sinding", "Sinding", dur=3.4, x=.16, y=.70),
    mis("y no volver a entrar en un mes", "Para recuperarla", "Mata a Sinding · espera un mes", dur=4.0, y=.30),

    # ================= CIERRE
    carr([("pinewatch", "15 · Guarda Pineda"), ("hoja_juramento_diag", "1 · La Hoja del juramento")],
         "Este es el top", ("Cuántos habías encontrado", -.2), ["De una choza", "a una espada"], titulo="De la choza a la espada"),
    mis("Déjalo en los comentarios", "Tu turno", "¿Cuántos habías encontrado?", dur=4.0, y=.30),
    com("Y Tito, que dice", C_TITO, dur=6.4, x=.32, y=.34, tam=760),
    mis("Suscríbete, que vamos", "Faltan 2 410 para diez mil", "Suscríbete", dur=3.2, y=.30),
    pv("Runa Caída, nuestro canal hermano", "runa_caida", "Runa Caída · canal hermano", dur=6.0, x=.72, y=.50, tam=520, marco="monitor"),
    ficha("es todo Elden Ring", "Runa Caída", "Todo *Elden Ring*", "Canal hermano · enlace en la descripción", dur=4.4, x=.26),
    mis("Nos vemos en Tamriel", "Crónicas de Tamriel", "Nos vemos en Tamriel", dur=3.0, y=.30),
]

# ---- SFX del JUEGO (nucleo/datos/sfx_juego/skyrim) y de la biblioteca (lo que la voz cuenta que pasa)
PISTAS = [dict(sfx="mision_completada", en=e, vol=.20) for e in (
    "Número quince", "Número catorce", "Número trece", "Número doce", "Número once", "Número diez", "Número nueve", "Número ocho",
    "Número siete", "Número seis", "Número cinco", "Número cuatro", "Número tres", "Número dos")]
PISTAS += [dict(sfx="lugar_descubierto", en=e, vol=.22) for e in (
    "una choza junto al camino", "hay un risco que el mapa no marca", "hay un islote en el mar helado", "hay unas ruinas sin nombre")]
PISTAS += [dict(sfx="estanteria", en="y la estantería se abre", vol=.40),
           dict(sfx="monedas", en="lingotes de oro y de plata", vol=.26),
           dict(sfx="huesos", en="aplastado por un cofre", vol=.30),
           dict(sfx="derrumbe", en="y se le vino el techo encima", vol=.36),
           dict(sfx="monedas", en="tres vetas de oro", vol=.24),
           dict(sfx="pilares", en="Gira los pilares", vol=.34),
           dict(sfx="reja", en="y se abre una reja", vol=.34),
           dict(sfx="losa", en="la puerta cede", vol=.34),
           dict(sfx="fantasma", en="un fantasma sale corriendo", vol=.34),
           dict(sfx="losa", en="y abres la trampilla", vol=.30),
           dict(sfx="subir_nivel", en="Y el número uno. La Hoja", vol=.24),
           dict(sfx="mision_completada", en="Este es el top", vol=.22)]
SFX = {}

import json as _json  # noqa: E402

_AJ = os.path.join(_AQUI, "_ajustes.json")
if os.path.exists(_AJ) and not os.environ.get("FAB_SIN_AJUSTES"):
    for _k, _v in sorted(_json.load(open(_AJ, encoding="utf-8")).items(), key=lambda kv: -int(kv[0])):
        _d = FX[int(_k)]
        if _v.get("quitar"):
            FX.pop(int(_k))
            continue
        if "retraso" in _v:
            _e = _d["en"]
            _d["en"] = (_e[0], _e[1] + _v["retraso"]) if isinstance(_e, tuple) else (_e, _v["retraso"])
        if "dur" in _v:
            _d["dur"] = _v["dur"]

# ---- TOMAS ATLAS 3D (atlas/_lista.json, sesión atlas-tesoros, 9-dic): capa de video ABAJO de todos los FX (después de los
# ajustes por índice para no correrlos). Cada mp4 dura exacto su ventana; fundido .4 s salvo que toque otra toma.
_RAIZ = os.path.dirname(os.path.dirname(_AQUI))
_LA = os.path.join(_AQUI, "atlas", "_lista.json")
_TL = sorted(_json.load(open(_LA, encoding="utf-8")), key=lambda x: x["de"]) if os.path.exists(_LA) else []
TOMAS = []
for _i, _x in enumerate(_TL):
    _en = 0.0 if _i and _TL[_i - 1]["a"] > _x["de"] - .05 else .4
    _sa = 0.0 if _i + 1 < len(_TL) and _TL[_i + 1]["de"] < _x["a"] + .05 else .4
    TOMAS.append(dict(tipo="video", ruta=os.path.join(_RAIZ, _x["mp4"]), de=_x["de"], a=_x["a"], desde=0.0, entra=_en, sale=_sa,
                      nombre="toma 3D " + _x["id"]))
FX = TOMAS + FX
