# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Los 20 CAMBIOS de los Zombies de Call of Duty» (SECUENCIA YT, Expediente 141, 18-dic-2026).
Plantilla: videos/cod_sin_resolver/efectos.py (kit nucleo/mg_cod.py + peg_estilos/peg_anim/presenta, tema «cod»).
MG NUEVOS de este guion (§R48, en mg_cod.py, 18-dic): `C.comparador` (cortinilla entre dos cuadros reales: GANCHO del meteorito,
p20 letrero del Pack-a-Punch, p10 puente de Alcatraz, p09 nieve de The Giant), `C.parche` (notas del parche en diff: p19 Thompson,
p14 neveras de Die Rise, p09 Xbox One, p04 Kino del iPhone, p01 «Nazi Zombies») y `C.onda` (dos grabaciones del mismo Nacht: p13).
Del kit con cambios: espejo (rifles, Deadshot, PhD/Widow's, Moon), linea (dónde nació el Pack-a-Punch, color del meteorito), caso
con veredicto «ERA VERDAD», contador, meta_subs (577/1000), fallida, logro, radio.
Cita de audio: los cuatro hablando en el Nacht de Black Ops (p13), con la voz callada («post»).
    fx --seco = tiempos ;  FAB_FX_FINAL=1 ... fx hoja = cuadros finales (siempre dentro de turno.py)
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
_CAP = os.path.join(_AQUI, "capturas")   # cuadros reales de cada versión (de medios/) para C.comparador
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






# ------------------------------------------------------------------ MG propios
def com(en, cid, dur=6.4, x=.36, y=.30, giro=-2):
    """Comentario real del canal (pegatinas/com_<id>.png, ≤ 10 días, ninguno repetido)."""
    return peg(en, "com_" + cid, "", dur=dur, x=x, y=y, tam=760, giro=giro)


_D, _I = dict(x=.80, y=.46), dict(x=.18, y=.46)          # 19-dic (revisión fx): a .62-.64 pisaban el HUD de abajo
_I2, _D2 = dict(x=.18, y=.40, tam=280), dict(x=.80, y=.40, tam=280)   # y tapaban «EXPEDIENTE n/20» del puesto (y .80)
CAMARA = {}




def cmp(antes, despues, ea, ed, de, a, marcas, titulo="ANTES · DESPUÉS", circulos=(), cambio="CAMBIÓ", fa=(.5, .5), fd=(.5, .5),
        x=.5, y=.46):
    """C.comparador (MG nuevo 18-dic): cortinilla entre dos cuadros REALES (capturas/<slug>.jpg sacados de medios/)."""
    return mg(C.comparador(os.path.join(_CAP, antes + ".jpg"), os.path.join(_CAP, despues + ".jpg"), ea, ed, titulo=titulo,
                           circulos=circulos, cambio=cambio, foco_a=fa, foco_d=fd),
              de=de, a=a, marcas=marcas, nombre="comparador " + titulo, x=x, y=y)


def diff(juego, lineas, de, a, marcas, version=("2008", "2010"), titulo="NOTAS DEL PARCHE", sello="NADIE LO ANUNCIÓ", x=.5, y=.44):
    """C.parche (MG nuevo 18-dic): notas del parche en diff (− tachado, + verde) y sello."""
    return mg(C.parche(juego, lineas, version=version, titulo=titulo, sello=sello), de=de, a=a, marcas=marcas,
              nombre="parche " + juego, x=x, y=y)


FX = [
    # ---------------- GANCHO: el meteorito rojo → azul con la cortinilla (C.comparador = la mejor animación del video, §R61)
    pv("Fuera de Shi No Numa hay", "shi_mapa", "Shi No Numa", dur=2.6, tam=300, **_I),
    cmp("meteoro_rojo", "meteoro_azul", "WORLD AT WAR · 2009", "BLACK OPS 3 · HOY", de=("En dos mil nueve era rojo", -.3),
        a=("Nadie te avisó", -.05), marcas=["En dos mil nueve era rojo", "Hoy es azul"], titulo="SHI NO NUMA · EL METEORITO",
        cambio="DE ROJO A AZUL"),
    mg_en(C.sello("CAMBIADO", "SIN AVISO"), "Nadie te avisó", 1.8, "sello nadie avisó", x=.70, y=.32),

    # ---------------- intro_b: Nacht → Die Maschine y Der Riese en el Kit Atlas (Gavilán); Alcatraz en clip
    pv("Y Alcatraz perdió su puente", "blood_mapa", "Blood of the Dead · Black Ops 4", dur=2.6, tam=300, **_D),
    mg_en(C.objetivo("Juega las dos versiones", "Lo jugaste mil veces. Solo una versión.", cabecera="EXPEDIENTE 141"),
          "Lo jugaste mil veces", 3.0, "objetivo una version", x=.30, y=.82),
    mg_en(C.contador(20, "CAMBIOS", "QUE NADIE ANUNCIÓ"), "veinte cambios que nadie anunció", 3.0, "contador veinte", x=.70, y=.30),

    # ---------------- 20 · el letrero del Pack-a-Punch (comparador)
    puesto("Número veinte", 20, "El letrero del Pack-a-Punch", "WORLD AT WAR → BLACK OPS"),
    pv("Número veinte", "pap", "Pack-a-Punch", dur=2.6, **_I2),
    cmp("pap_waw", "pap_bo1", "WORLD AT WAR", "BLACK OPS", de="las letras de la máquina", a=("Y la máquina nació justo", -.2),
        marcas=["las letras de la máquina", "son rombos"], titulo="EL LETRERO DEL PACK-A-PUNCH", circulos=[(.5, .21, .15)],
        cambio="CUADRADOS → ROMBOS"),
    mg(C.linea("DÓNDE ESTABA EL PACK-A-PUNCH", [("2008", "Nacht", "No existía"), ("2008", "Verrückt", "No existía"),
                                               ("2009", "Shi No Numa", "No existía"), ("2009", "Der Riese", "Aquí nació")]),
       de="Y la máquina nació justo", a=("La máquina más famosa", -.1),
       marcas=["Y la máquina nació justo", "en Nacht", "Verrückt#1", "Shi No Numa#2", "en dos mil ocho#1"], nombre="linea pap", y=.30),
    caso("La máquina más famosa", "verdad", "El logo cambió", "Desde Black Ops", x=.72, y=.26),

    # ---------------- 19 · el Thompson de 1500 que cobra 1200 (parche)
    puesto("En el diecinueve", 19, "La oferta de Nacht", "WORLD AT WAR · NACHT DER UNTOTEN"),
    pv("En el diecinueve", "nacht_mapa", "Nacht der Untoten", dur=2.6, **_D2),
    diff("NACHT DER UNTOTEN · THOMPSON", [("=", "Pared: Thompson"), ("-", "Letrero: 1500 puntos"), ("=", "Cobra: 1200 puntos"),
                                         ("+", "Letrero: 1200 puntos")],
         de="la pared del Thompson dice", a=("Era el arma de la primera", -.1),
         marcas=["la pared del Thompson dice", "mil quinientos puntos#1", "te cobra mil doscientos", "lo corrigieron",
                 "dicen lo mismo"], sello="CORREGIDO SIN AVISAR"),
    mg_en(C.contador(30, "TABLAS", "= 300 PUNTOS EN LA RONDA UNO"), "Era el arma de la primera", 3.0, "contador tablas",
          x=.30, y=.30),
    mg_en(C.contador(300, "PUNTOS", "DE DESCUENTO EN EL PRIMER MAPA", desde=0), "Trescientos puntos de descuento", 3.2,
          "contador 300", x=.70, y=.30),

    # ---------------- 18 · el mono del iPhone + Wunderwaffe de la tumba + ARMANDO
    puesto("Número dieciocho", 18, "El mono del iPhone", "CALL OF DUTY: ZOMBIES · IOS 2009"),
    pv("Número dieciocho", "cod_zombies_ios", "Call of Duty: Zombies · iPhone", dur=2.8, **_I2),
    rel("En consola, el mono se lanza", "monkey", "Monkey Bomb", "Consola: lejos · iPhone: a tus pies", dur=3.8, x=.78, y=.52),
    ficha("Atrae también a los perros", "El mono del iPhone", "Atrae a los *perros*. Y te *tumba* con Juggernog.",
          "INTEL / IPHONE 2009", dur=3.6, x=.27, y=.30),
    ficha("el armario de arriba no vendía", "Armario de Nacht · iPhone", "Un *lanzallamas* por *2000* puntos.", "INTEL / IPHONE 2009",
          dur=3.6, x=.70, y=.30),
    pv("la Wunderwaffe no salía de la caja", "wunderwaffe", "Wunderwaffe DG-2 · Shi No Numa iPhone", dur=3.4, tam=340, **_D),
    mg_en(C.objetivo("Cava la tumba", "La Wunderwaffe del iPhone"), "se ganaba cavando una tumba", 2.8, "objetivo tumba", x=.62, y=.30),
    com("Armando dice que siempre cena", "UgwS5k2skcARaBROP7F4AaABAg", dur=6.6),
    mg_en(C.logro("Aleja el plato", "Mono de iPhone a la vista"), "aleja el plato", 2.6, "logro plato", x=.5, y=.82),

    # ---------------- 17 · la Springfield que se volvió Kar98k (espejo con los dos rifles)
    puesto("En el diecisiete", 17, "El rifle equivocado", "VERRÜCKT · WAW → BLACK OPS"),
    pv("El manicomio está partido", "verruckt_mapa", "Verrückt", dur=2.8, **_I2),
    mg(C.espejo("LA PARED AMERICANA DE VERRÜCKT", ("2008", "World at War", ["Springfield", "Rifle americano"], P("springfield")),
                ("2010", "Black Ops", ["Kar98k", "Rifle alemán"], P("kar98k")), centro="MISMA PARED"),
       de="del lado americano vendía un rifle Springfield", a=("Un rifle de cerrojo por otro", .6),
       marcas=["del lado americano vendía un rifle Springfield", "esa misma pared vende un Kar98k", "Un rifle de cerrojo"],
       nombre="espejo rifles", y=.40),
    caso("El lado americano, armado", "verdad", "Rifle alemán en el lado americano", "Nadie lo cuestionó", x=.72, y=.26),

    # ---------------- 16 · el reloj de los potenciadores + caja de BO1 + ZINEDINE (Die Maschine)
    puesto(("Número dieciséis", .6), 16, "El reloj de los potenciadores", "NACHT · WAW → BLACK OPS"),
    pil([("insta_kill", "Insta-Kill"), ("doble_puntos", "Doble Puntos")], de="cuando agarrabas un Insta-Kill",
        a=("En Black Ops se lo quitaron", .4), marcas=["cuando agarrabas un Insta-Kill", "un Doble Puntos"], nombre="potenciadores",
        x=.20, y=.60, tam=260),
    mg_en(C.contador(0, "S", "TEMPORIZADOR · WORLD AT WAR", desde=30), "el juego te ponía un temporizador", 3.6, "contador reloj",
          x=.72, y=.30),
    mg_en(C.fallida("SIN RELOJ", "Black Ops: solo el icono que parpadea"), "En Black Ops se lo quitaron", 2.4, "fallida reloj"),
    aba([("thundergun", "Thundergun"), ("monkey", "Monos")], de="la caja de Nacht empezó a dar", a=("Zinedine ama", -.1),
        marcas=["la caja de Nacht empezó a dar", "y los monos"], nombre="caja bo1", x=.76, y=.46),
    com("Zinedine ama cómo pronuncio", "Ugxv-HjjFW67QZyAhwd4AaABAg", dur=6.2),
    pv("es Die Maschine, de Cold War", "die_maschine", "Die Maschine · Cold War", dur=3.2, tam=340, **_D),

    # ---------------- 15 · Deadshot más barata en PC
    puesto("En el quince", 15, "La Deadshot de los de PC", "BLACK OPS · PC"),
    mg(C.espejo("DEADSHOT DAIQUIRI · BLACK OPS", ("CONSOLA", "PS3 · Xbox 360", ["1500 puntos"], P("deadshot")),
                ("PC", "Ratón y teclado", ["1000 puntos"], P("deadshot")), centro="MISMA BEBIDA"),
       de="la Deadshot Daiquiri cuesta", a=("En Black Ops 2 y en Black Ops 3", -.1),
       marcas=["la Deadshot Daiquiri cuesta", "En PC, mil", "En PC, la bebida no te ayudaba"], nombre="espejo deadshot", y=.40),
    ficha("En Black Ops 2 y en Black Ops 3", "Black Ops 2 y 3", "*1500* en todas las plataformas.", "INTEL / DEADSHOT", dur=3.4,
          x=.27, y=.30),
    caso("Lo único en los Zombies con descuento", "verdad", "Descuento por no funcionar", "Solo en PC", x=.72, y=.26),

    # ---------------- 14 · las neveras de Die Rise (parche) + AZUMI (corrección aceptada)
    puesto(("Número catorce", .8), 14, "Las neveras de Die Rise", "BLACK OPS 2 · PARCHE"),
    pv("Número catorce", "die_rise_mapa", "Die Rise", dur=2.6, **_I2),
    diff("BLACK OPS 2 · DIE RISE", [("=", "Die Rise · lanzamiento 2013"), ("+", "Casillero: nevera de la sala de la luz"),
                                    ("+", "Banco: dos regaderas")],
         de="Llegaron después, con un parche", a=("Y hablando de neveras", -.1),
         marcas=["Llegaron después, con un parche", "el casillero es una nevera", "Y el banco, son dos regaderas"],
         version=("1.00", "1.04"), sello="PARCHE SILENCIOSO"),
    com("Azumi nos corrigió", "UgwroL7-33ZOr1dNlZ94AaABAg", dur=6.6),
    rel("las mejoradas sí se guardan", "nevera", "La nevera", "Pack-a-Punch: sí · armas maravilla: no", dur=3.8, x=.78, y=.52),
    mg_en(C.logro("Expediente parcheado", "Corrección de Azumi aplicada"), "Hasta este expediente", 2.6, "logro azumi", x=.5, y=.82),

    # ---------------- 13 · el Nacht que se quedó callado (C.onda, CITA real del Nacht de Black Ops)
    puesto("En el trece", 13, "El Nacht que se quedó callado", "BLACK OPS → BLACK OPS 3"),
    mg_en(C.radio("ESCUCHA", "Los cuatro, en el Nacht de Black Ops", "NACHT DER UNTOTEN · BLACK OPS"), ("Escúchalos tú mismo", .3),
          4.6, "radio nacht", x=.5, y=.22),
    mg(C.onda("BLACK OPS · 2010", "BLACK OPS 3 · 2017", frase="Los mismos cuatro, el mismo mapa",
              audio_antes=os.path.join(_AQUI, "audio", "_citas", "nacht_bo1.m4a"), desde=(54.0, 0), dura=6.0,
              titulo="EL MISMO NACHT, DOS GRABACIONES", cambio="SILENCIADOS"),
       de="En la versión de Black Ops 3 son", a=("Por fin, un Richtofen", -.1),
       marcas=["En la versión de Black Ops 3 son", "Y no dicen ni una palabra"], nombre="onda nacht", y=.44),
    cam("Por fin, un Richtofen", "richtofen", "Richtofen · sin diálogo", dur=2.8, x=.80, y=.62),

    # ---------------- 12 · PhD Flopper → Widow's Wine
    puesto("Número doce", 12, "La bebida que desapareció", "ZOMBIES CHRONICLES"),
    rel("La PhD Flopper te protegía", "phd", "PhD Flopper", "Ascension · Shangri-La · Moon", dur=3.6, x=.78, y=.52),
    mg(C.espejo("LA MÁQUINA DE BEBIDAS", ("2010", "Black Ops", ["PhD Flopper", "Explosión"], P("phd")),
                ("2017", "Black Ops 3", ["Widow's Wine", "Telarañas"], P("widows")), centro="MISMO HUECO"),
       de="En sus versiones de Black Ops 3", a=("Y Double Tap, de paso", -.1),
       marcas=["En sus versiones de Black Ops 3", "En su lugar está Widow's Wine"], nombre="espejo phd", y=.40),
    pv("Y Double Tap, de paso", "double_tap", "Double Tap → Double Tap II", dur=3.0, tam=320, **_I),
    mg_en(C.logro("Del kamikaze a la araña", "Bebida reemplazada"), "Del soldado kamikaze", 2.6, "logro araña", x=.5, y=.82),

    # ---------------- 11 · la Wii + SOLOALAYA
    puesto("En el once", 11, "El Pack-a-Punch de la Wii", "BLACK OPS · WII"),
    ficha("En la Wii, salía pintada", "Pack-a-Punch en Wii", "Camuflaje *amarillo y azul*.", "INTEL / WII", dur=3.4, x=.27, y=.30),
    rel("una AUG, junto a la trampa", "aug" if os.path.exists(P("aug")) else "kino_mapa", "AUG · Kino der Toten (Wii)",
        "Solo en la Wii", dur=3.8, x=.78, y=.40),
    pv("Y la Thundergun de la Wii", "thundergun", "Thundergun · recarga a medias", dur=3.0, tam=320, **_I),
    com("Soloalaya preguntó si podía", "UgwW_2UQj4_6jT7vWoF4AaABAg", dur=6.4),
    mg_en(C.sello("APROBADO", "PETICIÓN DE SOLOALAYA"), "Petición aprobada", 2.0, "sello aprobado", x=.74, y=.66),

    # ---------------- 10 · Alcatraz sin puente (comparador)
    puesto("Número diez", 10, "Alcatraz, sin puente", "MOB OF THE DEAD → BLOOD OF THE DEAD"),
    cmp("puente_mob", "puente_blood", "BLACK OPS 2 · 2013", "BLACK OPS 4 · 2018", de="termina en el puente Golden Gate",
        a=("Era el gran escape de Alcatraz", -.1), marcas=["termina en el puente Golden Gate", "lo borró entero"],
        titulo="EL FINAL DE ALCATRAZ", cambio="PUENTE BORRADO"),
    ficha("Era el gran escape de Alcatraz", "Mob of the Dead", "Alcatraz, *año nuevo de 1933*.", "INTEL / BLACK OPS 2", dur=3.4,
          x=.27, y=.30),
    rel("Y la Mule Kick del muelle", "mule_kick", "Mule Kick", "Ahora, en la red de la grúa", dur=3.8, x=.50, y=.36),
    mg_en(C.marcador("Mule Kick", 60, "Fondo de la bahía"), "la grúa saca su máquina", 3.0, "marcador mule", x=.55, y=.40),
    mg_en(C.objetivo("Busca tu tercera arma", "En el fondo de la bahía"), "Ahí tienes tu tercera arma", 2.6, "objetivo bahía",
          x=.30, y=.82),

    # ---------------- meta1: José, Sorcia, Honduras + META (577/1000)
    com("José fue el suscriptor", "UgxXzpNGiTNYLYJ3T414AaABAg", dur=4.0, x=.30, y=.26),
    com("Sorcia fue el quinientos", "UgzApge_UNrkYaZpund4AaABAg", dur=4.6, x=.66, y=.66, giro=2),
    com("Y desde Honduras llegó", "UgyFamPZWoRI7thCanF4AaABAg", dur=4.0, x=.34, y=.36),
    mg(C.meta_subs(577, 1000, titulo="META DEL EXPEDIENTE 141"), de="Sorcia, el único tutorial", a=("En el nueve, la fábrica", -.3),
       marcas=["para monetizar el expediente", "Faltan unos cuatrocientos#1", "Paso uno, el botón rojo"], nombre="meta subs", y=.32),

    # ---------------- 9 · Der Riese con nieve (comparador) + parche de Xbox One
    puesto("En el nueve", 9, "La fábrica con nieve", "DER RIESE → THE GIANT", dur=3.0),
    cmp("riese_waw", "giant_bo3", "WORLD AT WAR · 2009", "BLACK OPS 3 · 2015", de="Der Riese, en World at War, no tenía nieve",
        a=("En Xbox One, ni la nieve", -.1), marcas=["Der Riese, en World at War, no tenía nieve", "The Giant, sí"],
        titulo="EL PATIO DE DER RIESE", cambio="AHORA NIEVA"),
    diff("THE GIANT · XBOX ONE", [("-", "Nieve: no"), ("+", "Nieve: sí")], de="En Xbox One, ni la nieve",
         a=("Las bebidas cambian de sitio", -.1), marcas=["En Xbox One, ni la nieve", "hasta un parche de febrero"],
         version=("2015", "2016"), titulo="PARCHE DE FEBRERO 2016", sello="NEVÓ POR PARCHE"),
    ficha("Las bebidas cambian de sitio", "The Giant", "Bebidas *al azar*. Zombis de ojos *rojos*.", "INTEL / THE GIANT", dur=3.6,
          x=.73, y=.30),
    mg_en(C.logro("Invierno actualizado", "Hasta la nieve tuvo parche"), "Hasta el invierno tuvo", 2.6, "logro invierno", x=.5, y=.82),

    # ---------------- 8 · Moon en solitario
    puesto("Número ocho", 8, "El apocalipsis para uno", "MOON · BLACK OPS → BLACK OPS 3"),
    pv("Número ocho", "moon_mapa", "Moon", dur=2.6, **_I2),
    mg_en(C.contador(1, "JUGADOR", "PARA EL GRAN PLAN DE RICHTOFEN", desde=4), "se puede hacer solo", 3.2, "contador moon",
          x=.70, y=.30),
    cam("siempre eres Richtofen", "richtofen", "Richtofen", dur=2.8, x=.18, y=.64),
    rel("la Tierra en llamas", "tierra_destruida", "La Tierra en llamas", "Desde la Luna", dur=3.6, x=.22, y=.44),
    mg(C.espejo("PARA DESTRUIR LA TIERRA", ("2011", "Black Ops", ["Tres amigos"], P("c_bo1")),
                ("2017", "Black Ops 3", ["Solo tú"], P("z_chronicles")), centro="MISMO FINAL"),
       de="En dos mil once, para destruir", a=("En el siete, el Pentágono", -.3),
       marcas=["En dos mil once, para destruir", "En dos mil diecisiete, bastabas"], nombre="espejo moon", y=.40),

    # ---------------- 7 · Classified: ladrón → perros
    puesto("En el siete", 7, "Perros en el Pentágono", "FIVE → CLASSIFIED"),
    rel("la del ladrón del Pentágono", "ladron", "El ladrón del Pentágono", "Five · Black Ops", dur=3.6, x=.78, y=.52),
    pv("En su remake de Black Ops 4", "classified_mapa", "Classified · Black Ops 4", dur=2.8, **_I2),
    rel("Llegan los perros", "perro", "Perros del infierno", "Classified · Black Ops 4", dur=3.4, x=.22, y=.56),
    ficha("Y el edificio creció", "Classified", "*Archivos*, *oficinas* y una *sala de servidores*.", "INTEL / CLASSIFIED",
          dur=3.6, x=.73, y=.30),
    ficha("Y no era el primer parche silencioso", "Five · cuarto del Pack-a-Punch", "Revista del *gorila* → revista del *cohete*.",
          "INTEL / FIVE", dur=4.0, x=.27, y=.30),
    mg_en(C.fallida("DESPEDIDO", "El ladrón del Pentágono"), "Y al ladrón, el despido", 2.4, "fallida ladrón"),

    # ---------------- 6 · Call of the Dead sin Hollywood
    puesto("Número seis", 6, "Call of the Dead, sin Hollywood", "BLACK OPS → CELULAR 2012"),
    pv("Número seis", "cotd_mapa", "Call of the Dead", dur=2.6, **_I2),
    cam("con el zombi de George Romero", "romero", "George A. Romero", dur=3.0, x=.80, y=.62),
    ficha("Se llamó la versión del director", "Versión del director", "Sin *actores*. Sin su *Easter egg*.", "INTEL / MÓVIL 2012",
          dur=3.6, x=.27, y=.30),
    mg_en(C.fallida("EASTER EGG ELIMINADO", "Se fue con los actores"), "también desapareció su Easter egg", 2.4, "fallida egg"),

    # ---------------- 5 · la Wunderwaffe que te robaba el Juggernog
    puesto(("En el cinco", .9), 5, "El arma que te robaba la vida", "DER RIESE · WAW → BLACK OPS"),
    pv("En el Der Riese de World at War", "wunderwaffe", "Wunderwaffe DG-2", dur=3.0, tam=320, **_D),
    rel("un error te quitaba el efecto", "juggernog", "Juggernog", "El icono se queda · la vida extra no", dur=3.8, x=.22, y=.56),
    mg_en(C.fallida("JUGGERNOG PERDIDO", "Error de la Wunderwaffe · World at War"), "La vida extra, no", 2.4, "fallida jug"),
    ficha("la Wunderwaffe mejorada dejó", "Wunderwaffe mejorada", "Circuitos *rojos* → *dorada*.", "INTEL / BLACK OPS", dur=3.4,
          x=.73, y=.30),
    mg_en(C.contador(2500, "PUNTOS", "CONVERTIDOS EN CALCOMANÍA"), "Dos mil quinientos puntos de Juggernog", 3.2, "contador 2500",
          x=.70, y=.30),

    # ---------------- 4 · el Kino del iPhone
    puesto("Número cuatro", 4, "El Kino del iPhone", "BLACK OPS ZOMBIES · IOS 2011"),
    pv("Black Ops Zombies para iPhone", "boz", "Black Ops Zombies · iPhone", dur=3.0, **_I2),
    pv("La Ray Gun llegó dos meses", "ray_gun", "Ray Gun · llegó por actualización", dur=3.0, tam=300, x=.82, y=.70),
    diff("BLACK OPS ZOMBIES · IOS", [("+", "Ray Gun"), ("+", "Puntos con dinero real"), ("=", "Puertas · bebidas · revivir")],
         de="La Ray Gun llegó dos meses", a=("En el iPhone, además", -.1),
         marcas=["La Ray Gun llegó", "puntos que se compraban con dinero real", "para abrir puertas"],
         version=("1.0", "1.1"), titulo="ACTUALIZACIÓN 1.1", sello="PAGA PARA REVIVIR"),
    ficha("En el iPhone, además, no había", "Kino del iPhone", "Bebidas *sin límite*. Thundergun que hace *ceniza*.",
          "INTEL / IPHONE 2011", dur=3.6, x=.27, y=.30),
    mg_en(C.logro("Ronda cien a crédito", "Pagada en el banco de verdad"), "En el de verdad", 2.6, "logro banco", x=.5, y=.82),

    # ---------------- 3 · el meteorito (línea de tiempo del color)
    puesto("En el tres", 3, "El meteorito del principio", "SHI NO NUMA · ZOMBIES CHRONICLES"),
    rel("hay un meteorito gigante de Elemento", "elemento115", "Elemento 115", "Shi No Numa", dur=3.6, x=.78, y=.52),
    mg(C.linea("EL COLOR DEL METEORITO", [("2009", "World at War", "Rojo"), ("2010", "Black Ops", "Rojo"),
                                         ("2013", "Origins", "Fragmento azul"), ("2017", "Black Ops 3", "Azul")]),
       de="Tanto en World at War como", a=("Cuando la historia no cuadra", -.1),
       marcas=["Tanto en World at War como", "la piedra es roja", "la intro de Origins", "En la versión de Black Ops 3 es azul"],
       nombre="linea meteorito", y=.30),
    pv("la intro de Origins", "origins_mapa", "Origins · Black Ops 2", dur=3.0, tam=300, x=.80, y=.72),
    caso("Cuando la historia no cuadra", "verdad", "Piedra repintada", "Para encajar con Origins", x=.72, y=.26),

    # ---------------- 2 · los Zombies del DS
    puesto("Número dos", 2, "Los Zombies del DS", "BLACK OPS · NINTENDO DS"),
    pv("Black Ops también salió en Nintendo DS", "ds", "Black Ops · Nintendo DS", dur=3.0, **_I2),
    mg_en(C.contador(4, "MAPAS", "QUE NO EXISTEN EN NINGÚN OTRO"), "con cuatro mapas que no existen", 3.4, "contador ds", x=.70, y=.30),
    ficha("Sin bebidas, sin Pack-a-Punch", "Zombies del DS", "Sin *bebidas*. Sin *Pack-a-Punch*. *Un golpe*.", "INTEL / NINTENDO DS",
          dur=4.0, x=.27, y=.30),
    mg_en(C.fallida("UN GOLPE", "Desde la ronda uno"), "te matan de un golpe", 2.2, "fallida ds"),

    # ---------------- 1 · el nombre del modo (parche: NAZI ZOMBIES → CALL OF DUTY ZOMBIES)
    puesto("Y el número uno", 1, "El nombre del modo", "NACHT · WAW → BLACK OPS 3"),
    diff("NACHT DER UNTOTEN · INTRO", [("-", "NAZI ZOMBIES"), ("+", "CALL OF DUTY ZOMBIES"), ("-", "Banderas y símbolos"),
                                      ("=", "Ficha de misión de Verrückt"), ("=", "La radio que la lee")],
         de="terminaba con el título del modo", a=("Los zombis son los mismos", -.1),
         marcas=["terminaba con el título del modo", "la misma intro dice", "se borraron la palabra", "la ficha de misión",
                 "y la radio que la lee"], y=.60, version=("2008", "2017"), titulo="ZOMBIES CHRONICLES", sello="RENOMBRADO"),
    ficha("el Kino del iPhone ya había cambiado", "Kino del iPhone · 2011", "Símbolos → *águilas*.", "INTEL / IPHONE", dur=3.4,
          x=.27, y=.20),
    pv("En la versión de Black Ops 3, de dos mil diecisiete", "zc", "Zombies Chronicles", dur=3.0, tam=300, x=.84, y=.80),
    caso("Los zombis son los mismos", "verdad", "Mismo zombi, otro apellido", "Desde 2017", x=.72, y=.26),

    # ---------------- cierre: promo al final + suscripción ANTES de «Expediente cerrado» (§R77)
    pv("los veinte efectos Mandela", "promo_mandela_z", "20 efectos MANDELA de los Zombies", dur=3.6, tam=560, x=.72, y=.50),
    mg_en(C.contador(420, "SUSCRIPTORES", "PARA LOS 1000"), "faltan unos cuatrocientos veinte#2", 2.6, "contador 420", x=.30, y=.30),
    mg_en(C.sello("CERRADO", "EXPEDIENTE 141"), "Expediente cerrado", 1.8, "sello cierre", x=.33, y=.42),
    mg_en(C.logro("Retírate, soldado", "Expediente 141"), "Retírate, soldado", 2.4, "logro retirate", x=.5, y=.30),
]

PISTAS = [
    dict(sfx="cod_sello", en="Nadie te avisó", vol=.28),
    dict(sfx="cod_puesto", en="Número veinte", vol=.24),
    dict(sfx="cod_puesto", en="Número dieciocho", vol=.22),
    dict(sfx="cod_puesto", en="Número dieciséis", vol=.22),
    dict(sfx="cod_fallida", en="En Black Ops se lo quitaron", vol=.20),
    dict(sfx="cod_puesto", en="Número catorce", vol=.22),
    dict(sfx="cod_logro", en="Hasta este expediente", vol=.22),
    dict(sfx="cod_radio", en="Escúchalos tú mismo", vol=.20),
    dict(sfx="cod_puesto", en="Número doce", vol=.22),
    dict(sfx="cod_sello", en="Petición aprobada", vol=.22),
    dict(sfx="cod_puesto", en="Número diez", vol=.22),
    dict(sfx="cod_logro", en="Paso uno, el botón rojo", vol=.22),
    dict(sfx="cod_puesto", en="Número ocho", vol=.22),
    dict(sfx="cod_fallida", en="Y al ladrón, el despido", vol=.20),
    dict(sfx="cod_puesto", en="Número seis", vol=.22),
    dict(sfx="cod_fallida", en="La vida extra, no", vol=.20),
    dict(sfx="cod_puesto", en="Número cuatro", vol=.22),
    dict(sfx="cod_puesto", en="Número dos", vol=.24),
    dict(sfx="cod_puesto", en="Y el número uno", vol=.26),
    dict(sfx="cod_sello", en="Expediente cerrado", vol=.28),
]


# ---- TOMAS ATLAS 3D (atlas/tomas/_lista.json, sesión Gavilán, 18-dic): T1 Nacht → Die Maschine (12,50-20,30) · T2 Der Riese con
# nieve y la caja (20,30-26,20). Capa de video ABAJO de todos los FX; cada mp4 dura exacto su ventana (HUD quemado); fundido .4 s
# salvo donde toca la otra toma. Atlas = 13,7 s ≈ 1,5 % (§R64: Expediente 141 ≤ 10 % y solo al inicio).
import json as _json
_LA = os.path.join(_AQUI, "atlas", "tomas", "_lista.json")
_TL = sorted(((k, v[0], v[1]) for k, v in _json.load(open(_LA, encoding="utf-8")).items()), key=lambda x: x[1]) if os.path.exists(_LA) else []
TOMAS = []
for _i, (_id, _de, _a) in enumerate(_TL):
    _en = 0.0 if _i and _TL[_i - 1][2] > _de - .05 else .4
    _sa = 0.0 if _i + 1 < len(_TL) and _TL[_i + 1][1] < _a + .05 else .4
    TOMAS.append(dict(tipo="video", ruta=os.path.join(_AQUI, "atlas", "render", _id + ".mp4"), de=_de, a=_a, desde=0.0, entra=_en,
                      sale=_sa, nombre="toma 3D " + _id))
FX = TOMAS + FX
