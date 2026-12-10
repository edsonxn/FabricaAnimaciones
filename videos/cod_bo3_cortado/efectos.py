# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Los 20 secretos CORTADOS de Black Ops 3 Zombies» (SECUENCIA YT, Expediente 141, 9-dic-2026).
Plantilla: videos/cod_zombies_eliminado/efectos.py (kit nucleo/mg_cod.py + peg_estilos/peg_anim/presenta, tema «cod»).
MG NUEVOS de este guion (R48): `C.nota_dev` (documento interno filtrado REHECHO: cierra los puestos con «los documentos»),
`C.calendario` (tablero maya de 108 gemas, p19), `C.ensamblaje` (traje de poder pieza a pieza, p02) y `C.afinidad`
(dos Siervos: canto, ataque combinado y luto; GANCHO).
Citas (post): lo que se OYE es sfx/s_*.mp3 (recortes medidos con _citas.py, Whisper) en PISTAS voz=True, al acabar la frase.
Los clips se recortan con guion.SECUENCIA["recorte_por"] (hojas medios_01-05 revisadas 9-dic).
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



# ------------------------------------------------------------------ MG nuevos de este guion (9-dic-2026, R48)
def nota(titulo, lineas, de, a, marcas, dlc="", resalta=(), sello="CORTADO", x=.68, y=.46, cabecera="NOTA DE DESARROLLO"):
    """DOCUMENTO INTERNO FILTRADO rehecho (`C.nota_dev`): una línea por marca; la marca n estampa el sello."""
    return dict(tipo="mg", fn=C.nota_dev(titulo, lineas, cabecera=cabecera, dlc=dlc, resalta=resalta, sello=sello), de=de, a=a,
                marcas=list(marcas), x=x, y=y, sale=.35, nombre="MG nota " + titulo, ver=3.0)


CAMARA = {}   # los clips se recortan con guion.SECUENCIA["recorte_por"] (CAMARA solo mueve FOTOS)

