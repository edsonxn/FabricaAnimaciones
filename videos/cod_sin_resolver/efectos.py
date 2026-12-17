# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Los 20 misterios de los Zombies que NADIE ha resuelto» (SECUENCIA YT, Expediente 141, 17-dic-2026).
Plantilla: videos/cod_mitos_zombies/efectos.py (kit nucleo/mg_cod.py + peg_estilos/peg_anim/presenta, tema «cod»).
MG NUEVOS de este guion (§R48, en mg_cod.py, 17-dic): `C.corcho` (tablero de pistas con hilo rojo: GANCHO y castillo de p10),
`C.abierto` (expediente abierto: años sin resolver + sello; p17, p13 y p01) y `C.cifrado_roto` (la máquina de Pruebas de Cold War,
p14). Del kit con cambios: caso (estado SIN RESOLVER al cerrar cada puesto), contador, ficha, meta_subs (532/1000), consola (archivos
de WWII y de Revelations), nota_dev (el desarrollador de IW), linea (de WaW a BO4, la estantería).
Citas de audio: susurros de la puerta de Kino (p03) y canto de la grieta de Moon (p02), con la voz callada («post»).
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


def abierto(titulo, desde, de, a, marcas, datos=(), hasta=2026, x=.5, y=.30):
    return mg(C.abierto(titulo, desde, hasta, datos=datos), de=de, a=a, marcas=marcas, nombre="abierto " + titulo, x=x, y=y)


