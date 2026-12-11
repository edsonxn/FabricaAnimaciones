# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «5 atrocidades de Elden Ring que PISASTE sin saberlo» (SECUENCIA YT + KIT ATLAS 3D, Runa Caída, 4-dic-2026).
Molde: videos/er_marika_atrocidades/efectos.py (secuencia) + videos/fo_mojave_despues/efectos.py (tomas del Atlas y ventanas).
Reglas: docs/estilo_secuencia_yt.md § REGLA DE ORO y § Runa Caída · docs/estilo_atlas3d.md (U13: ≤ 20 s sin clip real).
- FICHAS: en español solo las citas es-ES verificadas (Cenizas de lágrima mimética, Hoja dactilocida, Prótesis de veterano,
  Shotel del eclipse; _investigacion/dossier.md). Lo verificado SOLO en inglés (Dedo marchito, traje y grasa festivos, capucha
  Nox, yelmo de Iji, vasija albináurica, hoz de marfil) va con su texto ORIGINAL en inglés y la voz lo traduce.
- Las fichas que caen dentro de una toma del Atlas (traje 275-291 en T3, capucha 435-450 en T4, vasija 841-853 en T6) van
  arriba a la derecha (_FX, _FY): la toma deja ese cuarto libre.
- PISTAS voz=True (sfx/, `post` en guion.py): s_albus (p1) · s_tragedia (p1b) · s_padre_expulsa (p1c) · s_latenna (p1d);
  durante cada una SOLO la traducción PARAFRASEADA arriba (y=.10): los clips de Stratek traen el subtítulo inglés abajo.
- pegatinas/alma_varada.png es el alma del Gran Ascensor de Dectus (R32): NO se usa (el alma de Dominula sale en su clip).
- MG NUEVOS (R48): tomos (introc) · molino (p4b) · forja_enterrada (p3b) · eclipse_fallido ×3 (p2, p2b) · mesa_peones ×3
  (gancho, p1d, p1e). Del kit con datos nuevos: cien (campaña 1 490 → 2 000), legajo de Gideon, abanico, carrusel.
- CARAS: gideon_cara, marika_cara, radagon_cara, mohg_cara, maliketh_cara (recortes desde arriba).
  FAB_FX_FINAL=1 python fab.py er_lugares_pisaste fx hoja    previews/fx_NN.jpg (MÍRALAS TODAS)