FX = [
    # ---------------- gancho (0-30 s): la mejor animación del video = los dos Siervos (C.afinidad)
    rel("Esta arma está viva", "apoticon", "Siervo Apoticón", "Shadows of Evil", dur=3.4, x=.24, y=.52),
    ficha("Tiene nombre, y te habla", "Arma maravilla", "Tiene *nombre* y te *habla*.", "INTEL / SHADOWS OF EVIL", dur=3.0, x=.74),
    mg_en(C.sello("FILTRADO", "DOCUMENTOS INTERNOS"), "según los documentos internos", 2.4, "sello filtrado", x=.30, y=.40),
    mg(C.afinidad(P("apoticon_retrato"), ("PORTADOR 1", "PORTADOR 2")), de="Si dos jugadores la llevaban", a=("No es lo único", -.05),
       marcas=["canto de apareamiento", ("canto de apareamiento", 1.0), "Y si uno moría"], nombre="afinidad gancho", y=.44),
    pv("Una Caja Misteriosa que te tragaba", "mystery_box", "¿La caja te traga?", dur=2.4, tam=300, **_I),
    ficha("Un traje de combate que bajaba", "Traje de combate", "Bajaba del cielo, *pieza a pieza*.", "INTEL / GOROD KROVI", dur=2.8, x=.74),
    mg_en(C.objetivo("¿Una gallina?", "En el último mapa de la saga"), "Y una gallina", 2.4, "objetivo gallina", x=.30, y=.82),

    # ---------------- intro_b
    mg_en(C.sello("CLASIFICADO", "EXPEDIENTE 141"), "Expediente ciento", 2.2, "sello", x=.33, y=.42),
    mg_en(C.contador(20, "SECRETOS", "CORTADOS DE BLACK OPS 3 ZOMBIES"), "Veinte secretos cortados", 2.6, "contador veinte", x=.70, y=.30),
    pv("de los Zombies de Black Ops", "c_bo3", "Black Ops III · 2015", dur=2.4, tam=260, **_I),
    ficha("Documentos de desarrollo filtrados", "Fuentes", "Documentos *filtrados*, versiones *alfa* y archivos del juego.",
          "INTEL / EXPEDIENTE 141", dur=3.6, x=.73),
    mg_en(C.objetivo("Nada de esto lo jugaste", "Lo que se quedó fuera del disco"), "Nada de esto lo jugaste", 2.4, "objetivo nada",
          x=.30, y=.82),
    pv("Empezamos en Morg City", "shadows_evil", "Morg City · Shadows of Evil", dur=2.6, tam=320, **_D),

    # ---------------- 20 · la caja que te tragaba
    puesto("Número veinte", 20, "La caja que te tragaba", "SHADOWS OF EVIL · MORG CITY"),
    pv("la Caja Misteriosa iba a ser", "mystery_box", "Caja Misteriosa", dur=2.8, tam=300, **_I),
    ficha("En el arte conceptual", "Arte conceptual", "La caja se abre *como una boca*.", "INTEL / SHADOWS OF EVIL", dur=3.4, x=.73),
    nota("La Caja Misteriosa", ["La caja puede comerse al jugador.", "Lo manda 10 segundos a una dimensión de bolsillo.",
                                "Después, lo escupe."],
         de="Y una nota de desarrollo", a=("En el juego final, la caja", -.05),
         marcas=["la caja podía comerse", "y mandarlo diez segundos", "Después, te escupía", ("Después, te escupía", 1.0)],
         dlc="SHADOWS OF EVIL", resalta=(1,)),
    mg_en(C.contador(950, "PUNTOS", "LO ÚNICO QUE SE TRAGA HOY"), "novecientos cincuenta puntos", 2.8, "contador 950", x=.70, y=.30),

    # ---------------- 19 · calendario maya (C.calendario)
    puesto("En el diecinueve", 19, "Calendario maya", "SHADOWS OF EVIL · MORG CITY"),
    mg(C.calendario(108, 3, 0, lado=560), de="Un tablero de piedra", a=("Rhp escribió", -.1),
       marcas=["repartidas en tres", ("repartidas en tres", .9), ("repartidas en tres", 1.8), "salió con cero"],
       nombre="calendario maya", x=.74, y=.50),
    ficha("La recompensa", "Recompensa", "Un deslizamiento que *mata de un golpe* y suelta una onda de choque.",
          "INTEL / DISEÑO ORIGINAL", dur=4.2, x=.27, y=.30),
    mg_en(C.logro("Daño permanente", "Repetible"), "para ganar daño permanente", 2.6, "logro daño", x=.27, y=.80),

    # ---------------- gracias1: Rhp + Daniel
    com("Rhp escribió", "Ugw_DV8VlqUJrG3wSTx4AaABAg", dur=9.4),
    mg_en(C.contador(336, "", "SUSCRIPTOR N.º"), "trescientos treinta y seis", 2.6, "contador 336", x=.74, y=.70),
    com("Y Daniel ya se vio", "Ugy-VJlGEFZqyqu9Mdp4AaABAg", dur=8.6, x=.36, y=.32),
    mg_en(C.logro("Maratón completado", "Todos los videos del canal"), "Daniel, aquí tienes uno más", 2.8, "logro daniel", x=.5, y=.82),

    # ---------------- 18 · Li'l Arnies en frascos
    puesto("Número dieciocho", 18, "Li'l Arnies en frascos", "SHADOWS OF EVIL"),
    rel("es una granada", "lil_arnie", "Li'l Arnie", "Granada · versión final", dur=3.8, x=.22, y=.54),
    nota("Li'l Arnie", ["Cazarlos como en el juego de golpear topos.", "Guardarlos en un frasco de cristal.",
                        "Al lanzarlo, el frasco se rompe y escapa."],
         de="En la nota de desarrollo", a=("En el diecisiete", -.05),
         marcas=["como en el juego de golpear", "y guardarlos en un frasco", "Al lanzarlo", "Una granada con fecha"],
         dlc="SHADOWS OF EVIL", resalta=(1,)),

    # ---------------- 17 · Ray Gun Mark III (post: Dempsey)
    puesto("En el diecisiete", 17, "Un reencuentro que nunca pasó", "GOROD KROVI → REVELATIONS"),
    pv("el arma maravilla de Gorod", "raygun3", "Ray Gun Mark III", dur=3.0, tam=320, **_D),
    pv("iba a volver en Revelations", "revelations", "Revelations · el último mapa", dur=2.6, tam=280, **_I),
    mg_en(C.fallida("NO VOLVIÓ", "Mark III · Revelations"), "No volvió", 1.8, "fallida mark3"),
    pv("están la Ray Gun y", "raygun", "Ray Gun", dur=2.2, **_I2),
    pv("y la Mark Dos", "raygun2", "Ray Gun Mark II", dur=2.2, **_D2),
    pv("Pero Dempsey dejó grabado", "dempsey_p", "«Tank» Dempsey", dur=3.0, tam=320, **_I),
    mg_en(C.radio("DEMPSEY · ARCHIVO DE VOZ", "Para la Mark III."), ("Escucha|fin", -.4), 3.6, "radio dempsey", x=.5, y=.20),

    # ---------------- 16 · dificultades y trajes (clips del menú pre-alfa)
    puesto("Número dieciséis", 16, "Dificultades y trajes", "BLACK OPS 3 · PRE-ALFA"),
    nota("Menú de Zombies", ["Dificultad: Superviviente.", "Dificultad: Cazador.", "Dificultad: Exterminador.",
                             "Trajes por experiencia."],
         de="el menú de Zombies tenía", a=("En ese menú", -.05),
         marcas=["Superviviente", "Cazador", "Exterminador", "Y trajes para tus", ("Y trajes para tus", 1.2)],
         cabecera="VERSIÓN PRE-ALFA", dlc="MENÚ", resalta=(3,), sello=None, x=.30, y=.46),
    pv("Nero todavía se llamaba", "nero", "Nero «Blackstone»", dur=3.4, tam=340, **_D),
    pv("volvieron en Black Ops", "c_bo4", "Black Ops 4 · 2018", dur=2.4, tam=240, **_I),
    mg_en(C.fallida("LOS TRAJES, NO", "Black Ops 3 · una sola dificultad"), "Los trajes, no", 2.0, "fallida trajes"),

    # ---------------- 15 · munición cortada
    puesto("En el quince", 15, "Munición cortada", "PACK-A-PUNCH · BLACK OPS 3"),
    pv("nunca llegó al", "pap", "Pack-a-Punch", dur=2.6, tam=300, **_D),
    ficha("salió con cinco municiones", "En el juego", "*5* municiones: fuego, rayo, fuegos artificiales, muro de viento y aliado.",
          "INTEL / VERSIÓN FINAL", dur=6.0, x=.27, y=.30),
    nota("Municiones nuevas", ["Disco Inferno: los zombis bailan.", "Dead Paint.", "Skymall.", "Honey Business: abejas."],
         de="En los documentos había más", a=("Christian escribió", -.1),
         marcas=["Disco Inferno", "Dead Paint", "Skymall", ("Skymall", 1.0), "Lo único que quedó"], dlc="PACK-A-PUNCH", resalta=(3,)),

    # ---------------- crit1: Christian + Luis (burla)
    com("Christian escribió", "UgxXVp5xBvfeFKEgQZd4AaABAg", dur=7.2),
    mg_en(C.descifra("MANUELA", "MANDELA", "CORRIGIENDO", "Manuela es la vecina"), "es la vecina", 3.0, "descifra mandela",
          x=.70, y=.70),
    mg_en(C.descifra("ECHOS", "HECHOS", "ORTOGRAFÍA", "con hache"), "Y hechos lleva hache", 2.6, "descifra hechos", x=.70, y=.70),
    mg_en(C.logro("Ahorcado", "Juego recomendado para Christian"), "al ahorcado", 2.4, "logro ahorcado", x=.5, y=.82),
    com("Y Luis dice", "Ugzmad2kSfVvPXVtJPB4AaABAg", dur=6.4),
    pv("la Torre Eiffel de la miniatura", "eiffel", "Puesto 3 · París", dur=3.0, tam=260, **_D),
    mg_en(C.fallida("TE FUISTE EN EL 4", "La Torre Eiffel salía en el 3"), "te fuiste en el cuatro", 2.4, "fallida luis"),

    # ---------------- 14 · el jardín asesino
    puesto("Número catorce", 14, "El jardín asesino", "ZETSUBOU NO SHIMA"),
    pv("En la isla japonesa", "zns", "Zetsubou No Shima", dur=2.6, tam=320, **_I),
    nota("Trampa del jardín", ["Tanques de 115 líquido.", "Aspersores sobre un jardín.", "Brotan plantas carnívoras gigantes."],
         de="Pero los documentos describen", a=("Hoy el invernadero", -.05),
         marcas=["tanques de ciento quince", "aspersores sobre", "plantas carnívoras", "Se comían a los zombis"],
         dlc="ZETSUBOU NO SHIMA", resalta=(2,)),
    mg_en(C.objetivo("Mucho más aburrido", "Hoy: solo plantas"), "Mucho más aburrido", 2.4, "objetivo aburrido", x=.30, y=.82),

    # ---------------- 13 · botas para las paredes
    puesto("En el trece", 13, "Botas para las paredes", "DER EISENDRACHE"),
    pv("el castillo. Los documentos", "de", "Der Eisendrache", dur=2.6, tam=320, **_I),
    nota("Botas absorbentes", ["Pisas un charco de 115.", "Corres por las paredes un rato.", "Caminos de escombros que se arman solos."],
         de="Los documentos hablan de unas botas", a=("De eso quedó", -.05),
         marcas=["pisabas un charco", "y podías correr", "Y de caminos de escombros", ("se armaban solos", .6)],
         dlc="DER EISENDRACHE", resalta=(1,)),
    ficha("Míralo bien", "Puente roto", "Flota junto al inicio: el *fantasma* de un camino.", "INTEL / DER EISENDRACHE", dur=4.0, x=.73),

    # ---------------- 12 · el Pack-a-Punch de Frankenstein
    puesto("Número doce", 12, "El Pack-a-Punch de Frankenstein", "DER EISENDRACHE"),
    pv("el Pack-a-Punch se arma", "pap", "Pack-a-Punch", dur=2.6, tam=280, **_I),
    pv("En el castillo, el Pack-a-Punch", "eisendrache", "El castillo", dur=2.4, tam=300, x=.80, y=.30),
    nota("Pack-a-Punch · plan original", ["Juntar cinco piezas.", "Una, dentro del tranvía.", "Elevador al tejado.",
                                          "Un rayo despierta la máquina."],
         de="El plan original", a=("Y el villano de ese castillo", -.05),
         marcas=["juntar cinco piezas", "una de ellas dentro", "subir en elevador", "y que un rayo", ("despertara la máquina", .5)],
         dlc="DER EISENDRACHE", resalta=(3,), sello="CAMBIADO"),
    pv("no iba a ser", "groph", "Doctor Groph", dur=3.0, tam=320, **_I),
    pv("Groph se quedó con el papel", "groph", "Se quedó el papel", dur=2.2, **_D2),
    ficha("Iba a ser otro doctor", "Villano original", "El *doctor Schuster*.", "INTEL / DER EISENDRACHE", dur=3.2, x=.73),
    mg_en(C.radio("DR. SCHUSTER", "Sin una sola línea."), "Y Schuster, ni con la radio", 2.8, "radio schuster", x=.5, y=.20),

    # ---------------- gracias2: Flex
    com("Flex añade", "Ugy1rnl5bDfQ1hIUzvd4AaABAg", dur=7.6),
    pv("el teatro acabó siendo", "kino", "Kino der Toten", dur=2.8, tam=280, **_D),
    mg_en(C.contador(3, "MAPAS", "PACK 4 DE WORLD AT WAR"), "tres mapas, un teatro", 3.0, "contador 3 mapas", x=.70, y=.30),
    pv("una costa y París", "eiffel", "París", dur=2.0, **_I2),

    # ---------------- 11 · dimensión paralela
    puesto("En el once", 11, "Una dimensión paralela", "REVELATIONS"),
    mg(C.espejo("Salas duplicadas", ("Jugador 1", "Dimensión A", ["Lo que haces aquí…"], P("revelations")),
                ("Jugador 2", "Dimensión B", ["…él lo ve como fantasma"], P("revelations_bo3")), "LA MISMA SALA"),
       de="Salas duplicadas", a=("Y allí, los zombis", -.05), marcas=["Salas duplicadas", "el otro lo veía"], nombre="espejo salas", y=.50),
    mg_en(C.contador(10, "RONDAS", "POR DELANTE EN LA OTRA DIMENSIÓN"), "diez rondas por delante", 2.6, "contador 10 rondas",
          x=.70, y=.30),
    pv("Los Apoticones del cielo", "apothicon", "Apoticón", dur=2.8, tam=320, **_I),
    nota("Apoticones del cielo", ["Macho y hembra.", "Arpón con piezas de cuatro islas.", "Cruzas por su cuerda, como tirolesa."],
         de="también iban a tener macho", a=("En el juego final, los Apoticones", -.05),
         marcas=["macho y hembra", "con un arpón", "y luego cruzabas", ("como en una tirolesa", .6)], dlc="REVELATIONS", resalta=(2,)),
    pv("los Apoticones solo pasan", "apoticon", "Pasan volando", dur=2.6, tam=300, **_D),
    mg_en(C.objetivo("No son los únicos", "Sigue en el número uno"), "Y no son los únicos", 2.6, "objetivo genero", x=.30, y=.82),

    # ---------------- 10 · crías de dragón
    puesto("Número diez", 10, "Crías de dragón", "GOROD KROVI · STALINGRADO"),
    pv("los dragones son de verdad", "gk", "Gorod Krovi", dur=2.8, tam=320, **_D),
    nota("Trampa de crías", ["Un faro atrae al enjambre.", "Las crías lo despedazan todo.", "Fuego del dragón: munición de magma."],
         de="Y los documentos tenían una trampa", a=("se quedó hijo único", -.15),
         marcas=["un faro que atraía", "que despedazaban", "El fuego del dragón", "Las crías nunca nacieron"],
         dlc="GOROD KROVI", resalta=(0,)),
    mg_en(C.fallida("NUNCA NACIERON", "El dragón, hijo único"), "se quedó hijo único", 1.8, "fallida crias"),

    # ---------------- gracias3: John + Aron
    com("John dice", "UgycsqNxgYEsrVi9N2F4AaABAg", dur=6.4),
    com("Y Aron, que tarde", "Ugx-nRajzhkGvb_QIfN4AaABAg", dur=4.6, x=.36, y=.32),
    mg_en(C.objetivo("Profecía anotada", "Aron · expediente abierto"), "anotamos la profecía", 2.4, "objetivo profecia", x=.30, y=.82),
    mg_en(C.contador(1000000, "", "EL VIDEO DEL MILLÓN"), "sales en el video del millón", 2.4, "contador millon", x=.70, y=.30),

    # ---------------- 9 · la gallina (post: s_gallina)
    puesto("En el nueve", 9, "La gallina", "REVELATIONS"),
    mg_en(C.contador(20, "SONIDOS", "CACAREOS Y ALETEOS · ARCHIVOS"), "y una veintena de sonidos", 3.0, "contador gallina", x=.70, y=.30),
    pv("como el de la araña de Zetsubou", "zns", "Cebo de araña · Zetsubou No Shima", dur=2.8, tam=280, **_I),
    pv("mezclado con la gallina de Dead", "dead_ops", "Dead Ops Arcade", dur=2.8, tam=320, **_D),
    pv("del portal de Kino", "kino", "Portal de Kino", dur=2.6, tam=260, **_I),
    mg_en(C.radio("GALLINA · ARCHIVOS DE REVELATIONS", "Nunca sonó en el mapa."), ("de los archivos|fin", -.4), 4.6,
          "radio gallina", x=.5, y=.20),

    # ---------------- 8 · el escudo equivocado
    puesto("Número ocho", 8, "El escudo equivocado", "REVELATIONS"),
    pv("aparecía el Escudo Cohete", "rocket_shield", "Escudo Cohete · Der Eisendrache", dur=3.2, tam=300, **_I),
    pv("lo cambiaron por el", "fafnir", "Guard of Fafnir · Gorod Krovi", dur=3.2, tam=300, **_D),
    mg_en(C.objetivo("Cambiaron el trozo", "Un mapa hecho de trozos"), "Y aun así, cambiaron", 2.4, "objetivo trozo", x=.30, y=.82),

    # ---------------- p08b: Titerito
    com("Titerito recuerda", "UgwVnRxW3puo-E-nr0Z4AaABAg", dur=7.0),
    pv("se llama Nightmares", "nightmares", "Nightmares · Black Ops 3", dur=3.0, tam=300, **_D),
    ficha("Aquí solo entra", "La regla", "Solo entra lo que *nunca jugaste*.", "INTEL / EXPEDIENTE 141", dur=3.2, x=.73),

    # ---------------- 7 · arañas de los árboles
    puesto("En el siete", 7, "Arañas de los árboles", "ZETSUBOU NO SHIMA"),
    pv("las arañas salen de agujeros", "spider", "Araña · Zetsubou No Shima", dur=2.8, tam=320, **_I),
    nota("Arañas", ["Bajan por su hilo desde los árboles.", "Te envuelven en un capullo.", "Huevos y una araña madre."],
         de="En los documentos, bajaban", a=("Número seis", -.05),
         marcas=["bajaban por su hilo", "Podían envolverte", "Y había huevos", "Si odias las arañas"],
         dlc="ZETSUBOU NO SHIMA", resalta=(1,)),

    # ---------------- 6 · los arcos
    puesto("Número seis", 6, "Los arcos del castillo", "DER EISENDRACHE → REVELATIONS"),
    pv("Revelations recicla", "revelations_bo3", "Revelations", dur=2.6, tam=300, **_D),
    rel("el soporte de los arcos", "arcos", "Ira de los Ancestros", "De adorno: no hace nada", dur=3.8, x=.22, y=.54),
    aba([("wolf_bow", "Arco del lobo"), ("arcos", "Arco base")], de="los cuatro arcos elementales", a=("contra el Hombre Sombra", -.05),
        marcas=["los cuatro arcos", "ganados en peleas"], nombre="arcos", x=.30),
    pv("contra el Hombre Sombra", "shadowman", "Hombre Sombra", dur=2.8, tam=300, **_D),
    mg_en(C.fallida("PERDIDOS EN EL VIAJE", "Se quedó el soporte"), "Los arcos se perdieron", 2.0, "fallida arcos"),

    # ---------------- gracias4: Emilio + Dark
    com("Emilio, nuevo en el canal", "UgxY-hPxqeShRRJ-q854AaABAg", dur=7.0),
    pv("en Black Ops 2 la culpa", "c_bo2", "Black Ops 2 · 2012", dur=2.0, tam=240, x=.80, y=.30),
    pv("no es solo de Maxis", "maxis", "Maxis", dur=2.4, **_I2),
    pv("Richtofen también la tiene", "richtofen", "Richtofen", dur=2.4, **_D2),
    mg_en(C.sello("CULPABLES", "NADIE ES INOCENTE"), "nadie es inocente", 2.0, "sello culpables", x=.50, y=.42),
    com("Y Dark asegura", "Ugz-1tZmU2C_qrhpqpZ4AaABAg", dur=6.0),
    pil([("c_cw", "Cold War"), ("c_bo6", "Black Ops 6"), ("c_bo7", "Black Ops 7")], de="sabe que Cold War", a=("Tranquilo, Dark", -.1),
        marcas=["sabe que Cold War", "Black Ops 6", "Black Ops 7"], nombre="exiliados", x=.80, y=.62, tam=260),
    pv("Hoy es Black Ops", "c_bo3", "Black Ops 3", dur=2.8, tam=260, **_D),
    mg_en(C.objetivo("Zona segura", "Black Ops 3"), "estás en zona segura", 2.2, "objetivo zona segura", x=.30, y=.82),

    # ---------------- 5 · la Arena Oscura
    puesto("En el cinco", 5, "La Arena Oscura", "REVELATIONS · KINO DER TOTEN"),
    pv("por una grieta", "kino", "Kino der Toten · en sombras", dur=2.6, tam=280, **_I),
    nota("Arena Oscura", ["Runas: luz, fuego, electricidad.", "Arma, sombra y sangre.", "Si tardaba, la arena se volvía mortal."],
         de="Un jugador hacía desafíos", a=("El resto, a oscuras", -.05),
         marcas=["desafíos de runas", "arma, sombra y sangre", "Si tardaba", "Algo de su arte"], dlc="REVELATIONS", resalta=(2,)),
    mg_en(C.objetivo("Lo que quedó", "Su arte, en la pelea final"), "El resto, a oscuras", 2.2, "objetivo arena", x=.30, y=.82),

    # ---------------- 4 · Morg City por los tejados
    puesto("Número cuatro", 4, "Morg City por los tejados", "SHADOWS OF EVIL"),
    ficha("tejados por donde caminar", "Maquetas", "Tejados en *dos barrios*, canales jugables y *tres túneles* de metro.",
          "INTEL / VERSIÓN ALFA", dur=6.0, x=.73),
    pv("la ciudad de Shadows", "shadows_evil", "Morg City", dur=2.6, tam=280, **_I),
    nota("Nota de desarrollo", ["Esta sección está cortada.", "El jugador entrará por una puerta de portal oculto."],
         de="Una nota de desarrollo lo deja", a=("Y quedó una pista", -.05),
         marcas=["esta sección está cortada", "el jugador entrará", ("puerta de portal oculto", .5)], dlc="SHADOWS OF EVIL", resalta=(0,)),
    dict(tipo="zoom", de=("hay paredes invisibles", -1.0), a=("hay paredes invisibles", 5.8), cuanto=1.22, entra=6.4, sale=.4, cx=.05, cy=.05),  # 081 es imagen fija: que se mueva
    ficha("hay paredes invisibles", "La pista", "*Paredes invisibles* donde la alfa tenía barreras de madera.", "INTEL / VERSIÓN ALFA", dur=4.6, x=.73),

    # ---------------- 3 · el Hombre Sombra gigante
    puesto("En el tres", 3, "El Hombre Sombra gigante", "REVELATIONS"),
    pv("al Hombre Sombra lo vences", "shadowman", "Hombre Sombra", dur=2.8, tam=300, **_I),
    mg(C.linea("La gran pascua", [("FASE 1", "En el juego", "Pelea corta"), ("FASE 2", "Cortada", "Gigante junto a una isla"),
                                  ("FASE 3", "Cortada", "Súper Pack-a-Punch")], h=400),
       de="eso era solo la primera fase", a=("del doctor Monty", -.05),
       marcas=["eso era solo la primera fase", "Después surgía una versión gigante", "La recompensa iba"], nombre="linea pascua", y=.30),
    pv("del doctor Monty", "monty", "Doctor Monty", dur=2.6, tam=300, **_D),
    mg_en(C.fallida("SOLO LA PRIMERA FASE", "El final de la saga"), "El final de toda la saga", 2.4, "fallida pascua"),

    # ---------------- 2 · traje de poder (C.ensamblaje)
    puesto("Número dos", 2, "Un traje de poder", "GOROD KROVI · STALINGRADO"),
    ficha("los mechs rusos son enemigos", "En el juego", "Los *mechs* rusos son enemigos.", "INTEL / GOROD KROVI", dur=3.0, x=.27, y=.30),
    mg(C.ensamblaje(["Casco", "Peto", "Cañón de rayos", "Lanzamisiles"], w=820, h=740), de="Juntabas el casco",
       a=("Lo recortaron", -.05), marcas=["el casco", "el peto", "un cañón de rayos", "y un lanzamisiles", "Funcionaba con diésel"],
       nombre="traje de poder", x=.70, y=.50),
    ficha("tenía mejoras como", "Mejoras", "*Puñetazo cohete* y gancho.", "INTEL / DOCUMENTOS", dur=3.2, x=.24, y=.30),
    mg_en(C.objetivo("Obligatorio", "Para vencer al dragón"), "era obligatorio para vencer", 2.4, "objetivo dragon", x=.27, y=.82),
    mg_en(C.fallida("RECORTADO", "Traje de poder · Gorod Krovi"), "Lo recortaron", 2.2, "fallida traje"),

    # ---------------- 1 · el arma que se enamoraba (post: s_apoticon)
    puesto("Y el número uno", 1, "El arma que se enamoraba", "SHADOWS OF EVIL"),
    rel("El Siervo Apoticón", "apoticon", "Siervo Apoticón", "Arma maravilla viva", dur=3.8, x=.24, y=.52),
    ficha("En cada partida tiene", "Siervo", "Un *nombre distinto* en cada partida.", "INTEL / SHADOWS OF EVIL", dur=3.4, x=.73),
    mg_en(C.radio("SIERVO APOTICÓN", "Su propio idioma."), ("propio idioma. Así|fin", -.3), 6.6, "radio siervo", x=.5, y=.20),

    # ---------------- 1b · lo que decían los documentos
    nota("Siervo Apoticón", ["Género: dos, y uno de atracción.", "Canto de apareamiento entre portadores.", "Ataques combinados.",
                             "Luto si muere el otro portador."],
         de="En los documentos iba mucho", a=("La mejora era", -.05),
         marcas=["Tenía género", "se llamaban con un canto", "y combinaban sus ataques", "guardaba luto", ("guardaba luto", .6)],
         dlc="SHADOWS OF EVIL", resalta=(1, 3)),
    ficha("La mejora era colgarla", "Mejora", "Colgarla en un *capullo* y darle un *corazón de Margwa*.", "INTEL / DOCUMENTOS",
          dur=4.4, x=.73),
    pv("el corazón de un Margwa", "margwa", "Margwa", dur=2.8, tam=300, **_I),
    mg_en(C.objetivo("Corazón de Margwa", "No sirve para nada"), "aparece un corazón", 3.0, "objetivo corazon margwa", x=.30, y=.82),
    mg_en(C.contador(2015, "", "AHÍ DESDE", desde=2000), "Lleva ahí desde", 2.6, "contador 2015", x=.70, y=.30),
    mg_en(C.objetivo("Misterio resuelto", "Era para el Siervo"), "Ahora ya sabes", 2.4, "objetivo corazon", x=.30, y=.82),

    # ---------------- cierre: pregunta de @operacionandroid5345 + promo interna al final
    mg_en(C.sello("CERRADO", "EXPEDIENTE 141"), "Expediente cerrado", 1.8, "sello cerrado", x=.33, y=.42),
    mg_en(C.contador(20, "COSAS", "QUE NUNCA TE DEJÓ JUGAR"), "Veinte cosas que Black Ops", 2.8, "contador cierre", x=.70, y=.30),
    com("Operación Android dice", "UgzTUOU5PMPQSMeVlod4AaABAg", dur=7.0),
    pv("Samantha anunciar", "samantha", "Samantha", dur=2.6, **_D2),
    pv("la Fire Sale en el Kino", "firesale", "Fire Sale", dur=2.6, **_I2),
    mg_en(C.objetivo("¿Alguien tiene el clip?", "Kino de Wii · Fire Sale"), "Si alguien tiene el clip", 3.0, "objetivo wii", x=.30, y=.82),
    ficha("Todos los comentarios se leen", "Expediente 142", "Los mejores comentarios salen en el *siguiente*.", "INTEL / EXPEDIENTE 141", dur=3.6, x=.73),
    pv("las veinte cosas eliminadas", "promo_eliminado", "20 cosas ELIMINADAS de los Zombies", dur=3.4, tam=340, **_D),
    mg_en(C.logro("Suscríbete", "Retírate, soldado"), "Suscríbete", 2.6, "logro suscribete", x=.5, y=.30),
]

