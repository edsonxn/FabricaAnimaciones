# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Los 20 EASTER EGGS más difíciles de los Zombies de CoD» (SECUENCIA YT, Expediente 141, 22-dic-2026).
Plantilla: videos/cod_cambios_zombies/efectos.py (kit nucleo/mg_cod.py + mg_expediente.py + peg_estilos/peg_anim, tema «cod»).
MG NUEVOS de este guion (§R48, mg_cod.py sección 22-dic): `C.dias` (gancho Classified 24, p03 SoE 6, p02 Revelations 9, p01 24 con
récord 9), `C.escuadra` (p12 Shangri-La, p07 Ascension, p03 SoE, p02 «dos jugadores»), `C.rondas` (gancho: cuelgue en 60; p01
completa hasta 150) y `C.anulado` (gancho y p06 Ashes of the Damned). Del Ajolote (21-dic): `X.anuncio` (lista de 20 con la última
prueba = Der Riese) y `X.cierre` (SIN RESOLVER). Del kit con cambios: puesto, caso RESUELTO con días, contador, objetivo, radio
(Morse de Shaolin), linea (final de BO2), meta_subs (908/1000), fallida, logro, sello.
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


import mg_expediente as X


def dias(n, juego, de, a, marcas, nombre, y=.46, **kw):
    """C.dias (MG nuevo 22-dic): casillas-día tachadas hasta el día en que cayó."""
    return mg(C.dias(n, juego, **kw), de=de, a=a, marcas=marcas, nombre="dias " + nombre, y=y)


def escuadra(nota, de, a, marcas, nombre, obligatorios=4, solo=True, y=.42):
    """C.escuadra (MG nuevo 22-dic): cuatro jugadores obligatorios, «SOLO: NO»."""
    return mg(C.escuadra(obligatorios, nota=nota, solo=solo), de=de, a=a, marcas=marcas, nombre="escuadra " + nombre, y=y)