FX = [
    # ---------------- gancho: el robot derribado (clip) + TABLERO de pistas (C.corcho, la mejor animación del video)
    mg_en(C.marcador("Cuarto robot", 120, "Origins · fuera del mapa"), "Tirado en el suelo", 2.6, "marcador robot", x=.55, y=.40),
    mg(C.corcho(["847.01", "¿Quién demonios eres?", "Blanco y negro", "El cuarto robot"], centro="?",
                titulo="EXPEDIENTE 141 · PISTAS SIN RESOLVER", sub="NADIE HA UNIDO LAS PIEZAS"),
       de="Una pantalla que marca", a=("En septiembre de dos mil", -.15),
       marcas=["Una pantalla que marca", "Un dibujo que pregunta", "Y una ciudad entera", ("que nadie sabe devolver", .6)],
       nombre="corcho gancho", y=.50),

    # ---------------- intro_b: cayeron los cifrados... pero estos no
    mg_en(C.contador(3958, "DÍAS", "CIFRADO DE THE GIANT · SIN ROMPER"), "El de The Giant llevaba", 3.4, "contador 3958", x=.70, y=.30),
    pv("El de The Giant llevaba", "the_giant", "The Giant · Black Ops 3", dur=3.0, tam=300, **_I),
    caso("Así que ya no queda nada", "resuelto", "Los cifrados", "Septiembre de 2026", x=.30, y=.30),
    mg_en(C.sello("ABIERTO", "EXPEDIENTE 141"), "Expediente ciento cuarenta", 2.2, "sello abierto", x=.33, y=.42),
    mg_en(C.contador(20, "MISTERIOS", "QUE NADIE HA RESUELTO"), "veinte misterios que siguen", 2.8, "contador veinte", x=.70, y=.30),

    # ---------------- 20 · zombi verde (BO7)
    puesto("Número veinte", 20, "El zombi verde", "BLACK OPS 7"),
    pv("Número veinte", "c_bo7", "Black Ops 7", dur=2.6, **_I2),
    mg_en(C.contador(0, "S", "TEMPORIZADOR", desde=30), "Y empieza a correr un temporizador", 3.2, "contador 30", x=.72, y=.30),
    mg_en(C.objetivo("Mátalo · persíguelo · déjalo vivir", "Ningún resultado"), "Lo han matado con todo", 3.4, "objetivo zombi", x=.30, y=.82),
    mg_en(C.fallida("NO PASA NADA", "El temporizador llega a cero"), "Cuando el reloj llega a cero", 2.4, "fallida zombi"),
    caso("Treyarch no lo ha explicado", "sin_resolver", "El zombi verde", "Sin explicación oficial", x=.70, y=.30),

    # ---------------- 19 · 847.01 (Five)
    puesto("En el diecinueve", 19, "Las pantallas de Five", "BLACK OPS 1 · FIVE"),
    pv("En la sala de guerra", "five_mapa", "Five · sala de guerra", dur=3.0, tam=320, **_I),
    mg_en(C.codigo("847.01", "CIFRA EN LAS PANTALLAS", "SALA DE GUERRA · FIVE"), "las pantallas rojas muestran", 4.0, "codigo 847", x=.70, y=.30),
    mg(C.pruebas("¿Qué es 847.01?", intentos=3, exitos=0, prueba="coordenada · fecha · frecuencia de radio", cols=3, w=760),
       de="Se ha probado como", a=("Dieciséis años después", -.1), marcas=["Se ha probado como", "Ninguna encaja"],
       nombre="pruebas 847", x=.30, y=.40),
    caso("Dieciséis años después", "sin_resolver", "847.01", "16 años sin explicación"),

    # ---------------- 18 · panel vacío (Final Reich)
    puesto("Número dieciocho", 18, "El panel vacío", "WWII · THE FINAL REICH"),
    pv("En los Zombies de la Segunda", "c_ww2", "Call of Duty WWII", dur=2.6, **_I2),
    rel("las piezas del arma Tesla", "tesla_wwii", "Arma Tesla", "The Final Reich", dur=3.6, x=.77, y=.52),
    ficha("En la plaza del pueblo", "La plaza de Mittelburg", "Un panel *igual* que los del Tesla. *Vacío*.", "INTEL / FINAL REICH", dur=3.8, x=.27),
    ficha("Contestó que no le iba", "Respuesta del desarrollador", "«No le voy a *arruinar el hallazgo* a la comunidad».",
          "INTEL / SLEDGEHAMMER", dur=4.4, x=.73, y=.30),
    caso("Nueve años después", "sin_resolver", "El panel de la plaza", "9 años cerrado"),

    # ---------------- 17 · el proyector de Kino (C.abierto)
    puesto("En el diecisiete", 17, "La película sin proyectar", "BLACK OPS 3 · REVELATIONS"),
    pv("Black Ops 3, Revelations", "revelations", "Revelations", dur=2.8, **_I2),
    pv("flota un pedazo del viejo", "kino_mapa", "Kino der Toten", dur=2.8, **_D2),
    ficha("Pero justo delante", "El haz de luz", "*Dos árboles* tapan el proyector.", "INTEL / REVELATIONS", dur=3.4, x=.27, y=.30),
    abierto("El proyector de Kino", 2017, de="Y nadie ha encontrado", a=("Treyarch construyó un cine", .9),
            marcas=["Y nadie ha encontrado", "Treyarch construyó un cine"], datos=("Animación: preparada", "Disparador: sin encontrar")),

    # ---------------- gracias1: Diego
    com("Diego llegó al canal", "UgzHP3BbrgFClQZyR7N4AaABAg", dur=7.0),
    mg_en(C.logro("Locutor halagado", "Sin sonrojo… oficialmente"), "Haré como que no me", 2.6, "logro diego", x=.5, y=.82),

    # ---------------- 16 · moneda de la Brew (BO4)
    puesto("Número dieciséis", 16, "La moneda de la prisión", "BLACK OPS 4 · BLOOD OF THE DEAD"),
    pv("dentro de la máquina Brew", "blood_mapa", "Blood of the Dead", dur=3.0, tam=300, **_I),
    mg(C.espejo("LA MÁQUINA BREW", ("BLOOD OF THE DEAD", "Brew", ["Con moneda"], P("blood_mapa")),
                ("CLASSIFIED", "Brew", ["Sin moneda"], P("c_bo4")), centro="MISMA MÁQUINA"),
       de="La misma máquina sale", a=("Además, en la pasarela", -.1), marcas=["La misma máquina sale", "y ahí no hay moneda"],
       nombre="espejo brew", y=.40),
    mg_en(C.contador(10, "BRAZOS", "EN LA PASARELA", desde=8), "entre ocho y diez brazos", 3.0, "contador brazos", x=.70, y=.30),
    ficha("Un probador del juego", "Probador del juego", "Había una *misión secundaria*.", "INTEL / BLOOD OF THE DEAD", dur=3.6, x=.27, y=.30),
    caso("Una moneda en una prisión", "sin_resolver", "Moneda y brazos", "Sin uso conocido"),

    # ---------------- 15 · el noir de Shadows of Evil
    puesto("En el quince", 15, "El blanco y negro sin salida", "BLACK OPS 3 · SHADOWS OF EVIL"),
    pv("Detrás del ring de boxeo", "shadows_evil", "Shadows of Evil · Morg City", dur=3.0, tam=320, **_D),
    mg_en(C.objetivo("Dispara a la foto · recógela", "Morg City en blanco y negro"), "Le disparas a una", 3.6, "objetivo noir", x=.30, y=.82),
    ficha("Los textos del juego hablan", "Textos del juego", "Hablan de una forma de *quitarlo*. *Nadie* la encontró.",
          "INTEL / SHADOWS OF EVIL", dur=4.0, x=.73, y=.30),
    caso("Shadows of Evil ya era cine", "sin_resolver", "El filtro noir", "9 años sin apagarse", x=.30, y=.30),

    # ---------------- 14 · máquina de Pruebas (C.cifrado_roto)
    puesto("Número catorce", 14, "La máquina de Pruebas", "BLACK OPS COLD WAR"),
    pv("Número catorce", "c_cw", "Black Ops Cold War", dur=2.6, **_I2),
    mg(C.cifrado_roto("TRIALCOMPUTERSCREENSCYCLEUNKNOWN", metodos=("¿CIFRADO?", "¿CÓDIGO?", "¿DECORADO?"),
                      titulo="¿CIFRADO? SIN CONFIRMAR", sub="Máquina de Pruebas · Cold War"),
       de="Pero nadie ha podido confirmar", a=("El primer misterio de la lista", -.1),
       marcas=["Pero nadie ha podido confirmar", "Si es un cifrado", "Si no lo es"], nombre="cifrado pruebas", y=.42),
    caso("El primer misterio de la lista", "sin_resolver", "¿Cifrado?", "Ni la pregunta está clara"),

    # ---------------- 13 · los dos huevos del desarrollador (nota_dev + abierto)
    puesto("En el trece", 13, "Los dos secretos del desarrollador", "INFINITE WARFARE"),
    pv("Uno en el mapa ochentero", "rave_mapa", "Rave in the Redwoods", dur=2.8, **_I2),
    pv("y otro en el de la bestia", "beast", "The Beast from Beyond", dur=2.8, **_D2),
    mg(C.nota_dev("DOS EASTER EGGS SIN ENCONTRAR", ["Rave in the Redwoods: 1", "The Beast from Beyond: 1", "Uno o dos pasos",
                                                   "Caprichosos"], cabecera="MENSAJE DEL DESARROLLADOR", dlc="INFINITE WARFARE",
                  resalta=(2,), sello="BORRADO"),
       de="Dijo que eran cortos", a=("La comunidad ha resuelto", -.1),
       marcas=["Dijo que eran cortos", "de uno o dos pasos", "y caprichosos", "El mensaje donde lo contó"], nombre="nota dev aj", x=.30, y=.48),
    caso("La comunidad ha resuelto", "sin_resolver", "Dos pasos", "Y siguen ganando", x=.70, y=.30),

    # ---------------- 12 · la estantería rota (linea 2008 → 2018)
    puesto("Número doce", 12, "La estantería rota", "WORLD AT WAR → BLACK OPS 4"),
    pv("En Town, de Black Ops 2", "town_mapa", "Town · Black Ops 2", dur=3.0, tam=300, **_I),
    mg_en(C.contador(10, "VECES", "LA MISMA ESTANTERÍA EN TOWN"), "son diez", 3.0, "contador estanteria", x=.70, y=.30),
    mg(C.linea("LA MISMA ESTANTERÍA ROTA", [("2008", "World at War", ""), ("2010", "Black Ops", ""), ("2012", "Black Ops 2", ""),
                                             ("2015", "Black Ops 3", ""), ("2018", "Black Ops 4", "y ahí sigue")]),
       de="Y la misma estantería", a=("Diez años con el mismo", -.1),
       marcas=["desde World at War", "en dos mil ocho", "hasta Black Ops 4", "en dos mil dieciocho"], nombre="linea estanteria", y=.30),
    caso("Diez años con el mismo", "sin_resolver", "¿Pereza o firma?", "Treyarch nunca lo aclaró"),

    # ---------------- 11 · armas en los archivos (WWII)
    puesto("En el once", 11, "Las armas que nadie puede tener", "WWII · THE FINAL REICH"),
    pv("En los archivos de los Zombies de la", "final_reich", "The Final Reich", dur=2.8, **_I2),
    ficha("hay una Tesla mejorada", "En los archivos", "Tesla mejorada *ACAC* · *Bloodthirst* más potente.", "INTEL / ARCHIVOS DE WWII",
          dur=4.2, x=.73, y=.30),
    mg_en(C.fallida("NO SE PUEDEN CONSEGUIR", "Ninguna de las dos"), "Ninguna de las dos se puede", 2.4, "fallida armas"),
    mg_en(C.marcador("La luz apagada", 6, "Mesa del Tesla"), "la del arma base es la única", 3.2, "marcador luz", x=.55, y=.45),
    caso("Nueve años de jugadores", "sin_resolver", "Tesla ACAC", "En los archivos, fuera del juego", x=.30, y=.30),

    # ---------------- meta1 (mitad): 441 → 501 → 520 → 532
    com("Javole se suscribió", "Ugyoiz_kiP5a22xZBCN4AaABAg", dur=3.6, x=.30, y=.30),
    com("Trapito fue el quinientos", "UgwdGA0CMfuzuWpiZHZ4AaABAg", dur=3.6, x=.68, y=.34, giro=2),
    com("E Iván, el quinientos", "UgyyBYao-chjRB5A1vZ4AaABAg", dur=3.2, x=.32, y=.36),
    mg(C.meta_subs(532, 1000, titulo="META DEL EXPEDIENTE 141"), de="Pero hoy el expediente", a=("Número diez", -.2),
       marcas=["Pero hoy el expediente", "Ese misterio, sí"], nombre="meta subs mitad", y=.30),

    # ---------------- 10 · el castillo que sobra (C.corcho otra vez, con las pistas del castillo)
    puesto("Número diez", 10, "El castillo que sobra", "BLACK OPS 3 · DER EISENDRACHE"),
    pv("Todos los Easter eggs oficiales", "eisendrache_mapa", "Der Eisendrache", dur=3.0, tam=320, **_D),
    caso("Todos los Easter eggs oficiales", "resuelto", "Easter eggs oficiales", "Der Eisendrache", x=.30, y=.30),
    mg(C.corcho(["3 espadas + ballesta (I-III)", "Ciervo-calavera", "Cuervos izq. / der.", "Reloj I-IV"], centro="?",
                titulo="DER EISENDRACHE · PISTAS SUELTAS", sub="NO LLEVAN A NINGUNA PARTE"),
       de="Tres espadas y una ballesta", a=("O es un acertijo", .6),
       marcas=["Tres espadas y una ballesta", "Cabezas de ciervo", "Cuervos que miran", "Y números del uno al cuatro"],
       nombre="corcho castillo", y=.50),

    # ---------------- 9 · locutores ocultos (Revelations)
    puesto("En el nueve", 9, "Los locutores ocultos", "BLACK OPS 3 · REVELATIONS"),
    pv("Cada vez que sale un potenciador", "pu_insta_kill", "Insta-Kill", dur=2.6, **_I2),
    rel("la del doctor Monty", "monty", "Doctor Monty", "Locutor sin usar", dur=3.0, x=.22, y=.52),
    rel("y la del Hombre Sombra", "shadowman", "El Hombre Sombra", "Locutor sin usar", dur=3.0, x=.78, y=.52),
    mg_en(C.radio("INSTA KILL", "Voces grabadas · sin activar", "ARCHIVOS DE REVELATIONS"), "Están terminadas", 3.4, "radio locutores",
          x=.5, y=.26),
    caso("Dos locutores con contrato", "sin_resolver", "Locutores ocultos", "Nada los activa"),

    # ---------------- gracias2: barF0G (115 vs 141)
    com("barF0G dice que los videos", "UgzypAlzc3CEJGCkO5V4AaABAg", dur=7.0),
    ficha("Pero el ciento quince vuelve", "115 contra 141", "El *115* vuelve loco a quien lo toca. El *141*, a quien lo edita.",
          "INTEL / EXPEDIENTE 141", dur=5.0, x=.27, y=.30),

    # ---------------- 8 · la torre del reloj (WWII)
    puesto("Número ocho", 8, "La torre de las bobinas", "WWII · THE FINAL REICH"),
    mg_en(C.contador(4, "BOBINAS TESLA", "EN LO ALTO DE LA TORRE"), "En lo alto de la torre hay", 2.8, "contador bobinas", x=.70, y=.30),
    ficha("En el pueblo, cuatro casas", "Mittelburg", "*4* tejas de cobre · *3* candelabros: juguetería, torre, pararrayos.",
          "INTEL / FINAL REICH", dur=5.0, x=.27, y=.30),
    mg_en(C.fallida("NADA SE ENCIENDE", "Bobinas · tejas · candelabros"), "Nada de eso se enciende", 2.4, "fallida bobinas"),
    ficha("llegó a hablar de una posible", "Versión del director", "Con lo que se *cortó* del mapa. *Nunca salió*.",
          "INTEL / SLEDGEHAMMER", dur=4.0, x=.73, y=.30),
    caso("nunca tuvieron un gran", "sin_resolver", "Las bobinas", "Siguen sin corriente", x=.30, y=.30),

    # ---------------- 7 · la mujer de ceniza (BO7)
    puesto("En el siete", 7, "La mujer de ceniza", "BLACK OPS 7 · PARADOX JUNCTION"),
    pv("Easter egg de Paradox Junction", "c_bo7", "Black Ops 7", dur=2.6, **_I2),
    ficha("Al acercarte, se deshace", "La guardiana de la tiza", "Se deshace *sin un solo sonido*.", "INTEL / PARADOX JUNCTION",
          dur=3.6, x=.73, y=.30),
    ficha("La teoría más popular dice que era", "Teoría", "¿Lo que quedaba de *Samantha Maxis*?", "TEORÍA / SIN CONFIRMAR",
          dur=3.8, x=.27, y=.30),
    caso("Treyarch no dice quién era", "sin_resolver", "La mujer de ceniza", "Sin nombre en el juego"),

    # ---------------- 6 · los dibujos de Arlington
    puesto("Número seis", 6, "Los dibujos de la Comadreja", "BLACK OPS 4 · BLOOD OF THE DEAD"),
    sil("Albert Arlington, la Comadreja", "arlington", "Albert Arlington", "La Comadreja", dur=4.2, lado="izq"),
    ficha("con una frase", "En la celda", "«*Who the hell are you?*»", "INTEL / BLOOD OF THE DEAD", dur=3.6, x=.73, y=.30),
    rel("En su historia, nunca lo había", "richtofen", "Richtofen", "Ultimis", dur=3.2, x=.78, y=.56),
    rel("nombraba a Nikolai", "nikolai", "Nikolai", "Ultimis", dur=3.0, x=.22, y=.56),
    rel("Ni el Kronorium sabe", "kronorium", "Kronorium", "Sin fecha del encuentro", dur=3.0, x=.78, y=.52),
    caso("La Comadreja, sí", "sin_resolver", "¿Cuándo los vio?", x=.30, y=.30),

    # ---------------- gracias3: Spiterman (la prueba que se borra)
    com("Spiterman cuenta que él", "UgwAIdog3f7zbqZ_kWB4AaABAg", dur=9.0, y=.34),
    mg_en(C.fallida("ARCHIVO BORRADO", "La única prueba"), "la única prueba siempre se borra", 2.4, "fallida prueba"),

    # ---------------- 5 · Arthur (Buried)
    puesto("En el cinco", 5, "Arthur, el gigante", "BLACK OPS 2 · BURIED"),
    sil("En Buried vive un gigante", "arthur", "Arthur", "El gigante de Buried", dur=4.2, lado="der"),
    pv("convertir un Max Ammo", "pu_max_ammo", "Max Ammo", dur=2.4, **_I2),
    pv("en un Insta-Kill", "pu_insta_kill", "Insta-Kill", dur=2.4, **_D2),
    pv("y hacer que la caja misteriosa", "mystery_box", "Caja misteriosa", dur=2.6, **_I2),
    rel("El Kronorium, la historia oficial", "kronorium", "Kronorium", "«Sirviente de un rey»", dur=3.4, x=.78, y=.52),
    caso("De dónde salió", "sin_resolver", "Arthur", "Origen desconocido", x=.30, y=.30),

    # ---------------- 4 · Shangri-La
    puesto("Número cuatro", 4, "Los soldados de Shangri-La", "BLACK OPS 1 · SHANGRI-LA"),
    pv("En el templo de Shangri-La", "shangri_mapa", "Shangri-La", dur=3.0, tam=320, **_D),
    pil([("group935", "Grupo 935"), ("kino_mapa", "Cápsulas como en Kino")],
        de="hay cadáveres de soldados", a=("El Kronorium no dice", -.1),
        marcas=["hay cadáveres de soldados", "Cápsulas de zombis"], nombre="shangri", x=.30, y=.56),
    mg_en(C.fallida("SIN INFORME", "Kronorium: ni una palabra"), "El Kronorium no dice", 2.6, "fallida kronorium"),
    caso("Una expedición entera muerta", "sin_resolver", "Grupo 935 en el templo", x=.70, y=.30),

    # ---------------- gracias4: MxReMex
    com("MxReMex recuerda que en", "UgwwNpEJO0RVaVE5qzZ4AaABAg", dur=6.0),
    pv("Es un manicomio, MxReMex", "verruckt_mapa", "Verrückt", dur=2.8, **_D2),

    # ---------------- 3 · la puerta de Kino (CITA: susurros)
    puesto("En el tres", 3, "La puerta de Kino", "BLACK OPS 3 · ZOMBIES CHRONICLES"),
    pv("Solo en la versión de Zombies", "z_chronicles", "Zombies Chronicles", dur=2.8, **_I2),
    mg_en(C.radio("ESCUCHA", "Detrás de la puerta marrón", "KINO DER TOTEN · CHRONICLES"), ("Y susurra. Escucha.", .3), 4.6, "radio susurros",
          x=.5, y=.22),
    ficha("La teoría más popular dice que es otro", "Teoría", "¿Otro *Maxis*? *Sin confirmar*.", "TEORÍA / KINO", dur=3.4, x=.73, y=.30),
    caso("En el teatro más famoso", "sin_resolver", "La puerta marrón", "No se abre", x=.30, y=.30),

    # ---------------- 2 · el canto de la grieta de Moon (CITA)
    puesto("Número dos", 2, "El canto de la Luna", "BLACK OPS 3 · ZOMBIES CHRONICLES"),
    pv("Junto a la grieta del exterior", "moon_mapa", "Moon", dur=3.0, tam=300, **_I),
    mg_en(C.radio("ESCUCHA", "La grieta de Moon", "MOON · CHRONICLES"), ("Escucha.#2", .3), 4.6, "radio ballena", x=.5, y=.22),
    mg(C.espejo("EL SONIDO DE LA GRIETA", ("2011", "Moon original", ["Sin sonido"], P("c_bo1")),
                ("2017", "Zombies Chronicles", ["Canto grave y largo"], P("z_chronicles")), centro="BLACK OPS 3"),
       de="Y ese sonido no estaba", a=("La teoría más popular habla", -.1), marcas=["Y ese sonido no estaba", "apareció en la versión"],
       nombre="espejo moon", y=.40),
    caso("Treyarch nunca lo explicó", "sin_resolver", "El canto de la grieta", x=.30, y=.30),

    # ---------------- 1 · el cuarto robot (C.abierto 2013 → 2026)
    puesto("Y el número uno", 1, "El cuarto robot de Origins", "BLACK OPS 2 · ORIGINS"),
    rel("Origins tiene tres robots", "robot_gigante", "Robots gigantes", "Freya · Odin · Thor", dur=3.6, x=.78, y=.52),
    mg_en(C.marcador("Cuarto robot", 300, "Derribado"), "hay un cuarto. Derribado", 3.0, "marcador cuarto", x=.55, y=.40),
    mg(C.linea("LOS ROBOTS DEL GRUPO 935", [("1", "Odin", ""), ("2", "Freya", ""), ("3", "Thor", ""), ("4", "Tyr", "Black Ops 7 · Totenreich")]),
       de="Según los planes del Grupo", a=("Pero ningún mapa", -.1),
       marcas=["eran cuatro: Odin", "Odin, Freya", "Freya, Thor", "Thor, y Tyr", "Y Tyr reaparece"], nombre="linea robots", y=.30),
    abierto("¿Quién derribó al cuarto robot?", 2013, de="Pero ningún mapa", a=("Expediente abierto", -.2),
            marcas=["Pero ningún mapa", "Un robot gigante en el suelo"], datos=("Mapas: 0 respuestas", "Intel: 0", "Kronorium: 0")),

    # ---------------- cierre: misterio 21 (Ashley) + meta + promo interna al final
    mg_en(C.sello("SIN RESOLVER", "EXPEDIENTE 141"), "Expediente abierto", 1.8, "sello cierre", x=.33, y=.42),
    com("Ashley jura que en Kino", "UgzxENj9HdVXErZM-gJ4AaABAg", dur=6.0, x=.36, y=.30),
    mg_en(C.contador(21, "", "EL MISTERIO", desde=20), "ese es el misterio veintiuno", 2.6, "contador 21", x=.70, y=.30),
    mg(C.meta_subs(532, 1000, titulo="META DEL EXPEDIENTE 141"), de="Del cuatrocientos cuarenta", a=("Y si quieres más", -.2),
       marcas=["Para monetizar el expediente", "Si te suscribes"], nombre="meta subs cierre", y=.30),
    ficha("los mejores salen en el siguiente", "El siguiente expediente", "Deja tu *número*: los mejores salen en el *siguiente*.",
          "INTEL / EXPEDIENTE 141", dur=3.4, x=.73, y=.70),
    pv("los veinte efectos Mandela", "promo_mandela_z", "20 efectos MANDELA de los Zombies", dur=3.6, tam=360, **_D),
    mg_en(C.logro("Retírate, soldado", "Expediente 141"), "Retírate, soldado", 2.6, "logro retirate", x=.5, y=.30),
]

