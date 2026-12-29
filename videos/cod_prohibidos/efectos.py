# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Los 20 lugares PROHIBIDOS de los Zombies de CoD» (SECUENCIA YT, Expediente 141, 29-dic-2026).
Base: videos/cod_perturbadores/efectos.py (kit nucleo/mg_cod.py + mg_expediente.py + peg_estilos/peg_anim, tema «cod»).
MG NUEVOS (§R48, mg_cod.py sección 29-dic): `C.limite` (gancho, p08), `C.atraviesa` (p20, p03, p01), `C.corte` (p13, p09), `C.acceso` (p11, p07).
SIN Atlas dentro del video (decisión en ESTADO.md). Las 2 citas suenan ORIGINALES por PISTAS (sfx/cita_*.wav) en los huecos «post».
    fx --seco = tiempos ;  FAB_FX_FINAL=1 ... fx hoja = cuadros finales (siempre dentro de turno.py)
"""
import os

import mg_cod as C
import mg_wow as W
import peg_estilos as PE

TEMA = "cod"
FUNDIDO = {}

_AQUI = os.path.dirname(os.path.abspath(__file__))
_PEG = os.path.join(_AQUI, "pegatinas")
_MAP = os.path.join(_AQUI, "mapas")
_CAP = os.path.join(_AQUI, "capturas")   # cuadros reales 1080p (_capturas.py + _recortes.py)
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
    return _pres(_plaquea(PR.carrusel(_f(fotos), tema=TEMA, marco=marco, titulo=titulo), [(34, 128)]) if titulo else PR.carrusel(_f(fotos), tema=TEMA, marco=marco), de, a, marcas, "carrusel")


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


SUBS = 1310                                               # suscriptores del 29-dic (volver a leer antes de `video`)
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
def D_acceso(*a, **k): return _denso(C.acceso(*a, **k))
def D_corte(*a, **k): return _denso(C.corte(*a, **k))
def D_consola(*a, **k): return _denso(X.legible("consola", *a, w=860, k=1.6, **k))
def D_placa(*a, **k):
    """Chapa a 1.55 y con más contraste: lo grabado (gris sobre gris) no se leía a tamaño de celular (29-dic)."""
    import numpy as np
    f0 = X.legible("placa", *a, k=k.pop("k", 1.55), **k)
    def fn(dt, dur, marcas):
        z = f0(dt, dur, marcas).copy(); v = z[..., :3].astype("f4")
        osc = v.max(-1, keepdims=True) < 66
        z[..., :3] = np.where(osc, v * .35, np.clip(v * .30 + 150, 0, 222)).astype("u1")
        return z
    return fn


def _crece(fn0, k):
    import cv2
    return lambda dt, dur, marcas: cv2.resize(fn0(dt, dur, marcas), None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
def SE(*a, **k): return C.sello(*a, placa=True, **k)


def _plaquea(fn0, bandas, margen=22):
    """Placa oscura detrás de cada banda de texto (filas y0-y1 de la pieza): sobre clip claro o con estrellas las letras sueltas no se leían (29-dic)."""
    import numpy as np
    def fn(dt, dur, marcas):
        a = fn0(dt, dur, marcas).copy()
        for y0, y1 in bandas:
            t = a[y0:y1, :, 3] if a.shape[0] >= y1 else a[:0, :, 3]
            c = np.where((t > 90).any(0))[0] if t.size else []
            if len(c) < 20:
                continue
            x0, x1 = max(0, c[0] - margen), min(a.shape[1], c[-1] + margen)
            z = a[y0:y1, x0:x1].astype("f4"); al = z[..., 3:] / 255; f = .88 * min(1, float(t.max()) / 235)
            sal = al + f * (1 - al)
            z[..., :3] = (z[..., :3] * al + np.array([12, 11, 10], "f4") * f * (1 - al)) / np.maximum(sal, 1e-3); z[..., 3:] = sal * 255
            a[y0:y1, x0:x1] = np.clip(z, 0, 255).astype("u1")
        return a
    return fn


def cap(n): return os.path.join(_CAP, n + ".png")


def full(fn, de, a, marcas, nombre):
    """Pieza de cuadro entero (1920×1080)."""
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=.5, y=.5, sale=.12, nombre="MG " + nombre, ver=2.0)


def marca(en, nombre, metros, sub=None, dur=3.4, x=.5, y=.4, lento=False):
    """`lento`: la distancia baja pero NO llega a 0 (la Tierra de Moon: «falta muchísimo»; revisor 29-dic)."""
    f = C.marcador(nombre, metros, sub)
    if lento:
        g = f
        def f(dt, dur_, marcas):
            z = g(dt, dur_ * 7, marcas).copy(); z[..., 3] = (z[..., 3] * min(1, max(0, (dur_ - dt) / .3))).astype("u1")
            return z
    return mg_en(_crece(_plaquea(f, [(90, 154), (274, 328)]), 1.35), en, dur, "marcador " + nombre, x=x, y=y)


# ------------------------------------------------------------------ CITAS: audio ORIGINAL del juego en los huecos «post» (la voz calla)
# audio/_citas/: Richtofen LRlChbJCFf0 @42-51 (Nuketown Zombies, ronda 10) · Avogadro ogQyYitlg6g @36-45. Comprobadas 29-dic (oído + wiki).
_G = .35                                                  # la cita arranca .35 s después de la última palabra

CINTA_R = mg(D_cinta("RICHTOFEN ENTRA AL SISTEMA", [("Login: Teddy.", "Usuario: Teddy."), ("Password? Is a liar.", "¿Contraseña? «Es un mentiroso»."),
                                                    ("I'm not, but that's why no one would guess it.", "Yo no lo soy, pero por eso nadie la adivinaría.")],
                     origen="RADIO · NUKETOWN ZOMBIES"),
             de=("Escucha su contraseña|fin", .05), a=("Escucha su contraseña|fin", _G + 8.4),
             marcas=[("Escucha su contraseña|fin", _G + s) for s in (0.15, 1.9, 4.6)], nombre="cinta richtofen", y=.46)
PULSO_A = mg(D_pulso("NÚCLEO DE LA CENTRAL · TRANZIT", "ENCERRADO", "SIGUE AHÍ", "AVOGADRO · SONIDO ORIGINAL"),
             de=("lo que hay ahí adentro|fin", .05), a=("lo que hay ahí adentro|fin", _G + 6.7),
             marcas=[("lo que hay ahí adentro|fin", _G), ("lo que hay ahí adentro|fin", _G + 5.4)], nombre="pulso avogadro", y=.62)
CITAS = [dict(sfx="cita_richtofen", en=("Escucha su contraseña|fin", _G), vol=1.0, voz=True),
         dict(sfx="cita_avogadro", en=("lo que hay ahí adentro|fin", _G), vol=.9, voz=True)]

FX = [
    # ---------------- GANCHO: la cabeza en el lavabo, fuera del área de combate
    full(C.limite("NUNCA PUDISTE ENTRAR", 10, sub="Mob of the Dead · la celda de al lado"), de=("En Mob of the Dead hay", .2),
         a=("Y no es lo único", -.05), marcas=[("En Mob of the Dead hay", .3), "nunca pudiste entrar"], nombre="limite gancho"),
    pv("Kino der Toten tiene cuartos", "kino_mapa", "Kino der Toten", dur=3.2, tam=420, **_I),
    pv("En Gorod Krovi, todas", "gorod_mapa", "Gorod Krovi", dur=3.4, tam=420, **_D),
    pv("de Shadows of Evil hay cuatro", "sod_mapa", "Shadows of Evil", dur=2.8, tam=420, **_I),
    dict(tipo="mg", fn=X.anuncio([(P("cap_cabeza"), "Mob of the Dead"), (P("cap_rojo"), "Kino der Toten"), (P("cap_suelo"), "Gorod Krovi"),
                                  (P("cap_five"), "Five")], 20, "LUGARES", gancho="LOS LUGARES PROHIBIDOS",
                                 remate="EL 20: TRAS LA VENTANA"),
         de="Expediente ciento cuarenta y uno: los veinte", a=("Número veinte", -.1),
         marcas=["Expediente ciento cuarenta y uno", "los veinte lugares", "de los Zombies#1", "y el veinte estaba detrás"],
         x=.5, y=.5, sale=.06, nombre="MG anuncio lista", ver=4.0),

    # ---------------- 20 · los archiveros de Five
    puesto("Número veinte. Los archiveros", 20, "Los archiveros", "BLACK OPS · FIVE"),
    pv("Número veinte. Los archiveros", "five_mapa", "Five · el Pentágono", dur=2.4, **_D2),
    full(C.atraviesa(cap("five_sala"), cap("archivo_l"), "LA SALA DE ATRÁS", "Aquí esperaban los zombis"),
         de=("Detrás de la ventana", -.1), a=("Tú nunca entraste", -.05), marcas=["Detrás de la ventana", "hay una sala entera"], nombre="atraviesa five"),
    mg(_crece(D_linea("LAS ETIQUETAS DE LOS CAJONES", [("TOP", "Secreto alto", "Existe"), ("MEDIUM", "Secreto medio", "Inventado"), ("LOW", "Secreto bajo", "Inventado")]), .78),
       de="Secreto alto", a=("Alguien escribió un chiste", -.1), marcas=["Secreto alto", "Secreto medio", "Y secreto bajo"], nombre="linea etiquetas", y=.79),
    mg_en(SE("CHISTE INTERNO", "PENTÁGONO, 1963"), "Alguien escribió un chiste", 2.8, "sello chiste", x=.68, y=.36),

    # ---------------- 19 · los buzones de Nuketown
    puesto("En el diecinueve", 19, "Los buzones", "BLACK OPS 2 · NUKETOWN"),
    pv("En el diecinueve", "nuketown_z", "Nuketown", dur=2.6, **_D2),
    mg_en(OBJ("Woods · Mason", "Los protagonistas de la campaña", cabecera="LOS QUE SÍ SE VEN"), "dicen Woods y Mason", 3.4, "objetivo woods", x=.345, y=.30),
    mg_en(OBJ("Hoggatt · Hammond · O'Brien · Reno", "Los que hicieron el juego", cabecera="AFUERA DEL MAPA"), "Hoggatt, Hammond", 5.0,
          "objetivo hoggatt", x=.42, y=.88),
    ficha("Adam Hoggatt es el diseñador", "Adam Hoggatt", "El diseñador que creó *Nuketown*.", "INTEL / TREYARCH", dur=3.8, x=.27, y=.82),
    mg_en(SE("WRECKS", "¿CHATARRA?", giro=-5), "Wrecks. O sea", 2.8, "sello wrecks", x=.28, y=.36),

    # ---------------- 18 · los libreros de Buried
    puesto("Número dieciocho", 18, "Las puertas secretas", "BLACK OPS 2 · BURIED"),
    pv("Número dieciocho", "buried_mapa", "Buried", dur=2.6, **_D2),
    mg_en(CONT(3, "LIBREROS", "UNO LO CONOCES. DOS, NO", desde=1), "es que hay otros dos", 3.4, "contador libreros", x=.70, y=.30),
    marca("El otro no da a ningún lado", "Aquí no hay piso", 30, "Cruzas y te caes", dur=3.4, x=.30, y=.40),
    mg_en(SE("SIN CONFIRMAR", "¿LA MANSIÓN IBA A CRECER?"), "Nadie lo ha confirmado", 2.4, "sello mansion", x=.68, y=.36),

    # ---------------- 17 · los cuartos que rodean Kino
    puesto("En el diecisiete", 17, "Los cuartos de afuera", "BLACK OPS · KINO DER TOTEN"),
    pv("En el diecisiete", "kino_mapa", "Kino der Toten", dur=2.4, **_D2),
    tabl([("cap_teatro", "El teatro"), ("cap_quirofano", "Quirófano"), ("cap_rojo", "Dormitorio rojo"), ("cap_cohete", "El cohete"), ("cap_normal", "Dormitorio")],
         [(0, 1), (0, 2), (0, 3), (0, 4)], de="No eran visiones", a=("Y el túnel morado", -.1),
         marcas=["No eran visiones", "Son cuartos", "de verdad, y", "están todos ahí", "al mismo tiempo"], titulo="TODOS EXISTEN A LA VEZ"),
    mg_en(CONT(4, "CAJAS NEGRAS", "UNA POR JUGADOR"), "son cuatro cajas negras", 3.4, "contador cajas", x=.70, y=.30),
    mg_en(SE("ESTACIONAMIENTO", "KINO DER TOTEN"), "al estacionamiento", 2.0, "sello estacionamiento", x=.32, y=.36),

    # ---------------- 16 · el cuarto gemelo de Der Eisendrache
    puesto("Número dieciséis", 16, "El cuarto gemelo", "BLACK OPS 3 · DER EISENDRACHE"),
    pv("Número dieciséis", "eisendrache_mapa", "Der Eisendrache", dur=2.6, **_D2),
    full(X.comparador(cap("eis_color_l"), cap("eis_bn_l"), "EL ORIGINAL", "EL GEMELO", titulo="NO ES UN FILTRO", cambio="SON DOS CUARTOS"),
         de=("No es un filtro", -.1), a=("Y más lejos", -.1), marcas=["Es otro cuarto", "y lo pusieron justo al lado"], nombre="comparador gemelo"),
    marca("está escondida la arena del jefe", "La arena del jefe", 60, "Bajo la montaña", dur=3.6, x=.50, y=.34),
    mg_en(SE("NIEVE: ENCENDIDA", "JUGADORES: 0"), "y dejaron la nieve", 2.2, "sello nieve", x=.32, y=.36),

    # ---------------- 15 · el cielo de Nuketown
    puesto("En el quince", 15, "El cielo", "BLACK OPS 2 · NUKETOWN"),
    rel("las máquinas de ventajas caen del cielo", "juggernog", "Juggernog", "Cae del cielo", dur=4.0, x=.80, y=.44),
    pv("junto al Pack-a-Punch", "packapunch", "Pack-a-Punch", dur=3.0, **_I2),
    mg(D_linea("ASÍ LLEGA UNA VENTAJA", [("1", "Desaparece", "De su lugar"), ("2", "Aparece", "En la explosión nuclear"), ("3", "Cae", "En tu patio")]),
       de="Cuando le toca a una", a=("Tú, rezando para", -.1), marcas=["desaparece de su lugar", "aparece en medio", "y se deja caer"],
       nombre="linea ventajas", y=.28),

    # ---------------- 14 · el jefe de Zetsubou
    puesto("Número catorce", 14, "El jefe que espera", "BLACK OPS 3 · ZETSUBOU NO SHIMA"),
    pv("Número catorce", "zetsubou_mapa", "Zetsubou No Shima", dur=2.8, **_D2),
    mg_en(SE("YA ESTÁ AHÍ", "Y NO ES SU TURNO"), "el jefe ya está ahí", 2.6, "sello jefe", x=.30, y=.36),
    ficha("No le puedes hacer nada", "El jefe", "No recibe daño. Pero *el cuarto sabe* que entraste.", "INTEL / ARENA FINAL", dur=4.6, x=.70, y=.30),
    com("Villegas nos contó", "UgzLNlec4dVj8M-raJh4AaABAg", dur=6.6),
    mg_en(OBJ("Alucinaciones", "Sangre en las paredes y sonidos de susto", cabecera="RESPIRASTE DEMASIADAS ESPORAS"), "Es cierto: el gas", 4.0,
          "objetivo esporas", x=.345, y=.74),

    # ---------------- 13 · el arsenal de Verrückt
    puesto("En el trece", 13, "El arsenal", "WORLD AT WAR · VERRÜCKT"),
    pv("En el trece", "verruckt_mapa", "Verrückt", dur=2.4, **_D2),
    aba([("bar", "BAR"), ("browning", "Browning"), ("fg42", "FG42"), ("mg42", "MG42")], de="las ametralladoras del mapa", a=("Y bajo la fuente", -.1),
        marcas=["la BAR#1", "la Browning", "la FG42", "la MG42"], nombre="abanico arsenal", x=.35, y=.44, tam=300),
    mg(_crece(D_corte([("EL PATIO", "Aquí peleas"), ("OSCURIDAD", "Nada"), ("BLOQUE NEGRO", "La torreta que cortaron")], "BAJO LA FUENTE", sello="CORTADA"), .68),
       de=("Y bajo la fuente", -.05), a=("La idea volvió después", -.05),
       marcas=["Y bajo la fuente", "otra más, montada", "sobre un bloque negro", "que cortaron antes"], nombre="corte verruckt", x=.775, y=.44),
    pv("La idea volvió después", "torreta", "Torreta automática · Kino", dur=2.6, **_I2),
    mg_en(CONT(950, "PUNTOS", "POR UN OSITO"), "pagando novecientos cincuenta", 3.2, "contador 950", x=.70, y=.30),
    com("Death Gun nos corrige", "UgyPRKjGnlqussb177p4AaABAg", dur=6.2),
    cam("Dempsey, sí", "dempsey", "Tank Dempsey", dur=2.6, x=.82, y=.42),
    mg_en(D_placa("Gunner", ["El cuarto marine", "Verrückt"], "desconocido"), "el cuarto se llamaba Gunner", 3.2, "placa gunner", x=.31, y=.46),

    # ---------------- 12 · el osito de Der Riese
    puesto("Número doce", 12, "El osito", "WORLD AT WAR · DER RIESE"),
    pv("Número doce", "riese_mapa", "Der Riese", dur=2.4, **_D2),
    mg_en(SE("NO ES PINTURA", "ES UNA SOMBRA"), "Parece pintada. No lo es", 2.4, "sello sombra", x=.70, y=.34),
    rel("hay un osito de verdad", "teddy", "El osito", "Con un cuchillo", dur=4.2, x=.80, y=.46),
    full(C.linterna(cap("teddy_l"), (.46, .40), "TEDDY IS A LIAR", "«Teddy es un mentiroso»", recorrido=((.80, .75), (.20, .70), (.70, .45)), luz=1.7, zoom=1.0),
         de=("Y en la pared, a mano", -.1), a=("Guarda esa frase", -.05), marcas=["Y en la pared, a mano", "alguien escribió que"], nombre="linterna teddy"),
    cam("se oye a Richtofen entrando", "richtofen", "Richtofen", dur=3.0, x=.82, y=.42),
    CINTA_R,
    mg(D_consola("ACCESO AL SISTEMA", ["USUARIO:     TEDDY", "CONTRASEÑA:  ES UN MENTIROSO", "SEGURIDAD:   NADIE LA ADIVINARÁ"]),
       de="Usuario: Teddy", a=("El hombre que tomó el control", -.1), marcas=["Usuario: Teddy", "es un mentiroso#2", "nadie la va a adivinar"],
       nombre="consola teddy", y=.40),
    mg_en(SE("PEGADA EN LA PARED", "COMO EN LA OFICINA"), "Como cualquier oficina", 1.9, "sello oficina", x=.62, y=.34),

    # ---------------- 11 · los gusanos de Shadows of Evil
    puesto("En el once", 11, "Los cuatro gusanos", "BLACK OPS 3 · SHADOWS OF EVIL"),
    pv("En el once", "sod_mapa", "Shadows of Evil", dur=2.6, **_D2),
    mg_en(CONT(4, "GUSANOS", "DESDE EL PRIMER SEGUNDO"), "los cuatro gusanos que te cuestan", 3.4, "contador gusanos", x=.70, y=.30),
    mg(D_acceso("EL LUGAR SAGRADO", "«Todavía no es la hora»", 1), de="Pero al llevarlos al lugar sagrado", a=("Cuatro rituales, cuatro", -.1),
       marcas=["el juego contesta"], nombre="acceso gusanos", y=.34),
    com("Kughar ya tiene sospechoso", "UgyTxZd9U2fdTYiEHCV4AaABAg", dur=6.2),
    aba([("cara_motd", "¿Quién es?"), ("nero", "¿Nero?")], de="No está confirmado, y", a=("Ese sí es un misterio", -.1),
        marcas=["No está confirmado, y", "y lo dice él mismo"], nombre="sospechoso", x=.30, y=.50, tam=330),
    mg_en(SE("TEORÍA", "SIN CONFIRMAR"), "que avisa que es teoría", 2.4, "sello teoria", x=.72, y=.62),

    # ---------------- meta
    com("Wallace fue el suscriptor", "UgyZNhjXaOZoFyvxw0t4AaABAg", dur=5.0, x=.33, y=.26),
    com("Lekiibi llegó apenas", "UgysohMX9fQQTTg2sQN4AaABAg", dur=5.0, x=.64, y=.64, giro=2),
    com("Luis insiste en que", "UgxUlxgOCN0nseaFQOB4AaABAg", dur=6.0),
    mg(D_meta_subs(SUBS, 2000, titulo="LA META", sub="DEJA TU NÚMERO ABAJO"), de=("La meta: dos mil", -.1), a=("Número diez", -.15),
       marcas=["La meta: dos mil", "deja tu número"], nombre="meta subs", y=.42),

    # ---------------- 10 · la Tierra de Moon
    puesto("Número diez", 10, "La Tierra", "BLACK OPS · MOON"),
    pv("Número diez", "moon_mapa", "Moon", dur=2.4, **_D2),
    mg_en(OBJ("Área 51 y la Luna", "Sin teletransporte. Están en el mismo mapa.", cabecera="RUTA PROHIBIDA"), "Si pudieras volar", 4.6, "objetivo luna", x=.345, y=.30),
    marca("Es un objeto, y se puede", "La Tierra", 384, "Falta muchísimo", dur=4.6, x=.50, y=.17, lento=True),
    mg_en(SE("ES PLANA", "UNA IMAGEN COLGADA EN LA NADA", giro=-6), "Es una imagen. Plana", 3.0, "sello plana", x=.70, y=.36),

    # ---------------- 9 · el piso que falta en Die Rise
    puesto("En el nueve", 9, "El piso que falta", "BLACK OPS 2 · DIE RISE"),
    pv("En el nueve", "die_rise_mapa", "Die Rise", dur=2.4, **_D2),
    mg(D_corte([("LO ALTO", "Aquí empiezas"), ("EL ELEVADOR", "La última parada"), ("UN PISO MÁS", "Sin luz ni muebles")], "EL ELEVADOR DEL PRINCIPIO", sello="NO SE VE"),
       de="Empiezas en lo alto", a=("Pero hay paredes", -.05), marcas=["Empiezas en lo alto", "el elevador del principio", "un piso más de los", "Ahí abajo no hay luz"],
       nombre="corte die rise", x=.70, y=.44),
    marca("No se ven: chocas", "Pared invisible", 6, "Aquí hay un muro", dur=3.4, x=.40, y=.40),
    ficha("hay otro piso escondido", "Otro edificio", "Alfombra. Parada de elevador. Y un pasillo que *termina en el aire*.", "INTEL / DIE RISE", dur=5.4, x=.70, y=.30),
    com("Sandi nos manda a buscar", "UgwQmaikyETNkYCgvrR4AaABAg", dur=6.6),
    mg_en(SE("SIN REGISTRO", "¿ALGUIEN LAS HA VISTO?"), "No las encontramos", 3.0, "sello botellas", x=.68, y=.70),

    # ---------------- 8 · Town esconde TranZit
    puesto("Número ocho", 8, "Lo que esconde Town", "BLACK OPS 2 · TOWN"),
    pv("Número ocho", "town", "Town", dur=2.6, **_D2),
    full(C.limite("TRANZIT SIGUE AQUÍ", 10, sub="Entero. Apagado."), de=("Pero si sales de ahí", -.1), a=("La cafetería está en su sitio", -.05),
         marcas=["Pero si sales de ahí", "TranZit todavía existe"], nombre="limite town"),
    mg_en(CONT(750, "PUNTOS", "LA PUERTA TODAVÍA COBRA"), "por setecientos cincuenta puntos", 3.0, "contador 750", x=.70, y=.30),
    pv("una caja misteriosa", "caja", "Caja misteriosa · descompuesta", dur=3.0, **_I2),
    ficha("Son los muebles que el juego", "Bloques negros", "Muebles apagados. *No se ven*, pero estorban.", "INTEL / LA CENTRAL", dur=4.4, x=.27, y=.28),

    # ---------------- 7 · la casa de Monty
    puesto("En el siete", 7, "La casa de Monty", "BLACK OPS 3 · REVELATIONS"),
    cam("En el siete", "monty", "Doctor Monty", dur=3.0, x=.82, y=.40, foco=(.44, .44, 1.1)),
    mg(D_acceso("LA CASA DE MONTY", "Revelations", 1), de=("Revelations empieza junto", -.1), a=("Y adentro hay de todo", -.05),
       marcas=["donde no te dejan entrar"], nombre="acceso monty", y=.34),
    pv("El de Samantha sí se visita", "samantha", "El cuarto de Samantha", dur=3.2, tam=340, x=.17, y=.40),
    mg_en(SE("SIN TERMINAR", "¿EL CUARTO DE MONTY?"), "quedó a medio terminar", 3.0, "sello sin terminar", x=.70, y=.36),

    # ---------------- 6 · el prisionero de TranZit
    puesto("Número seis", 6, "El prisionero", "BLACK OPS 2 · TRANZIT"),
    pv("Número seis", "tranzit_mapa", "TranZit", dur=2.4, **_D2),
    sil("No aparece. Ya estaba ahí", "avogadro", "Avogadro", None, dur=4.2, lado="der"),
    mg_en(SE("DESDE EL SEGUNDO UNO", "NÚCLEO DE LA CENTRAL"), "desde el primer segundo de la partida", 3.0, "sello segundo uno", x=.39, y=.36),
    PULSO_A,
    mg_en(LOGRO("Encontraste la palanca", "Felicidades"), "la palanca", 2.0, "logro palanca", x=.5, y=.30),

    # ---------------- 5 · las cabezas de Origins
    puesto("En el cinco", 5, "Las tres cabezas", "BLACK OPS 2 · ORIGINS"),
    pv("En el cinco", "origins_mapa", "Origins", dur=2.4, **_D2),
    mg_en(SE("ESTÁ VACÍA", "LA CABEZA DEL ROBOT"), "del robot está vacía", 2.2, "sello vacia", x=.30, y=.36),
    mg(D_linea("BAJO LA MONTAÑA, FUERA DEL MAPA", [("1", "Freya", "Cuarto"), ("2", "Thor", "Cuarto"), ("3", "Odín", "Cuarto")]),
       de=("Freya, Thor", -.2), a=("Y cuando el gigante sale", -.1), marcas=["Freya, Thor", "Thor y Odín", "Odín#1"], nombre="linea cabezas", y=.28),
    ban("Y cuando el gigante sale", "robot", "Baja, paso a paso", "Hasta desaparecer", dur=4.0, y=.24, foco=(.5, .4, 1.3)),

    # ---------------- 4 · la torre de Gorod Krovi
    puesto("Número cuatro", 4, "La torre", "BLACK OPS 3 · GOROD KROVI"),
    pv("Número cuatro", "gorod_mapa", "Gorod Krovi", dur=2.4, **_D2),
    carr([("cap_rota", "La hoja rota"), ("cap_codigos", "Los códigos"), ("cap_braille", "¿Braille?"), ("cap_maquina", "La máquina")],
         de=("una hoja rota en pedazos", -.3), a=("El mapa salió en julio", -.1),
         marcas=["una hoja rota en pedazos", "una página de puros", "puntos como de braille", "y una máquina de escribir"], titulo="EN EL PISO DE LA TORRE"),
    mg_en(OBJ("Julio de 2016", "Los encontraron la misma semana", cabecera="GOROD KROVI SALE A LA VENTA"), "El mapa salió en julio", 4.4, "objetivo julio", x=.345, y=.30),
    com("Antiflow nos agradece", "Ugx204D6qFyKzana8KZ4AaABAg", dur=6.2),

    # ---------------- 3 · el cuarto tapiado de Five
    puesto("En el tres", 3, "El cuarto tapiado", "BLACK OPS · FIVE"),
    pv("cuelga un retrato de Richtofen", "cap_retrato", "El retrato de Richtofen", dur=3.0, tam=360, x=.17, y=.42),
    full(C.atraviesa(cap("retrato_l"), cap("tapiado_l"), "EL CUARTO TAPIADO", "Tank Dempsey no mira a nadie"),
         de=("Y con otro retrato", -1.4), a=("Lo terminaron", -.05), marcas=[("Y con otro retrato", -1.2), "que no mira a nadie"], nombre="atraviesa dempsey"),
    mg_en(SE("CERRADO", "PARA SIEMPRE"), "y lo cerraron para siempre", 2.2, "sello tapiado", x=.70, y=.36),
    com("Emmanuel nos recordó", "Ugz4bQ0UdJ-sSbQ-51p4AaABAg", dur=6.2),
    cam("Primero le borran la memoria", "dempsey", "Dempsey", dur=4.0, x=.82, y=.42),

    # ---------------- 2 · el que flota afuera de Kino
    puesto("Número dos. El que flota", 2, "El que flota", "BLACK OPS 3 · KINO DER TOTEN"),
    pv("Número dos. El que flota", "kino_mapa", "Kino der Toten", dur=2.4, **_D2),
    mg(D_placa("Sin nombre", ["Sin cabeza", "No camina", "No ataca"], "desconocido", k=1.3), de=("Sin cabeza#1", -.1), a=("Nikolai dice que", -.15),
       marcas=["Sin cabeza#1", "No camina", "No ataca", "Nadie ha explicado"], nombre="placa zombi", x=.785, y=.34),
    com("Nikolai dice que", "UgzQldsMhfZHNqSl5Px4AaABAg", dur=6.6),
    pv("Entra tú, y dile", "cap_zombi", "Díselo a él", dur=3.4, tam=400, **_D),

    # ---------------- 1 · las celdas
    puesto("Y el número uno. Las celdas", 1, "Las celdas", "BLACK OPS 2 · MOB OF THE DEAD"),
    pv("Y el número uno. Las celdas", "mob_mapa", "Mob of the Dead", dur=2.6, **_D2),
    full(C.atraviesa(cap("reja_l"), cap("cabeza_l"), "LA CELDA QUE NADIE ABRE", "Una cabeza en el lavabo"),
         de=("Y en el lavabo, una cabeza", -1.9), a=("Si le quitas las sombras", -.05), marcas=[("Y en el lavabo, una cabeza", -1.6), ("Y en el lavabo, una cabeza", .15)],
         nombre="atraviesa mob"),
    mg_en(_crece(SE("OJOS ENCENDIDOS", "SIN SOMBRAS"), .8), "los ojos le siguen brillando", 2.4, "sello ojos", x=.74, y=.20),
    mg(D_linea("CÓMO ENTRAR", [("X", "Llave", "No hay"), ("X", "Paso secreto", "No hay"), ("X", "Premio", "No hay")]),
       de="No hay llave", a=("Y aun así, alguien se sentó", -.1), marcas=["No hay llave", "No hay paso secreto", "No hay premio"], nombre="linea sin llave", y=.28),

    # ---------------- cierre
    dict(tipo="mg", fn=X.cierre(P("promo_sin_resolver"), "Los Easter eggs SIN RESOLVER", faltan=2000 - SUBS - 1, meta="PARA LLEGAR A 2000"),
         de="A los secretos de este otro", a=("Expediente cerrado", -.1), marcas=["A los secretos de este otro", "Y si te suscribes"], x=.5, y=.5, sale=.3,
         nombre="MG cierre promo", ver=3.0),
    mg_en(SE("CERRADO", "EXPEDIENTE 141"), "Expediente cerrado", 1.8, "sello cierre", x=.33, y=.42),
    mg_en(LOGRO("Retírate, soldado", "Expediente 141"), "Retírate, soldado", 2.4, "logro retirate", x=.5, y=.30),
]

# Citas ORIGINALES (volumen de voz) + sonidos del kit
_P = ["Número veinte. Los archiveros", "En el diecinueve", "Número dieciocho", "En el diecisiete", "Número dieciséis", "En el quince", "Número catorce",
      "En el trece", "Número doce", "En el once", "Número diez", "En el nueve", "Número ocho", "En el siete", "Número seis", "En el cinco", "Número cuatro",
      "En el tres", "Número dos. El que flota", "Y el número uno. Las celdas"]
_S = ["Alguien escribió un chiste", "Wrecks. O sea", "Nadie lo ha confirmado", "el jefe ya está ahí", "Como cualquier oficina", "Es una imagen. Plana",
      "quedó a medio terminar", "y lo cerraron para siempre", "Nadie ha explicado", "Expediente cerrado"]
PISTAS = CITAS + [dict(sfx="cod_puesto", en=p, vol=.22) for p in _P] + [dict(sfx="cod_sello", en=p, vol=.22) for p in _S] + [
    dict(sfx="cod_radio", en="Usuario: Teddy", vol=.18), dict(sfx="cod_logro", en="la palanca", vol=.20)]