FX = [
    # ---------------- GANCHO: 24 días + la ronda que cuelga el juego (C.dias y C.rondas = lo mejor del video, §R61)
    dias(24, "CLASSIFIED · BLACK OPS 4", de=("Veinticuatro días. Eso tardó", -.2), a=("Había que llegar", -.1),
         marcas=["Veinticuatro días. Eso tardó", "no había ningún acertijo"], nombre="gancho classified", sello="SIN ACERTIJO"),
    mg(C.rondas(150, 60), de=("Había que llegar", -.1), a=("Y no es lo único", -.05),
       marcas=["Había que llegar", "Y no es lo único"], nombre="rondas gancho", y=.44),

    # ---------------- intro_b: SoE (Kit Atlas, Gavilán) · Revelations 9 días · BO7 anulado → anuncio de la lista
    pv("Revelations aguantó nueve días", "revelations_mapa", "Revelations · Black Ops 3", dur=2.6, tam=300, **_I),
    mg_en(C.contador(9, "DÍAS", "SIN QUE NADIE LO TERMINARA"), "Revelations aguantó nueve días", 2.6, "contador 9 dias",
          x=.70, y=.30),
    mg(C.anulado("PRIMERO DEL MUNDO", "«MI VICTORIA NO CUENTA»", sub="BLACK OPS 7"), de="Y en Black Ops 7",
       a=("Expediente ciento cuarenta y uno", -.1), marcas=["el primer equipo del mundo ganó", "y anuló su propia victoria"],
       nombre="anulado gancho", y=.46),
    dict(tipo="mg", fn=X.anuncio([(P("gorod_mapa"), "Gorod Krovi"), (P("sod_mapa"), "Shadows of Evil"),
                                  (P("eisendrache_mapa"), "Der Eisendrache"), (P("riese_mapa"), "Der Riese")],
                                 20, "EASTER EGGS", gancho="QUE SÍ SE RESOLVIERON", remate="LA TRAMPA PARA MOSCAS"),
         de="Expediente ciento cuarenta y uno", a=("Número veinte", -.1),
         marcas=["Expediente ciento cuarenta y uno", "pero costaron días", "algo de dignidad", "el veinte se esconde"],
         x=.5, y=.5, sale=.06, nombre="MG anuncio lista", ver=4.0),

    # ---------------- 20 · la trampa para moscas de Der Riese
    puesto("Número veinte", 20, "La trampa para moscas", "WORLD AT WAR · DER RIESE"),
    pv("Con un arma mejorada", "pap", "Pack-a-Punch", dur=2.6, **_I2),
    mg_en(C.contador(8, "OBJETOS", "EN TRES ESCONDITES"), "Ocho objetos salen volando", 3.0, "contador 8 objetos", x=.70, y=.30),
    rel("y un mono bomba, dentro de un horno", "monkey", "Mono bomba", "Dentro de un horno", dur=3.4, x=.78, y=.48),
    caso("Aun así, la comunidad lo sacó", "resuelto", "Trampa para moscas", "1-2 días", x=.72, y=.26),
    mg_en(C.logro("Elevate Your Senses", "Solo por empezarlo"), "El premio en World at War", 3.0, "logro fly trap", x=.5, y=.30),
    pv("En Black Ops 3, en The Giant", "the_giant", "The Giant · Black Ops 3", dur=2.6, **_D2),
    rel("con un Annihilator", "annihilator", "Annihilator", "El premio en The Giant", dur=3.0, x=.80, y=.42),
    com("Topillo dice que el video", "Ugxfyh9W7atNj_EyRGh4AaABAg", dur=6.0),

    # ---------------- 19 · Moon
    puesto("En el diecinueve, la Luna", 19, "El gran plan de Richtofen", "BLACK OPS · MOON"),
    pv("En el diecinueve, la Luna", "moon_mapa", "Moon", dur=2.6, **_D2),
    cam("El gran plan de Richtofen", "richtofen", "Richtofen", dur=3.0, x=.16, y=.40),
    rel("La Wave Gun salía de la caja", "wave_gun", "Wave Gun", "Solo de la caja", dur=3.4, x=.78, y=.38),
    mg_en(C.objetivo("Simón dice", "3 colores · 4 colores · 5 colores"), "un Simón dice de colores", 3.2, "objetivo simon",
          x=.30, y=.82),
    caso("cayó el mismo día del estreno", "resuelto", "El mismo día", "23 de agosto de 2011", x=.72, y=.26),
    pv("el premio eran las ocho bebidas", "juggernog", "Las 8 bebidas, para siempre", dur=2.8, **_I2),
    com("Danni nos corrige la Deadshot", "Ugw-GzIuF8k-8Ugm5EJ4AaABAg", dur=6.4),
    rel("En PC sí ayudaba", "deadshot", "Deadshot Daiquiri", "PC: mira cerrada, sin balanceo", dur=4.2, x=.78, y=.50),
    mg_en(C.sello("CORREGIDO", "GRACIAS, DANNI"), "Tiene razón, Danni", 2.0, "sello corregido", x=.66, y=.36),

    # ---------------- 18 · Origins
    puesto("Número dieciocho. Origins", 18, "Los cuatro bastones", "BLACK OPS 2 · ORIGINS"),
    pv("Número dieciocho. Origins", "origins_mapa", "Origins", dur=2.6, **_I2),   # 22-dic: a la izquierda; en la toma Atlas T2 el bastón de fuego cae en x .84, y .53
    # (22-dic) sin ficha de bastones: la toma Atlas T2 trae su lista «BASTONES ELEMENTALES» sincronizada palabra por palabra
    ficha("Los tres robots tienen nombre", "Los tres robots", "*Freya* · *Odín* · *Thor*.", "INTEL / ORIGINS", dur=3.4, x=.70, y=.30),
    caso("La comunidad lo terminó en dos días", "resuelto", "Origins", "2 días", x=.72, y=.26),
    com("Simón se reporta desde Colombia", "UgwQAowFtvGzBbF-9fB4AaABAg", dur=6.2),
    rel("el de hielo es obligatorio", "staff_hielo", "Bastón de hielo", "Obligatorio", dur=3.2, x=.78, y=.38),
    pv("los Panzer salen desde la ronda ocho", "panzer", "Panzer · desde la ronda 8", dur=2.6, **_I2),

    # ---------------- 17 · el faro de Call of the Dead
    puesto("En el diecisiete", 17, "El faro", "BLACK OPS · CALL OF THE DEAD"),
    pv("En el diecisiete", "cotd_mapa", "Call of the Dead", dur=2.6, **_D2),
    mg_en(C.objetivo("Código del faro: 2 · 7 · 4 · 6", "No está escrito en ninguna parte", cabecera="CUATRO DIALES"),
          "Dos, siete, cuatro, seis", 3.4, "objetivo faro", x=.30, y=.82),
    mg_en(C.fallida("SOLO: NO", "El de un jugador es otro Easter egg"), "no se puede hacer solo", 2.4, "fallida solo cotd"),
    caso("Cayó en un día", "resuelto", "El faro", "1 día", x=.72, y=.26),

    # ---------------- 16 · TranZit, lado de Maxis
    puesto("Número dieciséis", 16, "TranZit, lado de Maxis", "BLACK OPS 2 · TRANZIT"),
    pv("Número dieciséis", "tranzit_mapa", "TranZit", dur=2.6, **_D2),
    cam("el de Richtofen y el de Maxis", "maxis", "Maxis", dur=3.0, x=.16, y=.40),
    rel("granadas EMP a cuatro farolas", "emp", "Granada EMP", "Solo de la caja", dur=3.4, x=.78, y=.48),
    mg(C.linea("EL FINAL DE BLACK OPS 2", [("1", "TranZit", "Mismo lado"), ("2", "Die Rise", "Mismo lado"),
                                          ("3", "Buried", "El final")]),
       de="el final de verdad pedía", a=("En la niebla", -.1), marcas=["el final de verdad pedía", "Die Rise#1", "y Buried#1"],
       nombre="linea bo2", y=.30),
    caso("Lo resolvieron en dos días", "resuelto", "Lado de Maxis", "2 días", x=.72, y=.26),

    # ---------------- 15 · Attack of the Radioactive Thing
    puesto("En el quince", 15, "El examen de química", "INFINITE WARFARE · RADIOACTIVE THING"),
    pv("Attack of the Radioactive Thing es un mapa", "radioactive_mapa", "Attack of the Radioactive Thing", dur=2.8, tam=360, **_D),
    mg_en(C.contador(15, "COMPUESTOS", "POSIBLES EN LA TABLA"), "una tabla con quince compuestos", 3.0, "contador 15", x=.70, y=.30),
    ficha("cambiar el filtro de color", "Filtro de color", "Todo el mapa, al color de un *número escondido*.",
          "INTEL / IW", dur=3.6),
    caso("Tres días después ya había un video", "resuelto", "Radioactive Thing", "3 días", x=.72, y=.26),

    # ---------------- 14 · Shaolin Shuffle
    puesto("Número catorce", 14, "El Morse del metro", "INFINITE WARFARE · SHAOLIN SHUFFLE"),
    pv("Número catorce", "shaolin_mapa", "Shaolin Shuffle", dur=2.6, **_D2),
    mg_en(C.radio("TELÉFONO DEL METRO", "· — — ·   — · — ·   · · ·", origen="CÓDIGO MORSE"), "Un teléfono público del metro",
          4.0, "radio morse", x=.32, y=.30),
    caso("Dos días después, ya estaba resuelto", "resuelto", "Shaolin Shuffle", "2 días · PS4", x=.72, y=.26),
    mg_en(C.contador(30, "DÍAS", "DE VENTAJA EN PLAYSTATION"), "Treinta días de ventaja", 3.0, "contador 30 dias", x=.70, y=.30),

    # ---------------- 13 · Gorod Krovi
    puesto("En el trece, Gorod Krovi", 13, "Dragones en Stalingrado", "BLACK OPS 3 · GOROD KROVI"),
    pv("En el trece, Gorod Krovi", "gorod_mapa", "Gorod Krovi", dur=2.6, **_D2),
    ficha("un paso de cilindros", "Los cilindros", "Luces que cambian de *orden* en cada partida.", "INTEL / GOROD KROVI", dur=3.6),
    caso("lo terminaron al día siguiente", "resuelto", "Gorod Krovi", "1 día", x=.72, y=.26),
    mg_en(C.contador(115, "MINUTOS", "PARA TODAS LAS BEBIDAS"), "en menos de ciento quince minutos", 3.2, "contador 115",
          x=.70, y=.30),
    pv("el número favorito de los Zombies", "elemento115", "Elemento 115", dur=2.6, **_I2),

    # ---------------- 12 · Shangri-La
    puesto("Número doce. Shangri-La", 12, "Torcer el tiempo", "BLACK OPS · SHANGRI-LA"),
    pv("Número doce. Shangri-La", "shangri_mapa", "Shangri-La", dur=2.6, **_D2),
    escuadra("CUATRO DIALES A LA VEZ", de="los cuatro jugadores tenían que pulsar", a=("Y después venían paneles", -.1),
             marcas=["los cuatro jugadores tenían", "cuatro diales a la vez", "en el cuarto del inicio", "torcer el tiempo", "Sin cuatro personas"],
             nombre="shangri"),
    ficha("dos exploradores, Brock y Gary", "Brock y Gary", "Despertaron el *eclipse* por accidente.", "INTEL / SHANGRI-LA", dur=3.6),
    caso("Lo sacaron en dos días", "resuelto", "Shangri-La", "2 días", x=.72, y=.26),

    # ---------------- 11 · Die Rise
    puesto("En el once, Die Rise", 11, "El mahjong del fin del mundo", "BLACK OPS 2 · DIE RISE"),
    pv("En el once, Die Rise", "die_rise_mapa", "Die Rise", dur=2.6, **_D2),
    mg_en(C.contador(8, "FICHAS", "EN ONCE SITIOS POSIBLES"), "Ocho fichas, en once sitios", 3.0, "contador fichas", x=.70, y=.30),
    ficha("Solo en dificultad original", "Condiciones", "Dificultad *original*. *Cuatro* jugadores.", "INTEL / DIE RISE", dur=3.4),
    caso(("El único Easter egg donde", -1.4), "resuelto", "Die Rise", "2 días", x=.72, y=.26),

    # ---------------- meta1: Juanqui, Neo, Fabián + META (908/1000)
    com("Juanqui fue el suscriptor", "UgyaSQct7p0T5mTHj2B4AaABAg", dur=4.4, x=.30, y=.26),
    com("Neo, el ochocientos ochenta", "UgwelfC6HAXTYtALr0Z4AaABAg", dur=4.4, x=.66, y=.66, giro=2),
    com("Fabián dice que pronto", "Ugwffh6fymkZOT1wqrV4AaABAg", dur=4.0, x=.30, y=.72),
    mg(C.meta_subs(908, 1000, titulo="META DEL EXPEDIENTE 141"), de=("Fabián, primero los mil", -.1), a=("Número diez", -.3),
       marcas=["Para monetizar el expediente", "íbamos en novecientos ocho"], nombre="meta subs", y=.34),

    # ---------------- 10 · Voyage of Despair
    puesto("Número diez", 10, "El Titanic", "BLACK OPS 4 · VOYAGE OF DESPAIR"),
    pv("Número diez", "voyage_mapa", "Voyage of Despair", dur=2.6, **_D2),
    ficha("Solo uno por ronda", "Los enchufes", "*Un* zombi especial por ronda. Ronda tras ronda.", "INTEL / VOYAGE", dur=3.6),
    mg_en(C.fallida("EL BARCO SE HUNDE", "El recorrido cambia"), "el barco se hunde", 2.2, "fallida hunde"),
    caso("Los primeros lo terminaron en directo", "resuelto", "Voyage of Despair", "4 días", x=.72, y=.26),

    # ---------------- 9 · The Final Reich (sin pegatina del mapa: nada de símbolos)
    puesto("En el nueve, The Final Reich", 9, "El hardcore", "WWII · THE FINAL REICH"),
    ficha("el normal, y el hardcore", "Dos Easter eggs", "El *normal* y el *hardcore*, a la vez.", "INTEL / WWII", dur=3.4),
    mg_en(C.objetivo("Mata entre 30 y 50", "Nadie te decía cuántos"), "matar entre treinta y cincuenta", 3.2, "objetivo 30-50",
          x=.30, y=.82),
    mg_en(C.objetivo("Cuenta los parpadeos", "Cada racha = un número", cabecera="LUZ VERDE"), "una luz parpadeaba en verde",
          3.4, "objetivo parpadeos", x=.70, y=.30),
    caso("Tres días después del estreno", "resuelto", "The Final Reich", "3 días", x=.72, y=.26),

    # ---------------- 8 · Der Eisendrache
    puesto("Número ocho", 8, "Los cuatro arcos", "BLACK OPS 3 · DER EISENDRACHE"),
    pv("Número ocho", "eisendrache_mapa", "Der Eisendrache", dur=2.6, **_D2),
    rel("cuatro arcos elementales", "wrath_ancients", "Ira de los Ancestros", "Cuatro versiones", dur=3.6, x=.24, y=.46),
    mg_en(C.contador(4, "BÚSQUEDAS", "UN ARCO POR JUGADOR"), "un arco mejorado por cada jugador", 3.0, "contador arcos",
          x=.70, y=.30),
    caso("Tres días después ya había cinemática", "resuelto", "Der Eisendrache", "3 días", x=.72, y=.26),
    ficha("alguien lo terminó solo", "Al cuarto día", "Alguien lo terminó *solo*.", "INTEL / EISENDRACHE", dur=3.0, x=.70, y=.30),
    cam("Richtofen manda volar la Luna", "richtofen", "Richtofen", dur=2.8, x=.16, y=.40),

    # ---------------- 7 · Ascension
    puesto("En el siete, Ascension", 7, "Los cuatro interruptores", "BLACK OPS · ASCENSION"),
    pv("En el siete, Ascension", "ascension_mapa", "Ascension", dur=2.6, **_D2),
    escuadra("CUATRO INTERRUPTORES · RONDA DE MONOS", de="Un paso exigía que los cuatro", a=("Gersch te daba las gracias", -.3),
             marcas=["Un paso exigía", "pulsaran cuatro interruptores", "al mismo tiempo", "durante una ronda", "los monos se llevaban"],
             nombre="ascension", solo=False),
    mg_en(C.contador(90, "SEGUNDOS", "DE DEATH MACHINE"), "Durante noventa segundos", 3.0, "contador 90 s", x=.70, y=.30),
    com("Peter dice que la edición", "Ugwd9BfbBUrIjkObtGV4AaABAg", dur=6.4),

    # ---------------- 6 · Ashes of the Damned (BO7)
    puesto("Número seis", 6, "La victoria anulada", "BLACK OPS 7 · ASHES OF THE DAMNED"),
    pv("Número seis", "ashes_mapa", "Ashes of the Damned", dur=2.6, **_D2),
    pv("mejorar del todo el autobús", "tessie", "Ol' Tessie", dur=2.6, **_I2),
    rel("y el guantelete", "necrofluid", "Necrofluid", "Mejorado del todo", dur=3.0, x=.78, y=.48),
    cam("reactivar al robot Klaus", "klaus", "Klaus", dur=2.8, x=.16, y=.40),
    mg_en(C.contador(11, "HORAS", "DE CARRERA"), "La carrera duró más de once horas", 3.0, "contador 11 h", x=.70, y=.30),
    mg(C.anulado("PRIMER EQUIPO DEL MUNDO", "«MI VICTORIA NO CUENTA»", sub="EL PARCHE LLEGÓ DESPUÉS"),
       de="Su respuesta fue", a=("Once horas sin dormir", -.1), marcas=["Su respuesta fue", "mi victoria no cuenta"],
       nombre="anulado p06", y=.46),

    # ---------------- 5 · Buried
    puesto("En el cinco, Buried", 5, "El final de Black Ops 2", "BLACK OPS 2 · BURIED"),
    pv("En el cinco, Buried", "buried_mapa", "Buried", dur=2.6, **_D2),
    ficha("cifrado de tres en raya", "Cifrado", "Tres en raya → *3* carteles de *5*.", "INTEL / BURIED", dur=3.6),
    mg_en(C.contador(12, "EASTER EGGS", "ENTRE CUATRO PERSONAS"), "Doce Easter eggs entre cuatro", 3.0, "contador 12", x=.70, y=.30),
    caso("Buried cayó en dos días", "resuelto", "Buried", "2 días", dur=2.0, x=.74, y=.26),
    mg_en(C.contador(13, "AÑOS", "PARA HACERLO ENTRE DOS"), "Y trece años después", 3.2, "contador 13 años", x=.26, y=.30),

    # ---------------- 4 · Blood of the Dead
    puesto("Número cuatro", 4, "El pájaro de Alcatraz", "BLACK OPS 4 · BLOOD OF THE DEAD"),
    pv("Número cuatro", "blood_mapa", "Blood of the Dead", dur=2.6, **_D2),
    rel("que solo se ve con el escudo", "spectral_shield", "Escudo espectral", "Solo así se ve el pájaro", dur=3.4, x=.24, y=.46),
    mg_en(C.contador(40, "SITIOS", "POSIBLES · CUATRO VECES"), "en unos cuarenta sitios posibles", 3.0, "contador 40", x=.70, y=.30),
    ficha("marcando seis, seis, seis", "Cuarto del director", "Una *cuchara*. O *6-6-6* en un teclado.", "INTEL / ALCATRAZ",
          dur=3.6, x=.27, y=.28),
    caso("Este tardó más de cinco días", "resuelto", "Blood of the Dead", "Más de 5 días", x=.72, y=.26),

    # ---------------- 3 · Shadows of Evil
    puesto("En el tres, Shadows of Evil", 3, "Cuatro pecadores", "BLACK OPS 3 · SHADOWS OF EVIL"),
    pv("En el tres, Shadows of Evil", "sod_mapa", "Shadows of Evil", dur=2.6, **_D2),
    escuadra("EL ÚLTIMO PASO", de="el último paso solo se activa", a=("Tardaron seis días", -.1),
             marcas=["el último paso", "si hay cuatro jugadores", "en la partida", "que no se puede terminar solo", "Tardaron seis días"],
             nombre="sod"),
    dias(6, "SHADOWS OF EVIL", de=("Tardaron seis días", -.1), a=("Seis días. Y todo empezaba", -.1),
         marcas=["Tardaron seis días", "hasta entonces"], nombre="sod", total=12, sello="RÉCORD"),

    # ---------------- 2 · Revelations
    puesto("Número dos. Revelations", 2, "El récord", "BLACK OPS 3 · REVELATIONS"),
    pv("Número dos. Revelations", "revelations_mapa", "Revelations", dur=2.6, **_D2),
    ficha("en el orden en que murieron", "Las lápidas", "En el orden en que *murieron*. Nada te lo decía.", "INTEL / REVELATIONS",
          dur=3.8),
    rel("Otro: matar nueve", "margwa", "Margwa", "Nueve", dur=3.0, x=.78, y=.48),
    dias(9, "REVELATIONS", de=("Una semana después", -.1), a=("lo hicieron dos", -.1),
         marcas=["Una semana después", "Al noveno día"], nombre="revelations", total=12),
    mg_en(C.escuadra(2, titulo="LO TERMINARON", nota="DOS JUGADORES, NO CUATRO", solo=False), "lo hicieron dos jugadores", 3.2,
          "escuadra dos", x=.5, y=.40),
    com("Favio es nuevo en los Zombies", "UgzRupoiD43bMOadinp4AaABAg", dur=6.0),
    com("Juan Emmanuel pidió", "Ugx4h7CQYYPzaYHCiyV4AaABAg", dur=5.6, x=.64, y=.30, giro=2),

    # ---------------- 1 · Classified
    puesto("Y el número uno. Classified", 1, "La ronda 150", "BLACK OPS 4 · CLASSIFIED"),
    pv("Y el número uno. Classified", "classified_mapa", "Classified", dur=2.6, **_D2),
    pv("El remake de Five", "five_mapa", "Five · Black Ops (2010)", dur=2.8, **_I2),
    mg(C.rondas(150, 60, nota_fin="CINEMÁTICA · CON EXPLOITS"), de="No había misión", a=("El cinco de noviembre", -.1),
       marcas=["No había misión", "veinticuatro días después"], nombre="rondas p01", y=.44),
    dias(24, "CLASSIFIED", de="El cinco de noviembre", a=("Y los fans se enojaron", -.1),
         marcas=["El cinco de noviembre", "Rompieron el récord"], nombre="classified p01", record=(9, "REVELATIONS"), sello="RÉCORD"),
    caso("casi nadie iba a ver ese final", "a_medias", "Classified", "Con exploits", x=.72, y=.26),

    # ---------------- cierre: promo al final + suscripción ANTES de «Expediente cerrado» (§R77)
    dict(tipo="mg", fn=X.cierre(P("promo_sin_resolver"), "Los Easter eggs SIN RESOLVER"), de="Si quieres los que todavía",
         a=("Expediente cerrado", -.1), marcas=["Si quieres los que todavía"], x=.5, y=.5, sale=.3, nombre="MG cierre promo",
         ver=3.0),
    mg_en(C.sello("CERRADO", "EXPEDIENTE 141"), "Expediente cerrado", 1.8, "sello cierre", x=.33, y=.42),
    mg_en(C.logro("Retírate, soldado", "Expediente 141"), "Retírate, soldado", 2.4, "logro retirate", x=.5, y=.30),
]

