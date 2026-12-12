# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Los 20 MITOS de los Zombies de Call of Duty» (SECUENCIA YT, Expediente 141, 12-dic-2026).
Plantilla: videos/cod_bo3_cortado/efectos.py (kit nucleo/mg_cod.py + peg_estilos/peg_anim/presenta, tema «cod»).
MG NUEVOS de este guion (R48, en mg_cod.py): `C.rumor` (cómo creció el bulo, GANCHO), `C.poligrafo` (el mito pasa el detector:
p19 y p02), `C.pruebas` (casillas de intentos: p06, osito en los 3 primeros usos) y `C.meta_subs` (barra 421/1000 + botón:
meta1 y cierre). Del kit con cambios: rachas (vida por ronda, p01), espejo (Double Tap / 2.0), balanza (Olympia), linea (ruta del bus,
perro de la Luna), caso (veredicto VERDAD/FALSO al cerrar cada puesto).
Sin citas de audio (la de Kennedy no la confirmó Whisper). Los clips se recortan con guion.SECUENCIA["recorte_por"].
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


_D, _I = dict(x=.80, y=.62), dict(x=.18, y=.64)
_I2, _D2 = dict(x=.18, y=.64, tam=280), dict(x=.80, y=.62, tam=280)
CAMARA = {}

