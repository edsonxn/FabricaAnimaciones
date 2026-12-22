# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Película de ZELDA: lo que REVELA su primer tráiler» (SECUENCIA YT, Crónicas del gaming, 19-dic-2026).
Kit translúcido de Ocarina (receta `videos/navi_secretos/efectos.py`): `puesto`/`ficha` (mg_majora), pegatinas reales variadas
(pv/sil/rel/cam/leg/aba, tema n64), sello de veredicto (mg_oot.sello).
NUEVO en este video (§R48, nucleo/mg_oot.py, probadas en previews/mg_nuevas.jpg con _prueba_mg.py):
- `lista_fans` = las 4 preguntas de los fans con casilla; la activa se ilumina y recibe su veredicto (fans_*).
- `calendario` = 26 MAR y 7 MAY tachadas, 30 ABR con círculo y «DÍA DEL NIÑO EN MÉXICO» (fechas).
- `taquilla` = Mario 2023 / Galaxy 2026 + ZELDA «?» a la altura de la vara (fechas).
- `tira_cine` = 1989 / 2007 / 2008 / 2015 sellados y 2027 en verde (intentos).
22-dic (previews/mg_nuevas_direct.jpg, _prueba_mg2.py): `comparador` (cuadro del tráiler vs clip del juego de fondo + sello),
`trifuerza_tres` (la Trifuerza se arma con Zelda/Ganondorf/Link), `reparto` (cartas que se voltean).
DOS TIEMPOS (hecho el 22-dic): lo BASE + lo del Direct, que añadió: gancho + d1..dN (lo del Direct, sello FIEL/CAMBIÓ/NUEVO), el veredicto de
cada fans_* (VEREDICTOS abajo → la casilla y el sello) y las caras de Bo Bragason / Ainsworth (pegatinas desde el tráiler o
las fotos oficiales de Nintendo del 16-jul-2025).
§R71: nada de las fotos/videos FILTRADOS del rodaje en pantalla: las pistas se cuentan con fichas.
Hoja del cuadro final: FAB_FX_FINAL=1 + la etapa de efectos en modo hoja (dentro de turno.py) → previews/fx_NN.jpg (MÍRALA)
"""
import os

import mg_majora as M
import mg_oot as O
import peg_estilos as PE

# 22-dic (§R72, fx hoja): las placas translúcidas no se leían sobre la pantalla rosa de Zelda 1 ni sobre subtítulos del juego:
# en este video las placas de mg_majora/mg_oot van casi opacas (el kit no se toca).
_humo0 = M._humo
def _humo_opaco(w, h, *a, **k):
    k["alfa"] = max(k.get("alfa", .66), .88)
    return _humo0(w, h, *a, **k)
M._humo = O._humo = _humo_opaco

_AQUI = os.path.dirname(os.path.abspath(__file__))
_PEG = os.path.join(_AQUI, "pegatinas")
_FX, _FY = .74, .40
TEMA = "n64"

CAMARA = {}
FUNDIDO = {}


def _img(slug):
    for e in (".png", ".jpg"):
        r = os.path.join(_PEG, slug + e)
        if os.path.exists(r):
            return r
    raise FileNotFoundError(slug)


def pv(en, slug, titulo, dur=4.0, x=.17, y=.62, tam=400, **anim):
    import peg_anim as PA
    return dict(tipo="mg", fn=PA.variado(_img(slug), titulo, tam, tema=TEMA, **anim), en=en, dur=dur, x=x, y=y, sale=.06,
                nombre="pegatina " + slug, ver=1.0)


def sil(en, slug, nombre=None, sub=None, dur=5.0, lado="izq", alto=860, encuadre=(0, .62)):
    fn = PE.silueta(_img(slug), nombre, sub, alto=alto, encuadre=encuadre, lado=lado, tema=TEMA)
    x, y = PE.pos_silueta(fn, lado)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.35, nombre="pegatina " + slug, ver=1.4)


def rel(en, slug, nombre=None, sub=None, dur=4.5, x=.76, y=.52, tam=480):
    return dict(tipo="mg", fn=PE.reliquia(_img(slug), nombre, sub, tam, tema=TEMA), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="pegatina " + slug, ver=1.2)


def cam(en, slug, nombre=None, dur=3.8, x=.16, y=.66, tam=300, foco=(.5, .25, 1.6)):
    return dict(tipo="mg", fn=PE.camafeo(_img(slug), nombre, tam, foco, tema=TEMA), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina " + slug, ver=1.0)


def leg(slug, titulo, lineas, de, a, marcas=(), sello=None, x=.21, y=.52, ancho=500, giro=3.5):
    return dict(tipo="mg", fn=PE.legajo(_img(slug), titulo, lineas, sello=sello, ancho=ancho, giro=giro, tema=TEMA), de=de, a=a,
                marcas=list(marcas), x=x, y=y, sale=.35, nombre="pegatina " + slug, ver=1.2)


def aba(fotos, de, a, marcas, nombre, x=.31, y=.66, tam=290):
    return dict(tipo="mg", fn=PE.abanico([(_img(s), e) for s, e in fotos], tam, tema=TEMA), de=de, a=a, marcas=list(marcas),
                x=x, y=y, sale=.35, nombre="pegatina " + nombre, ver=2.0)


def ficha(en, titulo, texto, tipo=None, dur=6.0, a=None, x=_FX, y=_FY):
    d = dict(tipo="mg", fn=M.ficha(titulo, texto, tipo=tipo), en=en, x=x, y=y, sale=.35, nombre="ficha " + titulo, ver=1.6)
    if a:
        d.pop("en")
        d.update(de=en, a=a)
    else:
        d["dur"] = dur
    return d


def mg(fn, de, a, marcas, nombre, y=.50, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=5.0)


def sello(en, veredicto, sub=None, dur=3.4, x=.78, y=.30):
    return [dict(tipo="mg", fn=O.sello(veredicto, sub), en=en, dur=dur, x=x, y=y, sale=.35, nombre="sello " + veredicto, ver=1.2),
            dict(tipo="destello", en=en, dur=.3, fuerza=.35)]


# ---------------------------------------------------------------- las preguntas de los fans (veredicto el 22-dic)
PREGUNTAS = ["¿Link va a hablar?", "¿Qué juego adapta?", "¿Quién es Ganondorf?", "¿Suena el tema de Kondo?"]
VEREDICTOS = {0: "EN EL AIRE", 1: "CUMPLIÓ", 2: "CUMPLIÓ", 3: "EN EL AIRE"}   # 22-dic, tras ver el Direct (ESTADO.md)


def fans(k, de, a, marcas=()):
    """La lista en el renglón k. Con veredicto (22-dic) la marca 0 lo hace caer; los anteriores ya se ven contestados."""
    ver = {i: v for i, v in VEREDICTOS.items() if i <= k}
    return mg(O.lista_fans(PREGUNTAS, activo=k, veredictos=ver), de, a, list(marcas), f"lista fans {k}", y=.40, x=.30)


FX = [
    # ================================================================ GANCHO (lo mejor del tráiler, cuadros fijos del Direct oficial)
    aba([("tr_castillo", "Castillo de Hyrule"), ("tr_luna", "Luna de Sangre"), ("tr_link", "Link")],
        ("Un castillo blanco", -.1), ("con la espada en la mano|fin", .4), ["Una Luna de Sangre", "Y un Link rubio"],
        "gancho trailer", x=.50, y=.56, tam=420),
    cam(("Miyamoto lo presentó en persona", -.3), "miyamoto", "Shigeru Miyamoto", dur=4.0, x=.82, y=.62),
    ficha(("Nintendo por fin enseñó", -.1), "Primer tráiler", "Un *Direct* de la película: el tráiler, *Miyamoto* y *Wes Ball*.",
          tipo="Nintendo · oficial", a=("lo presentó en persona|fin", .3), x=.30, y=.34),
    ficha(("Te digo qué sacaron del juego", -.1), "Hoy toca", "Lo *fiel* al juego · lo *nuevo* · y qué contestó a los *fans*.",
          tipo="Veredicto por punto", a=("llevan años preguntando|fin", .5), x=.70, y=.36),

    # ================================================================ D1: LA TRIFUERZA = ZELDA, GANONDORF, LINK
    cam(("Lo dijo Miyamoto justo después", -.3), "miyamoto", "Miyamoto, tras el tráiler", dur=4.0, x=.18, y=.62),
    mg(O.trifuerza_tres([(_img("tr_zelda_arco"), (.27, .36, 2.6), "Sabiduría", "Zelda", "izq"),
                         (_img("tr_ganondorf"), (.37, .36, 3.0), "Poder", "Ganondorf", "arriba"),
                         (_img("tr_link"), (.47, .33, 3.0), "Valor", "Link", "der")]),
       ("La Trifuerza representa tres virtudes", -.1), ("cómo despierta cada uno de los tres|fin", .2),
       ["Sabiduría es Zelda", "poder es Ganondorf", "y valor es Link"], "trifuerza tres", y=.50),
    *sello(("desde Ocarina of Time", .2), "FIEL", "Ocarina of Time, 1998"),

    # ================================================================ D2: EL MUNDO (cuadro del tráiler vs clip del juego de fondo)
    ficha(("Lo segundo: el mundo", -.1), "En dos minutos", "Castillo · bosque · *Luna de Sangre* · islas del cielo · goron · rito · zora · desierto.",
          tipo="Lo que se ve en el tráiler", a=("casi todo Hyrule|fin", .5), x=.70, y=.36),
    mg(O.comparador(_img("tr_luna"), veredicto="FIEL", sub="Breath of the Wild"), ("Una Luna de Sangre, roja", -.1),
       ("una espada clavada en su pedestal", -.3), ["roja, igual", "igual a la de Breath of the Wild"], "comparador luna", x=.44, y=.40),
    pv(("una espada clavada en su pedestal", -.1), "tr_pedestal", "La espada en su pedestal", tam=440, x=.70, y=.52, dur=4.2),
    mg(O.comparador(_img("tr_islas"), veredicto="FIEL", sub="Tears of the Kingdom", lado="der"), ("islas de roca flotando", -.2),
       ("el de las islas en el cielo|fin", .5), ["Eso no es de un Zelda cualquiera", "viene directo del último juego"], "comparador islas",
       x=.56, y=.40),
    aba([("tr_goron", "Goron"), ("tr_rito", "Rito"), ("tr_dominio_zora", "Dominio Zora"), ("tr_desierto", "Desierto")],
        ("Y desfilan los pueblos", -.1), ("un desierto lleno de ruinas|fin", .5), ["un rito de plumas rojas", "la ciudad de los zora",
        "y un desierto"], "pueblos trailer", x=.50, y=.60, tam=330),

    # ================================================================ D3: REPARTO NUEVO
    mg(O.reparto([(_img("lachman"), (.5, .3, 1.0), "Dichen Lachman", "Impa", "La sheikah", False),
                  (_img("helberg"), (.6, .35, 1.3), "Simon Helberg", "Beedle", "El mercader", False)], titulo="Reparto nuevo", w=900),
       ("Lo tercero: caras nuevas", -.1), ("el Howard de The Big Bang Theory|fin", .4), ["Impa, la sheikah", "Y Beedle, el mercader"],
       "reparto", y=.44),
    mg(O.comparador(_img("tr_beedle"), veredicto="¿ES ÉL?", sub="La mochila de siempre"), ("pasa un mercader con una mochila", -.2),
       ("Tú dime si no es él|fin", .6), ["por en medio del mercado", "Tú dime si no es él"], "comparador beedle", x=.44, y=.40),
    pv(("Y el rey Rhoam", -.1), "tr_rey", "El rey, en el tráiler", tam=420, x=.24, y=.56, dur=5.0),
    cam(("lo interpreta Sam Neill", -.2), "sam_neill", "Sam Neill (1947 – 2026)", dur=7.0, x=.80, y=.60),

    # ================================================================ FANS 1: ¿LINK VA A HABLAR?
    fans(0, ("El miedo número uno de los fans", -.1), ("Eres tú quien habla por él|fin", .3)),
    pv(("Gritos, suspiros", -.1), "link_oot", "Link (Ocarina, 1998)", tam=320, x=.82, y=.56, dur=3.8),
    ficha(("Takaya Imamura", -.2), "Takaya Imamura", "Director de arte de *Majora's Mask*: si Link habla, «la *magia* de Zelda» se podría esfumar.",
          tipo="Lo escribió en X", a=("se podría esfumar|fin", .6), x=.70, y=.36),
    cam(("Wes Ball, el director, contestó", -.1), "wes_ball", "Wes Ball, el director", dur=5.2, x=.82, y=.62),
    fans(0, ("¿Y en el tráiler? Link corre", -.1), ("Esa sigue en el aire|fin", .4), ["Esa sigue en el aire"]),
    pv(("Pero no dice ni una palabra", -.1), "tr_link", "Link, en el tráiler", tam=340, x=.82, y=.62, dur=3.6),

    # ================================================================ FANS 2: ¿QUÉ JUEGO ADAPTA?
    fans(1, ("La segunda gran pregunta", -.1), ("de cuarenta años de la saga|fin", .3)),
    cam(("Miyamoto dijo que es una película original", -.1), "miyamoto", "Shigeru Miyamoto", dur=5.0, x=.82, y=.62),
    ficha(("unos curiosos grabaron el rodaje", -.1), "Rodaje filtrado", "*Noviembre de 2025*, Nueva Zelanda: videos grabados de *lejos* por curiosos.",
          tipo="Lo que vieron los fans", a=("cuadro por cuadro|fin", .5), x=.70, y=.36),
    aba([("zelda_botw", "Zelda de azul (BotW)"), ("link_oot", "Túnica verde clásica"), ("trifuerza", "La Trifuerza")],
        ("Primera pista", -.1), ("con la Trifuerza grabada|fin", .5), ["Segunda", "Y tercera"], "pistas rodaje", x=.30, y=.62),
    ficha(("Dos días después, Nintendo publicó", -.1), "17 de noviembre de 2025", "Nintendo publica *sus* fotos. Miyamoto: que los dejen trabajar *en paz*.",
          tipo="La respuesta", a=("ya bájenle|fin", .6), x=.30, y=.34),
    fans(1, ("Y el tráiler le da la razón", -.1), ("Zelda sale de azul|fin", .4), ["no adapta un solo juego"]),
    pv(("Zelda sale de azul", -.2), "tr_zelda_link", "Zelda de azul, en el tráiler", tam=360, x=.82, y=.62, dur=3.8),

    # ================================================================ FANS 3: ¿QUIÉN ES GANONDORF?
    fans(2, ("La tercera: el villano", -.1), ("de casi dos metros|fin", .2)),
    sil(("se filtró un nombre", -.2), "latukefu", "Uli Latukefu", "El nombre que se filtró", dur=5.6, lado="der", alto=780),
    rel(("la Trifuerza tiene un papel", -.3), "trifuerza", "La Trifuerza", "Pista de Miyamoto", dur=4.6, x=.24, y=.48),
    sil(("aparece el que la quiere completa", -.6), "ganondorf_totk", "Ganondorf", "Tears of the Kingdom", dur=4.4, lado="der", alto=800),
    fans(2, ("Y en el Direct se confirmó", -.1), ("su poderoso Ganondorf gerudo|fin", .4), ["presentó a Uli Latukefu"]),
    pv(("su poderoso Ganondorf gerudo", -.4), "tr_ganondorf", "Ganondorf, en el tráiler", tam=360, x=.82, y=.62, dur=3.8),

    # ================================================================ FANS 4: ¿SUENA EL TEMA DE KONDO?
    fans(3, ("La cuarta pregunta", -.1), ("no se ve, se oye|fin", .4)),
    cam(("La compuso Koji Kondo", -.2), "koji_kondo", "Koji Kondo", dur=4.6, x=.82, y=.62),
    ficha(("Y Nintendo no ha dicho quién hace la música", -.1), "Música", "Compositor: *sin anunciar*. El tema de siempre: *sin confirmar*.",
          tipo="Oficial", a=("el tema de siempre|fin", .6), x=.30, y=.34),
    fans(3, ("¿Y en el Direct? Ni una palabra", -.1), ("Esta sigue en el aire|fin", .5), ["Esta sigue en el aire"]),

    # ================================================================ QUIÉNES (caras de los actores: 22-dic)
    cam(("Zelda es Bo Bragason", -.1), "tr_zelda_arco", "Bo Bragason · Zelda", dur=7.0, x=.18, y=.66, foco=(.27, .36, 2.6)),
    ficha(("Zelda es Bo Bragason", -.1), "Bo Bragason · Zelda", "Inglesa. *Renegade Nell* (2024). De niña, captura de movimiento de *Luna* en *Kingsglaive* (FF XV).",
          tipo="Oficial · 16-jul-2025", a=("Final Fantasy quince|fin", .5), x=.70, y=.36),
    cam(("a Link lo interpreta", -.1), "tr_link", "Ainsworth · Link", dur=6.0, x=.82, y=.66, foco=(.47, .33, 3.0)),
    ficha(("a Link lo interpreta", -.1), "Benjamin Evan Ainsworth · Link", "Inglés. Fue *Pinocho* en la película de imagen real de Disney (2022).",
          tipo="Oficial · 16-jul-2025", a=("la película de imagen real|fin", .5), x=.30, y=.36),
    ficha(("Tenía ocho años", -.1), "8 años", "Su edad cuando salió *Breath of the Wild* (2017).",
          tipo="Link, de niño", a=("pero con contrato|fin", .4), x=.72, y=.34),
    pv(("Que si Zelda parecía campesina", -.1), "zelda_botw", "«Parece campesina»", tam=300, x=.18, y=.60, dur=3.6),
    pv(("que si Link sin peluca rubia", -.1), "link_botw", "«Sin peluca no es Link»", tam=300, x=.82, y=.60, dur=3.6),
    aba([("tr_link", "Link: rubio"), ("tr_zelda_arco", "Zelda: de trenza")], ("Pues para los que se quejaron", -.1),
        ("de trenza y vestido azul|fin", .5), ["Y Zelda, de trenza"], "link y zelda trailer", x=.50, y=.58, tam=380),

    # ================================================================ EQUIPO
    sil(("La dirige Wes Ball", -.2), "wes_ball", "Wes Ball", "Maze Runner · El reino del planeta de los simios", dur=6.0, lado="izq", alto=820),
    ficha(("un Miyazaki de imagen real", -.6), "Su sueño", "«Un *Miyazaki* de imagen real».", tipo="Wes Ball, 2023",
          a=("un Miyazaki de imagen real|fin", .8), x=.70, y=.36),
    aba([("miyamoto", "Shigeru Miyamoto"), ("avi_arad", "Avi Arad (Iron Man)")], ("La producen Miyamoto y Avi Arad", -.1),
        ("el productor de Iron Man|fin", .6), [], "productores", x=.70, y=.60),
    ficha(("Nintendo paga más de la mitad", -.2), "Quién paga", "*Nintendo*: más del 50 %. *Sony*: el resto y la distribución en cines.",
          tipo="Oficial", a=("la lleva a los cines|fin", .6), x=.30, y=.34),
    ficha(("Se filmó en Nueva Zelanda", -.1), "Rodaje", "*Nueva Zelanda* (Wellington y Otago). *Nov 2025 – abr 2026*.",
          tipo="El país de El Señor de los Anillos", a=("abril de 2026|fin", .6), x=.70, y=.36),

    # ================================================================ FECHAS Y TAQUILLA
    mg(O.calendario(), ("la fecha ya bailó dos veces", -.1), ("o para que te lleven a ti|fin", .3),
       ["Primero era el 26 de marzo", "Luego la mandaron al 7 de mayo", "la adelantaron una semana"], "calendario", y=.48),
    mg(O.taquilla(), ("la vara está altísima", -.1), ("con actores de carne y hueso|fin", .4),
       ["La película de Mario recaudó", "la de Super Mario Galaxy", "Pero esas eran animadas"], "taquilla", y=.48),

    pv(("Y el tráiler lo deja en pantalla", -.1), "tr_fecha", "El cartón final del tráiler", tam=640, x=.50, y=.55, dur=5.4),

    # ================================================================ INTENTOS
    mg(O.tira_cine([("1989", "Caricatura de la tele", "NO"), ("2007", "Película animada de Imagi", "NO"),
                    ("2008", "Tráiler de imagen real", "BROMA"), ("2015", "Serie de Netflix", "FALSO")],
                   final=("2027", "La película de Nintendo y Sony", "SÍ"), h=440),
       ("Y no es el primer intento", -.1), ("en movimiento|fin", .6),
       ["En 1989 Link tuvo caricatura", "En 2007, un estudio", "En 2008, un tráiler", "Y en 2015 se habló", "Así que este Direct"],
       "tira cine", y=.70),
    cam(("Iwata, el presidente de Nintendo", -.2), "iwata", "Satoru Iwata", dur=4.2, x=.84, y=.36),

    # ================================================================ CIERRE
    ficha(("Ahora te toca a ti", 0), "Te toca", "¿Link debe *hablar* en la película? *Sí* o *no*.",
          tipo="Comentarios", a=("Te leo en los comentarios|fin", .5), x=.30, y=.34),
]
FX = [d for d in FX if d]

SFX = {"link_gritos": ("Young male fantasy hero wordless vocal effort sounds: a sharp 'hyah!' sword swing shout, a short grunt, then a tired "
                       "sigh, classic adventure video game style, no words, no music", 3)}
# §R17: «Esta melodía la reconoces en tres notas» → suena el tema de Zelda 1 (OST oficial en la música de esa escena:
# armar_musica_ost.py); «Gritos, suspiros» → gritos de Link del juego (sfx/, 22-dic con el audio del juego).
PISTAS = [dict(sfx="link_gritos", en=("Gritos, suspiros", -.05), vol=.5)]   # §R17: lo que la voz nombra se oye