PISTAS = [
    dict(sfx="cod_sello", en="no había ningún acertijo", vol=.26),
    dict(sfx="cod_fallida", en="en un juego que se cerraba", vol=.20),
    dict(sfx="cod_puesto", en="Número veinte", vol=.24),
    dict(sfx="cod_logro", en="El premio en World at War", vol=.22),
    dict(sfx="cod_puesto", en="En el diecinueve, la Luna", vol=.22),
    dict(sfx="cod_sello", en="Tiene razón, Danni", vol=.22),
    dict(sfx="cod_puesto", en="Número dieciocho. Origins", vol=.22),
    dict(sfx="cod_puesto", en="Número dieciséis", vol=.22),
    dict(sfx="cod_radio", en="Un teléfono público del metro", vol=.20),
    dict(sfx="cod_puesto", en="Número catorce", vol=.22),
    dict(sfx="cod_puesto", en="Número doce. Shangri-La", vol=.22),
    dict(sfx="cod_puesto", en="Número diez", vol=.22),
    dict(sfx="cod_fallida", en="el barco se hunde", vol=.20),
    dict(sfx="cod_puesto", en="Número ocho", vol=.22),
    dict(sfx="cod_puesto", en="Número seis", vol=.22),
    dict(sfx="cod_fallida", en="mi victoria no cuenta", vol=.20),
    dict(sfx="cod_puesto", en="Número cuatro", vol=.22),
    dict(sfx="cod_puesto", en="Número dos. Revelations", vol=.24),
    dict(sfx="cod_puesto", en="Y el número uno. Classified", vol=.26),
    dict(sfx="cod_sello", en="Expediente cerrado", vol=.28),
]


# ---- TOMAS ATLAS 3D (atlas/tomas/_lista.json, sesión Gavilán cod-atlas, 22-dic). Capa de video ABAJO de todos los FX; cada mp4
# dura exacto su ventana (HUD quemado); fundido .4 s salvo donde toca la otra toma. §R64: Expediente 141 ≤ 10 % y solo al inicio.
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
