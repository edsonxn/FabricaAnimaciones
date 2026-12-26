# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Los 20 secretos más PERTURBADORES de los Zombies de CoD» (SECUENCIA YT, Expediente 141, 25-dic-2026).
Plantilla: videos/cod_easter_eggs/efectos.py (kit nucleo/mg_cod.py + mg_expediente.py + peg_estilos/peg_anim, tema «cod»).
MG NUEVOS (§R48, mg_cod.py sección 25-dic): `C.cinta` (gancho y p01 Sophia, p08 Banana, p06 Der Riese), `C.censurado` (p20, p10, p14),
`C.linterna` (p18 maniquí), `C.ciclo` (p05, p04), `C.pulso` (p03, p01b). Del Ajolote: `X.anuncio` y `X.cierre`.
SIN Atlas (decisión en ESTADO.md). Las 4 citas suenan ORIGINALES por PISTAS (sfx/cita_*.wav) en los huecos «post».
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
    return dict(tipo="mg", fn=FIC(titulo, texto, tipo, ancho=ancho), en=en, dur=dur, x=x, y=y, sale=.35,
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


def cam(en, slug, nombre=None, dur=3.2, x=.16, y=.66, tam=380, foco=(.5, .3, 1.6)):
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
    return peg(en, "com_" + cid, "", dur=dur, x=x, y=y, tam=880, giro=giro)


_D, _I = dict(x=.80, y=.46), dict(x=.18, y=.46)          # 19-dic (revisión fx): a .62-.64 pisaban el HUD de abajo
_I2, _D2 = dict(x=.18, y=.40, tam=420), dict(x=.80, y=.40, tam=420)   # y tapaban «EXPEDIENTE n/20» del puesto (y .80)
CAMARA = {}


import mg_expediente as X


# 26-dic (revisión de fx hoja, §R72): piezas chicas de mg_cod a mayor tamaño y sellos con placa
def _denso(fn0):
    """Panel casi opaco: sube la transparencia de la placa (no la del borde difuminado) para que el texto se lea sobre clip claro."""
    import cv2
    import numpy as np
    def fn(dt, dur, marcas):
        a = fn0(dt, dur, marcas).copy()
        k = min(1.0, dt / .35, max(0.0, dur - dt) / .35)                 # respeta la entrada y la salida
        al = a[..., 3].astype("f4") / 255
        cer = cv2.morphologyEx(al, cv2.MORPH_CLOSE, np.ones((9, 3), "u1"))    # la placa del kit trae líneas de barrido huecas: se rellenan
        hue = (cer - al) > .12
        a[hue, :3] = (12, 11, 10)
        al = np.where(hue, cer, al)
        a[..., 3] = (255 * np.where(al > .25, al + (np.maximum(al, .93) - al) * k, al)).astype("u1")
        return a
    return fn


def OBJ(*a, **k): return _denso(X.legible("objetivo", *a, k=1.42, **k))
def LOGRO(*a, **k): return _denso(X.legible("logro", *a, k=1.45, **k))
def CONT(*a, **k): return _denso(X.legible("contador", *a, k=1.3, **k))
def FIC(*a, **k): return _denso(X.legible("ficha", *a, k=1.42, **k))
def D_pulso(*a, **k): return _denso(C.pulso(*a, **k))
def D_ciclo(*a, **k): return _denso(C.ciclo(*a, **k))
def D_linea(*a, **k): return _denso(X.legible("linea", *a, w=1120, h=330, k=1.5, **k))
def D_meta_subs(*a, **k): return _denso(C.meta_subs(*a, **k))
def D_cinta(*a, **k): return _denso(C.cinta(*a, **k))
def SE(*a, **k): return C.sello(*a, placa=True, **k)


# ------------------------------------------------------------------ CITAS: audio ORIGINAL del juego en los huecos «post» (la voz calla)
# cortes y segundos de cada grabación: audio/_citas/ (sophia LY1uyfnpfKQ, otro UanUkXi7tH8, banana iLT4_dJr1is). Whisper 25-dic.
_G = .35                                                  # la cita arranca .35 s después de «Escucha.»


def cita(ancla, slug, dur, titulo, lineas, tiempos, origen, y=.46, vol=1.0):
    return (mg(D_cinta(titulo, lineas, origen=origen), de=(ancla, .05), a=(ancla, _G + dur + .15),
               marcas=[(ancla, _G + s) for s in tiempos], nombre="cinta " + slug, y=y),
            dict(sfx=slug, en=(ancla, _G), vol=vol, voz=True))


CINTA_INTRO, _S1 = cita("era una mujer Escucha|fin", "cita_intro", 6.15, "SOPHIA", [
    ("I feel... nothing.", "No siento… nada."), ("What have you done to me?", "¿Qué me has hecho?")], [0, 3.8], "GRABACIÓN · REVELATIONS", vol=1.32)
CINTA_BANANA, _S2 = cita("para no volverse loco Escucha|fin", "cita_banana", 13.5, "JOHN «BANANA», MARINE", [
    ("The mission has all gone south.", "La misión se fue al diablo."),
    ("It's Johnny here. Smokey is near.", "Aquí Johnny. Smokey está cerca."),
    ("Most likely with meat in his mouth.", "Seguro que con carne en la boca."),
    ("The mission has failed.", "La misión ha fracasado."),
    ("We came with low ammo and luck.", "Llegamos con poca munición y poca suerte."),
    ("And now Smokey's lost his head.", "Y ahora Smokey perdió la cabeza.")], [0, 2.3, 4.6, 6.6, 8.2, 10.95], "RADIO · REVELATIONS", vol=1.45)
CINTA_OTRO, _S3 = cita("deja de obedecer Escucha|fin", "cita_otro", 12.45, "PRUEBA DEL DOCTOR MAXIS", [
    ("Stand up!", "¡Levántate!"), ("Look at me. Over here!", "Mírame. ¡Aquí!"), ("Now walk forward.", "Ahora camina."),
    ("Stay there. Calm down.", "Quédate ahí. Cálmate."), ("I order you...", "Te ordeno…"), ("Kill it!", "¡Mátenlo!")],
    [0, 1.28, 3.96, 5.8, 8.75, 10.9], "RADIO · DER RIESE")
CINTA_SOPHIA, _S4 = cita("ver el brazo Escucha|fin", "cita_sophia", 10.15, "MAXIS Y SOPHIA", [
    ("May I see your arm?", "¿Me enseñas el brazo?"), ("No. Why do you need to see my arm?", "No. ¿Para qué quieres ver mi brazo?"),
    ("Relax, Sophia. I would never hurt you.", "Tranquila, Sophia. Yo nunca te haría daño."),
    ("You know that, right?", "Lo sabes, ¿verdad?")], [0, 1.8, 5.3, 8.6], "GRABACIÓN · REVELATIONS", vol=1.35)
CITAS = [_S1, _S2, _S3, _S4]

FX = [
    # ---------------- GANCHO: Sophia habla (cita original bajo la cinta)
    CINTA_INTRO,
    pv("En Zetsubou No Shima hay alguien", "zetsubou_mapa", "Zetsubou No Shima", dur=2.8, tam=420, **_I),
    pv("En el teatro de Kino der Toten hay", "kino_mapa", "Kino der Toten", dur=2.6, tam=420, **_D),
    pv("Y en Terminus, un elevador", "terminus_mapa", "Terminus · Black Ops 6", dur=2.8, tam=420, **_I),
    dict(tipo="mg", fn=X.anuncio([(P("sophia_gorod"), "Gorod Krovi"), (P("susto_origins"), "Origins"), (P("denizen"), "TranZit"),
                                  (P("shino_mapa"), "Shi No Numa")], 20, "SECRETOS", gancho="LOS MÁS PERTURBADORES",
                                 remate="CUELGA DEL TECHO"),
         de="Expediente ciento cuarenta y uno: los veinte", a=("Número veinte", -.1),
         marcas=["Expediente ciento cuarenta y uno", "los veinte secretos", "de los Zombies#1", "el veinte cuelga del techo"],
         x=.5, y=.5, sale=.06, nombre="MG anuncio lista", ver=4.0),

    # ---------------- 20 · Peter McCain
    puesto("Número veinte. El cuerpo", 20, "El cuerpo del techo", "WORLD AT WAR · SHI NO NUMA"),
    pv("Número veinte. El cuerpo", "shino_mapa", "Shi No Numa", dur=2.8, **_D2),
    mg(C.censurado("EXPEDIENTE: EL COLGADO", [("NOMBRE", "Peter McCain"), ("OFICIO", "Espía de los aliados"),
                                              ("CAUSA", "Un paracaídas")], sello="NADIE LO COLGÓ"),
       de=("casi nadie sabe que tiene nombre", -.2), a=("Es un paracaídas", 1.9),
       marcas=["Peter McCain#1", "un espía de los aliados", "Es un paracaídas", ("Es un paracaídas", .9)], nombre="censurado mccain", y=.44),
    mg_en(C.fallida("TE APLASTÓ PETER", "Está muerto. Tú también."), "puede matarte", 2.0, "fallida mccain"),
    pv("los protagonistas aterrizan en Stalingrado", "gorod_mapa", "Gorod Krovi · Black Ops 3", dur=3.0, **_I2),

    # ---------------- 19 · los números de Verrückt
    puesto("En el diecinueve", 19, "Los números de la pared", "WORLD AT WAR · VERRÜCKT"),
    pv("En el diecinueve", "verruckt_mapa", "Verrückt", dur=2.6, **_D2),
    rel("junto a la máquina de Speed Cola", "speedcola", "Speed Cola", "Los números están al lado", dur=3.2, x=.80, y=.44),
    mg_en(OBJ("24 / 06 / 1938", "Meteorito de Chicora, Pensilvania", cabecera="PRIMERA PARTE: UNA FECHA"),
          "veinticuatro de junio", 4.6, "objetivo fecha", x=.345, y=.30),
    mg_en(OBJ("Jeremías 9:21", "«La muerte ha subido por nuestras ventanas»", cabecera="SEGUNDA PARTE: UN VERSÍCULO"),
          "nueve veintiuno", 6.0, "objetivo versiculo", x=.5, y=.30),
    mg_en(SE("TUTORIAL", "NADIE LO LEYÓ"), "El tutorial del juego", 2.6, "sello tutorial", x=.68, y=.34),

    # ---------------- 18 · el maniquí de Kino
    puesto("Número dieciocho", 18, "El maniquí que sangra", "BLACK OPS · KINO DER TOTEN"),
    pv("Número dieciocho", "kino_mapa", "Kino der Toten", dur=2.4, **_D2),
    mg(C.linterna(os.path.join(_AQUI, "recursos", "maniqui_kino.png"), (.545, .30), "DISPÁRALE AQUÍ", "Kino der Toten · el vestuario",
                  recorrido=((.12, .25), (.30, .72), (.80, .30))),
       de="hay un maniquí con", a=("En ese mismo cuarto", -.1), marcas=["hay un maniquí con", "Dispárale justo ahí"], nombre="linterna maniqui",
       x=.5, y=.5),
    mg_en(SE("SANGRA", "KINO DER TOTEN", giro=-7), ("justo ahí Sangra|fin", -.6), 1.8, "sello sangra", x=.24, y=.36),
    ficha("algo golpea un cajón", "El cajón", "Algo golpea. Desde *adentro*.", "INTEL / VESTUARIO", dur=3.4, x=.70, y=.30),
    mg_en(OBJ("«Ayuda»", "«Sé que fuiste tú, Richtofen»", cabecera="ESCRITO EN LA PIZARRA"), "Uno dice: ayuda", 4.2,
          "objetivo pizarra", x=.345, y=.30),
    com("Soullogic siempre quiso", "Ugx3p6f0-BnE8paWfL54AaABAg", dur=6.6),

    # ---------------- 17 · 115 → 666
    puesto("En el diecisiete", 17, "El contador", "BLACK OPS 2 · MOB OF THE DEAD"),
    pv("En el diecisiete", "mob_mapa", "Mob of the Dead", dur=2.4, **_D2),
    pv("el número sagrado de los Zombies", "elemento115", "Elemento 115", dur=2.6, **_I2),
    cam("Brutus, el guardia", "brutus", "Brutus: «esta vez no»", dur=3.0, x=.84, y=.44, tam=340),
    mg_en(SE("NO DA NADA", "SOLO QUERÍA QUE LO SUPIERAS"), "No abre nada", 2.8, "sello nada", x=.68, y=.34),
    com("Dave, el suscriptor", "UgyQhw8Y8yFKWNw7QNp4AaABAg", dur=6.6),

    # ---------------- 16 · los sustos en la mira
    puesto("Número dieciséis", 16, "Los sustos en la mira", "BLACK OPS 2, 3 Y 4"),
    pv("El de Alcatraz lo conoce", "mob_mapa", "Alcatraz · el famoso", dur=2.8, **_I2),
    pv("En Origins, apunta", "susto_origins", "Origins · la iglesia", dur=3.6, **_D),
    pv("En Shadows of Evil, a ciertos", "susto_soe", "Shadows of Evil · los muelles", dur=3.8, **_I),
    pv("Y en Classified, a una luz", "classified_mapa", "Classified · Groom Lake", dur=3.2, **_D),

    # ---------------- 15 · la mira que recuerda
    puesto("En el quince", 15, "La mira que recuerda", "BLACK OPS 2 · TRANZIT"),
    pv("En TranZit, el reflejo", "tranzit_mapa", "TranZit", dur=2.4, **_D2),
    ficha("Enseña un lugar entero", "El reflejo", "El pueblo, *antes* del fin del mundo.", "INTEL / TRANZIT", dur=4.0, x=.27, y=.28),
    mg(D_cinta("EL SEMÁFORO HABLA", [("HELP ME SO I CAN HELP YOU", "Ayúdame, para que pueda ayudarte"),
                                     ("THE FUTURE IS OURS TO DESTROY", "El futuro es nuestro para destruirlo"),
                                     ("STAY CLOSE TO ME", "Quédate cerca de mí")], origen="CÓDIGO MORSE"),
       de="El semáforo del pueblo", a=("Y en el letrero", -.1),
       marcas=["Traducido#1", "El futuro es nuestro", "Quédate cerca"], nombre="cinta morse", y=.46),
    mg_en(OBJ("NOW DIE", "Muere ahora", cabecera="LAS SEIS LETRAS ENCENDIDAS"), "Now die", 3.2, "objetivo now die", x=.5, y=.80),

    # ---------------- 14 · los pacientes
    puesto("Número catorce", 14, "Los pacientes", "BLACK OPS 2 · TRANZIT"),
    ficha("camisas de fuerza", "La ropa", "Camisas de *fuerza*. Batas. Uniformes de *sanatorio*.", "INTEL / ZOMBIS", dur=4.4, x=.70, y=.30),
    mg_en(CONT(0, "HOSPITALES", "EN TODO TRANZIT", desde=9), "no hay un solo hospital", 2.6, "contador hospitales", x=.30, y=.32),
    rel("Las criaturas de la niebla", "denizen", "Denizen", "No es un animal", dur=4.2, x=.80, y=.46),
    mg_en(SE("BROKEN ARROW", "PROGRAMA SECRETO"), "Broken Arrow", 2.6, "sello broken arrow", x=.32, y=.36),

    # ---------------- 13 · el doble de Zetsubou
    puesto("En el trece", 13, "El que te espera", "BLACK OPS 3 · ZETSUBOU NO SHIMA"),
    pv("En el trece", "zetsubou_mapa", "Zetsubou No Shima", dur=2.6, **_D2),
    mg_en(OBJ("Mira los tubos", "Con un francotirador, en el búnker"), "Con un francotirador, hay", 3.4, "objetivo tubos", x=.345, y=.30),
    mg_en(SE("NO TE ACERQUES", "ES UN DOBLE"), "Es un doble", 2.4, "sello doble", x=.67, y=.32),
    ficha("Y solo lo ves tú", "Tus amigos ven", "A *ti*. Parado. Mirando a la nada.", "INTEL / COOPERATIVO", dur=4.0, x=.70, y=.30),

    # ---------------- 12 · el elevador de Terminus
    puesto("Número doce", 12, "El elevador", "BLACK OPS 6 · TERMINUS"),
    pv("Número doce", "terminus_mapa", "Terminus", dur=2.6, **_D2),
    mg(D_pulso("ELEVADOR DE TERMINUS", "BAJANDO", "DETENIDO", "NO DEJES DE SALTAR"), de="Salta sin parar", a=("Y aparecen unos ojos", -.05),
       marcas=["Salta sin parar", "El elevador se detiene"], nombre="pulso elevador", x=.5, y=.30),
    mg_en(SE("HELP", "ESCRITO EN EL MURO"), "help. Ayuda", 2.4, "sello help", x=.72, y=.34),
    com("Yahel pregunta por qué", "UgwZR-Sd6JIdHda1GFB4AaABAg", dur=6.6),

    # ---------------- 11 · la cabeza de Firebase Z
    puesto("En el once", 11, "La cabeza", "BLACK OPS COLD WAR · FIREBASE Z"),
    pv("En el once", "firebase_mapa", "Firebase Z", dur=2.6, **_D2),
    mg(D_linea("CÓMO DESPERTAR UNA CABEZA", [("1", "Al soporte", "La cabeza"), ("2", "Almas", "La alimentas"), ("3", "Revive", "Y te habla")]),
       de="La pones en un soporte", a=("Te dicta unos números", -.05), marcas=["La pones en un soporte", "la alimentas con almas", "y revive"],
       nombre="linea cabeza", y=.34),
    mg_en(CONT(3, "NÚMEROS", "ANTES DE EXPLOTAR"), "Te dicta unos números", 2.4, "contador 3 numeros", x=.70, y=.30),
    com("El House nos corrige", "Ugz7mmBftmuATZIgHGF4AaABAg", dur=6.4),
    mg_en(OBJ("2 · 7 · 4 · 6", "En cuatro papelitos de colores", cabecera="EL CÓDIGO DEL FARO"), "Sí estaba escrito", 4.4,
          "objetivo faro", x=.66, y=.72),
    mg_en(SE("CORREGIDO", "GRACIAS, HOUSE"), "Corregido, House", 2.0, "sello corregido", x=.68, y=.34),

    # ---------------- meta1
    mg_en(CONT(1120, "SUSCRIPTORES", "EN UNA SEMANA, DESDE 577", desde=577), "quinientos setenta y siete", 4.0, "contador mil", x=.5, y=.32),
    com("Demo fue más o menos", "UgzSTjPU9apUITpgytt4AaABAg", dur=5.4, x=.32, y=.28),
    com("Mizuno no recuerda", "UgzbREhm28IkIkus9Ed4AaABAg", dur=5.4, x=.64, y=.66, giro=2),
    mg(D_meta_subs(1120, 2000, titulo="NUEVA META", sub="DEJA TU NÚMERO ABAJO"), de="La nueva meta: dos mil", a=("Número diez", -.2),
       marcas=["La nueva meta", "Si te suscribes, deja"], nombre="meta subs", y=.40),

    # ---------------- 10 · el teatro
    puesto("Número diez", 10, "El teatro", "BLACK OPS · KINO DER TOTEN"),
    cam("El doctor Maxis las editaba", "maxis", "Dr. Maxis", dur=3.6, x=.82, y=.42),
    mg(C.censurado("INFORME DEL SUJETO", [("SUJETO", "2-6"), ("CARÁCTER", "Dócil para siempre"), ("ALARMA", "Atacó a su cuidador")],
                   sello="GUARDA EL NÚMERO"),
       de=("El paciente dos seis fue", -.1), a=("Va a volver en el número uno", 1.2),
       marcas=["El paciente dos seis fue", "dócil para siempre", "Y atacó a su cuidador", "Guarda ese número"], nombre="censurado 2-6", y=.44),
    com("King, de niño", "UgwJQP8Nnl_eym8gv2N4AaABAg", dur=6.6),

    # ---------------- 9 · el dron de Maxis
    puesto("En el nueve", 9, "Tu mascota", "BLACK OPS 2 · ORIGINS"),
    pv("En el nueve", "origins_mapa", "Origins", dur=2.4, **_D2),
    pv("se arma con tres piezas", "dron_modelo", "Dron Maxis · 3 piezas", dur=3.6, **_I),
    rel("Es el cerebro del doctor Maxis", "cerebro", "La pieza n.º 3", "El cerebro del doctor Maxis", dur=4.6, x=.79, y=.46),
    mg(D_cinta("LO PRIMERO QUE DICE EL DRON", [("I can no longer touch. No longer feel.", "Ya no puedo tocar. Ya no puedo sentir."),
                                               ("What have you done, Richtofen?", "¿Qué has hecho, Richtofen?")], origen="ORIGINS · DR. MAXIS"),
       de="Cuando lo armas, despierta", a=("Y tú, mientras tanto", -.1), marcas=["ya no puedo tocar", "Qué has hecho"],
       nombre="cinta dron", y=.46),
    mg_en(LOGRO("Munición máxima", "Gracias, doctor"), "la munición máxima", 2.4, "logro max ammo", x=.5, y=.30),

    # ---------------- 8 · Banana y Smokey
    puesto("Número ocho", 8, "Los marines", "WORLD AT WAR · VERRÜCKT"),
    pv("Número ocho", "verruckt_mapa", "Verrückt", dur=2.4, **_D2),
    ficha("se llamaban Banana", "Cuatro marines", "Dos tenían nombre: *Banana* y *Smokey*.", "INTEL / VERRÜCKT", dur=3.8, x=.27, y=.28),
    pv("en Revelations, una radio", "revelations_mapa", "Revelations · 2016", dur=3.0, **_D2),
    CINTA_BANANA,
    mg_en(SE("ERAS TÚ", "WORLD AT WAR"), "eras tú", 2.2, "sello eras tu", x=.70, y=.36),
    com("WarCy nos corrige", "UgwFrL1zhnF6238bguV4AaABAg", dur=6.4),
    pv("termina en Tag der Toten", "tag_mapa", "Tag der Toten · Black Ops 4", dur=3.6, **_D),

    # ---------------- 7 · Stuhlinger
    puesto("En el siete", 7, "El secreto de Stuhlinger", "BLACK OPS 2 · TRANZIT"),
    sil("Es uno de los cuatro supervivientes", "stuhlinger", "Stuhlinger", "Samuel J. Stuhlinger", dur=4.6),
    mg_en(SE("LA CARNE", "COMÍAN ZOMBIS"), "La Carne#1", 2.8, "sello la carne", x=.72, y=.34),
    mg(D_cinta("LA TELEVISIÓN DE DIE RISE", [("As they would consume us,", "Así como ellos nos consumirían,"),
                                             ("so we must consume them.", "nosotros debemos consumirlos.")], origen="LEMA DE LA CARNE"),
       de="En Die Rise, una televisión", a=("Y si juegas con él", -.1), marcas=["así como ellos", "nosotros debemos"], nombre="cinta la carne",
       y=.46),
    ficha("oyes voces que tus amigos", "Las voces", "Los zombis le hablan. *Solo a él*.", "INTEL / STUHLINGER", dur=4.2, x=.70, y=.30),

    # ---------------- 6 · la radio de Der Riese
    puesto("Número seis", 6, "Levántate", "WORLD AT WAR · DER RIESE"),
    pv("Número seis", "riese_mapa", "Der Riese", dur=2.4, **_D2),
    cam("Es una prueba grabada", "maxis", "Dr. Maxis", dur=3.4, x=.16, y=.42),
    CINTA_OTRO,
    mg_en(SE("EL SIGUIENTE", "DR. MAXIS"), "tráiganme otro", 2.4, "sello siguiente", x=.68, y=.36),

    # ---------------- 5 · Brock y Gary
    puesto("En el cinco", 5, "Brock y Gary", "BLACK OPS · SHANGRI-LA"),
    pv("En el cinco", "shangri_mapa", "Shangri-La", dur=2.4, **_D2),
    mg(D_ciclo(["Los zombis", "El gas", "Ahogados", "Una trampa"], "ASÍ MUEREN BROCK Y GARY", "OTRA VEZ"),
       de=("por los zombis, por el gas", -.3), a=("En el Easter egg, los salvas", -.1),
       marcas=["por los zombis", "por el gas", "ahogados", "en una trampa", ("en una trampa", .9)], nombre="ciclo brock", y=.47),
    mg_en(SE("CONDENADOS", "BLACK OPS 3 LO CONFIRMÓ"), "están condenados", 3.0, "sello condenados", x=.68, y=.36),
    com("Marc nos corrige", "Ugy63YhnWlRLjrLZgg54AaABAg", dur=6.4),
    pv("Era sirviente del rey", "arthur", "Arthur · Buried", dur=4.0, x=.82, y=.44, tam=300),

    # ---------------- 4 · el avión de Mob
    puesto("Número cuatro", 4, "El avión", "BLACK OPS 2 · MOB OF THE DEAD"),
    mg(D_ciclo(["Lo armas", "Despegas", "Te estrellas", "Mueres"], "EL PLAN DE FUGA", "ALCATRAZ"),
       de=("Lo armas, despegas", -.2), a=("En el Easter egg, unas cintas", -.1),
       marcas=["Lo armas, despegas", "despegas, te estrellas", "te estrellas", "mueres", "despiertas otra vez"], nombre="ciclo avion", y=.47),
    mg(C.censurado("ALCATRAZ, 31 DE DICIEMBRE DE 1933", [("AVIÓN", "Nunca se construyó"), ("LA AZOTEA", "Tres mataron al cuarto"),
                                                          ("ENERO", "Ejecutados los tres")], sello="ES EL CASTIGO"),
       de=("unas cintas cuentan", -.1), a=("Cliver recuerda", -.1),
       marcas=["ese avión nunca", "Tres de los presos", "los ejecutaron", "Es el castigo"], nombre="censurado alcatraz", y=.45),
    com("Cliver recuerda", "UgwDIrvjmf9vFbZD6HN4AaABAg", dur=6.4),
    mg_en(SE("ERA UN GLITCH", "EL OTRO FINAL NO EXISTE"), "era un glitch", 3.0, "sello glitch", x=.68, y=.70),

    # ---------------- 3 · Fluffy
    puesto("En el tres", 3, "Los perros", "WORLD AT WAR · DER RIESE"),
    ficha("Se llama Fluffy", "Fluffy", "Un regalo para su hija. Va a tener *cachorros*.", "RADIO / DR. MAXIS", dur=5.0, x=.27, y=.28),
    mg(D_pulso("TELETRANSPORTE · SUJETO: FLUFFY", "ESTABLE", "YA NO ES FLUFFY", "DER RIESE"), de="la mete en el teletransporte",
       a=("Siete años más tarde", -.1), marcas=["la mete en el teletransporte", "Y lo que vuelve"], nombre="pulso fluffy", y=.42),
    mg_en(CONT(7, "AÑOS", "PARA TERMINAR LA HISTORIA"), "Siete años más tarde", 2.8, "contador 7 años", x=.70, y=.30),
    rel("Son ellos", "hellhound", "Los cachorros", "Las rondas de perros", dur=4.4, x=.79, y=.46),
    mg_en(LOGRO("Munición máxima", "De nada"), "te daba munición máxima", 2.6, "logro perros", x=.5, y=.30),

    # ---------------- 2 · los tanques de la Luna
    puesto("Número dos. Los tanques", 2, "Los tanques", "BLACK OPS · MOON"),
    pv("Número dos. Los tanques", "moon_mapa", "Moon", dur=2.4, **_D2),
    ficha("de qué se alimenta", "La pirámide", "Se alimenta de *muertes*.", "INTEL / GRIFFIN STATION", dur=3.4, x=.27, y=.28),
    cam("Richtofen les mandó gente", "richtofen", "Richtofen", dur=3.2, x=.82, y=.42),
    mg_en(OBJ("Mata 25 zombis", "Junto al tubo. Y luego, junto a otro.", cabecera="PASO DEL EASTER EGG"), "matar veinticinco zombis", 4.2,
          "objetivo 25", x=.345, y=.30),
    mg_en(SE("LOS LLENASTE TÚ", "TANQUES: COMPLETOS"), "Los terminaste tú", 2.6, "sello tanques", x=.67, y=.36),

    # ---------------- 1 · Sophia
    puesto("Y el número uno. Sophia", 1, "Sophia", "DER RIESE → GOROD KROVI"),
    pv("Y el número uno. Sophia", "sophia", "Sophia", dur=3.0, x=.82, y=.42, tam=300),
    mg_en(SE("2-6", "EL PACIENTE DEL TEATRO"), "Te acuerdas del paciente", 2.8, "sello 2-6", x=.28, y=.36),
    CINTA_SOPHIA,
    mg(D_pulso("SOPHIA", "HUMANA", "MÁQUINA", "«TE SALVÉ, DE LA ÚNICA FORMA QUE SÉ»"), de="Lo siguiente que ella dice",
       a=("En una de las líneas", -.1), marcas=["Lo siguiente que ella", "no siente nada"], nombre="pulso sophia", y=.42),
    pv("esa es Sophia: la máquina", "sophia_gorod", "S.O.P.H.I.A. · Gorod Krovi", dur=4.2, **_D),
    mg_en(SE("LIBERADA", "VA A BUSCAR A MAXIS"), "Al final del mapa se libera", 3.0, "sello liberada", x=.30, y=.36),

    # ---------------- cierre
    dict(tipo="mg", fn=X.cierre(P("promo_sin_resolver"), "Los Easter eggs SIN RESOLVER", meta="PARA LLEGAR A 2000"), de="Los que nadie ha podido",
         a=("Expediente cerrado", -.1), marcas=["Los que nadie ha podido"], x=.5, y=.5, sale=.3, nombre="MG cierre promo", ver=3.0),
    mg_en(SE("CERRADO", "EXPEDIENTE 141"), "Expediente cerrado", 1.8, "sello cierre", x=.33, y=.42),
    mg_en(LOGRO("Retírate, soldado", "Expediente 141"), "Retírate, soldado", 2.4, "logro retirate", x=.5, y=.30),
]

# Citas ORIGINALES (volumen de voz) + sonidos del kit
PISTAS = CITAS + [
    dict(sfx="cod_puesto", en="Número veinte. El cuerpo", vol=.24),
    dict(sfx="cod_fallida", en="puede matarte", vol=.20),
    dict(sfx="cod_puesto", en="En el diecinueve", vol=.22),
    dict(sfx="cod_sello", en="El tutorial del juego", vol=.22),
    dict(sfx="cod_puesto", en="Número dieciocho", vol=.22),
    dict(sfx="cod_sello", en=("justo ahí Sangra|fin", -.6), vol=.24),
    dict(sfx="cod_puesto", en="En el diecisiete", vol=.22),
    dict(sfx="cod_puesto", en="Número dieciséis", vol=.22),
    dict(sfx="cod_puesto", en="En el quince", vol=.22),
    dict(sfx="cod_radio", en="El semáforo del pueblo", vol=.20),
    dict(sfx="cod_puesto", en="Número catorce", vol=.22),
    dict(sfx="cod_puesto", en="En el trece", vol=.22),
    dict(sfx="cod_sello", en="Es un doble", vol=.22),
    dict(sfx="cod_puesto", en="Número doce", vol=.22),
    dict(sfx="cod_puesto", en="En el once", vol=.22),
    dict(sfx="cod_sello", en="Corregido, House", vol=.22),
    dict(sfx="cod_puesto", en="Número diez", vol=.22),
    dict(sfx="cod_puesto", en="En el nueve", vol=.22),
    dict(sfx="cod_logro", en="la munición máxima", vol=.22),
    dict(sfx="cod_puesto", en="Número ocho", vol=.22),
    dict(sfx="cod_sello", en="eras tú", vol=.22),
    dict(sfx="cod_puesto", en="En el siete", vol=.22),
    dict(sfx="cod_puesto", en="Número seis", vol=.22),
    dict(sfx="cod_puesto", en="En el cinco", vol=.22),
    dict(sfx="cod_sello", en="están condenados", vol=.22),
    dict(sfx="cod_puesto", en="Número cuatro", vol=.22),
    dict(sfx="cod_puesto", en="En el tres", vol=.22),
    dict(sfx="cod_puesto", en="Número dos. Los tanques", vol=.24),
    dict(sfx="cod_puesto", en="Y el número uno. Sophia", vol=.26),
    dict(sfx="cod_sello", en="Expediente cerrado", vol=.28),
]