FX = [
    # ---------------- gancho: el bulo de la salida de Kino crece (C.rumor, la mejor animación)
    mg(C.rumor([("YOUTUBE · 2011", "Salida secreta en la ronda 50"), ("EL PATIO", "Si llegas a la 50, escapas"),
                ("LOS FOROS", "Hay que meterse en el fuego")], titulo="ASÍ CRECIÓ EL RUMOR", remate="¿MITO?"),
       de="En dos mil once", a=("Un teléfono rojo", -.15),
       marcas=["más de cinco millones", "cómo escapar de Kino", ("cómo escapar de Kino", 1.4), "Hoy vas a ver"],
       nombre="rumor gancho", y=.46),
    pv("Un teléfono rojo", "ascension", "Ascension · base soviética", dur=2.6, tam=300, **_I),
    pv("Un perro astronauta", "moon_mapa", "Moon · la Luna", dur=2.6, tam=300, **_D),
    mg_en(C.contador(163, "", "LA RONDA"), "Y una ronda en la que", 3.0, "contador gancho 163", x=.30, y=.80),

    # ---------------- intro_b
    mg_en(C.sello("CLASIFICADO", "EXPEDIENTE 141"), "Expediente ciento", 2.2, "sello", x=.33, y=.42),
    mg_en(C.contador(20, "MITOS", "DE LOS ZOMBIES QUE TODOS NOS CREÍMOS"), "Veinte mitos", 2.8, "contador veinte", x=.70, y=.30),
    ficha("en el patio, en los foros", "Origen", "El *patio*, los *foros* y *YouTube*.", "INTEL / EXPEDIENTE 141", dur=3.0, x=.27),
    mg_en(C.objetivo("Unos eran mentira", "Otros, verdad"), "Unos eran mentira", 3.4, "objetivo mentira", x=.30, y=.82),
    pv("Empezamos en Buried", "buried", "Buried · Black Ops 2", dur=2.6, tam=320, **_D),

    # ---------------- 20 · Time Bomb (VERDAD)
    puesto("Número veinte", 20, "La bomba que abría Buried", "BLACK OPS 2 · BURIED"),
    mg_en(C.contador(7450, "PUNTOS", "SACADOS DEL BANCO"), "saca todo del banco", 2.8, "contador banco", x=.70, y=.30),
    rel("La Time Bomb te regresa", "time_bomb", "Time Bomb", "Buried · Black Ops 2", dur=3.8, x=.22, y=.54),
    ficha("tus armas, tus perks", "Regresa", "Tus *armas*, tus *perks* y tus *puntos*.", "INTEL / TIME BOMB", dur=3.4, x=.73),
    ficha("Lo que no regresa", "Se queda", "Las *puertas* y las *barreras*, abiertas.", "INTEL / TIME BOMB", dur=3.2, x=.73),
    caso("Era verdad: el pueblo", "verdad", "Buried gratis", "Time Bomb + banco"),
    mg_en(C.logro("Pueblo gratis", "El primer mito salió cierto"), "Primer mito, y ya", 2.6, "logro pueblo", x=.5, y=.82),

    # ---------------- 19 · el cerdo (C.poligrafo)
    puesto("En el diecinueve", 19, "El cerdo del Pentágono", "BLACK OPS 1 · FIVE"),
    pv("En la sala inicial de Five", "five_mapa", "Five · el Pentágono", dur=3.0, tam=320, **_I),
    mg(C.poligrafo("Matar al cerdo enfurece el mapa", "FALSO"), de="Se puede matar", a=("El cerdo solo es parte", -.1),
       marcas=["Se puede matar", "Y no cambia nada", "los mismos zombis con bata"], nombre="poligrafo cerdo", y=.40),
    mg_en(C.objetivo("Enfurecido: solo el cerdo", "Sala de pruebas · Five"), "Lo único que se enfurece", 2.8, "objetivo cerdo",
          x=.30, y=.82),

    # ---------------- gracias1: Miu
    com("Miu escribió", "UgwLqagBS101d_AkVFZ4AaABAg", dur=8.0),
    mg_en(C.logro("Fe recompensada", "Salir en un video"), "Te elegimos por la fe", 2.6, "logro miu", x=.5, y=.82),

    # ---------------- 18 · mono en la ventana
    puesto("Número dieciocho", 18, "El mono en la ventana", "WORLD AT WAR · SHI NO NUMA"),
    pv("Si tirabas una Monkey Bomb", "monkey", "Monkey Bomb", dur=3.0, tam=300, **_I),
    pv("te regalaba un Max Ammo", "max_ammo", "Max Ammo", dur=2.6, **_D2),
    ficha("Salen de un ciclo", "Ciclo de potenciadores", "Cada uno entra en una *lista*: hasta que salen todos, *no vuelve a empezar*.",
          "INTEL / POTENCIADORES", dur=5.0, x=.73),
    pv("Lanzas el mono en la ventana", "shi_no_numa_mapa", "Shi No Numa", dur=2.6, **_I2),
    mg_en(C.fallida("SIN MAX AMMO", "El mono no cuenta"), "y ningún Max Ammo", 2.2, "fallida mono"),

    # ---------------- 17 · la nevera = Weapon Locker
    puesto("En el diecisiete", 17, "La nevera de la granja", "BLACK OPS 2 · TRANZIT"),
    pv("En la casa de la granja", "farm", "La granja · TranZit", dur=3.0, tam=300, **_I),
    pv("sale mejorada, como en el", "pap", "¿Pack-a-Punch?", dur=2.6, **_D2),
    rel("guarda tu arma para la siguiente", "weapon_locker", "Weapon Locker", "Guarda un arma", dur=4.2, x=.77, y=.52),
    pv("de TranZit a Die Rise", "die_rise", "Die Rise", dur=2.2, **_I2),
    pv("o a Buried", "buried", "Buried", dur=2.2, x=.18, y=.30, tam=260),
    caso("La nevera que iba a mejorar", "falso", "No mejora armas", "Las guarda… menos las mejoradas"),

    # ---------------- 16 · ruta B (C.linea con la ruta real)
    puesto("Número dieciséis", 16, "La ruta B del autobús", "BLACK OPS 2 · TRANZIT"),
    pv("el cartel de rutas", "bus_depot", "Estación · TranZit", dur=3.0, tam=300, **_I),
    mg(C.linea("EL ÚNICO CIRCUITO", [("1", "Estación", ""), ("2", "Restaurante", ""), ("3", "Granja", ""), ("4", "Central eléctrica", ""),
                                     ("5", "Pueblo", "y vuelta a empezar")]),
       de="No hay segunda", a=("La ruta B era decorado", -.1),
       marcas=["El autobús repite", "el restaurante, la granja", "la granja, la central", "la central eléctrica y", "y el pueblo"],
       nombre="linea ruta bus", y=.30),
    rel("Como el conductor", "bus_driver", "El conductor", "Robot · TranZit", dur=3.6, x=.77, y=.54),
    caso("La ruta B era decorado", "falso", "No hay ruta B", x=.30, y=.30),

    # ---------------- 15 · la risa de Buried (comentario = el mito)
    puesto("En el quince", 15, "La risa de Buried", "BLACK OPS 2 · BURIED"),
    com("Eldelosbonais escribe", "UgzX51l9ggiZRl93V054AaABAg", dur=8.0),
    ficha("Buscamos las grabaciones", "Tema de Buried · 2013", "Las grabaciones originales: *sin risa*.", "INTEL / BURIED", dur=3.8, x=.73),
    pv("La risa estaba en los primeros", "tranzit", "TranZit · con risa", dur=3.0, tam=300, **_I),
    pv("desde Die Rise los game", "die_rise", "Die Rise · sin risa", dur=2.8, **_D2),
    ficha("Las versiones de Buried con risas", "Ediciones de fans", "Las versiones con risa son *de años después*.",
          "INTEL / BURIED", dur=3.6, x=.27, y=.30),
    caso("No te la quitaron", "falso", "No hubo parche", "Tu memoria la trajo de TranZit"),

    # ---------------- 14 · Double Tap (C.espejo)
    puesto("Número catorce", 14, "Double Tap, ¿doble daño?", "WORLD AT WAR · BLACK OPS 1"),
    pv("Doble tiro, doble daño", "double_tap", "Double Tap Root Beer", dur=3.0, tam=300, **_I),
    mg_en(C.contador(33, "%", "MÁS CADENCIA · MISMO DAÑO"), "un treinta y tres por ciento", 3.0, "contador 33", x=.70, y=.30),
    mg(C.espejo("DOUBLE TAP", ("2008", "Double Tap", ["+33 % de cadencia", "Mismo daño"], P("double_tap")),
                ("2012", "Double Tap 2.0", ["+33 % de cadencia", "Balas ×2"], P("double_tap")), centro="BLACK OPS 2"),
       de="El que de verdad duplica", a=("Doce años después", -.1),
       marcas=["El que de verdad duplica", ("El que de verdad duplica", 1.2), "que llegó con Black Ops 2"], nombre="espejo double tap"),
    pv("Y en Black Ops 6", "c_bo6", "Black Ops 6", dur=2.6, **_D2),
    caso("Doce años después", "falso", "Doble daño", "Solo en la 2.0"),

    # ---------------- 13 · Deadshot
    puesto("En el trece", 13, "Deadshot Daiquiri", "BLACK OPS 1 · BLACK OPS 3"),
    rel("Deadshot Daiquiri. Todo", "deadshot", "Deadshot Daiquiri", "Perk", dur=3.8, x=.22, y=.54),
    ficha("No sube el daño", "Lo que hace", "*−35 %* de dispersión, *sin balanceo* y auto-apuntado *a la cabeza*.",
          "INTEL / DEADSHOT", dur=5.2, x=.73),
    mg_en(C.contador(1000, "PUNTOS", "DEADSHOT · PC · BLACK OPS 1", desde=1500), "costaba mil puntos", 3.2, "contador deadshot",
          x=.70, y=.30),
    mg_en(C.logro("Descuento por inútil", "Deadshot en PC"), "El propio juego te hacía", 2.6, "logro descuento", x=.5, y=.82),

    # ---------------- 12 · guardar el Max Ammo
    puesto("Número doce", 12, "Guardar el Max Ammo", "TODOS LOS MAPAS"),
    pv("Si lo dejabas desaparecer", "pu_max_ammo", "Max Ammo", dur=3.0, tam=300, **_I),
    ficha("Los potenciadores cuentan", "Regla", "Cuentan al *aparecer*, no al *recogerlos*.", "INTEL / POTENCIADORES", dur=3.6, x=.73),
    mg_en(C.contador(30, "SEGUNDOS", "Y DESAPARECE"), "Parpadean a los veinte", 3.0, "contador 30 s", x=.30, y=.80),
    pv("Hubo veteranos que se lo", "c_bo3", "Black Ops 3", dur=2.6, **_D2),
    mg_en(C.fallida("NO SE GUARDA", "Se va, como tu racha"), "El Max Ammo no se guarda", 2.4, "fallida max ammo"),

    # ---------------- 11 · escalera de Kino
    puesto("En el once", 11, "La escalera de Kino", "BLACK OPS 1 · KINO DER TOTEN"),
    pv("Junto al escenario del teatro", "kino", "Kino der Toten", dur=2.8, tam=300, **_I),
    pv("esperaba una Wunderwaffe secreta", "wunderwaffe", "¿Wunderwaffe DG-2?", dur=3.0, tam=320, **_D),
    mg_en(C.objetivo("Pasarela: vacía", "Ni Wunderwaffe, ni nada"), "La pasarela está vacía", 3.0, "objetivo pasarela", x=.30, y=.82),
    caso("La escalera no lleva", "falso", "No lleva a nada", x=.70, y=.30),

    # ---------------- meta1: la meta de suscriptores (C.meta_subs)
    com("Viride escribió", "UgxC7ynujTdS9gfNTN94AaABAg", dur=5.6),
    mg(C.meta_subs(421, 1000), de="Hoy el expediente tiene", a=("Número diez", -.2),
       marcas=["Hoy el expediente tiene", "el botón de suscribirte"], nombre="meta subs mitad", y=.72),

    # ---------------- 10 · PhD en Die Rise
    puesto("Número diez", 10, "PhD Flopper en Die Rise", "BLACK OPS 2 · DIE RISE"),
    pv("Desde el ascensor del inicio", "die_rise", "Die Rise", dur=2.8, tam=300, **_I),
    rel("se ve una máquina de PhD", "phd", "PhD Flopper", "Al fondo del pasillo", dur=4.0, x=.77, y=.52),
    mg_en(C.fallida("NO SE COMPRA", "PhD Flopper · Die Rise"), "se ve, pero no se compra", 2.4, "fallida phd"),
    mg_en(C.objetivo("Tan cerca", "Ahí desde 2013"), "Lleva ahí desde", 3.0, "objetivo phd", x=.30, y=.82),

    # ---------------- 9 · FEAR TEDDY
    puesto("En el nueve", 9, "FEAR TEDDY", "BLACK OPS 1 · BLACK OPS 2"),
    ficha("Las iniciales de los cuatro", "FEAR", "*F*irst Strike · *E*scalation · *A*nnihilation · *R*ezurrection",
          "INTEL / BLACK OPS 1", dur=5.0, x=.50, y=.28, ancho=900),
    aba([("tranzit", "T"), ("die_rise", "E"), ("mob", "D"), ("buried", "D")], de="TranZit, Die Rise", a=("Faltaba una Y", .4),
        marcas=["TranZit, Die Rise", "Die Rise, Mob", "Mob of the Dead y", "y Buried"], nombre="TEDD", x=.30, y=.62),
    pv("El último mapa fue Origins", "origins", "Origins · termina en S", dur=3.2, tam=320, **_D),
    mg_en(C.descifra("FEAR TEDDY", "FEAR TEDDS", "ÚLTIMO MAPA: ORIGINS", "Témele al osito… con errata"), "Fear Tedds", 3.4,
          "descifra tedds", x=.34, y=.40),

    # ---------------- 8 · armas fantasma de Der Riese
    puesto("Número ocho", 8, "Las armas fantasma", "WORLD AT WAR · DER RIESE"),
    pv("la lista de armas de Der Riese", "der_riese", "Der Riese", dur=2.8, tam=300, **_I),
    pv("el Type 99 y una", "type99", "Type 99", dur=3.0, tam=320, **_D),
    mg_en(C.logro("Elevate Your Senses!", "Lo único que da la trampa"), "Lo único que da, es un logro", 3.0, "logro der riese",
          x=.5, y=.82),
    ficha("En los archivos quedó", "Archivo del juego", "Nombre mejorado: *The Eviscerator*. Solo forzándolo por *consola*.",
          "INTEL / ARCHIVOS", dur=5.0, x=.73),
    pv("solo aparece si fuerzas", "arisaka", "Arisaka · Eviscerator", dur=2.8, **_I2),
    caso("Miles de tardes", "falso", "Nunca estuvo", "Type 99 · Der Riese", x=.70, y=.30),

    # ---------------- gracias2: Ricardo + IJN
    com("Ricardo dice que nunca", "UgxRsqcJ7dp26P9gcjZ4AaABAg", dur=6.4),
    com("Y IJN lo encontró", "UgwPKmxteLyEsd-8jt54AaABAg", dur=6.2, x=.62, y=.34, giro=2),
    mg_en(C.contador(580, "", "SUSCRIPTORES QUE FALTAN"), "y en las de quinientos ochenta", 2.8, "contador 580", x=.70, y=.74),

    # ---------------- 7 · Olympia → Ray Gun (VERDAD, C.balanza)
    puesto("En el siete", 7, "La Olympia que da Ray Gun", "BLACK OPS 2"),
    pv("compras la Olympia de la pared", "olympia", "Olympia", dur=3.0, tam=320, **_I),
    pv("y te sale una Ray Gun", "raygun", "Ray Gun", dur=2.6, **_D2),
    mg(C.balanza("REQUISITOS SECRETOS", [("5 bajas seguidas", True, ""), ("Tiros a la cabeza", False, ""), ("Cuchillo", False, ""),
                                         ("Reparar barreras", False, "")]),
       de="Matas cinco zombis", a=("Y si nunca has pasado", -.1),
       marcas=["Matas cinco zombis", "sin tiros a la cabeza", "sin cuchillo", "y sin reparar barreras"], nombre="balanza olympia",
       x=.70, y=.46),
    mg_en(C.objetivo("Ronda 10: se pierde", "Nunca haber pasado de la 10"), "Al llegar a la diez", 2.8, "objetivo ronda 10",
          x=.30, y=.82),
    caso("Los primos tenían razón", "verdad", "Olympia = Ray Gun", "Por el mismo precio"),

    # ---------------- 6 · rituales de la caja (C.pruebas)
    puesto("Número seis", 6, "Los rituales de la caja", "WORLD AT WAR · BLACK OPS 1"),
    pv("Dispararle al signo", "mystery_box", "Caja Misteriosa", dur=3.0, tam=300, **_I),
    mg(C.pruebas("OSITO EN LOS 3 PRIMEROS USOS", intentos=3, exitos=0, prueba="USOS DE LA CAJA EN UN SITIO",
                 nota="Nunca sale", w=760, cols=3),
       de="el osito nunca sale", a=("Del cuarto al séptimo", -.1),
       marcas=["el osito nunca sale", ("el osito nunca sale", 1.6)], nombre="pruebas osito", x=.70, y=.40),
    ficha("Del cuarto al séptimo", "Probabilidad de osito", "Usos 4-7: *15 %* · luego *30 %* · luego *50 %*.",
          "INTEL / CAJA MISTERIOSA", dur=4.6, x=.73),
    pv("Y en Shi No Numa, la Ray", "shi_no_numa_mapa", "Shi No Numa", dur=2.8, **_I2),
    caso("Todo ese ritual", "falso", "Los rituales no sirven", "La caja solo cuenta hasta 3"),

    # ---------------- gracias3: David + Lis
    com("David se alegra", "UgwCt0-22gLbo6g4yXB4AaABAg", dur=5.4),
    com("Y Lis es nueva", "UgxZAqHu3OMdur3loEh4AaABAg", dur=5.4, x=.62, y=.34, giro=2),
    pv("Con Deadshot, ya sabes", "deadshot", "Deadshot", dur=2.4, **_D2),

    # ---------------- 5 · perro de la Luna (C.linea)
    puesto("En el cinco", 5, "El perro de la Luna", "BLACK OPS 1 → BLACK OPS 3"),
    pv("En Moon se decía", "moon_mapa", "Moon", dur=2.8, tam=300, **_I),
    mg(C.linea("EL PERRO DE LA LUNA", [("2011", "Black Ops 1", "Nadie lo vio"), ("2017", "Black Ops 3", "Aparece")]),
       de="En Black Ops 1 nadie", a=("El bulo se volvió", -.1), marcas=["En Black Ops 1 nadie", "Pero en la versión de Moon"],
       nombre="linea perro", y=.28),
    pv("matas a un perro infernal", "hellhound", "Perro infernal", dur=2.6, **_D2),
    pv("disparas a todos los ositos", "teddy", "Ositos de la caja", dur=2.6, **_I2),
    caso("El bulo se volvió pascua", "verdad", "El perro del espacio", "Moon · Black Ops 3"),

    # ---------------- 4 · Marlton en el búnker
    puesto("Número cuatro", 4, "El búnker de Nuketown", "BLACK OPS 2 → BLACK OPS 4"),
    pv("En Nuketown Zombies hay", "nuketown_z", "Nuketown Zombies", dur=3.0, tam=320, **_I),
    rel("La comunidad dijo que era", "marlton", "Marlton Johnson", "TranZit", dur=4.0, x=.77, y=.52),
    caso("La voz era de Marlton", "verdad", "Era Marlton", x=.30, y=.30),
    pv("en Alpha Omega, de Black", "alpha_omega", "Alpha Omega · Black Ops 4", dur=3.0, **_D2),
    mg_en(C.contador(6, "AÑOS", "ENCERRADO"), "Seis años encerrado", 2.6, "contador 6 años", x=.70, y=.30),

    # ---------------- 3 · teléfonos de Ascension
    puesto("En el tres", 3, "Los teléfonos de Ascension", "BLACK OPS 1 → BLACK OPS 3"),
    pv("un teléfono rojo en la base", "ascension", "Ascension", dur=2.8, tam=300, **_I),
    mg_en(C.contador(3, "TELÉFONOS", "ROJOS · ASCENSION"), "Hay tres teléfonos rojos", 2.8, "contador telefonos", x=.70, y=.30),
    aba([("jfk", "Kennedy"), ("nixon", "Nixon"), ("castro", "Castro"), ("mcnamara", "McNamara")],
        de="oyes a los personajes de Five", a=("Y en la versión de Black", -.1),
        marcas=["oyes a los personajes", "desde el Pentágono", "en plena partida"], nombre="five telefono", x=.30, y=.62),
    pv("se oye a los Ultimis", "cotd", "Call of the Dead", dur=2.8, **_D2),
    caso("La línea roja de la Guerra", "verdad", "Teléfonos de Ascension", x=.30, y=.30),

    # ---------------- 2 · salida de Kino (C.poligrafo + Exfil)
    puesto("Número dos", 2, "La salida secreta de Kino", "BLACK OPS 1 → COLD WAR"),
    mg_en(C.contador(5135747, "VISTAS", "«SALIDA SECRETA» · 2011"), "Hoy tiene más de cinco", 3.0, "contador vistas", x=.70, y=.30),
    mg(C.poligrafo("Kino tiene salida en la ronda 50", "FALSO", titulo="RONDA 50 · KINO DER TOTEN"),
       de="Llega a la ronda cincuenta", a=("Ningún mapa de aquella", -.1),
       marcas=["Llega a la ronda cincuenta", "y aparece la salida", "Sobreviviste cincuenta rondas"], nombre="poligrafo kino", y=.40),
    pv("en Black Ops Cold War existe", "c_cw", "Black Ops Cold War", dur=2.6, **_I2),
    pv("en Die Maschine, desde", "die_maschine_mapa", "Die Maschine · Exfil", dur=3.0, tam=320, **_D),
    caso("Cinco millones esperando", "a_medias", "Hoy existe", "Exfil · Cold War"),

    # ---------------- 1 · ronda 163 (C.rachas = vida por ronda + el desborde)
    puesto("Y el número uno", 1, "La ronda 163", "WORLD AT WAR · BLACK OPS 1"),
    mg(C.rachas("VIDA DE UN ZOMBI", [(10, "1 045"), (83, "más de 1 millón"), (162, "más de 2 000 millones")],
                fantasma=(163, "vida negativa"), nota="SE DESBORDA"),
       de="La vida de los zombis", a=("los saca con la vida", -.1),
       marcas=["desde la décima", "En la ronda ochenta y tres", "En la ciento sesenta y dos", "En la ciento sesenta y tres"],
       nombre="rachas vida", x=.72, y=.46),
    mg_en(C.contador(2147483647, "", "TOPE DEL CONTADOR"), "dos mil ciento cuarenta y siete", 3.4, "contador tope", x=.30, y=.80),
    ficha("los saca con la vida", "Error de código", "Vida *negativa* → vuelven con la de la *ronda 1*.", "INTEL / RONDA 163",
          dur=4.0, x=.27, y=.30),

    # ---------------- 1b
    pv("Black Ops 2 y 3 lo taparon", "c_bo2", "Black Ops 2", dur=2.6, **_I2),
    pv("Y Black Ops 4 lo devolvió", "c_bo4", "Black Ops 4 · Hardcore", dur=3.0, tam=300, **_D),
    pv("la bomba nuclear ya no", "pu_nuke", "Nuke", dur=2.6, **_I2),
    caso("El mito más loco", "verdad", "Ronda 163", "El juego se rinde antes que tú"),

    # ---------------- cierre: meta + promo interna al final
    mg_en(C.sello("CERRADO", "EXPEDIENTE 141"), "Expediente cerrado", 1.8, "sello cerrado", x=.33, y=.42),
    mg(C.meta_subs(421, 1000, titulo="META DEL EXPEDIENTE 141"), de="Viride fue el", a=("Y si quieres más recuerdos", -.2),
       marcas=["Para llegar a los mil", "Si te suscribes"], nombre="meta subs cierre", y=.30),
    ficha("todos se leen", "Expediente 142", "Deja tu *número*: los mejores salen en el *siguiente*.", "INTEL / EXPEDIENTE 141",
          dur=3.6, x=.73, y=.70),
    pv("los veinte efectos Mandela", "promo_mandela_z", "20 efectos MANDELA de los Zombies", dur=3.6, tam=360, **_D),
    mg_en(C.logro("Retírate, soldado", "Expediente 141"), "Retírate, soldado", 2.6, "logro retirate", x=.5, y=.30),
]

