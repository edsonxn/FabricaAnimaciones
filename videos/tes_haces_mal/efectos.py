# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «20 cosas que llevas AÑOS haciendo MAL en Skyrim» (SECUENCIA YT, Crónicas de Tamriel, 30-nov-2026).
REGLA DE ORO (tes_secretos_40) + kits del 5-nov: pegatinas `pv()`, peg_estilos (reliquia, camafeo, abanico), presentaciones
(carrusel, podio), mapas con ruta y `entrada=` (coordenadas UESP de `_coords.txt`) y 4 MG NUEVOS de este video (R48), repartidos
desde el puesto 20: `mg_tes.mal_bien` (LO QUE HACES / HAZLO ASÍ), `multiplicador`, `carrera` y `carga`.
Cada puesto: aviso → pegatinas en su segundo → dato en MG → «Cómo hacerlo bien» → remate.
    python fab.py tes_haces_mal fx --seco      FAB_FX_FINAL=1 python fab.py tes_haces_mal fx hoja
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


# ---------------------------------------------------------------- helpers (de tes_builds_rotas)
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


def podi(tres, de, a, marcas, titulo=None):
    import presenta as PR
    return _pres(PR.podio(_f(tres), titulo, TEMA_PEG), de, a, marcas, "podio")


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


def mis(en, arriba, titulo, dur=3.0, y=.30):
    return dict(tipo="mg", fn=T.mision(arriba, titulo), en=en, dur=dur, y=y, sale=.4, nombre="MG misión " + titulo, ver=1.4)


