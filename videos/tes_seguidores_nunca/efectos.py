# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «15 SEGUIDORES de Skyrim que NUNCA debes llevar contigo» (SECUENCIA YT, Crónicas de Tamriel, 25-dic-2026).
Receta de tes_nivel_mal + 9 MG NUEVOS (R48) en nucleo/mg_tes.py § tes_seguidores_nunca: tope_seguidor (firma: una ficha por puesto con el
nivel en el que deja de crecer) · cartel (GANCHO) · grimorio (p14) · borrado (p3) · voz_muda (p6) · umbral (p5) · ordenes (p2) ·
opcion_borrada (p1) · salon (cierre, para captura). Tarjetas com_<id> con el id que va JUNTO a cada nombre en el guion (§R74).
Ventanas del Atlas (atlas/_lista.json, Gavilán): dentro solo el aviso del número (y=.13).
    fx --seco  ·  FAB_FX_FINAL=1 … fx hoja   (dentro de turno.py)
"""
import os

import mg_tes as T
import peg_estilos as PE

# Las reliquias de aquí ya traen transparencia real: el pico es delgado y el filtro de «recorte fallido» lo metía en un cuadro negro.
PE.recorte_fallido = lambda im: False

CAMARA = {}
FUNDIDO = {}

_AQUI = os.path.dirname(os.path.abspath(__file__))
_FX, _FY = .76, .30
_PEG = os.path.join(_AQUI, "pegatinas")
TEMA_PEG = "tes"


def P(slug):
    return os.path.join(_PEG, slug + ".png")


# ---------------------------------------------------------------- helpers (de tes_parejas_nunca)
def pv(en, slug, titulo, dur=4.0, x=.17, y=.62, tam=400, **anim):
    import peg_anim as PA
    fn = PA.variado(P(slug), titulo, tam, tema=TEMA_PEG, **anim)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.06, nombre="pegatina " + slug, ver=1.0)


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


def aviso(en, n, titulo, dur=3.0, y=.13):
    return dict(tipo="mg", fn=T.mision(f"Seguidor · número {n}", titulo), en=en, dur=dur, y=y, sale=.4,
                nombre="aviso " + titulo, ver=1.4)


def mg(fn, de, a, marcas, nombre, y=.52, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


def tope(en, n, nombre, slug, t, fijo=False, dur=5.0, x=.21, y=.80):
    return dict(tipo="mg", fn=T.tope_seguidor(n, nombre, P(slug), t, fijo=fijo), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="tope " + nombre, ver=1.4)


# ---------------------------------------------------------------- comentarios (≤ 10 días, ninguno usado antes; R46 + guion.py)
C_RODRO, C_JULI, C_ROBERTO = "UgzMEP35piu4ClO44tZ4AaABAg", "UgyT9KrxcoQkRKaq3H94AaABAg", "Ugx8KqxQDlHma5w6AoF4AaABAg"
C_KEREIKA, C_MERY, C_TERRESTRE = "UgxU8_soV90yF3RUp_14AaABAg", "UgwYYNUKG3FTwwR41KB4AaABAg", "UgwoNiAmUDrZV6C5mvl4AaABAg"
C_IAN, C_AVENTO, C_ALEJANDRO = "Ugz5VqfMVOxqHygFuA94AaABAg", "UgzdiGlQ1RtmH1mYHIh4AaABAg", "UgzE5c7u0ZS83n6GKVV4AaABAg"
C_HAMSTER = "Ugzdk2ZKuTLmUHL30BZ4AaABAg"

FX = [
    # ================= GANCHO (intro_0-2; Atlas at_gancho en intro_3)
    mg(T.cartel(P("belrand"), "Dos por uno", "500", "Espada", "Magia"),
       "En Skyrim hay un mercenario", ("Hay otro que se queda", -.1),
       [("te cobra quinientas", .2), "Y no se sabe", "un solo hechizo"], "cartel gancho", y=.50),
    pv(("Hay otro que se queda agachado", .3), "golldir", "Agachado para siempre", dur=3.4, x=.20, y=.56, tam=430, marco="polaroid"),
    pv(("carga con todas tus cosas", .1), "iniciada", "Un día, las borra", dur=3.8, x=.80, y=.56, tam=430, marco="rasgado"),
    mis("Hoy, quince seguidores", "Sin mods · así vienen de fábrica", "15 seguidores que nunca debes llevar", dur=5.4, y=.30),
    mis("Quédate hasta el número uno", "El número uno", "La favorita de casi todos", dur=5.0, y=.80),

    # ================= 15 · GOLLDIR
    aviso("Número quince. Golldir", 15, "Golldir", dur=2.6),
    ficha("puede quedarse agachado", "Golldir, agachado", "No se levanta ni *agachándote tú* ni *terminando su misión*", "Error del juego", dur=6.0, rojo=True),
    tope("Caminas por Skyrim como un héroe", 15, "Golldir", "golldir", 30, dur=5.0),

    # ================= 14 · BELRAND
    aviso("Número catorce. Belrand", 14, "Belrand", dur=2.6),
    mg(T.grimorio("El libro de hechizos de Belrand", P("destruccion"), "Destrucción", remate=("PAGASTE QUINIENTAS POR ESTO", 2)),
       "Su mejor habilidad es Destrucción", ("Lleva coraza pesada", -.1),
       [("Su mejor habilidad es Destrucción", .4), "no conoce ni un hechizo", "Cero"], "grimorio Belrand", y=.50),
    pv(("Lleva coraza pesada", .1), "coraza_acero", "Lleva: pesada · Sabe: ligera", dur=5.0, x=.80, y=.52, tam=520, marco="pergamino"),
    tope("Pagaste por un dos por uno", 14, "Belrand", "belrand", 40, dur=4.6),

    # ================= 13 · SVEN
    aviso("Número trece. Sven", 13, "Sven", dur=2.6, y=.80),
    tope("solo hay dos con el tope", 13, "Sven", "sven", 20, dur=6.0),
    ficha("Y mira lo que mejor se le da", "Lo mejor de tu escolta", "Alquimia · Encantamiento · *Herrería*", "En un combate: nada de eso", dur=6.6),
    rel(("Pero lo peor es la flauta", .1), "flauta", "Flauta", "Se para, toca y deja de seguirte", dur=6.6, x=.78, y=.50, tam=460),
    mis("Un dragón quemando el pueblo", "Ahora suena", "Concierto para dragón y flauta", dur=5.2, y=.80),

    # ================= 12 · KHARJO
    aviso("Número doce. Kharjo", 12, "Kharjo", dur=2.6),
    tope("Recuperas el amuleto", 12, "Kharjo", "kharjo", 30, dur=3.9),
    ficha("La caravana va y viene", "Si lo despides", "Vuelve a la caravana, *esté donde esté*", "Con tus cosas encima", dur=6.6, rojo=True),
    mis("Pero yo te estoy viendo", "Robarle a un gato", "Te estoy viendo", dur=3.0, y=.80),

    # ================= 11 · STENVAR
    aviso("Número once. Stenvar", 11, "Stenvar", dur=2.6),
    ficha("esta va por mi cuenta", "La frase que nunca dice", "«Esta va *por mi cuenta*»", "Grabada · bloqueada por una condición", dur=6.4, x=.26),
    ficha("Y si lo llevas cuando los Compañeros", "Misión de los Compañeros", "Te cambian de seguidor · *puede desaparecer*", dur=6.4, rojo=True),
    com("Rodro preguntó si ya había", C_RODRO, dur=8.0, x=.30, y=.30),
    tope("Stenvar quería invitarte", 11, "Stenvar", "stenvar", 40, dur=4.8),

    # ================= 10 · ANNEKKE
    aviso("Número diez. Annekke", 10, "Annekke Saltadora de Riscos", dur=3.0),
    tope("Exploradora retirada", 10, "Annekke", "annekke", 30, dur=5.4),
    rel(("Dale una espada y un pico", -.1), "pico", "Pico", "Con esto sí pelea a dos manos", dur=6.0, x=.78, y=.48, tam=480),
    pv(("Y tiene una hija", .1), "sylgja", "Sylgja, su hija", dur=5.6, x=.80, y=.52, tam=480, marco="polaroid"),
    ficha("Tu seguidora, la que te carga", "Haz la cuenta", "Tu seguidora es *tu suegra*", dur=4.4, x=.26, rojo=True),

    # ================= 9 · TALVAS
    aviso("Número nueve. Talvas", 9, "Talvas Fathryon", dur=2.8),
    tope("Está fijo en el nivel veinticinco", 9, "Talvas", "talvas", 25, fijo=True, dur=6.6),
    ficha("lo que le das a cargar", "Lo que le das a cargar", "Puede acabar *a la venta* en su tienda", "También es tendero", dur=6.4, rojo=True),
    com("Julisimo pregunta cómo saber", C_JULI, dur=7.0, x=.78, y=.32),
    ficha("ni un número, ni un aviso", "Cómo saber su límite", "Mira su *tope*: si lo pasas, ya no crece", "El juego no lo dice", dur=8.0, x=.74),

    # ================= 8 · ILLIA
    aviso("Número ocho. Illia", 8, "Illia", dur=2.6),
    rel(("aprende la tormenta de hielo", -.1), "ventisca", "Tormenta de hielo", "Atraviesa enemigos… y a ti", dur=6.4, x=.78, y=.50, tam=480),
    ficha("Te hiela, te frena", "Si peleas de cerca", "Menos salud · *más lento* · menos aguante", "Cortesía de tu escolta", dur=5.0, rojo=True, x=.26),
    com("Roberto dice que el que publica", C_ROBERTO, dur=12.0, x=.30, y=.30),
    tope("Illia te pidió ayuda", 8, "Illia", "illia", 40, dur=5.4),

    # ================= 7 · VIGILANCIA
    aviso("Número siete. Vigilancia", 7, "Vigilancia", dur=2.6),
    ficha("Si lo despides, o lo dejas", "Tres formas de pagar otra vez", "Despedirlo · 2 días esperando · *500 monedas*", dur=6.4, rojo=True),
    ficha("Tampoco puede cargar nada", "Perro de guerra", "Carga: *nada* · Sigilo: *ladra*", dur=6.0, x=.26),
    com("Kereika recreó en Skyrim", C_KEREIKA, dur=11.0, x=.22, y=.215, tam=680),
    tope("Vigilancia llega hasta el nivel cincuenta", 7, "Vigilancia", "vigilancia", 50, dur=3.0),
    tope(("Treinta más que Sven", .2), 13, "Sven", "sven", 20, dur=3.6, x=.79),

    # ================= 6 · EOLA
    aviso("Número seis. Eola", 6, "Eola", dur=2.6, y=.80),
    pv(("el plato principal es un sacerdote", -.1), "verulus", "Hermano Verulus · el menú", dur=3.0, x=.80, y=.52, tam=500, marco="naipe"),
    mg(T.voz_muda("Eola: frases de seguidora grabadas", P("eola"), "Eola",
                  [("«Sígueme»", 0), ("«Espera aquí»", 1), ("«Guárdame esto»", 2)], remate=("NADIE LAS GRABÓ", 3)),
       "Y después de todo eso", ("Y en combate puede hacer", -.1),
       [("se queda muda", -.2), "Le pides algo", "no suena nada", "no tiene grabadas"], "voz_muda Eola", y=.50),
    tope("Y deja de crecer en el nivel treinta", 6, "Eola", "eola", 30, dur=4.2),
    ficha("se pone en alerta", "Eola en combate", "Alerta · mira al enemigo · *no ataca*", "Error del juego", dur=5.4, rojo=True),
    com("Mery cuenta que se llevaba", C_MERY, dur=8.6, x=.30, y=.30),

    # ================= 5 · DURAK
    aviso("Número cinco. Durak", 5, "Durak", dur=2.6),
    tope("Y sobre el papel es buenísimo", 5, "Durak", "durak", None, dur=6.0),
    rel(("ballesta, y sin tope", -.1), "ballesta", "Ballesta", "La trae de fábrica", dur=5.0, x=.78, y=.46, tam=440),
    ficha("Pero su moral es estricta", "Durak", "Moral *estricta* + carácter *agresivo*", "Recompensa alta en La Grieta: te ataca", dur=6.6, rojo=True),
    mg(T.umbral("Tu recompensa en La Grieta", P("durak"), "Durak",
                [(P("queso_trozo"), "Un queso", 0), (P("queso"), "Otro queso", 1), (P("queso_grande"), "Y otro", 2)], 3, etiqueta="Hasta aquí te aguanta"),
       "Robas unos quesos en Riften", ("El Terrestre Sin Manos", -.1),
       [("Robas unos quesos", .3), ("en Riften", .1), "los guardias te buscan", "el que te clava"], "umbral Durak", y=.535),
    com("El Terrestre Sin Manos", C_TERRESTRE, dur=8.0, x=.30, y=.32),

    # ================= 4 · TELDRYN
    aviso("Número cuatro. Teldryn", 4, "Teldryn Sero", dur=2.6),
    tope("llega al nivel sesenta", 4, "Teldryn Sero", "teldryn", 60, dur=5.0),
    pv(("invocar un atronach", -.1), "atronach", "Su atronach de las llamas", dur=4.6, x=.80, y=.50, tam=520, marco="monitor"),
    ficha("Si le das a Teldryn un golpe", "Un roce tuyo", "Teldryn: *te perdona* · Su atronach: *te ataca*", "Error del juego", dur=7.6, rojo=True),
    com("Ian convirtió a su edecán", C_IAN, dur=11.0, x=.30, y=.30),

    # ================= CAMPAÑA
    mis("Somos ocho mil trescientos", "Somos 8 300", "Camino de diez mil", dur=4.0, y=.30),
    mis("Suscribirte es gratis", "No cobra 500 · no te ataca", "Suscríbete", dur=5.6, y=.30),

    # ================= 3 · INICIADOS
    aviso("Número tres. Los Iniciados", 3, "Los Iniciados de la Hermandad", dur=3.0),
    tope("suben contigo hasta el nivel cien", 3, "Iniciados", "iniciada", 100, dur=5.0),
    mg(T.borrado("El inventario de tu Iniciado", P("iniciada"), "Iniciado",
                 [(P("arco_ebano"), "Arco"), (P("armadura_dragon"), "Armadura"), (P("diamante"), "Diamante"), (P("espada_daedrica"), "Espada"),
                  (P("escudo_dragon"), "Escudo"), (P("rubi"), "Rubí")], remate=("PERDIDO PARA SIEMPRE", 2)),
       "Hasta que abres su inventario", ("Y si les dices que esperen", -.1),
       [("Hasta que abres", 0), "está vacío", "se pierde para siempre"], "borrado Iniciado", y=.50),
    ficha("A cualquier otro se le acaba", "«Espera aquí»", "Cualquiera se va · Ellos: *para siempre*", "Y no puedes contratar a nadie más", dur=8.0, rojo=True),
    com("Avento Aretino nos puso", C_AVENTO, dur=6.0, x=.30, y=.30),
    pv(("Con ese nombre, hijo", .1), "avento", "Avento Aretino, el del juego", dur=7.6, x=.80, y=.52, tam=460, marco="estampilla"),

    # ================= 2 · CICERÓN
    aviso("Número dos. Cicerón", 2, "Cicerón", dur=2.6, y=.80),
    tope("El bufón de la Hermandad", 2, "Cicerón", "ciceron", 50, dur=5.4),
    ficha("Se te pega demasiado", "Cicerón", "Se pega · repite saludos · *deja las órdenes a medias*", dur=6.4, rojo=True),
    mg(T.ordenes("Lo que le ordenas a Cicerón", P("ciceron"), "Cicerón",
                 [("Espera", 0, False), ("Vete a casa", 1, False), ("Ataca", 2, True)], remate=("SOLO CUMPLE UNA", 2)),
       "Si le cortas la frase", ("¿Y si te cansas de él?", -.1),
       ["le digas que espere", "que se vaya", ("cumple bien: atacar", .4)], "ordenes Cicerón", y=.50),
    ficha("Como seguidor, Cicerón es inmortal", "Cicerón, seguidor", "*Inmortal* · ya no hay vuelta atrás", "Tu única oportunidad: su misión", dur=7.0, rojo=True),

    # ================= 1 · SERANA
    aviso("Y el número uno. Serana", 1, "Serana", dur=3.2),
    tope("Tiene más vida que ningún", 1, "Serana", "serana", 50, dur=6.4),
    pv(("Y cuando el hechizo termina", .1), "ceniza", "Se vuelven ceniza", dur=4.6, x=.80, y=.50, tam=420, marco="museo"),
    ficha("Si eres nigromante", "Tus muertos", "Nigromante: *se los queda* · Hombre lobo: *menos cena*", dur=6.4, rojo=True, x=.26),
    ficha("Con sol, no recupera", "Serana al sol", "Salud, magia, aguante: *no se recuperan*", "Fuego: +50 % de daño", dur=6.6, rojo=True),
    rel(("Si te cruzas en su hechizo", .1), "drenar", "Drenar vida", "Puede dejarte débil al fuego", dur=6.4, x=.78, y=.50, tam=440),
    mg(T.opcion_borrada("Serana, después de despedirla", P("serana"), "Serana",
                        ["Quería preguntarte algo.", "Ven conmigo.", "Cuéntame de tu madre.", "Adiós."], 1, 1, remate=("PARA SIEMPRE", 2)),
       "Y la peor. Si la despides", ("Alejandro dice que", -.1),
       [("Y la peor", 0), "no aparezca", "nunca más"], "opcion_borrada Serana", y=.50),
    com("Alejandro dice que estos videos", C_ALEJANDRO, dur=8.0, x=.78, y=.30),
    mis("Pasó siglos encerrada", "La sacaste de la cripta", "Ahora no puedes dejarla sola", dur=5.6, y=.80),

    # ================= CIERRE
    mg(T.salon("¿Hasta qué nivel crece cada uno?",
               [(P("durak"), "Durak", None, False), (P("iniciada"), "Iniciados", 100, False), (P("teldryn"), "Teldryn Sero", 60, False),
                (P("serana"), "Serana", 50, False), (P("ciceron"), "Cicerón", 50, False), (P("vigilancia"), "Vigilancia", 50, False),
                (P("illia"), "Illia", 40, False), (P("stenvar"), "Stenvar", 40, False), (P("belrand"), "Belrand", 40, False),
                (P("golldir"), "Golldir", 30, False), (P("kharjo"), "Kharjo", 30, False), (P("annekke"), "Annekke", 30, False),
                (P("eola"), "Eola", 30, False), (P("talvas"), "Talvas", 25, True), (P("sven"), "Sven", 20, False)]),
       "Ya viste a los quince", ("Y si es Serana", -.1), [("Ya viste a los quince", 0)], "salon topes", y=.50),
    com("El Hámster Centurión", C_HAMSTER, dur=7.6, x=.30, y=.30),
    mis("Suscríbete, que vamos camino", "Camino de diez mil", "Suscríbete", dur=2.8, y=.30),
    pv(("Runa Caída, nuestro canal", -.1), "runa_caida", "Runa Caída · canal hermano", dur=5.0, x=.74, y=.52, tam=420, marco="monitor"),
    mis("Nos vemos en Tamriel", "Crónicas de Tamriel", "Nos vemos en Tamriel", dur=3.0, y=.80),
]

# ---- SFX del JUEGO (nucleo/datos/sfx_juego/skyrim; lo que la voz cuenta que pasa, §R17)
PISTAS = [dict(sfx="mision_completada", en=e, vol=.20) for e in (
    "Número quince", "Número catorce", "Número trece", "Número doce", "Número once", "Número diez", "Número nueve", "Número ocho", "Número siete",
    "Número seis", "Número cinco", "Número cuatro", "Número tres", "Número dos")]
PISTAS += [dict(sfx="mision_iniciada", en="Y el número uno", vol=.22),
           dict(sfx="mision_completada", en="Nos vemos en Tamriel", vol=.20)]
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

# ---- TOMAS ATLAS 3D (atlas/_lista.json, Gavilán): capa de video ABAJO de todos los FX. Cada mp4 dura exacto su ventana;
# fundido .4 s salvo que toque otra toma.
_RAIZ = os.path.dirname(os.path.dirname(_AQUI))
_LA = os.path.join(_AQUI, "atlas", "_lista.json")
_TL = _json.load(open(_LA, encoding="utf-8")) if os.path.exists(_LA) else []
if isinstance(_TL, dict):   # {id: [de, a]} → lista con su mp4
    _TL = [dict(id=_i, de=_v[0], a=_v[1], mp4=f"videos/tes_seguidores_nunca/atlas/render/{_i}.mp4") for _i, _v in _TL.items()]
_TL.sort(key=lambda x: x["de"])
# U13: VENTANAS de clip real dentro de una toma (atlas/tomas/_ventanas.json, Gavilán): ahí se ve el clip del beat y la toma se
# retoma con `desde`; fundido .3 en cada ventana.
_VENT = os.path.join(_AQUI, "atlas", "tomas", "_ventanas.json")
VENTANAS = _json.load(open(_VENT, encoding="utf-8")) if os.path.exists(_VENT) else {}
# Solo las tomas que el Gavilán avisó como APROBADAS (revisor aparte §R78); un mp4 en render/ sin aviso puede ser de prueba.
APROBADAS = {"at_gancho", "at_p13a", "at_p14", "at_p11", "at_p10", "at_p8", "at_p13b", "at_p6", "at_p12", "at_p15", "at_p9", "at_p7"}   # se llena con los avisos del Gavilán (atlas/PLAN.md)
# mis efectos que sobran cuando la toma Atlas de ese tramo está aprobada (python _choques.py)
_QUITA = {
    "at_gancho": ["Quédate hasta el número uno"], "at_p15": ["puede quedarse agachado"], "at_p14": ["Su mejor habilidad es Destrucción"],
    "at_p13a": ["solo hay dos con el tope"], "at_p13b": ["Pero lo peor es la flauta"], "at_p12": ["La caravana va y viene"],
    "at_p11": ["esta va por mi cuenta"], "at_p10": ["Dale una espada y un pico", "Y tiene una hija", "Tu seguidora, la que te carga"],
    "at_p9": ["Está fijo en el nivel veinticinco"], "at_p8": ["aprende la tormenta de hielo", "Te hiela, te frena"], "at_p7": ["Si lo despides, o lo dejas"], "at_p6": ["Y después de todo eso"],
}
_FUERA = {a for t in APROBADAS for a in _QUITA.get(t, [])}
_an = lambda f: (lambda e: e[0] if isinstance(e, tuple) else e)(f.get("en", f.get("de")))  # noqa: E731
FX = [f for f in FX if _an(f) not in _FUERA]
TOMAS = []
for _i, _x in enumerate(_TL):
    if _x["id"] not in APROBADAS or not os.path.exists(os.path.join(_RAIZ, _x["mp4"])):
        continue
    _t0, _t1 = _x["de"], _x["a"]
    _en = 0.0 if _i and _TL[_i - 1]["a"] > _t0 - .05 else .4
    _sa = 0.0 if _i + 1 < len(_TL) and _TL[_i + 1]["de"] < _t1 + .05 else .4
    _pz, _p0 = [], _t0
    for _va, _vb, *_ in sorted(VENTANAS.get(_x["id"], [])):
        if _va > _p0 + .05:
            _pz.append([_p0, _va])
        _p0 = max(_p0, _vb)
    if _t1 > _p0 + .05:
        _pz.append([_p0, _t1])
    for _k, (_a, _b) in enumerate(_pz):
        TOMAS.append(dict(tipo="video", ruta=os.path.join(_RAIZ, _x["mp4"]), de=_a, a=_b, desde=round(_a - _t0, 3),
                          entra=_en if abs(_a - _t0) < 1e-6 else .3, sale=_sa if abs(_b - _t1) < 1e-6 else .3,
                          nombre="toma 3D " + _x["id"] + ("" if _k == 0 else f" (sigue {_k})")))
FX = TOMAS + FX
# Sonido de las tomas 3D: atlas/render/<id>_sfx.json del Gavilán, solo de las aprobadas (volúmenes medidos con _nivel_fx.py)
_VOL = {("at_p13b", "at_flauta"): .75, ("at_p13b", "at_golpe"): .55, ("at_p8", "at_huesos"): .6, ("at_p8", "at_ventisca"): .65,
        ("at_p8", "at_hielo"): .6}      # {(toma, archivo): factor}: medidos con _nivel_fx.py, quedaban a 4-6 dB de la voz
# (los wav de atlas/sfx/listo se pasan a sfx/at_<nombre>.mp3 con _sonidos.py)
for _x in _TL:
    _j = os.path.join(_AQUI, "atlas", "render", _x["id"] + "_sfx.json")
    if _x["id"] in APROBADAS and os.path.exists(_j):
        for _s in _json.load(open(_j, encoding="utf-8")):
            _t, _n = _x["de"] + _s["t"], "at_" + os.path.splitext(os.path.basename(_s["sonido"]))[0]
            if any(_a <= _t < _b for _a, _b, *_ in VENTANAS.get(_x["id"], [])):
                continue                     # ahí se ve el clip real, no la toma
            PISTAS.append(dict(sfx=_n, en=round(_t, 3), vol=round(_s["volumen"] * _VOL.get((_x["id"], _n), 1), 3)))

