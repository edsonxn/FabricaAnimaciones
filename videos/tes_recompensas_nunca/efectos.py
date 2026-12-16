# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «15 recompensas de Skyrim que NUNCA debes tomar pronto» (SECUENCIA YT, Crónicas de Tamriel, 16-dic-2026).
REGLA DE ORO (tes_secretos_40) + receta de tes_dialogos_cambian: pegatinas `pv()` variadas, peg_estilos (reliquia, camafeo),
tarjetas com_<id> con el id que va JUNTO a cada nombre en el guion (§R74) y 3 MG NUEVOS de este video (R48), en nucleo/mg_tes.py:
  fijacion (dónde se fija de verdad: armadura de Ruiseñor y Desgarradora) · congelado (el nivel sigue y el Aro de mago no) ·
  cascada (Saarthal genera las 4 mazmorras de los Gauldur a la vez y congela la espada y el arco).
Del kit, NINGUNO de los 2 videos anteriores del canal (diálogos, tesoros): niveles, barras, versiones, ficha_oculta, multiplicador, nota.
Ventanas del Atlas (atlas/_lista.json, subagente Atlas): dentro solo el aviso del número (y=.13) y nada grande; el Atlas va
del gancho al n.º 9 (+ quizá una corta en el 5) y NADA desde 683 s (§R64).
    python fab.py tes_recompensas_nunca fx --seco      FAB_FX_FINAL=1 python fab.py tes_recompensas_nunca fx hoja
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


def P(slug):
    return os.path.join(_PEG, slug + ".png")


# ---------------------------------------------------------------- helpers (de tes_dialogos_cambian)
def pv(en, slug, titulo, dur=4.0, x=.17, y=.62, tam=400, **anim):
    import peg_anim as PA
    fn = PA.variado(P(slug), titulo, tam, tema=TEMA_PEG, **anim)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.06, nombre="pegatina " + slug, ver=1.0)


def carr(fotos, de, a, marcas, titulo=None, marco="carta"):
    import presenta as PR
    return dict(tipo="mg", fn=PR.carrusel([(P(s), n) for s, n in fotos], tema=TEMA_PEG, marco=marco, titulo=titulo), de=de, a=a,
                marcas=list(marcas), x=.5, y=.5, sale=.06, nombre="carrusel", ver=4.0)


def ficha(en, nombre, efecto, origen=None, dur=4.5, rojo=False, x=_FX, y=_FY):
    return dict(tipo="mg", fn=T.objeto(nombre, efecto, origen=origen, rojo=rojo), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="ficha " + nombre, ver=1.2)


def rel(en, slug, nombre=None, sub=None, dur=4.0, x=.24, y=.52, tam=460):
    return dict(tipo="mg", fn=PE.reliquia(P(slug), nombre, sub, tam), en=en, dur=dur, x=x, y=y, sale=.35, nombre="pegatina " + slug, ver=1.2)


def cam(en, slug, nombre=None, dur=3.0, x=.16, y=.70, tam=280, foco=(.5, .25, 1.6)):
    return dict(tipo="mg", fn=PE.camafeo(P(slug), nombre, tam, foco), en=en, dur=dur, x=x, y=y, sale=.3, nombre="pegatina " + slug, ver=1.0)


def mis(en, arriba, titulo, dur=3.0, y=.30):
    return dict(tipo="mg", fn=T.mision(arriba, titulo), en=en, dur=dur, y=y, sale=.4, nombre="MG misión " + titulo, ver=1.4)


