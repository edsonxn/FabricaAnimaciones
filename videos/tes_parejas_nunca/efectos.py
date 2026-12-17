# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «15 PAREJAS de Skyrim con las que NUNCA debes casarte» (SECUENCIA YT, Crónicas de Tamriel, 17-dic-2026).
REGLA DE ORO (tes_secretos_40) + receta de tes_recompensas_nunca: pegatinas variadas, peg_estilos (reliquia, camafeo),
tarjetas com_<id> con el id que va JUNTO a cada nombre en el guion (§R74), UNA por puesto (análisis §R77: nada de bloques),
y 3 MG NUEVOS de este video (R48), en nucleo/mg_tes.py:
  votos (tienda / comida / cama que cada pareja te quita) · triangulo (los que vienen en el paquete) · dote (el recibo de la boda).
Del kit, NINGUNO de los 2 videos anteriores (tesoros, recompensas): fuera niveles, versiones, ficha_oculta, multiplicador, nota,
fijacion, congelado, cascada, cortina, diario, cerradura, bendicion, receta, rejilla, contadores, agenda, cadena, bifurcacion.
Ventanas del Atlas (atlas/_lista.json, Gavilán): dentro solo el aviso del número (y=.13); NADA de Atlas desde el 70 %.
    fx --seco  ·  FAB_FX_FINAL=1 … fx hoja   (dentro de turno.py)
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
    return dict(tipo="mg", fn=T.mision(f"Pareja · número {n}", titulo), en=en, dur=dur, y=.13, sale=.4,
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



# ---------------------------------------------------------------- comentarios (≤ 10 días, ninguno usado antes; R46 + ESTADO.md)
C_NICOLAS, C_ANDER, C_ABRAHAM = "UgyLzXu2e4TJX5b67_d4AaABAg", "UgxagOY3i0MgsdLWpTN4AaABAg", "UgzDiPCIShcN8WG6_JZ4AaABAg"
C_JOSE, C_RACING, C_MARIO = "UgzMoEx_tPOT0XXV9DV4AaABAg", "UgzodWWmCbGVYpfkq0B4AaABAg", "Ugx9Rs1raSx79QLt6op4AaABAg"
C_ROBERTO, C_CRIMSON, C_CARLOS = "Ugy0DANC0-JBGaPL0zt4AaABAg", "UgzRafq9bpg9_1jW3Hh4AaABAg", "Ugyy2tOvG-AQQMrzXpR4AaABAg"

# el recibo de la boda crece a lo largo del video (Angrenor → Ysolda → Taarie → Muiri)
_R_ANG = (P("angrenor"), "Angrenor", "1 moneda")
_R_YSO = (P("ysolda"), "Ysolda", "1 colmillo de mamut")
_R_TAA = (P("taarie"), "Taarie", "500 + Inversor")

FX = [
    # ================= GANCHO (0-20 s: gameplay de boda + promesa; Atlas lazo_mara desde ~20 s)
    ficha("El código para una segunda boda", "Segunda boda", "Escrita en el juego · *nunca conectada*", "Lo que el juego no te dice",
          dur=5.0, rojo=True),

    # ================= REGLAS (frase 5 = Atlas Riften; 6-8 = la regla visual)
    mg(T.votos("Lo que ganas al casarte", P("amuleto_mara"), "Tu pareja"),
       "Lo que ganas", ("Y si tu pareja muere, te llega", -.15),
       ["tu pareja abre una tienda", "te cocina una vez al día", "y si duermes a su lado"], "votos reglas", y=.50),
    pv(("te llega una carta con su herencia", -.2), "carta_herencia", "La carta de la herencia", dur=4.6, x=.78, y=.48, tam=420,
       marco="pergamino"),
    mis("Apréndete esas tres cosas", "Tienda · comida · cama", "La mitad de esta lista te las quita", dur=5.2, y=.30),

    # ================= 15 · ONMUND (Atlas: Colegio, eco_bucle)
    aviso("Número quince. Onmund", 15, "Onmund", dur=3.4),
    com("Nicolás nos cuenta", C_NICOLAS, dur=6.6, x=.30, y=.30),
    mis("te lo va a recordar el resto", "No debimos perturbar Saarthal", "Para siempre", dur=3.4, y=.80),

    # ================= 14 · BRELYNA MARYON (Atlas: metamorfosis)
    aviso("Número catorce. Brelyna", 14, "Brelyna Maryon", dur=3.4),
    mg(T.votos("Brelyna Maryon · ya casada", P("brelyna"), "Brelyna",
               pierde=[(2, "Cada vez que la despides: «vuelvo al Colegio»", 3)], remate=("Aunque viva en tu casa", 4)),
       "Y ya casada", ("Y hasta que no terminas", -.1),
       [("Y ya casada", .1), ("Y ya casada", .4), ("Y ya casada", .7), "te dice que vuelve al Colegio", "Aunque viva en tu casa"],
       "votos Brelyna", y=.50),
    com("Ander dice", C_ANDER, dur=9.0, x=.30, y=.30),

    # ================= 13 · SONDAS DRENIM (Atlas: sombra_sigue)
    aviso("Número trece. Sondas", 13, "Sondas Drenim", dur=3.4),
    com("Abraham estaba jugando", C_ABRAHAM, dur=9.0, x=.30, y=.30),

    # ================= 12 · ANGRENOR (Atlas: limosna_eterna)
    aviso("Número doce. Angrenor", 12, "Angrenor Antaño Honrado", dur=3.6),
    mg(T.dote("El precio de la boda", [_R_ANG + (0, False)]),
       "Le das una moneda", ("La boda más barata", -.3), [("Le das una moneda", .3)], "dote Angrenor", x=.70, y=.50),
    ficha("Y su herida de guerra cambia", "Herida de guerra de Angrenor", "*Pecho* o *espalda* · según el día",
          "Lo único fijo: la mano extendida", dur=6.4, rojo=True),

    # ================= CRÍTICA 1 · ROBERTO
    com("Roberto nos dejó su crítica", C_ROBERTO, dur=6.0, x=.30, y=.30),
    mis("Pero por lo menos da las gracias", "Angrenor", "Tres palabras · y da las gracias", dur=4.6, y=.80),

    # ================= 11 · YSOLDA
    aviso("Número once. Ysolda", 11, "Ysolda", dur=3.4),
    mis("después de la batalla por Carrera Blanca", "Ysolda", "Vuelve sola a su casa", dur=3.6, y=.80),
    com("José lleva jugando", C_JOSE, dur=10.0, x=.30, y=.30),

    # ================= 10 · MJOLL LA LEONA
    aviso("Número diez. Mjoll", 10, "Mjoll la leona", dur=3.4),
    mg(T.triangulo("Te casas con dos", P("mjoll"), "Mjoll",
                   [(P("aerin"), "Aerin", "Viene en el paquete", 0, False)], remate=("Se queda a cenar · todas las noches", 1)),
       "Y esa casa que ella tiene", ("Racing escribe", -.2), [("Y esa casa que ella tiene", .3), "se queda a cenar"],
       "triángulo Mjoll", y=.50),
    com("Racing escribe", C_RACING, dur=7.4, x=.30, y=.30),

    # ================= 9 · CAMILA VALERIO
    aviso("Número nueve. Camila", 9, "Camila Valerio", dur=3.4),
    mg(T.triangulo("Viene con dos exnovios", P("camilla"), "Camila",
                   [(P("faendal"), "Faendal", "Exnovio", 0, False), (P("sven"), "Sven", "Exnovio", 1, False)]),
       "Viene con dos exnovios", ("Si te quedas a vivir", -.1), ["Faendal", "y Sven"], "triángulo Camila", y=.50),
    mg(T.votos("Camila Valerio · ya casada", P("camilla"), "Camila",
               pierde=[(0, "En Cauce Boscoso, puede no abrir nunca", 3)], remate=("Y si matas a Lucano, ya no se casa contigo", 4)),
       "Si te quedas a vivir", ("Y si tienes una casa construida", -.1),
       [("Si te quedas a vivir", .2), ("Si te quedas a vivir", .5), ("Si te quedas a vivir", .8), "Adiós a las cien monedas",
        "para que ella herede el negocio"], "votos Camila", y=.50),
    com("Mario es nuevo en Skyrim", C_MARIO, dur=8.4, x=.30, y=.30),

    # ================= 8 · ANWEN (Atlas: cama_fantasma)
    aviso("Número ocho. Anwen", 8, "Anwen", dur=3.4),
    cam(("con su compañera Orla", -.1), "orla", "Orla", dur=2.9, x=.80, y=.66),
    cam(("trabaja Senna", -.1), "senna", "Senna", dur=4.4, x=.16, y=.66),

    # ================= 7 · BENOR
    aviso("Número siete. Benor", 7, "Benor", dur=3.4),
    mis("Le apuestas cien monedas", "Pelea a puñetazos", "Apuesta de 100 monedas", dur=4.0, y=.30),
    mg(T.informe("Benor · el luchador increíble", (P("benor"), "Benor"),
                 [("Casa", "El cuartel de la guardia", 0), ("Llave del cuartel", "No tiene", 1), ("Cama libre", "Ninguna", 2)],
                 sello=("SIN DÓNDE DORMIR", 3)),
       "Le ganaste a golpes", ("Crimson dice", -.2),
       [("Le ganaste a golpes", .2), ("Le ganaste a golpes", .8), "vives con alguien", "ni dónde dormir"], "informe Benor", y=.50),

    # ================= CRÍTICA 2 · CRIMSON
    com("Crimson dice", C_CRIMSON, dur=7.0, x=.30, y=.30),
    mis("Benor tampoco tiene nada que ver", "Benor", "Tampoco tiene nada que ver con su casa", dur=4.0, y=.80),

    # ================= 6 · JORDIS LA ESPADACHINA
    aviso("Número seis. Jordis", 6, "Jordis la Espadachina", dur=3.4),
    rel(("la de la Mansión Espira Orgullosa", -.2), "espira", "Mansión Espira Orgullosa", "Soledad", dur=3.8, x=.78, y=.50, tam=460),
    mg(T.votos("Jordis · tu propia edecán", P("jordis"), "Jordis",
               pierde=[(2, "Con tu edecán, el bono de dormir se rompe", 3)], remate=("¿De quién es la mansión?", 4)),
       "Y si adoptaste niños", ("Número cinco", -.2),
       [("Y si adoptaste niños", .1), ("Y si adoptaste niños", .4), ("Y si adoptaste niños", .7), "ni siquiera aparece",
        "el juego no sabe de quién"], "votos Jordis", y=.50),

    # ================= 5 · UTHGERD LA INDÓMITA
    aviso("Número cinco. Uthgerd", 5, "Uthgerd la Indómita", dur=3.4),
    rel(("En La yegua abanderada", -.1), "yegua", "La yegua abanderada", "Carrera Blanca", dur=3.6, x=.78, y=.50, tam=440),
    mg(T.paciencia("Uthgerd · cuándo se vuelve contra ti", (P("uthgerd"), "Uthgerd"), golpes=2, aviso="Aviso", estallido="Te ataca",
                   remate=("Al entrar a la posada", 3)),
       "Y si cometes un crimen", ("Y como seguidora", -.1),
       ["Y si cometes un crimen", "cuando muere un vecino", "puede atacarte al entrar", ("al entrar a la posada", .3)], "paciencia Uthgerd", y=.50),
    mis("Lo bueno: su casa", "La casa de Uthgerd", "Gratis · y ella no duerme ahí", dur=5.0, y=.30),

    # ================= CAMPAÑA
    mis("Somos siete mil ochocientos", "Faltan 2 140 para diez mil", "Suscríbete", dur=4.6, y=.30),
    ficha("Suscribirte es como casarte", "Suscripción", "Sin trampa: *si te arrepientes, te puedes ir*",
          "La única boda con divorcio", dur=5.6),

    # ================= 4 · REVYN SADRI
    aviso("Número cuatro. Revyn", 4, "Revyn Sadri", dur=3.4),
    pv(("El dueño de Artículos Usados", .3), "sadri", "Artículos Usados de Sadri · Ventalia", dur=4.0, x=.80, y=.40, tam=440,
       marco="pergamino"),
    mg(T.triangulo("Él o Viola", P("revyn"), "Revyn Sadri",
                   [(P("viola"), "Viola Giordano", "Ya no se casa contigo", 0, True)], corazon_roto=1,
                   remate=("Y Revyn tampoco", 1)),
       "Y es él o Viola", ("Ya casado, puede dejar", -.1), ["Viola ya no se casa", "Revyn tampoco"], "triángulo Revyn", y=.50),
    mis("si entras, es allanamiento", "Artículos Usados de Sadri", "Cerrada en horario · allanamiento", dur=4.0, y=.80),

    # ================= 3 · VILKAS
    aviso("Número tres. Vilkas", 3, "Vilkas", dur=3.4),
    rel(("Compañero de Jorrvaskr", .2), "jorrvaskr", "Jorrvaskr", "Los Compañeros · Carrera Blanca", dur=3.8, x=.78, y=.50, tam=460),
    mg(T.mal_bien("Vilkas · el esposo hombre lobo", (P("vilkas"), "Él es hombre lobo"),
                  (P("vilkas"), "Tú te transformas… y te ataca"), dato="Y en su casa, no duermes en su cama"),
       "Vilkas es hombre lobo", ("Y si tienes una recompensa", -.1),
       ["Vilkas es hombre lobo", "si te transformas", "cerca de él, puede atacarte", "no puedes dormir en su cama"],
       "mal_bien Vilkas", y=.50),
    com("Carlos dice", C_CARLOS, dur=11.0, x=.30, y=.30),

    # ================= 2 · TAARIE
    aviso("Número dos. Taarie", 2, "Taarie", dur=3.4),
    cam(("ante la jarl Elisif", -.1), "elisif", "Elisif la Bella", dur=3.4, x=.80, y=.66),
    ficha("necesitas la ventaja de Inversor", "Casarte con Taarie", "*Inversor* · Elocuencia *70* · *500* monedas",
          "Solo en el juego base", dur=5.6, x=.26, y=.30),
    cam(("su hermana gemela, Endarie", .2), "endarie", "Endarie", dur=4.0, x=.16, y=.66),
    mg(T.inversion("La dote de Taarie", (P("taarie"), "Taarie"), [(500, "Para su tienda")],
                   nota=("AL COFRE EQUIVOCADO", 1), remate=("Pagaste la dote", 2)),
       "esas quinientas monedas se pierden", ("Y el número uno", -.2),
       ["esas quinientas monedas", "van a un cofre", "Pagaste la dote"], "inversión Taarie", y=.50),

    # ================= 1 · MUIRI
    aviso("Y el número uno. Muiri", 1, "Muiri", dur=3.6),
    mis("El lamento nunca llega", "Hermandad Oscura", "El lamento nunca llega", dur=3.8, y=.30),
    cam(("Te pide matar a Alain", .1), "alain", "Alain Dufont", dur=3.4, x=.16, y=.66),
    mg(T.dote("El precio de la boda", [_R_ANG + (0, False), _R_YSO + (0, False), _R_TAA + (0, False),
                                       (P("muiri"), "Muiri", "Alain + Nilsine", 1, True)], total=("DOS VIDAS", 2)),
       "Y hay un objetivo extra", ("Nilsine era la única hija", -.1),
       ["Y hay un objetivo extra", "matar también a Nilsine", "Solo si haces el extra"], "dote Muiri", x=.68, y=.50),
    cam(("Nilsine era la única hija", .3), "tova", "Tova Escudo Quebrado", dur=4.6, x=.80, y=.66),
    mis("Sangre y hielo, la misión", "Sangre y hielo", "Puede quedar imposible de empezar", dur=4.4, y=.30),
    cam(("esperar a que muera Bothela", -.1), "bothela", "Bothela", dur=4.4, x=.16, y=.66),

    # ================= CIERRE
    ficha("unos bandidos la pueden secuestrar", "Hearthfire · secuestro", "Rescate: *5 000 monedas*", "Para todas las parejas",
          dur=5.6, rojo=True),
    rel(("Con Farkas", -.1), "farkas", "Farkas", "La única que sí", dur=4.0, x=.78, y=.52, tam=480),
    mg(T.mal_bien("Muiri contra Farkas", (P("muiri"), "Dos vidas para la boda"), (P("farkas"), "Inmortal · te entrena gratis"),
                  dato="Nunca te quedas viudo para siempre"),
       "Farkas debía dejar de ser inmortal", ("Es entrenador maestro", -.1),
       [("Farkas debía dejar", .1), "No se puede morir", ("No se puede morir", .6), "nunca te quedas viudo"],
       "mal_bien Farkas", y=.50),
    mis("¿Con quién te casaste tú", "Tu turno", "¿Con quién te casaste… y de qué te arrepientes?", dur=5.0, y=.14),
    mis("Suscríbete, que vamos", "Faltan 2 140 para diez mil", "Suscríbete", dur=3.2, y=.30),
    pv("Radio Yermo, nuestro canal hermano", "radio_yermo", "Radio Yermo · canal hermano", dur=6.0, x=.72, y=.50, tam=520, marco="monitor"),
    ficha("es todo Fallout", "Radio Yermo", "Todo *Fallout*", "Canal hermano · enlace en la descripción", dur=3.4, x=.26),
    mis("Nos vemos en Tamriel", "Crónicas de Tamriel", "Nos vemos en Tamriel", dur=3.0, y=.30),
]

# ---- SFX del JUEGO (copiados de nucleo/datos/sfx_juego/skyrim a sfx/; lo que la voz cuenta que pasa)
PISTAS = [dict(sfx="mision_completada", en=e, vol=.20) for e in (
    "Número quince", "Número catorce", "Número trece", "Número doce", "Número once", "Número diez", "Número nueve",
    "Número ocho", "Número siete", "Número seis", "Número cinco", "Número cuatro", "Número tres", "Número dos. Taarie")]
PISTAS += [dict(sfx="monedas", en="te vende el amuleto por doscientas", vol=.22),
           dict(sfx="monedas", en="Le das una moneda", vol=.26),
           dict(sfx="monedas", en="a ciento cincuenta monedas", vol=.22),
           dict(sfx="monedas", en="y quinientas monedas para su tienda", vol=.24),
           dict(sfx="monedas", en="Y piden cinco mil monedas", vol=.24),
           dict(sfx="mision_iniciada", en="El lamento nunca llega", vol=.22),
           dict(sfx="mision_iniciada", en="Y el número uno. Muiri", vol=.22),
           dict(sfx="mision_completada", en="Con Farkas", vol=.22)]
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