"""
import json
import os

import mg_er as E
import mg_tes as T
import peg_estilos as PE

_AQUI = os.path.dirname(os.path.abspath(__file__))
_PEG = os.path.join(_AQUI, "pegatinas")
_PAN = os.path.join(_AQUI, "pantallas")
_MAP = os.path.join(_AQUI, "mapas")
_FX, _FY = .70, .32     # fichas: arriba a la derecha
TEMA_MAPA = "er"
TEMA = "er"

CAMARA = {}
FUNDIDO = {}

_P = lambda s: os.path.join(_PAN, s + ".jpg")
_G = lambda s: os.path.join(_PEG, s + ".png")
FALTAN = []             # pantallas pedidas que aún no existen (se cubren con su alternativa)


def _hay(slug):
    return os.path.exists(_P(slug))


def pto(xy, nombre, foto=None, tipo=None):
    return (xy[0], xy[1], nombre, tipo, foto) if foto else (xy[0], xy[1], nombre, tipo)


CON_CARA = {"marika", "marika_reina", "melina", "hewg", "roderika", "rogier", "fia", "corhyn", "d_cazador", "queelign",
            "miquella", "malenia", "radahn", "radagon", "godwyn", "messmer", "mohg", "morgott", "godfrey", "godrick",
            "ranni", "rykard", "centinela", "asesina_cuchillo", "zampaheces", "midra"}   # el vitral las vuelve ilegibles


def peg(en, slug, titulo, dur=4.0, x=.17, y=.62, tam=400, **fijo):
    """Pegatina con animación de presentación variada (nucleo/peg_anim.py, regla del 5-nov-2026); los comentarios, tarjeta fija."""
    if slug.startswith("com_"):
        return dict(tipo="mg", fn=T.pegatina(_G(slug), titulo, tam), en=en, dur=dur, x=x, y=y, sale=.3,
                    nombre="pegatina " + slug, ver=1.0)
    import peg_anim as PA
    if (slug.endswith("_cara") or slug in CON_CARA) and "marco" not in fijo:   # vitral y cristal tapan la cara (25-nov)
        rec = PA.es_recorte(_G(slug))
        rot = PA.rotador(PA._video_de(_G(slug)), TEMA)
        fijo["marco"] = rot._saca("marco" + ("R" if rec else ""), [m for m in PA.MARCOS_TODOS if rec or m != "aura"],
                                  lambda o: o not in ("cristal", "vitral"), ult="marco")
    return dict(tipo="mg", fn=PA.variado(_G(slug), titulo, tam, tema=TEMA, **fijo), en=en, dur=dur, x=x, y=y, sale=.06,
                nombre="pegatina " + slug, ver=1.0)


def grande(en, slug, titulo, lado="izq", dur=4.6, tam=600, y=.48, **fijo):
    return peg(en, slug, titulo, dur=dur, x=.25 if lado == "izq" else .75, y=y, tam=tam, **fijo)


def com(en, cid, dur=6.0, x=.28, y=.32, tam=760):
    """Tarjeta del comentario REAL (nucleo/comentarios.tarjeta → pegatinas/com_<id>.png)."""
    return peg(en, "com_" + cid, "", dur=dur, x=x, y=y, tam=tam)


def rel(en, slug, nombre=None, sub=None, dur=4.5, x=.24, y=.44, tam=500):
    """Objeto flotando sobre un círculo de runas."""
    return dict(tipo="mg", fn=PE.reliquia(_G(slug), nombre, sub, tam, tema=TEMA), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="reliquia " + slug, ver=1.2)


def cam(en, slug, nombre=None, dur=3.8, x=.16, y=.66, tam=300, foco=(.5, .2, 2.0)):
    """Medallón para las menciones rápidas."""
    return dict(tipo="mg", fn=PE.camafeo(_G(slug), nombre, tam, foco, tema=TEMA), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="camafeo " + slug, ver=1.0)


def aba(fotos, de, a, marcas, nombre, x=.50, y=.58, tam=290):
    """Cartas que se abren en abanico cuando la voz enumera. fotos = [(slug, etiqueta ≤ 12 letras)]."""
    return dict(tipo="mg", fn=PE.abanico([(_G(s), t) for s, t in fotos], tam, tema=TEMA), de=de, a=a, marcas=list(marcas),
                x=x, y=y, sale=.35, nombre="abanico " + nombre, ver=2.0)


def leg(slug, titulo, lineas, de, a, marcas, sello=None, x=.22, y=.45, ancho=400):
    """Expediente de pergamino con retrato en sepia; `sello` = (texto, i_marca) se estampa con la voz."""
    return dict(tipo="mg", fn=PE.legajo(_G(slug), titulo, lineas, sello=sello, ancho=ancho, tema=TEMA), de=de, a=a,
                marcas=list(marcas), x=x, y=y, sale=.35, nombre="legajo " + slug, ver=1.6)


def pant(slug, de, a, zoom=(1.0, 1.10), pan=(0, 0, 0, 0), oscuro=0.0, alt=None):
    """Imagen REAL a pantalla completa (mg_wow.pantalla); si `slug` aún no existe, `alt` (otra pantalla que sí exista)."""
    if not _hay(slug):
        FALTAN.append(slug)
        slug = alt
    import mg_wow as M
    return dict(tipo="pantalla", fn=M.pantalla(_P(slug), zoom, pan, oscuro=oscuro), de=de, a=a,
                entra=.5, sale=.5, nombre="pantalla " + slug, ver=2.0)


def ficha(en, nombre, texto, tipo=None, icono=None, dur=6.0, a=None, y=None):
    """Ficha del inventario con la cita VERIFICADA. Sin `y`, se baja lo justo para que su borde de arriba quede ≥ 4 %."""
    fn = E.descripcion(nombre, texto, tipo=tipo, icono=_G(icono) if icono else None)
    if y is None:
        y = _FY
        try:
            y = max(_FY, (fn(30.0, 60.0, []).shape[0] / 2 + 46) / 1080)
        except Exception:            # stubs de _anclas.py
            pass
    d = dict(tipo="mg", fn=fn, en=en, x=_FX, y=y, sale=.35, nombre="ficha " + nombre, ver=1.6)
    if a:
        d.pop("en")
        d.update(de=en, a=a)
    else:
        d["dur"] = dur
    return d


def puesto(en, arriba, titulo, dur=3.4):
    return dict(tipo="mg", fn=E.puesto(arriba, titulo), en=en, dur=dur, y=.80, sale=.45, nombre="puesto " + titulo, ver=1.4)


def mg(fn, de, a, marcas, nombre, y=.50, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=marcas, x=x, y=y, sale=.4, nombre="MG " + nombre, ver=5.0)


def ban_p(de, a, arriba, titulo, nombre):
    """Rótulo `puesto` abajo con inicio y fin anclados."""
    return mg(E.puesto(arriba, titulo), de, a, [], nombre, y=.80)


def top(de, a, arriba, titulo, nombre):
    """Rótulo `puesto` ARRIBA (y=.10): diálogos que solo existen en inglés, PARAFRASEADOS (nunca entre comillas)."""
    return mg(E.puesto(arriba, titulo), de, a, [], "arriba " + nombre, y=.10)


def msg(lineas, de, a, marcas, nombre, y=.76):
    """Mensaje del suelo (texto ámbar)."""
    return mg(E.mensaje(lineas), de, a, marcas, "mensaje " + nombre, y=y)


def mapa(slug, puntos, de, a, marcas, titulo=None, sub=None, ventana=False, x=.70, y=.42, **kw):
    import mg_mapa as MP
    ruta = next((os.path.join(_MAP, slug + e) for e in (".jpg", ".png") if os.path.exists(os.path.join(_MAP, slug + e))),
                os.path.join(_MAP, slug + ".jpg"))
    fn = MP.mapa(ruta, puntos, TEMA_MAPA, titulo=titulo, sub=sub, modo="ventana" if ventana else "pantalla", **kw)
    if ventana:
        return dict(tipo="mg", fn=fn, de=de, a=a, marcas=marcas, x=x, y=y, sale=.35, nombre="mapa " + (titulo or slug), ver=3.0)
    return dict(tipo="pantalla", fn=fn, de=de, a=a, marcas=marcas, entra=.5, sale=.5, nombre="mapa " + (titulo or slug), ver=4.0)


# VARIAS IMÁGENES A LA VEZ (nucleo/presenta.py): máx. 1 de cada por video.
def _pres(fn, de, a, marcas, nombre):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=.5, y=.5, sale=.06, nombre=nombre, ver=4.0)


def _f(fotos):
    return [(_G(s), n) for s, n in fotos]


def carr(fotos, de, a, marcas, titulo=None, marco="carta"):
    import presenta as PR
    return _pres(PR.carrusel(_f(fotos), tema=TEMA, marco=marco, titulo=titulo), de, a, marcas, "carrusel")


def tabl(fotos, hilos, de, a, marcas, titulo=None):
    import presenta as PR
    return _pres(PR.tablero(_f(fotos), hilos, titulo, TEMA), de, a, marcas, "tablero")



# Comentarios (ESTADO.md; tarjetas en pegatinas/com_<id>.png). Cada uno UNA vez, cuando la voz lo lee.
C_GABO, C_OSCAR, C_ARIAN = "Ugzv3Eu8_Pr6aemftRV4AaABAg", "Ugzsmfw1Ut9wRQuKlj14AaABAg", "UgzlHcL03T3wAx3w5f14AaABAg"
C_ANDRES, C_JOHN_MESS, C_JOHN_MAR = "UgzV7KSI1059IV4oHpl4AaABAg", "Ugy5_7Xa027lIIO58mx4AaABAg", "Ugyek86zD1trzpfMTS14AaABAg"
C_ADRIAN, C_EDMAS, C_JOHN = "Ugx50Yf3kvPVD_GjV9x4AaABAg", "UgwzQlvlx_6Q8yMZKzZ4AaABAg", "Ugwe__peGvXlWabFMcp4AaABAg"
C_ALUCARD, C_LAVIDA = "Ugw3ESz4a837mnxH3fR4AaABAg", "Ugx8lk5TqzQ0pnOXzol4AaABAg"

# Los 4 diálogos ORIGINALES con la voz callada (regla del 31-oct-2026 y regla 10; cortes en sfx/, `post` en guion.py).
# Los clips de Stratek traen el subtítulo inglés abajo: la traducción PARAFRASEADA va arriba (top, y=.10).
P_ALBUS = "Y te dice esto. Escúchalo|fin"
P_TRAG = "te lo cuenta. Escúchalo|fin"
P_PADRE = "te confirma lo peor. Escúchalo|fin"
P_LAT = "te recibe así. Escúchalo|fin"
PISTAS = [
    dict(sfx="s_albus", en=P_ALBUS, vol=1.0, voz=True),
    dict(sfx="s_tragedia", en=P_TRAG, vol=1.0, voz=True),
    dict(sfx="s_padre_expulsa", en=P_PADRE, vol=1.0, voz=True),
    dict(sfx="s_latenna", en=P_LAT, vol=1.0, voz=True),
]

COLECCION = [("marika_cara", "Márika"), ("radagon_cara", "Radagon"), ("miquella", "Miquella"), ("malenia", "Malenia"),
             ("ranni", "Ranni"), ("melina", "Melina"), ("radahn", "Radahn"), ("morgott", "Morgott"), ("mohg_cara", "Mohg"),
             ("godrick", "Godrick"), ("godfrey", "Godfrey"), ("rykard", "Rykard"), ("messmer", "Messmer"),
             ("maliketh_cara", "Maliketh")]
_NC = [n for _, n in COLECCION]
MARCAS_COLECCION = ["de " + ", ".join(_NC[:3])] + [", ".join(_NC[i:i + 3]) for i in range(1, 12)] + \
    ["Messmer, Maliketh, y las", "Maliketh, y las tuyas"]

FX = [
    # ================================================================ GANCHO (0-39) · la aldea y el hombre de la Mesa
    ban_p(("En Liurnia, al pie de", -.1), ("Casas rotas, vasijas que", -.1), "En Liurnia, al pie de un acantilado",
          "Un pueblo destrozado", "pueblo"),
    cam(("vasijas que hablan", 0), "vasija_albinaurica", "Vasijas que hablan", dur=3.6, x=.84, y=.40, foco=(.5, .5, 1.0)),
    ban_p(("Casi todo el mundo pasa", -.1), ("Pero el hombre que ordenó", -.2), "Casi todo el mundo",
          "Mata al jefe y sigue su camino", "siguen"),
    puesto(("Pero el hombre que ordenó", 0), "El hombre que lo ordenó", "No está ahí", dur=3.2),
    grande(("Está en la Mesa Redonda", 0), "gideon_cara", "Te aconseja desde el primer día", lado="der", dur=5.6, tam=520,
           y=.44),
    # MG NUEVO mesa_peones (avance) · («te da también la dirección», -.3) → T1 (ver MG_NUEVOS abajo)

    # ---- introb · T1_alfileres (39-68) y Gabo
    com(("Gabo nos contó que empezó", 0), C_GABO, dur=6.6),
    ban_p(("Gabo, eso le pasa a", -.1), ("Lo bueno es que hoy", -.1), "Gabo", "Eso le pasa a casi todos", "gabo"),
    msg(["Sin lore.", "Basta con mirar al suelo."], ("Lo bueno es que hoy", -.1), ("Y antes de empezar, la", -.3),
        [("Lo bueno es que hoy", 0), ("Te va a bastar con", 0)], "mira al suelo"),

    # ---- introc · Óscar (crítica que lo deja en ridículo) + MG NUEVO tomos
    com(("Y antes de empezar, la", 0), C_OSCAR, dur=13.2),
    # MG NUEVO tomos · «Ligeramente.» → «caso» (ver MG_NUEVOS)
    ban_p(("Hoy los protagonistas son tan", -.1), ("En otros dos comentarios, Óscar", -.2), "Hoy, los protagonistas",
          "Son el suelo que pisaste", "suelo"),
    cam(("Óscar nos pidió a Ymir", 0), "ymir", "Ymir · apuntado", dur=4.6, x=.84, y=.40, tam=340, foco=(.50, .30, 2.2)),  # en su trono la cara sale chica (R44)
    ban_p(("Ymir, por su parte, todavía", -.1), ("Empezamos por el primer sitio", -.2), "Ymir, por su parte",
          "Videos de Óscar pedidos: cero", "ymir cero"),
    puesto(("Empezamos por el primer sitio", 0), "Empezamos", "Por el sitio del minuto uno", dur=3.6),

    # ================================================================ N.º 5 · CAPILLA DE LA ESPERA (T2_capilla 129-172)
    # ---- p5b · el dedo y el mensaje del suelo
    rel(("Su cuerpo guarda un dedo", 0), "dedo_marchito", "Dedo marchito del Sinluz", "desde el minuto uno", dur=5.2),
    ban_p(("Lo llevas en el inventario", -.1), ("Un dedo de cera de", -.4), "Lo llevas encima", "Desde el primer minuto",
          "inventario"),
    ficha(("Un dedo de cera de", -.3), "Tarnished's Wizened Finger",
          "A finger of corpse wax, so emaciated the bone is visible. It is a *relic of those who came before*, left to help "
          "those who would come after.",
          tipo="Herramienta · texto original en inglés", icono="dedo_marchito", a=("A esta capilla ya habían", -.2)),
    msg(["Antes que tú,", "ya habían llegado otros."], ("A esta capilla ya habían", -.1), ("Y en el suelo, al lado", -.3),
        [("A esta capilla ya habían", 0), ("Y lo único que queda", 0)], "antes que tu"),
    grande(("Y en el suelo, al lado", 0), "doncella_cadaver", "Tu doncella", lado="izq", dur=4.0, tam=460),
    msg(["Aunque el camino esté roto e incierto,", "reclama tu lugar como Señor del Círculo."],
        ("Dice que, aunque el camino", -.1), ("Te despiertas junto a un", -.2),
        [("Dice que, aunque el camino", 0), ("reclames tu lugar como Señor", 0)], "mensaje del suelo"),
    ban_p(("Te despiertas junto a un", -.1), ("Nadie te dice quién la", -.2), "Despiertas junto a un cadáver",
          "Y te mandan a por la corona", "corona"),
    puesto(("Nadie te dice quién la", 0), "Nadie te dice", "Quién la mató · cuántos hubo antes", dur=4.4),
    ban_p(("hace falta un portal escondido", -.1), ("casi nadie se molesta en usar|fin", .4), "Para volver",
          "Un portal escondido en Liurnia · y una llave", "portal"),

    # ================================================================ N.º 4 · DOMINULA (T3_dominula 246-297)
    # ficha del traje DENTRO de la toma (la toma deja libre el cuarto de arriba a la derecha de 275 a 291 s)
    ficha(("El traje de las bailarinas", -.2), "Festive Garb",
          "Ceremonial garb worn by dancers at the festivities in Dominula, the village of windmills. *Faintly bloodstained.*",
          tipo="Armadura · texto original en inglés", icono="traje_festivo", a=("Ligeramente Como quien dice", .4)),
    # ---- p4b · la grasa, el Árbol, el alma, MG NUEVO molino, Arian
    rel(("Luego está la grasa festiva", 0), "grasa_festiva", "Grasa festiva", "se unta en las armas", dur=4.8),
    ficha(("Se prepara mezclando, entre otras", -.3), "Festive Grease",
          "…made from a mixture of *bone shards*… The delightful festival is an old tradition; one old enough for the "
          "Erdtree to *tacitly tolerate* its endurance.",
          tipo="Herramienta · texto original en inglés", icono="grasa_festiva", a=("El Árbol Áureo La fe", -.2)),
    cam(("El Árbol Áureo La fe", 0), "arbol_aureo", "El Árbol Áureo · la fe de Márika", dur=3.6, x=.16, y=.40, foco=(.5, .45, 1.2)),
    # «Lo sabían» = MG NUEVO molino (avance), en MG_NUEVOS
    ban_p(("Y al sur del pueblo", -.1), ("Ay, oigo una melodía festiva", -.3), "Al sur del pueblo",
          "Un alma varada · solo habla si la tocas", "alma"),
    msg(["Oigo una melodía festiva…", "No, no… no me desuellen."], ("Ay, oigo una melodía festiva", -.2),
        ("Oye la música Y lo", -.1), [("Ay, oigo una melodía festiva", 0), ("No, no, no me desuellen", 0)],
        "desuellen"),
    ban_p(("Oye la música Y lo", -.1), ("Del Apóstol y de su", -.2), "Oye la música",
          "Y pide que no le arranquen la piel", "piel"),
    cam(("Del Apóstol y de su", 0), "apostol_render", "Video de Maliketh", dur=3.6, x=.84, y=.40, foco=(.5, .3, 1.2)),
    # MG NUEVO molino · («Un traje con sangre», -.35) → («Pero las bailarinas siguen», +.7)
    com(("Arian nos escribió que estos", 0), C_ARIAN, dur=6.8),
    ban_p(("Arian, para eso estamos", -.1), ("Y el Zampaheces, que ya", -.2), "Arian",
          "Lo que te perdías por no leer un traje", "arian"),
    cam(("Y el Zampaheces, que ya", 0), "zampaheces", "Apuntado", dur=3.8, x=.84, y=.40, foco=(.5, .3, 1.3)),

    # ================================================================ N.º 3 · NOKRON (T4_nokron 396-465)
    # ficha de la capucha DENTRO de la toma (cuarto de arriba a la derecha libre de 435 a 450 s)
    ficha(("Hace mucho tiempo, los Nox", -.3), "Nox Monk Hood",
          "Long ago, the Nox invoked the ire of the Greater Will, and were *banished deep underground*. Now they live under "
          "a *false night sky*, in eternal anticipation of their liege.",
          tipo="Armadura · texto original en inglés", icono="capucha_nox", a=("Desterrados, bajo un cielo falso", .6)),
    # ---- p3b · la lágrima, MG NUEVO forja_enterrada, la Hoja dactilocida
    puesto(("Y qué hicieron los de", 0), "¿Qué hicieron", "para merecer semejante castigo?", dur=3.8),
    rel(("Las cenizas de la lágrima", 0), "lagrima_mimetica", "Cenizas de lágrima mimética", "versión española", dur=4.4),
    ficha(("Las lágrimas miméticas son el", -.3), "Cenizas de lágrima mimética",
          "Las lágrimas miméticas son el resultado del intento de la Ciudad Eterna de *forjar a un señor*.",
          tipo="Cenizas de espíritu", icono="lagrima_mimetica", a=("Un pueblo que quiso fabricarse", -.4)),
    # MG NUEVO forja_enterrada · («Un pueblo que quiso», -.25) → («Y hay una prueba», -.2)
    puesto(("Y hay una prueba más", 0), "Una prueba más", "Pasa por tus manos", dur=3.4),
    rel(("La Hoja dactilocida En este", 0), "hoja_dactilocida", "Hoja dactilocida", "en el canal, «Hoja matadedos»",
        dur=5.4),
    cam(("la que le llevas a", 0), "ranni", "Se la llevas a Ranni", dur=3.6, x=.84, y=.40, foco=(.5, .3, 1.3)),
    ficha(("Esta hoja supuestamente nacida de", -.3), "Hoja dactilocida",
          "Esta hoja supuestamente nacida de un cadáver es el tesoro oculto de la Ciudad Eterna de Nokron. Este amuleto "
          "manchado de sangre es *la prueba de la alta traición* cometida por las ciudades eternas, y simboliza su caída.",
          tipo="Objeto clave", icono="hoja_dactilocida", a=("La prueba de la alta traición Lo", .6)),
    msg(["La prueba de la alta traición."], ("La prueba de la alta traición Lo", -.1), ("Es la prueba del crimen", -.3),
        [("La prueba de la alta traición Lo", 0)], "alta traicion"),
    ban_p(("Es la prueba del crimen", -.1), ("Y ella la quiere para", -.2), "Lo que le entregas a Ranni",
          "La prueba de un crimen", "crimen"),
    grande(("Y ella la quiere para", 0), "ranni", "Para lo que dice su nombre", lado="der", dur=3.8, tam=480),
    # ---- p3c · Iji
    grande(("Su consejero, Iji, lleva", 0), "iji", "Iji, consejero de Ranni", lado="izq", dur=4.0, tam=460),
    ficha(("Su descripción dice que lo", -.3), "Iji's Mirrorhelm",
          "Worn by those committed to *high treason*, it wards off the intervention of the Greater Will… Iji was afraid. "
          "*Terrified of his own treachery.*",
          tipo="Yelmo · texto original en inglés", icono="yelmo_iji", a=("Aterrado Sabía muy bien", .3)),
    msg(["Aterrado de su propia traición."], ("Estaba aterrado de su propia", -.1), ("Aterrado Sabía muy bien", .2),
        [("Estaba aterrado de su propia", 0)], "aterrado"),
    ban_p(("Sabía muy bien qué les", -.1), ("Una ciudad entera bajo tierra", -.2), "Iji lo sabía",
          "Qué les pasó a los últimos que lo intentaron", "ultimos"),
    ban_p(("Una ciudad entera bajo tierra", -.1), ("Y la próxima vez que bajes", -.2), "Nokron",
          "Esperando a un señor que nunca vuelve", "espera"),
    puesto(("Estás dentro de la celda", -.2), "No lo estás mirando", "Estás dentro de la celda", dur=3.8),

    # ================================================================ CAMPAÑA + N.º 2 · CASTILLO DE SÓL (T5_sol 598-629)
    mg(E.cien("Rumbo a los 2 000", 75, remate=("Cada estrella, veinte de ustedes", 1)),
       ("Antes del número dos hoy", -.2), ("Basta con el botón de", 1.8),
       [("hoy somos casi mil quinientos", 0), ("y vamos por los dos", 0)], "cien campana", y=.46),
    ban_p(("Pero en esa iglesia hay", -.1), ("Oh, gran sol", -.5), "En la iglesia del castillo",
          "Un alma varada que reza", "reza"),
    # MG NUEVO eclipse_fallido A · («Oh, gran sol», -.3) → («se tragara al sol», +.8)
    ban_p(("Y con eso, darle vida", -.1), ("Y arriba, en la azotea", -.3), "Rezaban por un eclipse",
          "Para dar vida a unos huesos sin alma", "huesos"),
    # ---- p2b · la azotea (MG NUEVO eclipse_fallido B), Niall, el Shotel (eclipse_fallido C)
    ban_p(("Y arriba, en la azotea", -.1), ("Señor Miquella, perdóname El", -.4), "En la azotea",
          "La última alma · le habla a alguien", "azotea"),
    # MG NUEVO eclipse_fallido B · «Señor Miquella, perdóname» → «sigue sin alma»
    pant("arbol_hieratico", ("Ya nunca podré verlo Tu", -.2), ("Señor Miquella Un castillo", -.1), zoom=(1.0, 1.08)),
    ban_p(("por encargo de Miquella para", -.1), ("No funcionó Y el último", -.2), "Por encargo de Miquella",
          "Devolverle el alma a un camarada", "encargo"),
    puesto(("No funcionó Y el último", 0), "No funcionó", "Y el último se muere pidiendo perdón", dur=4.4),
    puesto(("Quién era ese camarada sin", 0), "¿Quién era", "ese camarada sin alma?", dur=3.6),
    ban_p(("Tenemos un sospechoso Pero", -.1), ("Y luego está el comandante", -.2), "Tenemos un sospechoso",
          "Pero ese, para otro video", "sospechoso"),
    grande(("Y luego está el comandante", 0), "niall", "Comandante Niall", lado="izq", dur=4.0, tam=480),
    rel(("La Prótesis de veterano su", 0), "protesis_veterano", "Prótesis de veterano", "su pierna de metal", dur=4.2,
        x=.76),
    ficha(("El Comandante Niall, veterano del", -.3), "Prótesis de veterano",
          "…El Comandante Niall, veterano del Castillo de Sól, *ofreció su prótesis a cambio de las vidas* de los "
          "caballeros derrotados y apresados, a quienes reunió en un ejército apátrida.",
          tipo="Arma", icono="protesis_veterano", a=("En la versión japonesa no", .5)),
    msg(["No ofreció la prótesis.", "Ofreció su pierna."], ("En la versión japonesa no", -.1),
        ("Se quedó sin pierna para", .6), [("En la versión japonesa no", .4), ("Ofrece su pierna Se", 0)], "pierna"),
    ban_p(("Se quedó sin pierna para", -.1), ("La cuchilla de metal con", -.2), "Se quedó sin pierna",
          "Para comprar la vida de sus hombres", "comprar"),
    ban_p(("La cuchilla de metal con", -.1), ("Y en Sól, dice el", -.2), "La cuchilla con la que te patea",
          "Es lo que le pusieron en su lugar", "cuchilla"),
    rel(("Y en Sól, dice el", 0), "shotel_eclipse", "Shotel del eclipse", "versión española", dur=3.4),
    ficha(("el eclipse infunde un gran", -.4), "Shotel del eclipse",
          "En Sól, el eclipse infunde un gran temor, pero *no es posible apartar la mirada* ante tal fenómeno.",
          tipo="Arma", icono="shotel_eclipse", a=("Un castillo aterrado de lo", -.1)),
    # MG NUEVO eclipse_fallido C · «Un castillo aterrado» → «una y otra vez»
    # ---- p2c · Andrés y John (5-dic, el usuario: John PIDE un video dos veces, no critica → broma amable que termina a su favor)
    com(("Andrés nos escribió que siempre", 0), C_ANDRES, dur=6.2),
    ban_p(("Gracias, Andrés Lo de", -.1), ("Porque hablando de rezar dos", -.2), "Gracias, Andrés",
          "Lo de la elocuencia, lo mantenemos", "andres"),
    com(("En el video de Messmer nos", 0), C_JOHN_MESS, dur=10.6, x=.27, y=.30, tam=700),
    com(("Seis días después, en el", 0), C_JOHN_MAR, dur=7.8, x=.73, y=.62, tam=700),
    puesto(("Esta vez con puntos suspensivos", 0), "Misma frase · otra vez", "Ahora con puntos suspensivos", dur=4.0),
    ban_p(("John, el alma de la", -.1), ("Tú la rezas igualita", -.2), "John",
          "El alma de Sól al menos variaba su plegaria", "variaba"),
    puesto(("Tú la rezas igualita", 0), "Palabra por palabra", "Eso ya es pura devoción", dur=4.0),
    grande(("Sellen está apuntada", 0), "sellen", "Sellen · apuntada", lado="der", dur=3.6, tam=400, y=.38),
    ban_p(("Tu plegaria, a diferencia", -.1), ("Y esa mitad del medallón", -.2), "Tu plegaria, John",
          "Esta sí se escuchó", "plegaria"),
    rel(("Y esa mitad del medallón", 0), "medallon_izq", "Medallón secreto · izquierda", "la mitad de Sól", dur=4.6),
    puesto(("Y para el número uno", -.1), "Para el número uno", "Hay que volver a ese pueblo", dur=3.6),

    # ================================================================ N.º 1 · LA ALDEA DE LOS ALBINÁURICOS (T6_aldea 819-854)
    # ficha de la vasija DENTRO de la toma (cuarto de arriba a la derecha libre de 841 a 853 s)
    ficha(("La descripción de la vasija", -.2), "Albinauric Pot",
          "The Knights of the Cuckoos do declare. *Behold, thy defiled blood…*",
          tipo="Herramienta · texto original en inglés", icono="vasija_albinaurica", a=("Si hablas con una de", -.1)),
    grande(("sale un viejo Albus", 0), "albus", "Albus", lado="der", dur=4.2, tam=480),
    # ---- PISTA 1: s_albus (8,35 s)
    top((P_ALBUS, .1), (P_ALBUS, 8.4), "Albus · en inglés", "Los sembradores de maldiciones lo arrasaron",
        "pista albus"),
    # ---- p1b · el medallón, la hoz, Nepheli
    msg(["Estamos acabados.", "Todo el pueblo está acabado."], ("Estamos acabados Todo el", -.1),
        ("Albus te entrega media medalla", -.3), [("Estamos acabados Todo el", 0), ("Todo el pueblo está acabado", 0)],
        "acabados"),
    rel(("Albus te entrega media medalla", 0), "medallon_der", "Medallón secreto · derecha", "la mitad de Albus", dur=4.8),
    ban_p(("Te dice que a los", -.1), ("El refugio de Miquella Su", -.2), "Una tierra elegida",
          "Y el medallón es la llave de la ciudad", "llave"),
    cam(("El refugio de Miquella Su", 0), "miquella", "El refugio de Miquella", dur=3.4, x=.84, y=.40, foco=(.30, .44, 2.0)),
    ban_p(("Su gente murió defendiendo la", -.1), ("Hasta sus hoces de marfil", -.2), "Su gente murió",
          "Defendiendo la llave de un sitio al que nunca llegó", "nunca llego"),
    ficha(("Hasta sus hoces de marfil", -.2), "Ivory Sickle",
          "…dedication to the Haligtree, *despite never having entered its presence*.",
          tipo="Arma · texto original en inglés", icono="hoz_marfil", a=("Y quién mandó a los", -.2)),
    puesto(("Y quién mandó a los", 0), "¿Quién mandó", "a los que arrasaron el pueblo?", dur=3.6),
    grande(("Nepheli, la guerrera que te", 0), "nepheli", "Nepheli Loux", lado="der", dur=4.6, tam=480),
    ban_p(("Si sigues su historia hasta", -.1), (P_TRAG, -.05), "Si sigues su historia",
          "Hasta el final, en la Mesa Redonda", "historia"),
    # ---- PISTA 2: s_tragedia (9,55 s)
    top((P_TRAG, .1), (P_TRAG, 9.6), "Nepheli · en inglés", "Ya no puede fiarse de su padre: él ordenó esa tragedia",
        "pista tragedia"),
    # ---- p1c · su padre
    msg(["¿Dónde está la justicia", "que él predica?"], ("Dónde está la justicia que", -.2), ("Su padre Nepheli es", -.2),
        [("Dónde está la justicia que", 0)], "justicia"),
    leg("gideon_cara", "Sir Gideon Ofnir", ["el Omnisciente", "Consejero de la Mesa Redonda", "Padre de Nepheli"],
        ("Su padre Nepheli es", -.2), ("Y cuando vuelves a hablar", -.2),
        ["Su padre Nepheli es", "el Omnisciente El hombre", "Redonda que te da consejos", ("Su padre Nepheli es", .6)],
        sello=("SU PADRE", 3), ancho=480),
    ban_p(("Y cuando vuelves a hablar", -.1), (P_PADRE, -.05), "Cuando vuelves a hablar con ella", "Te confirma lo peor",
          "peor"),
    # ---- PISTA 3: s_padre_expulsa (8,45 s)
    top((P_PADRE, .1), (P_PADRE, 8.5), "Nepheli · en inglés", "La echó por quitar de en medio a sus peones",
        "pista padre"),
    # ---- p1d · MG NUEVO mesa_peones, Ensha (clip), T7_direccion (1000-1027), Adrián, Latenna
    # MG NUEVO mesa_peones · («Su padre la echó», -.3) → «que mataste»
    ban_p(("que mataste con la ayuda", -.1), ("Y aquí entras tú En", -.2), "El Asesino de augurios",
          "Lo mataste tú, con Nepheli", "asesino"),
    puesto(("Y aquí entras tú En", 0), "Y aquí", "Entras tú", dur=2.8),
    grande(("te embosca Ensha El subordinado", 0), "ensha", "Ensha · subordinado de Gideon", lado="der", dur=4.4, tam=460),
    com(("Adrián nos lo pidió en", 0), C_ADRIAN, dur=7.2),
    ban_p(("Adrián, aquí los tienes Y", -.1), ("Es lo que te hizo", -.2), "Adrián", "Aquí los tienes", "adrian"),
    puesto(("Es lo que te hizo", 0), "Lo peor no es lo que hizo él", "Es lo que te hizo hacer a ti", dur=2.7),
    grande(("La mujer de la cueva", 0), "latenna", "Latenna, la albináurica", lado="der", dur=4.6, tam=480),
    ban_p(("Vive con su lobo, Lobo", -.1), ("Y cuando llegas, antes de", -.2), "Su lobo, Lobo", "Su mejor mitad", "lobo"),
    ban_p(("Y cuando llegas, antes de", -.1), (P_LAT, -.05), "Cuando llegas", "Antes de saber quién eres", "llegas"),
    # ---- PISTA 4: s_latenna (13,25 s)
    top((P_LAT, .1), (P_LAT, 6.6), "Latenna · en inglés", "Sinluz inmundo: ¿qué quieres?", "pista lat 1"),
    top((P_LAT, 6.6), (P_LAT, 13.3), "Latenna · en inglés", "Ya le dijo al bruto que no tiene el medallón",
        "pista lat 2"),
    # ---- p1e · el bruto que todo lo oye, MG NUEVO mesa_peones (recadero)
    msg(["¿No le bastó", "con su otra mitad?"], ("No le bastó con su", -.2), ("Un bruto que todo lo", .15),
        [("No le bastó con su", 0), ("No le bastó con su", .4)], "otra mitad"),
    ban_p(("Un bruto que todo lo", .2), ("Y en todo el juego", -.2), "Un bruto que todo lo oye",
          "Otro Sinluz, que llegó antes", "bruto"),
    grande(("hay uno solo que presume", 0), "gideon_cara", "Gideon, el Omnisciente", lado="der", dur=4.6, tam=500,
           marco="museo"),
    puesto(("Esa es la atrocidad que", 0), "Número uno", "La atrocidad que pisaste", dur=3.4),
    # MG NUEVO mesa_peones (recadero) · («Una mujer interrogada», -.3) → fin de p1e

    # ================================================================ CIERRE (T8_expediente 1116-1152)
    com(("Edmas nos preguntaba si alguien", 0), C_EDMAS, dur=6.6),
    ban_p(("Edmas, después de hoy, la", -.1), ("Boc, de momento, se salva", -.2), "Edmas",
          "La lista de inocentes no ha crecido", "inocentes"),
    cam(("Boc, de momento, se salva", 0), "boc", "Boc · se salva", dur=3.2, x=.84, y=.40, foco=(.5, .35, 1.2)),
    puesto(("Tú, en cambio, ya sabes", 0), "Tú, en cambio", "Ya sabes lo que hiciste en Liurnia", dur=3.6),
    # ---- cierreb · comentarios, próximos, colección, Tamriel
    com(("John dice que nos sigue", 0), C_JOHN, dur=6.4),
    com(("Y Alucard nos va a", 0), C_ALUCARD, dur=5.4, x=.72),
    ban_p(("Alucard, este dura poco más", -.1), ("Gracias a los dos Y", -.2), "Alucard",
          "Veinte minutos: para tus turnos, casi un descanso", "alucard"),
    ban_p(("Gracias a los dos Y", -.1), ("Ahora mismo, los que más", -.2), "Cada comentario se lee",
          "Los buenos y los otros", "se lee"),
    aba([("bayle", "Bayle"), ("midra", "Midra")], ("Ahora mismo, los que más", -.2), ("Dinos cuál va primero|fin", .8),
        ["son Bayle y Midra", "y Midra, el Señor"], "proximos", x=.30, tam=320),
    com(("que ya va por el día", -.2), C_LAVIDA, dur=5.2, x=.72, y=.30, tam=640),
    carr(COLECCION, ("En el canal tienes las", -.2), ("Suscríbete, que vamos por", 0), MARCAS_COLECCION,
         titulo="La colección"),
    puesto(("Suscríbete, que vamos por", 0), "Suscríbete", "Rumbo a los 2 000", dur=3.4),
    ban_p(("Crónicas de Tamriel, nuestro canal", -.3), ("Y la próxima vez que empieces", -.2), "Nuestro canal hermano",
          "Crónicas de Tamriel · Skyrim", "tamriel"),
    ban_p(("Y la próxima vez que empieces", -.1), ("Tu doncella sigue ahí", -.4), "Cuando despiertes en la capilla",
          "Date la vuelta", "vuelta"),
    grande(("Tu doncella sigue ahí", -.2), "doncella_cadaver", "Tu doncella sigue ahí", lado="izq", dur=4.2, tam=520,
           marco="museo"),
]

# ---------------------------------------------------------------- MG NUEVOS (R48, flujo animaciones-nuevas 4-dic; mg_er)
LIBROS = [("Radagon", 463), ("Miquella", 1215), ("Ranni", 737), ("Malenia", 1175), ("Melina", 1232), ("Radahn", 1479),
          ("Morgott", 1268), ("Mohg", 1453), ("Godrick", 1496), ("El Sinluz", 1678), ("Godfrey", 1503), ("Rykard", 1609),
          ("Messmer", 1495), ("Maliketh", 1476), ("Márika", 1478)]   # duraciones en s: canales/metricas/runa_caida_2026-12-04.json
CARAS = dict(jefe=("Sir Gideon Ofnir", "el Omnisciente", _G("gideon_cara"), (.44, .30, 1.7), 1.2),
             hija=("Nepheli", "su hija", _G("nepheli"), (.50, .27, 1.9)),
             peon=("Asesino de augurios", "su peón", _G("asesino_augurios"), (.57, .22, 4.2), 1.15),
             sub=("Ensha", "su subordinado", _G("ensha"), (.50, .22, 2.3), 1.35),
             cueva=("Latenna", "la albináurica", _G("latenna"), (.54, .25, 2.9), 1.25))
_VAS = _G("vasija_albinaurica")
MG_NUEVOS = [
    # gancho: avance del tablero (termina antes de T1)
    mg(E.mesa_peones("avance", casillas=("El pueblo", None), vasija=_VAS), ("te da también la dirección", -.3),
       ("terminar el trabajo|fin", 1.0), ["te da también la dirección", "Para que vayas tú", "terminar el trabajo"],
       "mg mesa avance"),
    # introc: la torre de los quince (Óscar, «ligeramente»)
    mg(E.tomos(LIBROS), ("Ligeramente. Quince", -.15), ("Hoy los protagonistas", .3),
       ["Ligeramente. Quince", "Quince videos", "con la fuente", "pantalla", ("Pero ligeramente", .15), "te hicimos caso"],
       "mg tomos"),
    # p4b: el Árbol que aparta su luz (avance) y las cuatro aspas
    mg(E.molino(modo="avance", w=1200, h=660), ("Lo sabían", -.25), ("para otro lado|fin", .55),
       ["Lo sabían", ("para otro lado", .3)], "mg molino avance", y=.46),
    mg(E.molino(pruebas=(("Un traje con sangre", _G("traje_festivo"), "gota", None),
                         ("Una grasa de huesos", _G("grasa_festiva"), "huesos", None),
                         ("Un alma que tiembla con la música", None, "tiembla", None))),
       ("Un traje con sangre", -.35), ("Pero las bailarinas siguen", .7),
       ["Un traje con sangre", "Una grasa de huesos", "Un alma que tiembla", "tiembla con la música",
        "árbol sagrado que lo toleraba", "toleraba#2", "celebraba en Dominula", "El juego no lo dice",
        "Pero las bailarinas siguen"], "mg molino"),
    # p3b: la forja enterrada de Nokron
    mg(E.forja_enterrada(icono=_G("lagrima_mimetica")), ("Un pueblo que quiso", -.25), ("Y hay una prueba", -.2),
       ["Un pueblo que quiso", "fabricarse su propio señor", "sin pedir permiso", "lo enterraron", "cielo pintado",
        "era de noche"], "mg forja enterrada"),
    # p2 / p2b: el sol que no se dejó tragar (A plegaria · B azotea · C el Shotel en bucle)
    mg(E.eclipse_fallido([("sol", "¡Oh, gran sol!", "Ohh great sun!"), ("frio", "¡Frío sol de Sól!", "Frigid sun of Sol!"),
                          ("muerde", "¡Entrégate al eclipse!", "Surrender yourself to the eclipse!"),
                          ("huesos", "¡Da vida a los huesos sin alma!", "Grant life to the soulless bones!"),
                          ("avanza", "", None)], quien="Alma varada · Iglesia del Eclipse"),
       ("Oh, gran sol", -.3), ("se tragara al sol|fin", .5),
       ["Oh, gran sol", "Frío sol de Sól", "Entrégate al eclipse", "Da vida a los huesos", "se tragara al sol"],
       "mg eclipse A"),
    mg(E.eclipse_fallido([("alma", "Señor *Miquella*, perdóname.", "Lord Miquella, forgive me."),
                          ("falla", "El sol no ha sido tragado.", "The sun has not been swallowed."),
                          ("apaga", "~Nuestras plegarias no bastaron.~", "Our prayers were lacking."),
                          ("texto", "Tu camarada sigue sin alma.", "Your comrade remains soulless..."),
                          ("sin_alma", None, None)], quien="Alma de la azotea", desde=.80,
                         destinatario=("Miquella", _G("miquella"), (.10, .20, .66, .76))),
       ("Señor Miquella", -.3), "Ya nunca podré verlo",
       ["Señor Miquella", "El sol no ha sido tragado", "Nuestras plegarias", "Tu camarada", "sigue sin alma"],
       "mg eclipse B"),
    mg(E.eclipse_fallido([("arma", None, None), ("bucle", None, None)], arma=_G("shotel_eclipse")),
       ("Un castillo aterrado", -.33), ("una y otra vez|fin", .35), ["Un castillo aterrado", "rezándolo igual"],
       "mg eclipse C"),
    # p1d / p1e: la Mesa Redonda como tablero de Gideon (peones · recadero)
    mg(E.mesa_peones("peones", **CARAS, vasija=_VAS), ("Su padre la echó", -.3), "que mataste",
       ["Su padre la echó", "Por olvidar la misión", "peones", "Los que arrasaron la aldea", "El Asesino de augurios"],
       "mg mesa peones"),
    mg(E.mesa_peones("recadero", **CARAS, vasija=_VAS, medallon=_G("medallon_der")), ("Una mujer interrogada", -.3),
       ("El recadero eras tú|fin", .6),
       ["Una mujer interrogada", "Y un recadero", "con la dirección exacta", "El recadero eras tú"], "mg mesa recadero"),
]
FX += MG_NUEVOS

FX = [d for d in FX if d]
# ---------------------------------------------------------------- TOMAS 3D del Kit Atlas (atlas/final/<n>.mp4 = render + HUD)
_LUGARES = {   # lo llena la dirección (disenar-tomas-3d) para el chequeo «lo nombrado se ve»
    "T1_alfileres": "Aldea de los albináuricos, íconos originales del mapa, zancadas por Necrolimbo desde las Ruinas del "
                    "Bosque Neblinoso, círculo de tinta en Velo Tormentoso, mapa entero, ESCENA DEL CRIMEN, manchas de sangre "
                    "en los cinco lugares, prueba escondida, Hoja dactilocida, Viejo Albus, «?» detrás de cada mancha",
    "T2_capilla": "Capilla de la Espera · El primer paso · Iglesia de Elleh · doncella de los Dedos · Mohg",
    "T3_dominula": "Dominula · la aldea del molinar · Meseta Altus · molinos que giran · flores · bailarinas en corro · "
                   "emboscada (clip 031) · Apóstol Sacrodermo · el traje (clip 033) · manchado de sangre",
    "T4_nokron": "Nokron · río Siofra bajo Necrolimbo (pozo del Siofra, Ruinas de Nokron, lágrima mimética, monje Nox, "
                 "falso cielo estrellado bajo tierra)",
    "T5_sol": "Castillo de Sól · Picos de los gigantes · Campo sacroníveo · Iglesia del Eclipse · Shotel del eclipse · "
              "Medallón secreto (izquierda) · Árbol Hierático · Miquella",
    "T6_aldea": "Aldea de los albináuricos · Liurnia, tierra encharcada · Meseta del Altar · vasijas · Asesino de augurios · "
                "sentencia de los caballeros de Cuclillo",
    "T7_direccion": "la dirección de Gideon · Liurnia · aldea de los albináuricos · cueva de Latenna · ruinas de Laskyar · "
                    "medallón",
    "T8_expediente": "Capilla de la Espera · Dominula · Nokron, la Ciudad Eterna · Castillo de Sól · Aldea de los "
                     "albináuricos · hilo rojo · lacre · EXPEDIENTE",
}
_LISTA = os.path.join(_AQUI, "atlas", "tomas", "_lista.json")
_TOMAS = json.load(open(_LISTA, encoding="utf-8")) if os.path.exists(_LISTA) else {}
_ORD = sorted(_TOMAS.items(), key=lambda kv: kv[1][0])


def _fundido(i):
    n, (t0, t1) = _ORD[i]
    entra = sale = .4
    if i and _ORD[i - 1][1][1] > t0 - .05:
        entra = 0
    if i + 1 < len(_ORD) and _ORD[i + 1][1][0] < t1 + .05:
        sale = 0
    return entra, sale


# U13 (3-dic, lote 2): VENTANAS de clip real dentro de una toma (atlas/tomas/_ventanas.json, lo escribe atlas/tomas.py):
# en [a, b] la toma se aparta (fundido .3 s) y se ve el clip real del beat de debajo; después sigue donde iba (desde).
_VENT = os.path.join(_AQUI, "atlas", "tomas", "_ventanas.json")
VENTANAS = json.load(open(_VENT, encoding="utf-8")) if os.path.exists(_VENT) else {}
_FV = .3                                                    # fundido toma ↔ clip en cada ventana


def _piezas(i):
    """la toma i partida por sus ventanas: [(p0, p1, entra, sale)]; desde = p0 − t0."""
    n, (t0, t1) = _ORD[i]
    e0, s0 = _fundido(i)
    out, p0 = [], t0
    for a, b, *_ in sorted(VENTANAS.get(n, [])):
        if a > p0 + .05:
            out.append([p0, a])
        p0 = max(p0, b)
    if t1 > p0 + .05:
        out.append([p0, t1])
    return [(p0, p1, e0 if abs(p0 - t0) < 1e-6 else _FV, s0 if abs(p1 - t1) < 1e-6 else _FV) for p0, p1 in out]


TOMAS = [dict(tipo="video", ruta=os.path.join(_AQUI, "atlas", "final", n + ".mp4"), de=p0, a=p1, desde=round(p0 - t0, 3),
              entra=ea, sale=sa, nombre=f"toma 3D {n}{'' if k == 0 else f' (sigue {k})'} {_LUGARES.get(n, '')}".strip())
         for i, (n, (t0, t1)) in enumerate(_ORD) if os.path.exists(os.path.join(_AQUI, "atlas", "final", n + ".mp4"))
         for k, (p0, p1, ea, sa) in enumerate(_piezas(i))]
FX = TOMAS + FX   # las tomas van debajo de las pegatinas/MG que caigan encima (no deberían: cada toma lleva su propio HUD)

# T8_expediente · U13: el clip real de cada ventana (atlas/tomas.py → _ventanas.json) ENCIMA del beat de debajo, que no
# coincide: «despiertas junto al cadáver de tu doncella» = scene-018 desde 2,9 s (el cadáver junto al jugador) · «Y un pueblo
# que te mandaron a terminar» = scene-131 desde 1,2 s (la Aldea de los albináuricos ardiendo). Entran con el fundido de la toma.
_DESDE_T8 = {"scene-018": 2.9, "scene-131": 1.2}
FX += [dict(tipo="video", ruta=os.path.join(_AQUI, "medios", b + ".mp4"), de=round(a0 - _FV, 3), a=round(a1 + .15, 3),
            desde=_DESDE_T8[b], recorte=0.0, entra=_FV, sale=_FV, nombre=f"ventana T8_expediente · clip real {b}")
       for a0, a1, b in VENTANAS.get("T8_expediente", []) if b in _DESDE_T8]

if FALTAN:
    print("efectos.py: pantallas que aún no existen (cubiertas con su alternativa):", " ".join(sorted(set(FALTAN))))