def com(en, cid, dur=6.0, x=.30, y=.30, tam=760):
    return dict(tipo="mg", fn=T.pegatina(P("com_" + cid), "", tam, giro=-3.0), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina com_" + cid, ver=1.0)


def aviso(en, n, titulo, dur=3.0):
    return dict(tipo="mg", fn=T.mision(f"Recompensa · número {n}", titulo), en=en, dur=dur, y=.13, sale=.4,
                nombre="aviso " + titulo, ver=1.4)


def mg(fn, de, a, marcas, nombre, y=.52, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


def mapa(img, titulo, puntos, de, a, marcas, sub, x=.66, y=.44, **kw):
    """Mapa 2D en ventana (mg_mapa) con foto real en cada marcador (§R30/§R31)."""
    import mg_mapa as MP
    fn = MP.mapa(os.path.join(_MAP, img), puntos, "tes", titulo=titulo, sub=None, modo="ventana", **kw)
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.35, nombre="mapa " + sub, ver=3.0)


def pt(clave, nombre, tipo, foto=None):
    xy = _CO[clave]
    return (xy[0], xy[1], nombre, tipo) + ((P(foto),) if foto else ())


# coordenadas del papel de Skyrim (mapas/skyrim.jpg = SR-map-Skyrim) calculadas desde gamemap.uesp.net por el subagente Atlas
_CO = {k: v[:2] for k, v in __import__("json").load(open(os.path.join(_AQUI, "atlas", "coords.json"), encoding="utf-8")).items()
       if not k.startswith("_")}


# ---------------------------------------------------------------- tramos de UESP (investigacion.md)
def _aro(n):            # Aro de mago: magia +20 … +70, sube cada 5 niveles (1-4, 5-9, 10-14, 15-19, 20-24, 25+)
    return 20 + 10 * min(5, n // 5)


# ---------------------------------------------------------------- comentarios (≤ 10 días, ninguno usado antes; R46 + ESTADO.md)
C_CHARLY, C_VEXX, C_JESUS = "UgztphkuHpIpkdPcyGZ4AaABAg", "UgyoVSJAH8V4VecmwqF4AaABAg", "UgwbmHJjSenaoG733vp4AaABAg"
C_FAFEB, C_JOSE, C_HUGO = "UgyuaAx2gZ0z75XMUmB4AaABAg", "UgxbcNgYVhiNLNomC494AaABAg", "UgwhuW39diyoBtnlmpt4AaABAg"
C_SARA, C_FERNANDO = "UgwRfKdnZhOELP6URxx4AaABAg", "UgwMhlwlpNAPmpFl-914AaABAg"
C_EUMIR, C_DARIAN = "Ugyy-3dXcNNgYQG7rVd4AaABAg", "Ugx_mo382poPMKXaA394AaABAg"

FX = [
    # ================= GANCHO (0-40; Atlas T1 contador_hielo + T2 candados: nada grande encima)
    # (pegatina del Colegio y título fuera: caen dentro de at_intro2, que ya rotula el Colegio de Magos)

    # ================= 15 · AMULETO DE LA ARTICULACIÓN (Atlas T3 ruleta ≈ 46-75)
    aviso("Número quince", 15, "Amuleto de la articulación", dur=4.4),
    rel(("El Amuleto de la articulación", .2), "amuleto_icono", "Amuleto de la articulación", "La trampa al revés", dur=3.8,
        x=.78, y=.55, tam=420),
    mis("Un amuleto para convencer", "Amuleto de la articulación", "Se consigue cargando partida", dur=5.4, y=.30),

    # ================= 14 · ARMAS DE THANE (Atlas T4 armería de las 9 comarcas ≈ 86-132; promesa a Hugo)
    aviso("Número catorce", 14, "Las armas de thane", dur=3.4),
    carr([("hoja_falkreath", "Hoja de Falkreath"), ("hoja_haafingar", "Hoja de Haafingar"), ("hoja_palido", "Hoja del Pálido"),
          ("hoja_hibernalia", "Hoja de Hibernalia")], ("la Hoja de Falkreath", -.3), ("No son armas fijas", -.2),
         ["la Hoja de Falkreath", "la de Haafingar", "la del Pálido", "la de Hibernalia"], titulo="Las hojas de thane"),
    com("Hugo nos preguntó", C_HUGO, dur=4.0, x=.30, y=.24, tam=700),

    # ================= 13 · HACHA DE CARRERA BLANCA (Atlas T5 ≈ 137-166)
    aviso("Número trece", 13, "El Hacha de Carrera Blanca", dur=3.8),
    mis("Robarle al jarl en su propio salón", "Hacha de Carrera Blanca", "Primero la robas · luego te la regalan", dur=5.6, y=.30),
    com("Charly se va a comprar Skyrim", C_CHARLY, dur=8.4, x=.32, y=.32),
    cam("ya sabes a quién mirarle los bolsillos", "balgruuf", "Balgruuf el Grande", dur=3.6, x=.80, y=.66),

    # ================= 12 · ESCUDO DE SOLEDAD (Atlas T6 tramos ≈ 205-222)
    aviso("Número doce", 12, "El Escudo de Soledad", dur=3.4),
    cam("Falk Barba de Fuego te encarga", "falk", "Falk Barba de Fuego", dur=3.4, x=.16, y=.68),
    pv("en el Palacio Azul", "palacio_azul", "Palacio Azul · Soledad", dur=2.7, x=.80, y=.32, tam=400, marco="pergamino"),
    # (el Escudo de Soledad lo muestra at_p12 a los 203,7 s)
    ficha("Lo escondido: la carta de Falk", "Carta de Falk Barba de Fuego", "Llega tras *subir un nivel fuera de Soledad*",
          "Después de «El hombre que lloró lobo»", dur=6.0, rojo=True),
    mis("El juego te obliga a subir de nivel", "Escudo de Soledad", "Te hace subir… lo justo", dur=5.0, y=.80),

    # ================= 11 · AZOTE DE DRAGONES (Atlas T7 ≈ 244-290)
    aviso("Número once", 11, "El Azote de dragones", dur=3.4),
    rel(("Está en la armería", .2), "azote", "Azote de dragones", "Templo de Refugio Celestial", dur=3.4, x=.78, y=.56, tam=420),

    # ================= CRÍTICA 1 · SARA (290-317)
    com("Sara nos escribió", C_SARA, dur=8.0, x=.32, y=.30),
    cam(("a qué nivel entraste", .6), "mercer", "Mercer Frey", dur=3.4, x=.80, y=.66),
    mis("Lo obvio, a veces", "Quince años · todo obvio", "Congela con cinco puntos", dur=4.6, y=.30),

    # ================= 10 · MIRAAK (Atlas T8 ≈ 322-358)
    aviso("Número diez", 10, "La espada y la máscara de Miraak", dur=3.8),
    mis("Miraak lleva siglos esperando", "Miraak · en Apocrypha", "Siglos esperando · unos niveles más", dur=5.6, y=.30),

    # ================= 9 · FILO LÍVIDO (Atlas T9 pedestal ≈ 369-399)
    aviso("Número nueve", 9, "El Filo Lívido", dur=3.4),
    mis("La única espada de Skyrim con cargador", "El Filo Lívido", "Cargador incluido · al fondo de una cripta", dur=8.0, y=.30),

    # ================= 8 · HOJA DE RUISEÑOR (sin Atlas desde aquí)
    aviso("Número ocho", 8, "La Hoja de Ruiseñor", dur=3.4),
    cam("Te la da Karliah", "karliah", "Karliah", dur=3.4, x=.16, y=.68),
    rel(("Te la da Karliah", .8), "hoja_ruisenor", "Hoja de Ruiseñor", "Respuestas difíciles", dur=5.6, x=.78, y=.54, tam=440),
    mg(T.niveles("Hoja de Ruiseñor · absorber salud y aguante",
                 [("1-18", 5), ("19-26", 10), ("27-35", 15), ("36-45", 20), ("46+", 25)],
                 notas=[(4, "Trampa de la forja", T.SANGRE, 2), (3, "La meta", T.ORO, 3)], unidad=" + aguante"),
       "A nivel bajo, absorbe", ("Vexxjess ya va", -.3),
       ["A nivel bajo, absorbe", "En su tramo alto", "la versión del cuarenta y seis", "la meta es el treinta y seis"], "niveles Ruiseñor"),
    com("Vexxjess ya va por el nivel", C_VEXX, dur=8.0, x=.32, y=.30),
    mis("Menos esta, que te sale", "Vexxjess · nivel 80", "Todo al máximo… menos esta", dur=3.6, y=.80),

    # ================= 7 · ARMADURA DE RUISEÑOR
    aviso("Número siete", 7, "La armadura de Ruiseñor", dur=3.4),
    pv("Coraza, guantes, capucha y botas", "armadura_ruisenor", "Armadura de Ruiseñor", dur=5.0, x=.80, y=.52, tam=440, marco="carta"),
    ficha("Resistencia a la escarcha", "Armadura de Ruiseñor · encantamientos", "Escarcha *15 → 50* · ganzúa *15 → 25 %*",
          "La armadura no cambia: cambian los encantamientos", dur=6.0, x=.26, y=.30),
    # ★ NUEVO (R48) · fijacion: la gente cree que se fija al ponértela; se fija al EMPEZAR la misión
    mg(T.fijacion("Armadura de Ruiseñor · cuándo se fija",
                  ["Respuestas difíciles", "La persecución", "Empieza La vuelta del triunvirato", "Te pones la armadura",
                   "Percepción ciega"], recoges=3, fija=2, objeto=P("armadura_ruisenor"), remate=("Máximo: nivel 32", 4)),
       "Y aquí el momento es traicionero", ("Llega al máximo", -.3),
       ["Y aquí el momento es traicionero", "es traicionero", ("es traicionero", .8), "el set se fija al empezar", "Llega al máximo"],
       "fijación Ruiseñor", y=.50),
    # (barras de las botas 295 → 5434: las cuenta la balanza de at_p7, 488,8-506,8)
    com("Jesús volvió a Skyrim", C_JESUS, dur=8.0, x=.32, y=.30),
    mis("En supervivencia, eso es un abrigo", "Armadura ligera · resiste la escarcha", "Un abrigo con capucha", dur=3.4, y=.80),

    # ================= CRÍTICA 2 · FERNANDO (523-542)
    com("Fernando dice que es una pena", C_FERNANDO, dur=7.6, x=.32, y=.30),
    mis("Lo de la voz, ya lo estás oyendo", "Métele voz", "Lleva nueve minutos hablando", dur=3.6, y=.80),

    # ================= PAUSA · CAMPAÑA (542-562)
    mis("Somos siete mil ochocientos", "Faltan 2 200 para diez mil", "Suscríbete", dur=4.6, y=.30),
    mis("de cada siete personas que ven esto", "De cada siete que ven esto", "Seis no están suscritos", dur=4.0, y=.30),
    ficha("Suscribirte no se nivela", "Suscripción", "Igual a nivel *1* que a nivel *80*", "La única que conviene tomar pronto",
          dur=6.0),

    # ================= 6 · ARCO DE RUISEÑOR
    aviso("Número seis", 6, "El Arco de Ruiseñor", dur=3.4),
    mapa("skyrim.jpg", "El final del Gremio de Ladrones",
         [pt("nightingale_hall", "Salón de los Ruiseñores", "inicio", "karliah"), pt("irkngthand", "Irkngthand", "meta", "irkngthand")],
         ("Es el final del Gremio", .3), ("doce de daño, diez de escarcha", -1.6), ["en Irkngthand"], "De Riften a Irkngthand",
         ancho=1100),
    mg(T.versiones("Arco de Ruiseñor · el mismo arco",
                   (P("arco_ruisenor"), "Antes del nivel 19", ["12 de daño", "10 de escarcha", "5 de descarga"], 0),
                   (P("arco_ruisenor"), "Desde el nivel 46", ["19 de daño", "30 de escarcha", "15 de descarga"], 1), pie=None),
       ("doce de daño, diez de escarcha", -1.6), ("Y lo que casi nadie nota", -.2),
       ["doce de daño, diez de escarcha", "diecinueve de daño"], "versiones arco Ruiseñor"),
    dict(tipo="mg", fn=T.ficha_oculta("Arco de Ruiseñor", ["Daño 19", "Escarcha 30", "Descarga 15"], "Suena como un arco normal",
                                      origen="Gremio de Ladrones · Percepción ciega", sello="TE DELATA"),
         de="Y lo que casi nadie nota", a=("Fafebb nos escribe", -.2), marcas=["no es un arco silencioso", "te delata"],
         x=.74, y=.46, sale=.35, nombre="MG ficha oculta arco", ver=1.2),
    com("Fafebb nos escribe desde Brasil", C_FAFEB, dur=8.0, x=.32, y=.30),

    # ================= 5 · ARCO NEGRO DE GAULDUR
    aviso("Número cinco", 5, "El Arco negro de Gauldur", dur=3.4),
    cam("Se lo quitas a Sigdis Gauldurson", "sigdis", "Sigdis Gauldurson", dur=3.6, x=.16, y=.68),
    mapa("skyrim.jpg", "Donde espera Sigdis",
         [pt("geirmund", "Sala de Geirmund · lago Geir", "peligro", "sala_geirmund")],
         ("en la Sala de Geirmund", -.4), ("ocho de daño", -1.4), ["en la Sala de Geirmund"], "Sala de Geirmund", ancho=1000),
    # (niveles del arco negro: los cuentan los clones de at_p5, 631,7-646,0)
    # (clones de Sigdis: los muestra at_p5; el ancla caía a 666 s, en el Aro de mago)

    # ================= 4 · ARO DE MAGO (nada de Atlas desde 683 s)
    aviso("Número cuatro", 4, "El Aro de mago", dur=3.4),
    cam("te lo da Savos Aren", "savos", "Savos Aren", dur=3.4, x=.16, y=.68),
    # ★ NUEVO (R48) · congelado: el nivel sigue subiendo y el aro se queda en +20
    mg(T.congelado("El aro del alumno nuevo", P("aro_mago"), "Aro de mago", 1, 3, 25, _aro, 70, " magia",
                   remate=("Para siempre", 5)),
       "Sube cada cinco niveles", ("Número tres", -.3),
       ["Sube cada cinco niveles", "Y el mago que va directo", "lo recibe con muy poco nivel", "le toca la peor versión",
        "El colegio de magos premia", "Para siempre"], "congelado aro", y=.50),

    # ================= 3 · DESGARRADORA GÉLIDA
    aviso("Número tres", 3, "La Desgarradora gélida", dur=3.4),
    mapa("skyrim.jpg", "La casa de Mercer Frey",
         [pt("riftweald", "Hacienda Bosque de la Grieta · Riften", "meta", "hacienda_grieta")],
         ("La espada de cristal de Mercer", .2), ("Y aquí está la trampa", -.3), ["en una vitrina de la Hacienda"],
         "Hacienda Bosque de la Grieta", ancho=1000),
    mg(T.fijacion("Desgarradora gélida · cuándo se fija",
                  ["Entras en la casa", "Abres la vitrina", "Coges la espada", "Vuelves a nivel 27"], recoges=2, fija=0,
                  objeto=P("desgarradora")),
       "Y aquí está la trampa", ("Cinco puntos de escarcha antes", -.1),
       ["Y aquí está la trampa", ("Y aquí está la trampa", .6), "no se fija cuando la coges", "Se fija la primera vez"],
       "fijación Desgarradora", y=.50),
    ficha("Cinco puntos de escarcha antes", "Desgarradora gélida", "Escarcha *5 → 30* · carga *14 → 41 usos*",
          "Antes del 11 → desde el 46", dur=7.0, rojo=True, x=.74, y=.30),
    mis("Y ese truco famoso", "Saltar al tejado desde el templo de Mara", "A nivel bajo = versión débil", dur=5.0, y=.30),
    cam("Mercer Frey le robó todo", "mercer", "Mercer Frey", dur=3.4, x=.80, y=.66),
    com("José se bajó Skyrim", C_JOSE, dur=8.0, x=.32, y=.30),

    # ================= 2 · ESPADA NEGRA DE GAULDUR
    aviso("Número dos", 2, "La Espada negra de Gauldur", dur=3.4),
    cam("Se la quitas a Mikrul", "mikrul", "Mikrul Gauldurson", dur=3.4, x=.16, y=.68),
    mapa("skyrim.jpg", "La tumba de Mikrul",
         [pt("folgunthur", "Folgunthur · Marca de Hjaal", "peligro", "folgunthur")],
         ("Se la quitas a Mikrul", .4), ("absorbe cinco puntos de salud", -1.4), ["en Folgunthur"], "Folgunthur", ancho=1000),
    mg(T.multiplicador("Espada negra de Gauldur · absorber salud", 5, [("Antes del nivel 12", 1, 0), ("Desde el 36", 5, 1)],
                       unidad="DE SALUD", remate=("Cinco veces más", 2)),
       ("absorbe cinco puntos de salud", -1.4), ("Y un truco", -.2),
       ["absorbe cinco puntos de salud", "Desde el treinta y seis, veinticinco", "Cinco veces más"], "multiplicador espada negra"),
    pv("en la Roca de la Cuenca", "roca_cuenca", "Roca de la Cuenca", dur=3.4, x=.80, y=.32, tam=400, marco="pergamino"),
    carr([("espada_gauldur", "Espada negra × 2"), ("arco_gauldur", "Arco negro × 2")], "te llevas otra espada negra",
         ("Y el número uno", -.4), ["te llevas otra espada negra", "Dos de cada"], titulo="Saqueo de los espíritus"),

    # ================= 1 · SAARTHAL
    aviso("Y el número uno", 1, "Saarthal", dur=4.4),
    pv(("Saarthal: la misión", .2), "saarthal", "Saarthal · Hibernalia", dur=4.0, x=.80, y=.40, tam=480, marco="pergamino"),
    mis("Y las cuatro se generan a la vez", "Las armas de los Gauldur", "Se fijan al generar sus mazmorras", dur=4.6, y=.30),
    # ★ NUEVO (R48) · cascada: un disparador que no tiene nada que ver congela dos armas que no has visto
    mg(T.cascada("Saarthal fija las armas de los Gauldur",
                 ["Leer «Leyendas perdidas de Skyrim»", "Acercarte a una de las tumbas", "Ir a Saarthal con el Colegio"],
                 [("Folgunthur", P("folgunthur")), ("Sala de Geirmund", P("sala_geirmund")), ("Roca de la Cuenca", P("roca_cuenca")),
                  ("Saarthal", P("saarthal"))],
                 [("Espada negra · nivel 8", P("espada_gauldur"), 0), ("Arco negro · nivel 8", P("arco_gauldur"), 1)],
                 remate=("Sin oír hablar de Gauldur", 5)),
       "Basta con leer el libro", ("Y al volver, Savos Aren", -.1),
       ["Basta con leer el libro", "o con acercarte", "A Saarthal, por ejemplo", ("A Saarthal, por ejemplo", 1.2),
        "y la Espada negra y el Arco negro", "Sin que hayas oído"], "cascada Saarthal", y=.50),
    mis("El Colegio de Hibernalia te cobra", "Colegio de Hibernalia", "Tres recompensas en una tarde", dur=5.6, y=.30),

    # ================= CIERRE
    carr([("amuleto_articulacion", "15 · Amuleto"), ("desgarradora", "3 · Desgarradora"), ("saarthal", "1 · Saarthal")],
         "Este es el top", ("Para tu próxima partida", -.2), ["Del amuleto de Brynjolf", "a la tumba de Saarthal"],
         titulo="Las 15 recompensas"),
    mg(T.nota("Para tu próxima partida", [("Gremio de Ladrones", "pausa antes de Respuestas difíciles hasta el nivel 46"),
                                          ("Saarthal", "no la pises antes del nivel 36")], pie="Con eso, casi toda la lista sale al máximo"),
       "Para tu próxima partida", ("Y ojo con los falsos", -.2), ["Para tu próxima partida", "y no pises Saarthal"], "nota partida"),
    carr([("hoja_ebano", "Hoja de ébano · no se nivela"), ("hoja_bolar", "Hoja del juramento de Bolar · tampoco"),
          ("baston_miraak", "Bastón de Miraak · mismo efecto"), ("lunas_silenciosas", "Lunas Silenciosas · reaparecen")],
         "Y ojo con los falsos", ("¿Cuál de estas tomaste", -.2),
         ["Y ojo con los falsos", "la Hoja del juramento", "Y el Bastón de Miraak", "Y las armas lunares"], titulo="Los falsos"),
    mis("¿Cuál de estas tomaste demasiado pronto?", "Tu turno", "¿Cuál tomaste demasiado pronto?", dur=4.4, y=.14),
    com("Eumir pregunta", C_EUMIR, dur=4.6, x=.30, y=.30),
    com("y Darian pide", C_DARIAN, dur=5.4, x=.36, y=.56),
    mis("Suscríbete, que vamos", "Faltan 2 200 para diez mil", "Suscríbete", dur=3.2, y=.30),
    pv("Runa Caída, nuestro canal hermano", "runa_caida", "Runa Caída · canal hermano", dur=6.0, x=.72, y=.50, tam=520, marco="monitor"),
    ficha("es todo Elden Ring", "Runa Caída", "Todo *Elden Ring*", "Canal hermano · enlace en la descripción", dur=4.4, x=.26),
    mis("Nos vemos en Tamriel", "Crónicas de Tamriel", "Nos vemos en Tamriel", dur=3.0, y=.30),
]

# ---- SFX del JUEGO (copiados de nucleo/datos/sfx_juego/skyrim a sfx/; lo que la voz cuenta que pasa)
PISTAS = [dict(sfx="mision_completada", en=e, vol=.20) for e in (
    "Número quince", "Número catorce", "Número trece", "Número doce", "Número once", "Número diez", "Número nueve",
    "Número ocho", "Número siete", "Número seis", "Número cinco", "Número cuatro", "Número tres", "Número dos")]
PISTAS += [dict(sfx="lugar_descubierto", en=e, vol=.22) for e in (
    "en el Palacio Azul", "en Irkngthand", "en la Sala de Geirmund", "en Folgunthur", "en la Roca de la Cuenca")]
PISTAS += [dict(sfx="monedas", en="a nivel bajo valen", vol=.24),
           dict(sfx="monedas", en="En el tramo alto, cinco mil", vol=.26),
           dict(sfx="subir_nivel", en="tienes que subir un nivel", vol=.24),
           dict(sfx="subir_nivel", en="Sube cada cinco niveles", vol=.22),
           dict(sfx="mision_iniciada", en="Y el número uno. Saarthal", vol=.22),
           dict(sfx="mision_completada", en="Este es el top", vol=.22)]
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

# ---- TOMAS ATLAS 3D (atlas/_lista.json, subagente Atlas): capa de video ABAJO de todos los FX. Cada mp4 dura exacto su ventana;
# fundido .4 s salvo que toque otra toma.
_RAIZ = os.path.dirname(os.path.dirname(_AQUI))
_LA = os.path.join(_AQUI, "atlas", "_lista.json")
_TL = sorted(_json.load(open(_LA, encoding="utf-8")), key=lambda x: x["de"]) if os.path.exists(_LA) else []
TOMAS = []
for _i, _x in enumerate(_TL):
    _en = 0.0 if _i and _TL[_i - 1]["a"] > _x["de"] - .05 else .4
    _sa = 0.0 if _i + 1 < len(_TL) and _TL[_i + 1]["de"] < _x["a"] + .05 else .4
    TOMAS.append(dict(tipo="video", ruta=os.path.join(_RAIZ, _x["mp4"]), de=_x["de"], a=_x["a"], desde=0.0, entra=_en, sale=_sa,
                      nombre="toma 3D " + _x["id"]))
FX = TOMAS + FX