PISTAS = [
    dict(sfx="cod_sello", en="Expediente ciento cuarenta", vol=.30),
    dict(sfx="cod_puesto", en="Número veinte", vol=.24),
    dict(sfx="cod_fallida", en="Cuando el reloj llega a cero", vol=.22),
    dict(sfx="cod_puesto", en="Número dieciocho", vol=.22),
    dict(sfx="cod_puesto", en="Número dieciséis", vol=.22),
    dict(sfx="cod_puesto", en="Número catorce", vol=.22),
    dict(sfx="cod_puesto", en="Número doce", vol=.22),
    dict(sfx="cod_fallida", en="Ninguna de las dos se puede", vol=.20),
    dict(sfx="cod_logro", en="Ese misterio, sí", vol=.22),
    dict(sfx="cod_puesto", en="Número diez", vol=.22),
    dict(sfx="cod_radio", en="Están terminadas", vol=.20),
    dict(sfx="cod_puesto", en="Número ocho", vol=.22),
    dict(sfx="cod_fallida", en="Nada de eso se enciende", vol=.20),
    dict(sfx="cod_puesto", en="Número seis", vol=.22),
    dict(sfx="cod_fallida", en="la única prueba siempre se borra", vol=.20),
    dict(sfx="cod_puesto", en="Número cuatro", vol=.22),
    dict(sfx="cod_fallida", en="El Kronorium no dice", vol=.20),
    dict(sfx="cod_puesto", en="Número dos", vol=.24),
    dict(sfx="cod_puesto", en="Y el número uno", vol=.26),
    dict(sfx="cod_sello", en="Expediente abierto", vol=.28),
    dict(sfx="cod_logro", en="Si te suscribes", vol=.22),
]
