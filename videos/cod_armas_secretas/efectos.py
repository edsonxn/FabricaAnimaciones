# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Los 20 secretos de las ARMAS de los Zombies de CoD» (SECUENCIA YT, Expediente 141, 4-ene-2027).
Base: videos/cod_prohibidos/efectos.py. MG NUEVOS (§R48): nucleo/mg_cod_armas.py = AR.banco (p20, p04), AR.leet (p19), AR.microondas (p17),
AR.forja (p13, p11, p10, p09), AR.coordenadas (p05). Citas ORIGINALES del juego: cita_mono (p18), cita_pap (p02), cita_jeb (p01) en los huecos «post».
    fx --seco = tiempos ;  FAB_FX_FINAL=1 ... fx hoja = cuadros finales (siempre dentro de turno.py)
"""
import os

import mg_cod as C
import mg_cod_armas as AR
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


def puesto(en, n, titulo, sub, dur=3.8):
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


SUBS = 1390                                               # suscriptores del 31-dic (volver a leer antes de `video`)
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
# mono: 2aGtzDEjqns 8.3-14.95 (gritos y explosión) + 16.5-22.15 (la niña) · pap: Pack-a-Punch_Extended_Jingle.ogg 22.55-37.9 · jeb: Jebediah_Record4 87.95-103.15
_G = .35
_M = ("la musiquita no suena. Escucha|fin", 0); _J = ("Y empieza contando una historia. Escucha|fin", 0); _B = ("fue al cementerio. Escucha|fin", 0)


def _t(ancla, s): return (ancla[0], round(ancla[1] + s, 2))


PULSO_M = mg(D_pulso("EL MONO, EN EL HORNO", "GRITANDO", "EXPLOTÓ", "SONIDO ORIGINAL · DER RIESE"), de=_t(_M, .05), a=_t(_M, _G + 6.7),
             marcas=[_t(_M, _G), _t(_M, _G + 6.0)], nombre="pulso mono", x=.36, y=.62)
NINA = mg(_denso(X.legible("radio", "LA NIÑA", "«¿Por qué eres tan cruel con el señor Mono?»", origen="SONIDO ORIGINAL DEL JUEGO", k=1.35)), de=_t(_M, _G + 6.75), a=_t(_M, 12.9),
          marcas=[], nombre="radio nina", x=.44, y=.62)
DISCO_P = mg(D_linea("LO QUE CUENTA LA CANCIÓN", [("1", "Jeb Brown", "El herrero del pueblo"), ("2", "Su madre", "La mordieron"), ("3", "Los ángeles", "Bajan a hablarle"), ("4", "La máquina", "El Pack-a-Punch")]),
             de=_t(_J, .05), a=_t(_J, _G + 15.3), marcas=[_t(_J, _G + s) for s in (.3, 3.4, 8.1, 11.7)], nombre="linea cancion", y=.70)
CINTA_B = mg(D_cinta("LA CONFESIÓN DE JEB BROWN", [("Jeb Brown", "Quizá fue el whisky. Quizá, el delirio."), ("Jeb Brown", "No sé cómo decirlo…"), ("Jeb Brown", "La desenterré. Y la llevé al pueblo.")],
                     origen="DISCO ORIGINAL · TAG DER TOTEN"),
             de=_t(_B, .05), a=_t(_B, _G + 15.2), marcas=[_t(_B, _G + s) for s in (.2, 4.2, 6.2)], nombre="cinta jeb", y=.46)
CITAS = [dict(sfx="cita_mono", en=_t(_M, _G), vol=1.0, voz=True), dict(sfx="cita_pap", en=_t(_J, _G), vol=.95, voz=True),
         dict(sfx="cita_jeb", en=_t(_B, _G), vol=1.15, voz=True)]
_PAP = P("packapunch")
_DA = dict(x=.80, y=.40, tam=440); _IA = dict(x=.19, y=.42, tam=420)

FX = [
    # ---------------- GANCHO: la máquina que se tragó a una mujer
    dict(tipo="mg", fn=X.legible("censurado", "PACK-A-PUNCH", [("ENTRÓ", "UNA MUJER"), ("SALIÓ", "NADA"), ("¿QUIÉN ERA?", "ESTÁ EN EL NÚMERO 1")], foto=P("cap_fantasma"), cabecera="EXPEDIENTE 141 · ARCHIVO CENSURADO", k=1.0),
         de=("El Pack-a-Punch, la máquina que mejora", .9), a=("Y no es lo único que te escondían", -.1), marcas=["se tragó a una mujer", ("se tragó a una mujer", 1.1), "Y tú ya la conociste"],
         x=.5, y=.5, sale=.2, nombre="MG gancho censurado", ver=2.0),
    mg(AR.forja("THUNDERGUN", "LOBO FEROZ", maquina=P("lobo_letras"), titulo="LO QUE LLEVA PINTADO"), de=("La Thundergun lleva pintada", -.05), a=("Una pistola de World at War", -.1),
       marcas=["La Thundergun lleva pintada", "sacada de un cuento infantil"], nombre="forja gancho", y=.52),
    rel("Una pistola de World at War", "c3000", "La Colt mejorada", "Te insulta con números", dur=3.6, x=.78, y=.50, tam=520),
    pv("Y el nombre de la Baby Gun", "cap_grabado", "El nombre de la Baby Gun", dur=4.4, x=.5, y=.50, tam=900, marco="clasico", estancia="kenburns"),
    dict(tipo="mg", fn=X.anuncio([(P("cap_five"), "Five"), (P("cap_traje"), "Call of the Dead"), (P("cap_kt4b"), "Zetsubou No Shima"), (P("cap_orion"), "IX")], 20, "SECRETOS",
                                 gancho="LAS ARMAS DE LOS ZOMBIES", remate="EL 20: LO LLEVABAS EN LAS MANOS", luz=1.25),
         de="Expediente ciento cuarenta y uno: los veinte", a=("Número veinte", -.1),
         marcas=["Expediente ciento cuarenta y uno", "los veinte secretos", "de las armas de los Zombies", "Y el veinte lo llevabas"], x=.5, y=.5, sale=.06, nombre="MG anuncio lista", ver=4.0),

    # ---------------- 20 · Thundergun
    puesto("Número veinte. La advertencia", 20, "La advertencia", "THUNDERGUN · ASCENSION"),
    rel("Número veinte. La advertencia", "thundergun", "Thundergun", None, dur=3.4, x=.80, y=.40, tam=470),
    mg(AR.banco(P("_orig/Thundergun__Thunder_Gun"), [(.385, .47, "«Остережение: большой плохой волк»", "PRECAUCIÓN: LOBO FEROZ")], lleno=True, radio=225, aumento=1.6),
       de=("En los tubos del arma", -.1), a=("El de los tres cochinitos", -.05), marcas=["encontraron esto"], nombre="banco thundergun"),
    mg_en(SE("SOPLA", "Y SOPLA, Y SOPLA…"), "la Thundergun: sopla", 2.2, "sello sopla", x=.70, y=.34),
    mg_en(OBJ("El viento que mata", "Diseñado en la Unión Soviética", cabecera="ARMA SOVIÉTICA"), "Los soviéticos inventaron", 3.6, "objetivo viento", x=.345, y=.30),

    # ---------------- 19 · la Colt
    puesto("En el diecinueve", 19, "La pistola que te insulta", "WORLD AT WAR · DER RIESE"),
    pv("En el diecinueve", "riese_mapa", "Der Riese", dur=2.4, **_DA),
    rel("La Colt del principio", "colt", "Colt M1911", "La primera que tienes", dur=4.2, x=.78, y=.46, tam=480),
    rel("sale disparando granadas", "c3000", "Ya mejorada", "Dispara granadas", dur=3.6, x=.78, y=.46, tam=500),
    mg(AR.leet("C-3000 b1at-ch35", "", [(8, "i"), (14, "e"), (15, "s")]), de=("Parece un número de serie", -.05), a=("Te pasaste diez rondas", -.1),
       marcas=["el uno es una i", "el tres es una e", "y el cinco es una ese", "que aquí no voy a leer"], nombre="leet colt", y=.48),
    mg_en(LOGRO("Te contestó", "Diez rondas de burlas"), "Ella nada más te contestó", 2.4, "logro colt", x=.5, y=.30),

    # ---------------- 18 · el mono
    puesto("Número dieciocho", 18, "El mono que grita", "WORLD AT WAR · DER RIESE"),
    pv("El mono bomba toca los platillos", "cap_mono", "El mono bomba", dur=4.2, x=.80, y=.44, tam=430, marco="polaroid", estancia="flota"),
    PULSO_M, NINA,
    ficha("Él solo quería jugar", "El señor Mono", "No quería explotar. Solo quería *jugar*.", "INTEL / DER RIESE", dur=3.0, x=.70, y=.30),
    com("Creeper nos dejó la pista", "UgwLnXk-RqBfJULDHEZ4AaABAg", dur=6.4),
    rel("Es la misma de cuando se va la caja", "teddy", "El osito", "La misma risa", dur=3.2, x=.80, y=.48, tam=420),

    # ---------------- 17 · la Wave Gun
    puesto("En el diecisiete", 17, "Lo que de verdad es", "BLACK OPS · MOON"),
    pv("En el diecisiete", "moon_mapa", "Moon", dur=2.4, **_DA),
    pv("El arma de Moon infla", "wave_gun", "Wave Gun", dur=3.6, x=.80, y=.44, tam=460, marco="monitor", estancia="kenburns"),
    mg(AR.microondas(foto=P("cap_wave")), de=("Porque no es un láser", -.1), a=("El arma del futuro", -.1), marcas=["el arma tiene otro nombre", "suena un timbre"], nombre="microondas", y=.50),
    mg_en(SE("PARA RECALENTAR", "TRES MINUTOS, POTENCIA MEDIA"), "Y es para recalentar", 2.2, "sello recalentar", x=.62, y=.36),

    # ---------------- 16 · la Jet Gun
    puesto("Número dieciséis", 16, "La frase borrada", "BLACK OPS 2 · TRANZIT"),
    rel("Número dieciséis", "jetgun", "Jet Gun", None, dur=3.2, x=.79, y=.40, tam=500),
    pv("cuatro piezas, regadas", "plano_jet", "Cuatro piezas", dur=3.6, x=.80, y=.44, tam=440, marco="carta", estancia="flota"),
    mg(X.legible("parche", "TRANZIT · JET GUN", [("-", "¡Oh, sí! …"), ("+", "Mantén el botón para tomarla")], version=("ANTES", "HOY"), titulo="EL LETRERO DE LA MESA", sello="SE ACABÓ LA FIESTA", w=1180, k=1.25),
       de=("El letrero empezaba", -.05), a=("Y si la usas demasiado", -.05), marcas=["¡oh, sí!", "Hoy solo dice", ("Hoy solo dice", 1.6)], nombre="parche jetgun", y=.46),
    mg_en(SE("SOBRECALENTADA", "SE DESARMA SOLA"), "se te deshace en las manos", 2.4, "sello jet", x=.68, y=.36),
    com("Stneyder insiste en que", "Ugwk77qQh9xdL6QOHAp4AaABAg", dur=6.2),
    cam("avísale al chofer", "bus_driver", "El chofer", dur=3.4, x=.82, y=.44, foco=(.44, .30, 1.5)),

    # ---------------- 15 · Kimat
    puesto("En el quince", 15, "La mordida del perro", "BLACK OPS 2 · ORIGINS"),
    rel("El bastón del rayo de Origins", "baston", "Bastón del rayo", "La mordida de Kimat", dur=4.6, x=.77, y=.44, tam=560),
    mg_en(OBJ("Kimat", "No es un dios: es el perro del dios", cabecera="DUEÑO DE LA MORDIDA"), "Y Kimat es su perro", 2.0, "objetivo kimat", x=.345, y=.30),
    ficha("Sale de una leyenda de Filipinas", "Leyenda tinguian", "Kadaklan es el *dios del cielo*. Kimat, su perro.", "NORTE DE FILIPINAS", dur=4.8, x=.70, y=.30),
    mg(D_linea("CÓMO CAE UN RAYO", [("1", "Kadaklan", "Se enoja"), ("2", "Suelta a Kimat", "Baja del cielo"), ("3", "La mordida", "Donde caiga")]),
       de=("Cuando el dios se enoja", -.05), a=("Así que el arma más elegante", -.1), marcas=["Cuando el dios se enoja", "lo suelta", "sea un árbol, una casa"], nombre="linea kimat", y=.28),
    mg_en(SE("PERRO BRAVO", "AMARRADO A UN PALO"), "un perro bravo amarrado", 2.4, "sello perro", x=.70, y=.36),

    # ---------------- 14 · la V-R11
    puesto("Número catorce", 14, "El que siempre vuelve", "BLACK OPS · CALL OF THE DEAD"),
    rel("La V-R11", "vr11", "V-R11", "No mata: cura", dur=4.0, x=.78, y=.42, tam=520),
    mg(D_placa("Sin nombre", ["Traje", "Corbata", "Lentes"], "vuelve"), de=("Traje. Corbata", -.1), a=("Cures a quien cures", -.1), marcas=["Traje#1", "Corbata", "Lentes", "El mismo hombre"],
       nombre="placa traje", x=.75, y=.40),
    pv("siempre regresa la misma persona", "cap_traje", "El mismo hombre", dur=2.8, x=.26, y=.44, tam=560, marco="polaroid", estancia="flota"),
    mg_en(SE("OFICINISTA", "LUNES A VIERNES"), "Es un oficinista", 2.2, "sello oficinista", x=.68, y=.36),

    # ---------------- 13 · Typhoid & Mary
    puesto("En el trece", 13, "Las de la cocinera", "BLACK OPS · HS-10"),
    mg(AR.forja("HS-10", ["TYPHOID", "MARY"], foto=P("hs10"), maquina=_PAP, nota="Tifoidea y María"), de=("La HS-10 entra", -.05), a=("Existió. Mary Mallon", -.1),
       marcas=["La HS-10 entra", "y salen dos", "Tifoidea, y María"], nombre="forja typhoid", y=.50),
    leg("mary_mallon", "MARY MALLON", ["Cocinera en Nueva York", "Nunca se sintió enferma", "Contagió a las familias"], de=("Existió. Mary Mallon", -.05), a=("La encerraron en una isla", -.1),
        marcas=["cocinera en Nueva York", "Nunca se sintió enferma", "fue contagiando"]),
    mg(D_linea("MARY MALLON", [("1", "Encerrada", "En una isla"), ("2", "Libre", "Volvió a cocinar"), ("3", "Encerrada", "Hasta que murió")]), de=("La encerraron en una isla", -.05), a=("Repartía la muerte", -.1),
       marcas=["La encerraron en una isla", "Salió, volvió a cocinar", "y la encerraron otra vez"], nombre="linea mary", y=.28),
    rel("Igualito que la escopeta", "typhoid", "Typhoid & Mary", None, dur=3.0, x=.74, y=.52, tam=620),

    # ---------------- 12 · Gersh
    puesto("Número doce", 12, "No era una bomba", "BLACK OPS · ASCENSION"),
    rel("El dispositivo Gersh, de Ascension", "gersh", "Dispositivo Gersh", None, dur=4.0, x=.79, y=.44, tam=460),
    mg(D_acceso("TELETRANSPORTE DE BOLSILLO", "Lo inventaron para viajar", 1, concedido="ENTRA"), de=("lo inventaron para viajar", -.1), a=("Por eso, si saltas adentro", -.05), marcas=["Era un teletransporte"], nombre="acceso gersh", y=.34),
    marca("Apareces en otro lado", "Aquí apareces tú", 40, "Al azar, en el mapa", dur=3.2, x=.62, y=.36),
    mg_en(D_placa("Doctor Gersh", ["Inventor", "Atrapado adentro"], "mia"), "lo dejó atrapado adentro", 3.4, "placa gersh", x=.31, y=.46),
    com("Iceberg encontró estos", "UgwJw0Ow2ECxYRxfoth4AaABAg", dur=6.4),
    cam("el doctor Monty no hace regalos", "monty", "Doctor Monty", dur=3.2, x=.82, y=.42, foco=(.5, .40, 1.25)),

    # ---------------- 11 · Hyena Infra-dead
    puesto("En el once", 11, "Nombre de hiena", "BLACK OPS · CALL OF THE DEAD"),
    mg(AR.forja("SCAVENGER", "HYENA INFRA-DEAD", foto=P("scavenger"), maquina=_PAP, nota="H. Yena"), de=("El Scavenger, el francotirador", -.05), a=("Y no es por el animal", -.1),
       marcas=["El Scavenger, el francotirador", "Hyena Infra-dead", ("Hyena Infra-dead", 1.2)], nombre="forja hyena", y=.50),
    leg("carta_yena", "DR. HARVEY YENA", ["Construyó el rifle", "H. + Yena = hiena"], de=("Es por el hombre que lo construyó", -.05), a=("Y Yena guardaba un secreto", -.1), marcas=["Es por el hombre que lo construyó", "En inglés, se lee hiena"]),
    dict(tipo="mg", fn=X.legible("censurado", "HARVEY YENA", [("TRABAJA PARA", "GRUPO 935"), ("ESPÍA PARA", "ESTADOS UNIDOS")], cabecera="EXPEDIENTE 141 · ARCHIVO CENSURADO", w=1120, k=1.0),
         de=("Trabajaba para los alemanes", -.4), a=("Un espía encubierto", -.1), marcas=["Grupo nueve treinta y cinco", "para Estados Unidos"], x=.5, y=.48, sale=.3, nombre="MG censurado yena", ver=1.5),
    mg_en(SE("ENCUBIERTO", "FIRMÓ EL RIFLE"), "Que le puso su nombre", 2.2, "sello encubierto", x=.68, y=.36),

    # ---------------- meta
    com("Kiomi es el suscriptor", "UgyPCOADXNn9Nqkuxa54AaABAg", dur=5.2, x=.33, y=.26),
    com("Daniel fue el setecientos", "UgyLThkH7sqS2SyPJVl4AaABAg", dur=6.6, x=.62, y=.62, giro=2),
    com("Miguel se quejó", "Ugz9QdZfdDdBa1SmmLx4AaABAg", dur=5.0),
    mg(D_meta_subs(SUBS, 2000, titulo="LA META", sub="DEJA TU NÚMERO ABAJO"), de=("La meta: dos mil", -.1), a=("Número diez", -.15), marcas=["La meta: dos mil", "deja tu número#1"], nombre="meta subs", y=.42),

    # ---------------- 10 · DG-3 JZ
    puesto("Número diez", 10, "La firma", "WUNDERWAFFE · DER RIESE"),
    mg(AR.forja("WUNDERWAFFE DG-2", "DG-3 JZ", foto=P("wunderwaffe"), maquina=_PAP, nota="¿J. Z.?"), de=("El arma de rayos de Der Riese", -.05), a=("El tres se entiende", -.1),
       marcas=["El arma de rayos de Der Riese", "se vuelve la DG-3", "jota, zeta"], nombre="forja dg3", y=.50),
    pv("Son las iniciales de Jimmy Zielinski", "zielinski", "Jimmy Zielinski", dur=4.4, x=.76, y=.44, tam=620, marco="clasico", estancia="kenburns"),
    ficha("quizá, vienen de Die Glocke", "Die Glocke", "En alemán, *La Campana*. No está confirmado.", "TEORÍA / D Y G", dur=3.6, x=.70, y=.30),
    mg_en(SE("J. Z.", "PROPIEDAD DE JIMMY"), "Con las iniciales puestas", 2.4, "sello jz", x=.68, y=.36),

    # ---------------- 9 · Tokyo & Rose
    puesto("En el nueve", 9, "La voz de la radio", "BLACK OPS · PM63", dur=2.9),
    mg(AR.forja("PM63", ["TOKYO", "ROSE"], foto=P("tokyo"), maquina=_PAP, nota="Tokyo Rose"), de=("La PM63, mejorada", -.05), a=("era como les decían los soldados", -.1),
       marcas=["La PM63, mejorada", "Tokyo, y Rose", "Tokyo Rose"], nombre="forja tokyo", y=.50),
    mg_en(_denso(X.legible("radio", "TOKYO ROSE", "Música de su tierra. Y malas noticias.", origen="PROPAGANDA JAPONESA", k=1.35)), "Les ponían música de su tierra", 5.0, "radio tokyo", x=.42, y=.32),
    mg(D_linea("LA FECHA GRABADA", [("AÑOS 60", "La campaña", "Donde la usas"), ("1972", "La PM63", "En el arma")]), de=("la fecha en que la fabricaron", -.05), a=("Teletransportes, elemento", -.1),
       marcas=["La campaña donde la usas", "Mil novecientos setenta y dos"], nombre="linea 1972", y=.28),
    mg_en(SE("VIAJE EN EL TIEMPO", "ESTABA EN LA ETIQUETA"), "estaba en la etiqueta", 2.2, "sello etiqueta", x=.62, y=.36),

    # ---------------- 8 · Sliquifier
    puesto("Número ocho", 8, "La mejora guardada", "BLACK OPS 2 · DIE RISE"),
    rel("La Sliquifier, de Die Rise", "sliq", "Sliquifier", "Sin mejora", dur=4.4, x=.78, y=.44, tam=520),
    mg(X.legible("carpeta", "zombies/die_rise/armas", [("Sliquifier", "Die Rise", "EN EL JUEGO"), ("Sliquifier mejorada", "Die Rise", "GUARDADA")], resalta=(1,), nota="El charco dura el doble", cols=("ARMA", "MAPA", "ESTADO"), k=1.5),
       de=("Pero en los archivos del juego hay", -.05), a=("¿Por qué la guardaron", -.1), marcas=["Pero en los archivos del juego hay", "hay una versión mejorada", "dura el doble"], nombre="carpeta sliq", y=.44),
    mg_en(OBJ("Daño infinito", "En cualquier ronda. Hasta que un parche se lo quitó", cabecera="EL DISPARO DIRECTO"), "ya hacía daño infinito", 4.0, "objetivo sliq", x=.345, y=.30),
    com("Jack nos reclama que", "Ugx7T020JJc7lOwrGmB4AaABAg", dur=6.6),
    mg_en(LOGRO("Ascenso", "El mono, desde 2017"), "ya le dieron un ascenso", 2.4, "logro ascenso", x=.5, y=.30),

    # ---------------- 7 · Death of Orion
    puesto("En el siete", 7, "Está viva", "BLACK OPS 4 · IX"),
    rel("puedes cargar un escorpión", "orion", "La muerte de Orión", "Death of Orion", dur=5.0, x=.78, y=.46, tam=520),
    pv("Orión era el gran cazador", "orion_mapa", "Orión, el cazador", dur=4.2, x=.77, y=.44, tam=460, marco="museo", estancia="kenburns"),
    pv("se llama el beso de Serket", "serket", "Serket", dur=4.6, x=.80, y=.46, tam=400, marco="museo", estancia="kenburns"),
    mg_en(CONT(950, "PUNTOS", "EL FIN DE UN CAZADOR"), "por novecientos cincuenta puntos", 2.4, "contador 950", x=.70, y=.30),

    # ---------------- 6 · Five
    puesto("Número seis", 6, "El cuarto de armas", "BLACK OPS · FIVE"),
    pv("En los laboratorios del Pentágono", "five_mapa", "Five · el Pentágono", dur=2.4, **_DA),
    aba([("raygun", "Ray Gun"), ("howl", "Winter's Howl"), ("thundergun", "Thundergun")], de=("Ahí están la Ray Gun", -.05), a=("Las ves. Te acercas", -.1), marcas=["Ahí están la Ray Gun", "la Winter's Howl", "en un estante de metal"],
        nombre="abanico five", x=.33, y=.46, tam=330),
    mg(D_acceso("THUNDERGUN", "Favor de no tocar", 2), de=("Las ves. Te acercas", -.05), a=("Pero la Thundergun no estaba", -.1), marcas=["Y no puedes tomar"], nombre="acceso five", y=.34),
    aba([("jfk", "Kennedy"), ("nixon", "Nixon"), ("mcnamara", "McNamara"), ("castro", "Castro")], de=("las frases que Kennedy", -.3), a=("Iba a salir en ese mapa", -.1), marcas=["que Kennedy", "Nixon", "McNamara", "y Castro"],
        nombre="abanico presidentes", x=.36, y=.46, tam=310),
    mg_en(SE("LA QUITARON", "Y LA DEJARON A LA VISTA"), "La quitaron. Y dejaron", 2.6, "sello five", x=.70, y=.36),

    # ---------------- 5 · Baby Gun
    puesto("En el cinco", 5, "El nombre", "BLACK OPS · SHANGRI-LA"),
    rel("El arma que encoge zombis", "babygun", "Baby Gun", "31-79 JGb215", dur=4.4, x=.76, y=.44, tam=620),
    pv("Está grabado en el costado", "cap_grabado", "31-79 JGb215", dur=2.6, x=.5, y=.48, tam=980, marco="clasico", estancia="kenburns"),
    full(AR.coordenadas([("31", None), ("-", None), ("79", None), ("J", "10"), ("G", "7"), ("b", "2"), ("215", None)], "31° 10.72' N   ·   79° 2.15' E", 31.179, 79.036, "HIMALAYA"),
         de=("Y hay quien cree que es una dirección", -.05), a=("Pero si es casualidad", -.05), marcas=["Cambia cada letra por su lugar", "se convierte en coordenadas", "A las montañas del Himalaya", "Nadie lo ha confirmado"], nombre="coordenadas babygun"),
    com("Jesús extraña la época", "UgzNoxgYpM_sTobAWuJ4AaABAg", dur=6.4),

    # ---------------- 4 · KT-4 (serio)
    puesto("Número cuatro", 4, "Lo que está escrito", "BLACK OPS 3 · ZETSUBOU NO SHIMA"),
    pv("con veneno de araña", "spider", "Veneno de araña", dur=2.6, **_IA),
    mg(AR.banco(P("cap_kt4"), [(.735, .36, "解毒薬", "ANTÍDOTO")], lleno=True), de=("En la culata lleva una bolsa", -.1), a=("Y en el costado, otra frase", -.05), marcas=["con tres letras japonesas"], nombre="banco kt4"),
    ficha("Habla de un centro de investigación", "En el costado", "Centro de investigación de guerra bacteriológica: *731*.", "INSCRIPCIÓN / KT-4", dur=5.0, x=.70, y=.30),
    pv("La Unidad siete treinta y uno fue", "unidad731", "Unidad 731", dur=6.0, x=.74, y=.44, tam=620, marco="clasico", estancia="kenburns"),
    mg_en(SE("NUNCA JUZGADOS", "ENTREGARON LOS RESULTADOS"), "a varios de sus jefes", 3.6, "sello 731", x=.68, y=.36),

    # ---------------- 3 · Ray Gun
    puesto("En el tres", 3, "Nadie la pidió", "WORLD AT WAR · RAY GUN"),
    rel("En el tres, la Ray Gun", "raygun", "Ray Gun", None, dur=3.2, x=.79, y=.42, tam=480),
    pv("a un artista de Treyarch, Maxwell Porter", "porter", "Maxwell Porter", dur=4.6, x=.79, y=.44, tam=430, marco="polaroid", estancia="flota"),
    mg_en(CONT(1, "HORA AL DÍA", "SIN QUE NADIE SE LA PIDIERA"), "una hora al día", 3.0, "contador hora", x=.70, y=.30),
    mg_en(OBJ("Porter's X2", "Lleva su apellido", cabecera="RAY GUN MEJORADA"), "se llama Porter's X2", 3.8, "objetivo porter", x=.345, y=.30),
    mg_en(LOGRO("Empleado del mes", "Perdiendo el tiempo"), "dile que estás haciendo", 2.4, "logro jefe", x=.5, y=.30),

    # ---------------- 2 · la canción
    puesto("Número dos. La canción", 2, "La canción completa", "PACK-A-PUNCH"),
    pv("La tonada de la máquina", "packapunch", "Pack-a-Punch", dur=3.4, x=.80, y=.42, tam=380),
    DISCO_P,
    pv("nada más una canción", "cap_papdorado", "Pack-a-Punch de Tag der Toten", dur=5.0, x=.75, y=.44, tam=560, marco="clasico", estancia="kenburns"),
    mg_en(CONT(10, "AÑOS", "DESPUÉS"), "Pasaron diez años", 2.6, "contador 10", x=.30, y=.32),

    # ---------------- 1 · Jeb
    puesto("Y el número uno. Lo que Jeb", 1, "Lo que Jeb metió", "BLACK OPS 4 · TAG DER TOTEN"),
    mg(D_linea("1885", [("1", "La mina", "Un minero infectado"), ("2", "Su madre", "Muere en la puerta"), ("3", "La máquina", "Entra y mejora")]), de=("Cuenta que en mil ochocientos", -.05), a=("Y una noche, borracho", -.1),
       marcas=["un minero infectado", "a su madre en la puerta", "Después construyó la máquina"], nombre="linea 1885", y=.28),
    CINTA_B,
    mg(AR.forja("SU MADRE", "NADA", foto=P("fantasma"), maquina=_PAP), de=("y la metió en el Pack-a-Punch", -.3), a=("Pero cuando Jeb llegó", -.05), marcas=["y la metió en el Pack-a-Punch", "no salió nada"], nombre="forja madre", y=.50),
    pv("Tocando el piano", "cap_piano", "Buried", dur=2.8, x=.77, y=.44, tam=470, marco="clasico", estancia="kenburns"),
    cam("Y conoces a esa mujer", "fantasma_c", "El fantasma de Buried", dur=4.4, x=.77, y=.42, tam=560, foco=(.5, .36, 1.05)),

    # ---------------- cierre
    dict(tipo="mg", fn=X.cierre(P("promo_prohibidos"), "Los 20 lugares PROHIBIDOS", faltan=2000 - SUBS, meta="PARA LLEGAR A 2000"),
         de=("Están en este otro expediente", -.1), a=("Expediente cerrado", -.1), marcas=["Están en este otro expediente", "Y si te suscribes"], x=.5, y=.5, sale=.3, nombre="MG cierre promo", ver=3.0),
    mg_en(SE("CERRADO", "EXPEDIENTE 141"), "Expediente cerrado", 1.8, "sello cierre", x=.33, y=.42),
    mg_en(LOGRO("Retírate, soldado", "Expediente 141"), "Retírate, soldado", 2.4, "logro retirate", x=.5, y=.30),
]

_P = ["Número veinte. La advertencia", "En el diecinueve", "Número dieciocho", "En el diecisiete", "Número dieciséis", "En el quince", "Número catorce", "En el trece", "Número doce", "En el once", "Número diez",
      "En el nueve", "Número ocho", "En el siete", "Número seis", "En el cinco", "Número cuatro", "En el tres", "Número dos. La canción", "Y el número uno. Lo que Jeb"]
_S = ["la Thundergun: sopla", "Y es para recalentar", "se te deshace en las manos", "un perro bravo amarrado", "Es un oficinista", "Que le puso su nombre", "Con las iniciales puestas", "estaba en la etiqueta",
      "La quitaron. Y dejaron", "Expediente cerrado"]
PISTAS = CITAS + [dict(sfx="cod_puesto", en=p, vol=.22) for p in _P] + [dict(sfx="cod_sello", en=p, vol=.22) for p in _S] + [
    dict(sfx="cod_logro", en=p, vol=.20) for p in ("Ella nada más te contestó", "ya le dieron un ascenso", "dile que estás haciendo")] + [
    dict(sfx="micro_timbre", en="suena un timbre", vol=.45), dict(sfx="cod_radio", en="Les ponían música de su tierra", vol=.12)]