PISTAS = [
    dict(sfx="cod_sello", en="Expediente ciento", vol=.30),
    dict(sfx="cod_puesto", en="Número veinte", vol=.24),
    dict(sfx="cod_logro", en="Primer mito, y ya", vol=.20),
    dict(sfx="cod_puesto", en="Número dieciocho", vol=.22),
    dict(sfx="cod_fallida", en="y ningún Max Ammo", vol=.22),
    dict(sfx="cod_puesto", en="Número dieciséis", vol=.22),
    dict(sfx="cod_puesto", en="Número catorce", vol=.22),
    dict(sfx="cod_puesto", en="Número doce", vol=.22),
    dict(sfx="cod_fallida", en="El Max Ammo no se guarda", vol=.20),
    dict(sfx="cod_logro", en="el botón de suscribirte", vol=.22),
    dict(sfx="cod_puesto", en="Número diez", vol=.22),
    dict(sfx="cod_fallida", en="se ve, pero no se compra", vol=.20),
    dict(sfx="cod_puesto", en="Número ocho", vol=.22),
    dict(sfx="cod_logro", en="Lo único que da, es un logro", vol=.20),
    dict(sfx="cod_puesto", en="Número seis", vol=.22),
    dict(sfx="cod_puesto", en="Número cuatro", vol=.22),
    dict(sfx="cod_radio", en="Hay tres teléfonos rojos", vol=.20),
    dict(sfx="cod_puesto", en="Número dos", vol=.24),
    dict(sfx="cod_puesto", en="Y el número uno", vol=.26),
    dict(sfx="cod_sello", en="Expediente cerrado", vol=.28),
    dict(sfx="cod_logro", en="Si te suscribes", vol=.22),
    # ---- SONIDOS NOMBRADOS (§R17): se oyen bajo la voz
    dict(sfx="s_telefono", en=("Un teléfono rojo que suena", .4), vol=.45),
    dict(sfx="s_telefono", en=("teléfonos rojos que suenan", .3), vol=.45),
    dict(sfx="s_escotilla", en=("Si la acuchillas", .2), vol=.55),
]