PISTAS = [
    dict(sfx="cod_sello", en="según los documentos internos", vol=.24),
    dict(sfx="cod_sello", en="Expediente ciento", vol=.30),
    dict(sfx="cod_puesto", en="Número veinte", vol=.24),
    dict(sfx="cod_puesto", en="Número dieciocho", vol=.22),
    dict(sfx="cod_fallida", en="No volvió", vol=.22),
    dict(sfx="cod_puesto", en="Número dieciséis", vol=.22),
    dict(sfx="cod_fallida", en="Los trajes, no", vol=.20),
    dict(sfx="cod_logro", en="al ahorcado", vol=.22),
    dict(sfx="cod_fallida", en="te fuiste en el cuatro", vol=.22),
    dict(sfx="cod_puesto", en="Número catorce", vol=.22),
    dict(sfx="cod_puesto", en="Número doce", vol=.22),
    dict(sfx="cod_radio", en="Y Schuster, ni con la radio", vol=.20),
    dict(sfx="cod_puesto", en="Número diez", vol=.22),
    dict(sfx="cod_puesto", en="Número ocho", vol=.22),
    dict(sfx="cod_puesto", en="Número seis", vol=.22),
    dict(sfx="cod_fallida", en="Los arcos se perdieron", vol=.20),
    dict(sfx="cod_puesto", en="Número cuatro", vol=.22),
    dict(sfx="cod_fallida", en="El final de toda la saga", vol=.22),
    dict(sfx="cod_puesto", en="Número dos", vol=.24),
    dict(sfx="cod_fallida", en="Lo recortaron", vol=.22),
    dict(sfx="cod_puesto", en="Y el número uno", vol=.26),
    dict(sfx="cod_sello", en="Expediente cerrado", vol=.28),
    dict(sfx="cod_logro", en="Suscríbete", vol=.20),
    # ---- SONIDOS NOMBRADOS (regla 31-oct-2026): la voz los anuncia y se oyen en el hueco (post), a nivel de voz
    dict(sfx="s_dempsey", en=("Escucha|fin", .15), vol=1.0, voz=True),
    dict(sfx="s_gallina", en=("de los archivos|fin", .15), vol=1.0, voz=True),
    dict(sfx="s_apoticon", en=("propio idioma. Así|fin", .15), vol=1.0, voz=True),
]