def com(en, cid, dur=6.0, x=.30, y=.30, tam=760):
    return dict(tipo="mg", fn=T.pegatina(P("com_" + cid), "", tam, giro=-3.0), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina com_" + cid, ver=1.0)


def aviso(en, n, titulo, dur=3.4):
    return dict(tipo="mg", fn=T.mision(f"Número {n} · lo haces mal", titulo), en=en, dur=dur, y=.13, sale=.4, nombre="aviso " + titulo, ver=1.4)


def mg(fn, de, a, marcas, nombre, y=.52, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


def mapa(img, titulo, puntos, de, a, marcas, sub, ventana=False, x=.70, y=.42, **kw):
    import mg_mapa as MP
    fn = MP.mapa(os.path.join(_MAP, img), puntos, TEMA_MAPA, titulo=titulo, sub=sub, modo="ventana" if ventana else "pantalla", **kw)
    if ventana:
        return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.35, nombre="mapa " + sub, ver=3.0)
    e = .05 if kw.get("entrada") else .5
    return dict(tipo="pantalla", fn=fn, de=de, a=a, marcas=list(marcas), entra=e, sale=e, nombre="mapa " + sub, ver=4.0)


def zoom(de, a, cuanto=1.15, cx=0.0, cy=0.0):
    return dict(tipo="zoom", de=de, a=a, cuanto=cuanto, entra=.6, sale=.4, cx=cx, cy=cy)


def pt(xy, nombre, tipo, foto=None):
    return (xy[0], xy[1], nombre, tipo) + ((P(foto),) if foto else ())



def mb(titulo, mal, bien, dato, de, a, marcas, remate=None, y=.52):
    """LO QUE HACES / HAZLO ASÍ (mg_tes.mal_bien, nuevo 30-nov). mal/bien = (slug|None, texto)."""
    m = (P(mal[0]) if mal[0] else None, mal[1])
    b = (P(bien[0]) if bien[0] else None, bien[1])
    return mg(T.mal_bien(titulo, m, b, dato=dato, remate=remate), de, a, marcas, "mal_bien " + titulo, y=y)


def evita(en, texto, dur=3.4):
    return dict(tipo="mg", fn=T.mision("Cómo hacerlo bien", texto), en=en, dur=dur, y=.27, sale=.4, nombre="bien " + texto, ver=1.4)


# ---------------------------------------------------------------- coordenadas UESP (mapas/skyrim.jpg, `_coords.txt`, error 0,035)
CARRERA, RIVERWOOD, SOLEDAD, MARKARTH = (.539, .525), (.547, .633), (.342, .202), (.108, .488)
AMANTE, CORCEL, GUARDIANAS, BRISA = (.159, .445), (.272, .170), (.505, .675), (.544, .527)
ATALAYA, HIBERNALIA, VENTALIA, RIFTEN = (.499, .546), (.729, .208), (.792, .402), (.887, .783)

# ---------------------------------------------------------------- comentarios (≤ 10 días, ninguno usado antes; R46 + ESTADO.md)
C_BARUCH, C_ZACK, C_DANTE = "Ugyrbs2UD5Db1jRz41V4AaABAg", "UgwADEY5PH-ez8Sycyx4AaABAg", "UgwNrnQc_9rTnZw3gXF4AaABAg"
C_JACK, C_WARRIOR = "UgwXUCTJxtDEQy5sQxJ4AaABAg", "Ugyum3FwnLAm-bFpORZ4AaABAg"
C_JULIA, C_ESTEBAN, C_PETRUSCO = "UgzAldxfAkPSumUUR2x4AaABAg", "UgwUL-l5hT97r9oictx4AaABAg", "UgwEDtaj683Zmli6n9B4AaABAg"
ORO, ROJO, AZUL, VERDE = (214, 186, 120), (178, 52, 40), (110, 150, 200), (120, 170, 110)

FX = [
    # ================= GANCHO: un elemento nuevo cada 2-3 s
    zoom(0.0, "Hoy, las veinte cosas", 1.12),
    pv("Llevas años durmiendo", "cama", "Tu cama de siempre", dur=3.0, x=.80, y=.58, tam=380, entrada="tinta"),
    ficha("Y casi nunca te ha servido", "Dormir", "Lo que te dio: *casi nada*", "Llevas años", dur=3.0, rojo=True),
    aba([("lydia", "Lydia"), ("flecha_ebano", "Tus flechas de ébano")], "Llevas años lanzando", ("y dándole tus mejores flechas", 1.2),
        ["Llevas años lanzando", "y dándole tus mejores flechas"], "intro lydia", x=.26),
    mis("Hoy, las veinte cosas", "Crónicas de Tamriel", "20 cosas que haces MAL", dur=3.2, y=.30),
    carr([("cama", "Dormir"), ("encantador", "Encantar"), ("escudo", "Combatir"), ("piedras_guardianas", "Elegir piedra")],
         "Sin mods y sin trucos", ("Y quédate hasta el número uno", -.1), ["Sin mods y sin trucos", "solo lo que el juego hace",
                                                                          "y cómo hacerlo bien"], titulo="Lo que haces mal"),
    pv("es un error que te recomendé yo", "piedra_amante", "¿Cuál será?", dur=3.6, x=.76, y=.56, tam=420, marco="polaroid"),

    # ================= 20 · EL MERCADER SIN ORO
    aviso("Número veinte", 20, "Dejar al mercader sin oro"),
    pv("Vendes todo el botín", "belethor", "Belethor", dur=3.4, x=.80, y=.58, tam=380, marco="carta"),
    ficha("Y ahí lo dejas", "El resto del botín", "Lo que no te paga: *regalado*", "Tendero sin oro", dur=3.4, rojo=True),
    mg(T.contadores("El oro del tendero", [("Horas para que se rellene la caja", 48, None, 0), ("Inversor · monedas más", 500, 1, 2),
                                          ("Maestro comerciante · monedas más", 1000, 3, 4)]),
       "El oro de cada mercader", ("Cómo hacerlo bien: reparte", -.2),
       ["Cada cuarenta y ocho horas", "la ventaja Inversor", "le das quinientas monedas", "Con cien, Maestro comerciante",
        "mil monedas más"], "oro tendero", y=.36, x=.68),
    mapa("skyrim.jpg", "Reparte la venta", [pt(CARRERA, "Carrera Blanca · Belethor", "inicio", "belethor"),
                                            pt(RIVERWOOD, "Cauce Boscoso · Mercader", "meta", "comerciante_cauce")],
         "Cómo hacerlo bien: reparte", ("Belethor no está en quiebra", 0), ["reparte la venta", "y vuelve a los dos días"], "tiendas",
         ventana=True, ancho=880, x=.70, y=.45),
    mis("Belethor no está en quiebra", "Carrera Blanca", "Belethor no está en quiebra", dur=3.4, y=.30),

    # ================= CRÍTICA 1 · @juliachm5295
    com("Y esto va para Julia", C_JULIA, dur=6.5, x=.32, y=.34, tam=780),
    mis("El uno por ciento que falta", "Skyrim al 99 %", "El 1 % que falta: las 19 que vienen", dur=3.4, y=.72),

    # ================= 19 · HUIR DE ESPALDAS
    aviso("Número diecinueve", 19, "Huir de espaldas"),
    pv("Un oso te persigue", "oso", "Oso", dur=3.4, x=.80, y=.58, tam=380, entrada="vuela"),
    ficha("Correr hacia atrás", "Hacia atrás", "Casi *la mitad* de lento · *sin* esprintar", "Retroceder", dur=4.0, rojo=True),
    ficha("a menos que tengas Montaraz", "Montaraz", "Arquería *60* · te mueves rápido con el arco tensado", "La ventaja", dur=4.0),
    mb("Número 19", ("oso", "Retroceder mirando al oso"), (None, "Darte la vuelta, esprintar y girarte a disparar"),
       "Hacia atrás: casi la mitad de lento", ("Cómo hacerlo bien: date", 0), ("El oso no tiene ventajas", .2),
       [("Cómo hacerlo bien: date", 0), ("Cómo hacerlo bien: date", .6), "esprinta", "y gírate a disparar"]),
    mis("El oso no tiene ventajas", "Un oso", "No tiene ventajas. Corre de frente.", dur=3.2, y=.30),

    # ================= 18 · LA DIFICULTAD NO DA MÁS EXPERIENCIA
    aviso("Número dieciocho", 18, "Subir la dificultad para subir más"),
    ficha("La experiencia de combate no depende", "Experiencia de combate", "*Igual* en Novato que en Legendario",
          "Cada golpe", dur=4.2),
    mg(T.barras("Lo único que cambia: el daño", [(None, "Tu daño en Novato", 100, 0, AZUL), (None, "Tu daño en Legendario", 25, 1, ROJO),
                                                 (None, "Su daño en Legendario", 300, 2, ROJO)], unidad=" %"),
       "Lo único que cambia es el daño", ("Y hay una trampa", -.1), ["Lo único que cambia", "tus golpes hacen la cuarta parte",
                                                                  "y los suyos, el triple"], "dificultad daño", y=.46),
    ficha("Destrucción sube más lento", "Destrucción", "Sube *más lento* por encima de *Adepto*", "La trampa", dur=4.0, rojo=True),
    rel("el mago que pone Legendario", "encantador", "El mago listo", "Sube más lento. Y se muere.", dur=4.2, x=.24, y=.52, tam=420),
    evita("Cómo hacerlo bien: elige la dificultad", "La dificultad que te divierta"),

    # ================= 17 · HABILIDADES LEGENDARIAS
    aviso("Número diecisiete", 17, "Dejar las habilidades en 100"),
    mis("el juego te deja hacerla legendaria", "Habilidad a 100", "Hacer legendaria", dur=3.2, y=.30),
    mg(T.contadores("Hacerla legendaria", [("La habilidad vuelve a", 15, None, 0), ("% de ventajas que recuperas", 100, 0, 1)],
                    remate=("Y SE VUELVE A SUBIR", 2)),
       "Al hacerla legendaria vuelve", ("Sin eso, el nivel máximo", -.1),
       ["vuelve a quince", "te devuelve todos los puntos", "y puedes volver a subirla"], "legendaria", y=.40, x=.68),
    mg(T.barras("Tu techo de nivel", [(None, "Sin legendarias", 81, 0, AZUL), (None, "Con legendarias · todas las ventajas", 252, 1, ORO)]),
       "Sin eso, el nivel máximo", ("Cómo hacerlo bien: haz legendaria", -.1), ["el nivel máximo es", "doscientos cincuenta y dos"],
       "techo nivel", y=.46),
    evita("Cómo hacerlo bien: haz legendaria", "Legendaria la que ya no usas"),
    rel("Herrería a cien después de forjarte", "armadura_dragon", "Armadura de dragón", "Ya está hecha. Recicla.", dur=4.6, x=.74, y=.52),

    # ================= AGRADECIMIENTOS 1
    mis("gracias a los que comentan", "Esta semana", "Llegaron muchos jugadores nuevos", dur=3.2, y=.72),
    com("Baruch de Spinoza es nuevo", C_BARUCH, dur=4.6, x=.30, y=.32, tam=720),
    com("Zack acaba de llegar", C_ZACK, dur=4.4, x=.70, y=.36, tam=720),
    com("Y Dante Meira", C_DANTE, dur=4.4, x=.32, y=.36, tam=720),
    pv("Lo que te falta es dormir bien", "cama", "Dormir bien", dur=3.4, x=.76, y=.58, tam=340, marco="polaroid"),

    # ================= 16 · DORMIR EN CUALQUIER SACO  (MG NUEVO: carrera)
    aviso("Número dieciséis", 16, "Dormir en cualquier saco"),
    ficha("una bonificación de experiencia", "Descanso", "Experiencia extra · *8 h* de juego", "A todas las habilidades", dur=4.0),
    mg(T.carrera("Quién sube primero", [("Silla · esperar", 0, None), ("Saco o cama ajena · Descansado", 5, AZUL),
                                       ("Casa o posada · Bien descansado", 10, VERDE), ("Casado, en casa", 15, ORO)]),
       "En un saco de una cueva", ("Cómo hacerlo bien: antes de una sesión", -.1),
       ["En un saco de una cueva", "un quince por ciento"], "carrera descanso", y=.50),
    mapa("skyrim.jpg", "Dónde dormir", [pt(CARRERA, "Carrera Blanca · la Yegua Abanderada", "inicio", "yegua_abanderada"),
                                        pt(BRISA, "Hogar Brisa · tu casa", "meta", "hogar_brisa")],
         "Cómo hacerlo bien: antes de una sesión", ("El amor en Skyrim existe", 0), ["una cama en la posada", "Y si puedes, cásate"],
         "camas", ventana=True, ancho=860, x=.70, y=.45),
    mis("El amor en Skyrim existe", "Comodidad del amante", "El amor se mide en experiencia", dur=3.4, y=.30),

    # ================= 15 · ENCANTAR CON GEMAS GRANDES
    aviso("Número quince", 15, "Encantar con gemas grandes"),
    pv("Cada vez que encantas algo", "encantador", "Encantador arcano", dur=3.6, x=.80, y=.58, tam=380, marco="museo"),
    mg(T.barras("Experiencia por encantamiento", [(P("daga_hierro"), "Daga de hierro + gema insignificante", 1, 0, AZUL),
                                                  (P("armadura_daedrica"), "Armadura daédrica + gran gema", 1, 1, ORO)],
                remate=("LA MISMA EXPERIENCIA", 2)),
       "Una daga de hierro", ("Cómo hacerlo bien: para subir, dagas", -.1),
       ["Una daga de hierro", "una armadura daédrica", "Y encima, esa daga"], "encantar igual", y=.46),
    aba([("daga_hierro", "Daga de hierro"), ("gema_insignificante", "Gema insignificante")], "Cómo hacerlo bien: para subir, dagas",
        ("Una gran gema de alma para subir", -.1), ["dagas de hierro y gemas pequeñas", "Las grandes, para el equipo final"],
        "dagas y gemas", x=.28),
    pv("como pagar la posada", "gran_gema", "Gran gema de alma", dur=3.6, x=.76, y=.56, tam=380, entrada="cristal"),

    # ================= 14 · SOLTAR LA FLECHA ANTES DE TIEMPO
    aviso("Número catorce", 14, "Soltar la flecha antes de tiempo"),
    ficha("Disparas a medio tensar", "Flecha a medio tensar", "Hasta *dos tercios* menos de daño", "Para ir más rápido", dur=4.0, rojo=True),
    ficha("no hay daño extra por tiro a la cabeza", "Tiro a la cabeza", "Daño extra: *cero*", "En Skyrim", dur=3.8, rojo=True),
    ficha("La flecha, además, sube", "Trayectoria", "A media distancia *sube* · muy lejos *cae*", "Apunta algo más abajo", dur=4.0),
    mb("Número 14", (None, "Soltar a medio tensar y apuntar a la cabeza"), ("flecha_ebano", "Tensar hasta el final y apuntar al pecho"),
       "Sin tensar: hasta 2/3 menos de daño", "Cómo hacerlo bien: tensa", ("En Skyrim, el pecho paga", 1.0),
       ["Cómo hacerlo bien: tensa", "apunta al pecho", "y recoge las flechas", "El tiro a la cabeza es para las películas"]),

    # ================= CRÍTICA 2 · @estebanxmoreno4127
    com("Esteban Moreno escribió", C_ESTEBAN, dur=6.0, x=.32, y=.34, tam=780),
    mis("Aquí, por lo menos, se tensa", "Crónicas de Tamriel", "Aquí se tensa hasta el final", dur=3.2, y=.72),

    # ================= 13 · EXPERIMENTADOR
    aviso("Número trece", 13, "Gastar puntos en Experimentador"),
    pv("Para saber qué hace un ingrediente", "laboratorio_alquimia", "Laboratorio de alquimia", dur=3.6, x=.80, y=.58, tam=380, marco="carta"),
    mg(T.contadores("El precio de Experimentador", [("Puntos de ventaja", 6, None, 0), ("Pociones mejores", 0, 0, 1)],
                    remate=("NO CAMBIA NADA", 1)),
       "Pero entre ella y las ventajas", ("Todos los efectos de un ingrediente", -.1),
       ["se te van seis puntos", "Y no cambia nada"], "experimentador", y=.40, x=.68),
    ficha("Si mezclas dos que comparten", "Mezclar de dos en dos", "Sale la poción · y *descubres* el efecto", "Gratis", dur=4.2),
    rel("el juego te marca en gris", "caldero_arcadia", "Arcadia, Carrera Blanca", "Lo ya probado sale en gris", dur=4.0),
    evita("Cómo hacerlo bien: mezcla de dos", "Mezcla de dos en dos · guarda los 6 puntos"),

    # ================= 12 · DOS POCIONES IGUALES
    aviso("Número doce", 12, "Beberte dos pociones iguales"),
    pv("Llega el jefe", "draugr", "El jefe", dur=3.0, x=.80, y=.58, tam=360, marco="aura"),
    mg(T.barras("Resistir fuego", [(None, "1 poción", 50, 0, ORO), (None, "3 pociones iguales", 50, 1, ROJO),
                                   (None, "1 poción + anillo", 80, 2, VERDE)], unidad=" %", remate=("SOLO CUENTA LA MÁS FUERTE", 1)),
       "Los efectos de las pociones no se suman", ("Y las pociones de reforzar", -.1),
       ["no se suman entre sí", "Solo cuenta la más fuerte", "un anillo de resistir fuego"], "pociones", y=.46),
    ficha("Y las pociones de reforzar Restauración", "Reforzar Restauración", "Mejora tus *hechizos* de curación · *no* tus pociones",
          "Otra trampa", dur=4.4),
    evita("Cómo hacerlo bien: una poción por efecto", "Una poción por efecto · el resto, en el equipo"),
    mis("Las otras dos son agua cara", "Tres pociones", "Una funciona. Dos son agua cara.", dur=3.2, y=.30),

    # ================= 11 · HERRERÍA SIN LA VENTAJA DEL MATERIAL
    aviso("Número once", 11, "Mejorar sin la ventaja del material"),
    pv("vas a la piedra de afilar", "piedra_afilar", "Piedra de afilar", dur=3.4, x=.80, y=.58, tam=360, marco="carta"),
    mg(T.barras("Calidad máxima con Herrería a 100", [(None, "Sin la ventaja del material", 5, 0, AZUL),
                                                       (None, "Con la ventaja · desde 91", 6, 1, ORO)],
                refs=[("PERFECTO", 5, 0), ("LEGENDARIO", 6, 1)]),
       "Sin la ventaja de ese material", ("Y si el arma ya está encantada", -.1), ["te quedas en Perfecto", "llegas a Legendario"],
       "calidad herreria", y=.46),
    ficha("Herrería arcana", "Herrería arcana", "Mejorar armas *encantadas* · ventaja de nivel *60*", "Herrería", dur=4.0),
    mb("Número 11", ("piedra_afilar", "Mejorar cualquier material y encantar primero"),
       (None, "Mejorar el material de tu ventaja, antes de encantar, con poción"),
       "Con la ventaja: Legendario desde 91", "Cómo hacerlo bien: mejora el material", ("Cien de Herrería, y la espada", 2.0),
       ["Cómo hacerlo bien: mejora el material", "mejora antes de encantar", "y bébete una poción", "Cien de Herrería"]),

    # ================= AGRADECIMIENTOS 2
    com("gracias también a Jack Marston", C_JACK, dur=6.0, x=.30, y=.34, tam=760),
    mis("Son quince años haciéndolo mal", "Desde 2011", "15 años haciéndolo mal", dur=3.2, y=.72),
    com("al guerrero de los comentarios", C_WARRIOR, dur=4.6, x=.68, y=.36, tam=700),

    # ================= 10 · RESISTENCIA A LA MAGIA SIN CONTROL
    aviso("Número diez", 10, "Apilar resistencia a la magia"),
    aba([("anillo", "Anillo"), ("collar", "Collar"), ("escudo", "Escudo")], "Anillo, collar, escudo y poción", ("hasta pasarte del cien", 1.0),
        ["Anillo, collar, escudo", ("Anillo, collar, escudo", .45), ("Anillo, collar, escudo", .9)], "resistencias", x=.30),
    ficha("La resistencia a la magia tiene un tope", "Resistir magia", "Tope: *85 %* · lo de encima, *perdido*", "El techo", dur=4.2),
    mg(T.barras("Una bola de fuego de 100", [(None, "Sin resistencias", 100, 0, ROJO), (None, "85 de magia", 15, 1, AZUL),
                                             (None, "85 de magia + 85 de fuego", 2.25, 2, ORO)], remate=("98 % MENOS DE DAÑO", 3)),
       "Una bola de fuego de cien", ("Cómo hacerlo bien: no pases", -.1),
       ["Una bola de fuego de cien", "se queda en quince", "en dos y cuarto", "Eso es casi un noventa y ocho"], "resistencias", y=.46),
    evita("Cómo hacerlo bien: no pases", "Máximo 85 en cada una · y reparte"),
    pv("El dragón de fuego escupe", "dragon", "Dragón", dur=3.4, x=.76, y=.56, tam=420, entrada="vuela"),

    # ================= 9 · MALGASTAR LAS GEMAS DE ALMA
    aviso("Número nueve", 9, "Malgastar las gemas de alma"),
    pv("le lanzas Trampa de alma", "trampa_alma", "Trampa de alma", dur=3.2, x=.80, y=.58, tam=360, entrada="cristal"),
    ficha("El alma entra siempre", "Las almas", "Entran en la gema vacía *más pequeña* donde quepan", "La regla", dur=4.2),
    aba([("gran_gema", "Gran gema"), ("gema_insignificante", "Lo que vale: insignificante")], "el alma del conejo se queda",
        ("La Estrella de Azura", -.1), ["el alma del conejo", "Y vale lo mismo"], "gema malgastada", x=.28),
    rel("La Estrella de Azura", "estrella_azura", "Estrella de Azura", "Gran gema reutilizable", dur=4.4, x=.74, y=.52),
    evita("Cómo hacerlo bien: lleva gemas pequeñas", "Gemas pequeñas para bichos pequeños"),
    mis("Un conejo en una gran gema", "Un conejo", "Solo en un autobús de 50 plazas", dur=3.4, y=.30),

    # ================= 8 · LANZAR CON LAS DOS MANOS  (MG NUEVO: multiplicador)
    aviso("Número ocho", 8, "Lanzar con las dos manos"),
    ficha("Sin la ventaja de lanzamiento doble", "Sin la ventaja", "Lanzar doble = lanzar *dos veces*", "Lanzamiento doble", dur=4.0),
    mg(T.multiplicador("Lanzamiento doble", 100, [("Efecto ×2,2", 2.2, 0), ("Coste de magia ×2,8", 2.8, 1)], unidad="",
                       remate=("+10 % DE DAÑO · +40 % DE COSTE", 2)),
       "Con la ventaja, haces dos veces", ("Y la experiencia: un lanzamiento doble", -.1),
       ["haces dos veces y pico el efecto", "pero gastas casi el triple", "Un diez por ciento más"], "doble coste", y=.48),
    ficha("un lanzamiento doble da lo mismo", "Experiencia", "Doble = *lo mismo* que una mano", "Para subir", dur=3.6, rojo=True),
    ficha("el aturdimiento de Impacto", "Impacto", "Destrucción *40* · el doble *aturde*", "Lo único bueno", dur=4.0),
    evita("Cómo hacerlo bien: para subir, una mano", "Una mano y luego la otra"),

    # ================= CRÍTICA 3 · @Petrusco2
    com("Y Petrusco dice", C_PETRUSCO, dur=6.0, x=.32, y=.34, tam=780),
    mis("Tristísimo es gastar", "Crónicas de Tamriel", "Lo triste: el triple de magia", dur=3.2, y=.72),

    # ================= 7 · IR SOBRECARGADO  (MG NUEVO: carga)
    aviso("Número siete", 7, "Ir sobrecargado"),
    mg(T.carga("Tu mochila", 300, [("Armadura de acero", 60, 0), ("Botín de la cripta", 180, 1), ("Cuarenta espadas de hierro", 360, 2)]),
       "Te pasaste del peso", ("Montado a caballo", -.1), ["Te pasaste del peso", "no puedes viajar rápido", "y caminas media hora"],
       "mochila", y=.48),
    pv("Montado a caballo", "caballo", "Caballo", dur=3.4, x=.80, y=.58, tam=380, marco="polaroid"),
    ficha("La que sí sirve es la Poción de fuerza", "Poción de fuerza", "Suma *carga* de verdad · reforzar aguante *no*", "Alquimia", dur=4.2),
    mapa("skyrim.jpg", "La piedra del corcel", [pt(SOLEDAD, "Soledad", "inicio"), pt(CORCEL, "La piedra del corcel", "meta", "piedra_corcel")],
         "Y La piedra del corcel", ("Cómo hacerlo bien: caballo", -.1), ["al noroeste de Soledad", "cien de carga más"], "piedra corcel",
         ventana=True, ancho=860, x=.70, y=.45),
    evita("Cómo hacerlo bien: caballo", "Caballo · Poción de fuerza · Piedra del corcel"),
    mis("Esas cuarenta espadas", "Cuarenta espadas de hierro", "No te van a hacer rico", dur=3.2, y=.30),

    # ================= 6 · ATAQUE FURTIVO CON MARTILLO  (MG NUEVO: multiplicador)
    aviso("Número seis", 6, "El ataque furtivo con un martillo"),
    pv("con tu martillo de guerra", "martillo", "Martillo de guerra", dur=3.4, x=.80, y=.58, tam=360, marco="carta"),
    mg(T.multiplicador("Ataque furtivo", 50, [("Martillo a dos manos ×2", 2, 0), ("Arco ×2 · Puntería mortífera ×3", 3, 1),
                                              ("Espada de una mano ×3 · Puñalada ×6", 6, 2)]),
       "Un arma a dos manos multiplica", ("Y el veneno y el encantamiento", -.1),
       ["multiplica el ataque furtivo por dos", "El arco, el doble", "y seis veces con Puñalada"], "furtivo", y=.48),
    ficha("Y el veneno y el encantamiento", "Veneno y encantamiento", "*No* se multiplican · solo el arma", "Ataque furtivo", dur=4.0),
    ficha("hace ruido al atacar", "Ruido", "Todo lo que no sea daga *hace ruido*", "Al atacar", dur=3.6, rojo=True),
    evita("Cómo hacerlo bien: para entrar", "Entrar: una mano o arco · martillo, después"),
    mis("Es una amenaza con aviso", "Sigilo", "Una amenaza con aviso", dur=3.2, y=.30),

    # ================= 5 · LIBROS DE HABILIDAD
    aviso("Número cinco", 5, "Leer los libros en cuanto los encuentras"),
    ficha("Cada libro de habilidad", "Libro de habilidad", "*+1* nivel · da igual si estás a 15 o a 90", "Uno", dur=4.2),
    mg(T.barras("Lo que te ahorra un libro", [(None, "De 15 a 16", 1, 0, AZUL), (None, "De 90 a 91", 33, 1, ORO)], unidad=" ×",
                remate=("33 VECES MÁS", 1)),
       "Pero subir de quince a dieciséis", ("Y no puedes guardarlo", -.1), ["cuesta muy poco", "unas treinta y tres veces más"],
       "libros", y=.46),
    pv("El truco es que lo recoja tu seguidor", "lydia", "Lydia, tu bibliotecaria", dur=3.6, x=.78, y=.56, tam=380, marco="polaroid"),
    evita("Cómo hacerlo bien: pídele a tu seguidor", "Que los recoja · léelos con la habilidad alta"),

    # ================= 4 · LA DIADEMA
    aviso("Número cuatro", 4, "Ponerte una diadema"),
    aba([("casco_acero", "Casco"), ("diadema", "Diadema")], "Te quitas el casco", ("Bien pertrechado", -.1),
        ["Te quitas el casco", "O mezclas una pieza ligera"], "casco y diadema", x=.28),
    mg(T.contadores("Lo que pierdes sin casco", [("Bien pertrechado o A medida · %", 25, None, 0), ("Conjunto · %", 25, 1, 2)],
                    remate=("UNA DIADEMA NO ES ARMADURA", 3)),
       "Bien pertrechado, en armadura pesada", ("Cómo hacerlo bien: cuatro piezas", -.1),
       ["un veinticinco por ciento más", "Y Conjunto", "otro veinticinco", "Una diadema no es armadura"], "diadema", y=.40, x=.68),
    mb("Número 4", ("diadema", "Diadema encantada y piezas mezcladas"), ("casco_acero", "Cuatro piezas del mismo tipo y material"),
       "Hasta +50 % de armadura", "Cómo hacerlo bien: cuatro piezas", ("Al dragón también", 1.0),
       ["Cómo hacerlo bien: cuatro piezas", "y del mismo material", "ponlo en el casco", "La diadema te queda preciosa"]),

    # ================= CAMPAÑA DE SUSCRIPCIÓN (13 de cada 100)
    mg(T.rejilla("De cada cien que ven el canal", n=100, encendidas=13, remate=("Solo 13 suscritos", 1)),
       "De cada cien personas", ("Somos casi siete mil", -.1), ["De cada cien personas", "solo trece están suscritas"],
       "rejilla suscritos", y=.44),
    mg(T.contadores("Camino de diez mil", [("Suscriptores", 7300, None, 0), ("La meta", 10000, 0, 1)], remate=("SUSCRIBIRTE ES GRATIS", 2)),
       "Somos casi siete mil", ("Y no se puede hacer mal", 1.2), ["Somos casi siete mil", "camino de diez mil", "suscribirte es gratis"],
       "meta suscriptores", y=.40, x=.68),

    # ================= 3 · EL GOLPE CON ESCUDO
    aviso("Número tres", 3, "No usar el golpe con escudo"),
    pv("Y te comes el ataque poderoso", "draugr", "Draugr", dur=3.2, x=.80, y=.58, tam=360, marco="aura"),
    ficha("Con el bloqueo pulsado", "Golpe con escudo", "Bloqueo + ataque · *aturde* e *interrumpe*", "Combate", dur=4.2),
    rel("en los dragones, los ataques poderosos", "dragon", "Dragón en el suelo", "Toma aire… y le cortas el grito", dur=4.8, x=.74, y=.52),
    aba([("martillo", "Arma a dos manos"), ("antorcha", "Antorcha: prende fuego")], "Funciona también con un arma",
        ("Cómo hacerlo bien: espera", -.1), ["con un arma a dos manos", "con una antorcha en la mano"], "golpe sin escudo", x=.28),
    evita("Cómo hacerlo bien: espera", "Que cargue el golpe · y golpéale tú primero"),
    mis("Cortarle el grito a un dragón", "Escudo de madera", "Eso es Skyrim", dur=3.2, y=.30),

    # ================= 2 · EL EQUIPO DEL SEGUIDOR
    aviso("Número dos", 2, "Darle tu mejor equipo al seguidor"),
    pv("Le das a Lydia", "lydia", "Lydia", dur=3.4, x=.80, y=.58, tam=380, marco="carta"),
    ficha("Todo seguidor lleva un arco", "Arco de caza oculto", "Flechas de hierro *infinitas* · con *una* flecha tuya, también",
          "Todo seguidor", dur=4.6),
    rel("lleva un arco de caza escondido", "arco_caza", "Arco de caza", "Escondido en su equipo", dur=3.0, x=.22, y=.56, tam=400),
    ficha("los encantamientos de reforzar habilidad", "Reforzar habilidad", "En un seguidor: *no sirven*", "Encantamientos", dur=3.8, rojo=True),
    mb("Número 2", (None, "200 flechas de ébano y anillos de habilidad"), ("lydia", "Una flecha buena, armadura y resistencias"),
       "Una flecha = munición infinita", "Cómo hacerlo bien: dale una flecha", ("Y que no te pongas delante", 1.0),
       ["Cómo hacerlo bien: dale una flecha", "y quédate las otras", "dale armadura y resistencias", "Lydia no necesita"]),

    # ================= 1 · LA PIEDRA DEL AMANTE  (MG NUEVO: carrera)
    aviso("Número uno", 1, "La piedra del amante"),
    mapa("skyrim.jpg", "Las piedras guardianas", [pt(GUARDIANAS, "Piedras guardianas", "inicio", "piedras_guardianas"),
                                                  pt(AMANTE, "La piedra del amante", "meta", "piedra_amante")],
         "Tiene fama de ser la mejor", ("Pero mientras la tienes activa", -.1), ["la mejor piedra guardiana", "suben un quince por ciento"],
         "piedra amante", entrada="foco"),
    ficha("dormir deja de darte bonificación", "Piedra del amante", "Descansado · Bien descansado: *nada*", "Mientras la tengas",
          dur=4.4, rojo=True),
    aba([("piedra_ladron", "Ladrón"), ("piedra_guerrero", "Guerrero"), ("piedra_mago", "Mago")], "La piedra del ladrón",
        ("Con Bien descansado encima", -.1), ["La piedra del ladrón", "a las habilidades de sigilo"], "tres piedras", x=.30, tam=280),
    mg(T.carrera("Tu habilidad principal", [("Piedra del amante", 15, ROJO), ("Ladrón + Bien descansado", 30, VERDE),
                                           ("Ladrón + casado, en casa", 35, ORO)]),
       "Con Bien descansado encima", ("La del amante solo compensa", -.1),
       ["Con Bien descansado encima", "más del doble en lo que de verdad usas"], "carrera piedras", y=.50),
    pv("solo compensa a los hombres lobo", "hombre_lobo", "Hombre lobo", dur=3.6, x=.78, y=.56, tam=380, entrada="vuela"),
    evita("Cómo hacerlo bien: la piedra guardiana", "La piedra de tu estilo · y una cama propia"),
    mis("yo te mandé a la piedra del amante", "Builds rotas · fe de erratas", "Llevamos años haciéndolo mal", dur=4.0, y=.30),

    # ================= CIERRE
    podi([("belethor", "Un tendero sin oro"), ("piedra_amante", "La piedra del amante"), ("escudo", "El golpe con escudo")],
         "Este es el top", ("Ahora te toca a ti", -.1), ["Este es el top", "De un tendero sin oro", "a una piedra"],
         "Del tendero a la piedra"),
    mis("Ahora te toca a ti", "Te toca", "¿Cuántas hacías mal?", dur=3.6, y=.30),
    mis("Y suscríbete, que vamos", "Camino de diez mil", "Suscríbete", dur=3.2, y=.30),
    pv("Radio Yermo, nuestro canal hermano", "radio_yermo", "Radio Yermo · canal hermano", dur=6.0, x=.72, y=.50, tam=520, marco="monitor"),
    ficha("es todo Fallout", "Radio Yermo", "Todo *Fallout*", "Canal hermano · enlace en la descripción", dur=4.4, x=.26),
    mis("Nos vemos en Tamriel", "Crónicas de Tamriel", "Nos vemos en Tamriel", dur=3.0, y=.30),
]

# ---- SFX del JUEGO (banco nucleo/datos/sfx_juego/skyrim/), solo en momentos clave
PISTAS = [dict(sfx="mision_completada", en=e, vol=.20) for e in (
    "Número veinte", "Número diecinueve", "Número dieciocho", "Número diecisiete", "Número dieciséis", "Número quince",
    "Número catorce", "Número trece", "Número doce", "Número once", "Número diez", "Número nueve", "Número ocho", "Número siete",
    "Número seis", "Número cinco", "Número cuatro", "Número tres", "Número dos")]
PISTAS += [dict(sfx="lugar_descubierto", en=e, vol=.22) for e in (
    "Cómo hacerlo bien: reparte", "Cómo hacerlo bien: antes de una sesión", "Y La piedra del corcel", "Tiene fama de ser la mejor")]
PISTAS += [dict(sfx="monedas", en="El oro de cada mercader", vol=.28), dict(sfx="monedas", en="le das quinientas monedas", vol=.24),
           dict(sfx="subir_nivel", en="Al hacerla legendaria vuelve", vol=.24), dict(sfx="subir_nivel", en="Cada libro de habilidad", vol=.22),
           dict(sfx="subir_nivel", en="Y el número uno", vol=.24), dict(sfx="mision_completada", en="Este es el top", vol=.22),
           dict(sfx="grito_bajio", en="toma aire", vol=.40)]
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
