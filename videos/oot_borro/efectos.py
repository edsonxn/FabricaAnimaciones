# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Ocarina of Time: 12 cosas que Nintendo BORRÓ» (SECUENCIA YT, Crónicas del gaming, 11-dic-2026).
Kit translúcido de Ocarina: `puesto` (mg_majora), `ficha` = diálogo de N64, pegatinas reales variadas (pv/sil/rel/cam/leg/aba,
tema n64), mapa real de Hyrule (mapas/hyrule_3ds.png, coordenadas de mapas/hyrule_rejilla.jpg).
NUEVO en este guion (§R48, nucleo/mg_oot.py, probadas en previews/mg_*.jpg):
- `medallas` = las 6 medallas (modelo real de N64) con su HECHIZO funcionando y el botón C; al final, a gris = GANCHO + n.º 1.
- `texto_beta` = el texto JAPONÉS real de 1997 (TCRF, fuentes_tcrf/t.txt) tecleado en el diálogo + su traducción.
- `cartucho` = el cartucho de pruebas de F-Zero X por dentro: el espacio que sobraba se escanea → Ocarina de 1997.
- `tienda` = leche y huevos Ingo a 10 000 contra la cartera de 500: «NO TE ALCANZA», ×20.
- `piedras` = las piedras espirituales se apagan, la Puerta del Tiempo se cierra y las medallas las recargan.
- `sello` = BORRADO ×6 / SOBREVIVIÓ ×4 / VOLVIÓ EN EL REMAKE ×2 (candado.md).
Sin comentarios nuevos (10-dic: 0 en ≤ 10 días) → sin tarjetas; pregunta al cierre.
    FAB_FX_FINAL=1 python fab.py oot_borro fx hoja    previews/fx_NN.jpg (MÍRALA)
"""
import os

import mg_majora as M
import mg_oot as O
import peg_estilos as PE

_AQUI = os.path.dirname(os.path.abspath(__file__))
_PEG = os.path.join(_AQUI, "pegatinas")
_MAP = os.path.join(_AQUI, "mapas")
_FX, _FY = .74, .40     # fichas: a la derecha (el cartel del puesto va arriba)
TEMA = "n64"

CAMARA = {  # 12-dic: imágenes fijas que el detector del MASTER vio congeladas → acercamiento lento
    "scene-001": dict(a=(1.0, 0, 0), b=(1.28, 0, -.45)),     # el cartucho sobre la N64 (gancho)
    "scene-004": dict(a=(1.0, 0, 0), b=(1.18, -.3, 0)),
    "scene-020": dict(a=(1.0, 0, 0), b=(1.30, -.2, -.1)),    # la bomba con el círculo rojo
    "scene-036": dict(a=(1.0, 0, 0), b=(1.15, .2, 0)),
}
FUNDIDO = {}


def _img(slug):
    for e in (".png", ".jpg"):
        r = os.path.join(_PEG, slug + e)
        if os.path.exists(r):
            return r
    raise FileNotFoundError(slug)


_P = _img


def pv(en, slug, titulo, dur=4.0, x=.17, y=.62, tam=400, **anim):
    """Pegatina con la siguiente combinación del rotador (marco + entrada + estancia + salida, nunca dos iguales seguidas)."""
    import peg_anim as PA
    return dict(tipo="mg", fn=PA.variado(_img(slug), titulo, tam, tema=TEMA, **anim), en=en, dur=dur, x=x, y=y, sale=.06,
                nombre="pegatina " + slug, ver=1.0)


def grande(en, slug, titulo, lado="izq", dur=4.6, tam=620):
    return pv(en, slug, titulo, dur=dur, x=.25 if lado == "izq" else .75, y=.52, tam=tam)


def filav(en, items, y=.66, tam=300, dur=4.6, xs=(.12, .28, .44, .60, .76)):
    return [pv(a or en, s, t, dur=dur, x=xs[i], y=y, tam=tam) for i, (s, t, a) in enumerate(items)]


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


def puesto(en, num, titulo, dur=3.8):
    return dict(tipo="mg", fn=M.puesto(num, titulo, arriba=f"Borrado n.º {num}"), en=en, dur=dur, x=.5, y=.17, sale=.45,
                nombre=f"puesto {num}", ver=1.4)


def _hasta(a, lista):
    """12-dic: las pegatinas salen en un ancla (no por duración) para no pisar la animación que sigue."""
    out = []
    for d in lista:
        d = dict(d); d["de"] = d.pop("en"); d.pop("dur", None); d["a"] = a; out.append(d)
    return out


def mg(fn, de, a, marcas, nombre, y=.50, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=5.0)


def beta(jp, es, de, a, nombre, quien=None, marcas=(), y=.56, x=.5, etiqueta="TEXTO DE 1997"):
    """El texto ORIGINAL de la beta (japonés de TCRF) tecleado + su traducción."""
    return mg(O.texto_beta(jp, es, quien=quien, etiqueta=etiqueta), de, a, marcas, "texto beta " + nombre, y=y, x=x)


def mapa(puntos, de, a, marcas, titulo=None, sub=None, ventana=True, x=.74, y=.42, **kw):
    import mg_mapa as MP
    fn = MP.mapa(os.path.join(_MAP, "hyrule_3ds.png"), puntos, "zelda", titulo=titulo, sub=sub,
                 modo="ventana" if ventana else "pantalla", **kw)
    if ventana:
        return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.35, nombre="mapa hyrule", ver=3.0)
    return dict(tipo="pantalla", fn=fn, de=de, a=a, marcas=list(marcas), entra=.5, sale=.5, nombre="mapa hyrule", ver=4.0)


# Hyrule (mapas/hyrule_3ds.png = «OOT3D Map of Hyrule», Zelda Wiki; coordenadas leídas en mapas/hyrule_rejilla.jpg)
CIUDADELA, KAKARIKO, KOKIRI, LONLON = (.51, .21), (.66, .24), (.80, .56), (.46, .45)
PUENTE_GERUDO, FORTALEZA, DESIERTO, PRADERA = (.22, .25), (.15, .20), (.06, .24), (.41, .39)


def sello(en, veredicto, sub=None, dur=3.4, x=.78, y=.30):
    """El veredicto: BORRADO / SOBREVIVIÓ / VOLVIÓ EN EL REMAKE de tinta que cae con golpe + destello."""
    return [dict(tipo="mg", fn=O.sello(veredicto, sub), en=en, dur=dur, x=x, y=y, sale=.35, nombre="sello " + veredicto,
                 ver=1.2),
            dict(tipo="destello", en=en, dur=.3, fuerza=.35)]


MED = os.path.join(_PEG, "med_{}_g.png")
MEDALLAS_1997 = [(MED.format("fuego"), "Fuego", "Lanza un hechizo de fuego", "llamas"),
                 (MED.format("agua"), "Hielo", "Lo congela todo", "copos"),
                 (MED.format("bosque"), "Viento", "Te teletransporta", "remolino"),
                 (MED.format("luz"), "Luz", "Ilumina lo oscuro", "rayos"),
                 (MED.format("sombra"), "Sombra", "Todo negro: no te ven", "sombra"),
                 (MED.format("espiritu"), "Espíritu", "Te convierte en Navi", "hada")]

FX = [
    # ================================================================ GANCHO: EL CARTUCHO + LAS MEDALLAS (MG desde el segundo 0)
    mg(O.cartucho("F-ZERO X", "OCARINA OF TIME", "FINALES DE 1997", ("MAPAS", "DIBUJOS", "TEXTOS"), "ENERO 2021"),
       ("En enero de 2021", -.2), ("y todos sus textos|fin", .6),
       ["había otra cosa", "Con sus mapas", "sus dibujos", "y todos sus textos"], "cartucho", y=.50),
    pv("Un juego de carreras", "fzerox", "F-Zero X (1998)", tam=300, x=.86, y=.26, dur=3.6),
    mg(O.medallas(MEDALLAS_1997[5:], titulo="Medalla del Espíritu, 1997", remate="", w=660, h=520),
       ("hay una medalla que te convertía en Navi", -.2), ("Una posada que atendía Ingo", .1), ["hay una medalla"],
       "medalla navi gancho", y=.36, x=.30),
    pv("Una posada que atendía Ingo", "ingo", "Ingo, ¿posadero?", tam=360, x=.80, y=.46, dur=3.2),
    mg(O.texto_beta(["地雷　８コ　８０ルピー"], ["*Minas*: 8 por 80 rupias"], etiqueta="CARTUCHO DE 1997"),
       ("Y minas que explotaban al pisarlas", -.1), ("Nada de eso llegó|fin", .2), [], "texto beta minas gancho", y=.66, x=.44),
    pv("Nada de eso llegó a tu Nintendo 64", "n64", "Nintendo 64 (1998)", tam=280, x=.84, y=.30, dur=3.4),
    ficha("Hoy te traigo 12 cosas", "12 cosas borradas", "Contadas por sus *creadores*… y por lo que quedó *escondido en el código*.",
          tipo="Este video", a=("escondido en el código|fin", .4), x=.27, y=.32),

    # ================================================================ CONTEXTO: LOS TRES SELLOS
    *sello(("Borrado, si ya no queda nada", 0), "BORRADO", dur=6.4, x=.24, y=.26),
    *sello(("Sobrevivió, si un pedazo", 0), "SOBREVIVIÓ", dur=4.8, x=.52, y=.55),
    *sello(("Y volvió en el remake", 0), "VOLVIÓ EN EL REMAKE", dur=3.4, x=.74, y=.82),
    pv("casi treinta años después", "switch2", "El remake (Switch 2)", tam=280, x=.86, y=.30, dur=3.0),
    *filav("Empezamos por una mujer", [("zelda_nina", "Una mujer sin nombre", None),
                                       ("med_espiritu_g", "Y unas medallas", "Y terminamos con unas medallas")],
           y=.62, tam=300, dur=4.4, xs=(.16, .84)),

    # ================================================================ 12 / LA MUJER SIN NOMBRE
    puesto("Número 12.", 12, "La mujer sin nombre"),
    leg("n64", "Zelda 64 (1996-1997)", ["Primeras imágenes", "Una hylian que no sale", "en el juego final"],
        ("En las primeras imágenes de Zelda sesenta y cuatro", -.2), ("que no sale en el juego|fin", .3), x=.22, y=.52),
    ficha("Su modelo sigue dentro del cartucho final", "Dentro del cartucho", "Su modelo *sigue ahí*… pero con el formato de *Mario 64*.",
          tipo="Lo que quedó", a=("que a los de Ocarina|fin", .4), x=.74, y=.34),
    ficha("Por eso el juego no la puede cargar", "Rearmada por fans", "El juego *no la carga*: los fans le pusieron *esqueleto* y *animaciones*.",
          tipo="Para verla moverse", a=("para verla moverse|fin", .3), x=.27, y=.32),
    ficha("La llaman Aria", "«Aria»", "Nombre de un supuesto *infiltrado* que nadie pudo *confirmar*.", tipo="El nombre",
          a=("El nombre es dudoso", .1), x=.74, y=.34),
    *sello("El cuerpo es de verdad. Sobrevivió", "SOBREVIVIÓ", "El nombre es dudoso"),

    # ================================================================ 11 / SARIA RECEPCIONISTA
    puesto("En el 11, una Saria", 11, "Una Saria que no te conocía"),
    sil("En el juego final, Saria es tu amiga", "saria", "Saria", "Tu amiga de toda la vida", lado="izq", dur=5.4, encuadre=(0, .7)),
    pv("La que te regala su ocarina", "ocarina_hada", "Ocarina de las Hadas", tam=220, x=.84, y=.62, dur=3.2),
    beta(["コキリの森へ　ようこそジャラ！", "アタシは　コキリ族の　サリア！　よろしくネ！"],
         ["Bienvenido al *Bosque Kokiri*.", "Soy Saria, de los Kokiri. ¡*Mucho gusto*!"],
         ("Pero en el texto de la demo de 1997", -.2), ("Era la guía de la feria|fin", .2), "saria",
         quien="Saria", etiqueta="DEMO DE 1997", y=.40),   # 12-dic: arriba del globo del juego
    ficha("Y en japonés terminaba sus frases", "«…jara»", "Como los Goron con su *goro*, ella cerraba con *jara*.", tipo="En japonés",
          a=("con un goro|fin", .3), x=.74, y=.34),
    pv("Ese bosque tampoco era el que conoces", "kokiri", "Bosque Kokiri (2020)", tam=300, x=.16, y=.32, dur=3.4),
    ficha("En la filtración de 2020", "El bosque viejo", "*Enorme*, con *niebla*… y tan a medio hacer que *te caes al vacío*.",
          tipo="Filtración de 2020", a=("se cae al vacío|fin", .4), x=.74, y=.34),
    *sello("Tu amiga de la infancia empezó de recepcionista. Borrado", "BORRADO"),

    # ================================================================ 10 / EL INVENTARIO PERDIDO
    puesto("Número 10.", 10, "El inventario perdido"),
    beta(["地雷を手に入れた！", "Ｃでセットし、触れると爆発！"], ["Conseguiste *minas*.", "Ponlas en *C*: explotan al *tocarlas*."],
         ("Como las minas terrestres", -.3), ("O las lanzabas|fin", .3), "minas", etiqueta="CARTUCHO DE 1997", y=.55),
    mg(O.contador(0, 80, "8 minas", _P("rupia"), sub_antes="Cartera", sub_despues="Rupias"), ("Y se vendían a ocho", -.4),
       ("Seguramente las reemplazaron|fin", -.5), [("Y se vendían", -.2)], "minas 80", y=.30, x=.74),
    pv("Seguramente las reemplazaron los Bombchus", "bombchu", "Bombchu", tam=260, x=.84, y=.62, dur=3.6),
    aba([("flecha_fuego", "Fuego"), ("flecha_hielo", "Hielo"), ("flecha_luz", "Luz (las blancas)")],
        ("También había flechas de seis colores", -.2), ("Son tus flechas de luz|fin", .3),
        ["También había flechas", "Las verdes, las negras", "Son tus flechas de luz"], "flechas", x=.26, y=.62),
    ficha("Las verdes, las negras y las amarillas", "Flechas de 1997", "Seis colores, *una por medalla*. Tres *se borraron*.",
          tipo="Inventario beta", a=("Son tus flechas de luz|fin", .2), x=.74, y=.34),
    mg(O.contador(4, 8, "Piezas por corazón", _P("pieza_corazon"), sub_antes="Juego final", sub_despues="1997"),
       ("Y para un contenedor de corazón", -.2), ("Borrado, por el bien|fin", -.3), [("ocho piezas, no cuatro", 0)],
       "piezas corazon", y=.40, x=.30),
    pv("Y para un contenedor de corazón", "contenedor", "Contenedor de corazón", tam=240, x=.84, y=.30, dur=3.6),
    *sello("Borrado, por el bien de todos", "BORRADO", "Por el bien de todos"),

    # ================================================================ 9 / LA HIERBA DEL CABALLO
    puesto("En el 9, la hierba", 9, "La hierba para llamar al caballo"),
    pv("Antes de la Canción de Epona", "link_epona", "Link y Epona", tam=340, x=.84, y=.32, dur=4.0),
    beta(["馬の草笛を手に入れた！", "Ｃにセットし、吹いてみる。", "馬に乗りたきゃ、吹いてみる。"],
         ["Conseguiste la *hierba del caballo*.", "Ponla en un *botón C*, y sóplala", "cuando quieras montar."],
         ("El texto de 1997 lo dice tal cual", -.2), ("cuando quieras montar|fin", .6), "hierba", etiqueta="TEXTO DE 1997", y=.55),
    *filav("Ocho años después volvió en Twilight Princess", [("link_tp", "Twilight Princess (2006)", None),
                                                               ("hierba_tp", "Hierba de herradura", "unas hierbas en forma de herradura")],
           y=.60, tam=320, dur=5.0, xs=(.16, .84)),
    pv("y la ocarina se quedó con su trabajo", "ocarina_tiempo", "La ocarina hizo su trabajo", tam=260, x=.16, y=.34, dur=3.4),
    *sello("En Ocarina, la hierba se fue", "BORRADO", x=.78, y=.30),

    # ================================================================ 8 / OTRO MAPA DE HYRULE
    puesto("Número 8.", 8, "Otro mapa de Hyrule"),
    mapa([(*PUENTE_GERUDO, "Puente del valle", "poder"), (*DESIERTO, "Desierto (1997)")],
         ("El Valle Gerudo de 1997", -.2), ("Esa arena se podía recorrer|fin", .4), ["que bajaba a un desierto"],
         titulo="Valle Gerudo, 1997", sub="Un segundo camino", x=.74, y=.42),
    pv("lleno de Leevers", "leever", "Leever", tam=240, x=.16, y=.66, dur=3.4),
    mapa([(*PUENTE_GERUDO, "Puente"), (*FORTALEZA, "Fortaleza Gerudo", "poder"), (*DESIERTO, "Desierto")],
         ("En el juego final cerraron el hueco", -.2), ("detrás de la fortaleza|fin", .4), ["detrás de la fortaleza"],
         titulo="Juego final", sub="El desierto, detrás de la fortaleza", x=.26, y=.42),
    ficha("Las tiendas de campaña gerudo eran más", "Tiendas gerudo", "Más tiendas… con una *oración a Din* escrita en *su idioma*.",
          tipo="Valle de 1997", a=("la diosa del poder|fin", .4), x=.74, y=.34),
    pv("una oración a Din", "fuego_din", "Din, diosa del poder", tam=200, x=.16, y=.34, dur=3.0),
    ficha("un mapa de pruebas para disparar flechas a caballo", "Mapa de pruebas", "Flechas *a caballo* entre arbustos *planos*, como en *Super Nintendo*.",
          tipo="En el mismo cartucho", a=("como en Super Nintendo|fin", .4), x=.27, y=.32),
    *sello("El Hyrule que tú recorriste era la versión recortada", "BORRADO", "La versión recortada"),

    # ================================================================ 7 / INGO, EL POSADERO
    puesto("Número 7.", 7, "Ingo, el posadero"),
    sil("En el juego final, Ingo se queda", "ingo", "Ingo", "El capataz del rancho", lado="izq", dur=5.0, encuadre=(0, .7)),
    pv("cuando llega Ganondorf", "ganondorf", "Ganondorf", tam=260, x=.84, y=.30, dur=3.0),
    beta(["いらっしゃいませ～！ここはゴージャスな宿屋です。", "わたしは支配人の　インゴー　です。"],
         ["Hola, bienvenido a la *Posada Preciosa*.", "Yo soy el encargado, *Ingo*."],
         ("Atendía una posada en la ciudad del castillo", -.2), ("Y tenía una socia", -.1), "ingo", quien="Ingo",
         etiqueta="TEXTO DE 1997", y=.55),
    ficha("Y tenía una socia", "Karma", "La *dueña* de la posada. Su socia.", tipo="La socia", a=("llamada Karma|fin", 1.0), x=.74,
          y=.30),
    mg(O.tienda([(_P("leche_g"), "Leche Ingo"), (_P("huevo_g"), "Huevo Ingo")], 10000, 500, rupia=_P("rupia"),
                icono_cartera=_P("cartera_g"), titulo="La tienda de Ingo"),
       ("La tienda de Ingo", -.2), ("Una tienda donde no puedes comprar nada|fin", .4),
       ["Vende leche Ingo", "La cartera más grande", "Una tienda donde no puedes"], "tienda ingo", y=.50),
    *sello("Ingo ya era Ingo. Sobrevivió", "SOBREVIVIÓ", "En los datos de las tiendas"),

    # ================================================================ 6 / LA ESPADA DE SHEIK
    puesto("En el 6, la espada de Sheik", 6, "La espada de Sheik"),
    rel("Impa, la guardiana de Zelda", "impa", "Impa", "Una espada corta a la espalda", x=.78, y=.50, tam=440, dur=4.6),
    pv("para hacerse pasar por Sheik", "zelda_nina", "Zelda", tam=240, x=.16, y=.34, dur=3.0),
    rel("En el arte oficial de Ocarina, Sheik pelea", "sheik_arte_espada", "Sheik, espada en mano", "Arte oficial de Ocarina", x=.25, y=.50, tam=560, dur=5.0),
    ficha("Pero en el juego, Sheik nunca saca un arma", "En el juego", "Toca el *arpa*… y desaparece con un *destello*.",
          tipo="Sheik en N64", a=("desaparece con un destello|fin", .4), x=.74, y=.34),
    pv("en el remake, Sheik pelea con espada", "sheik_remake", "Remake: Sheik con espada", tam=380, x=.78, y=.36, dur=4.0),
    ficha("contra el monstruo que escapa del pozo de Kakariko", "El pozo de Kakariko", "El monstruo que *escapa del pozo*… y Sheik, *espada en mano*.",
          tipo="Remake", a=("del pozo de Kakariko|fin", .5), x=.27, y=.32),
    *sello("Lo que se quedó en el papel, por fin se movió", "VOLVIÓ EN EL REMAKE"),

    # ================================================================ 5 / DUELO A CABALLO Y RANCHO EN LLAMAS
    puesto("Número 5.", 5, "Un duelo a caballo, y un rancho en llamas"),
    cam("Miyamoto quería que", "miyamoto", "Shigeru Miyamoto", x=.16, y=.34, tam=280, dur=4.4),
    aba([("link_epona", "Flechas al galope: entró"), ("link_tp", "El duelo: Twilight Princess")],
        ("Lo primero entró", -.3), ("después, en Twilight Princess|fin", .4), ["Lo primero entró", "El duelo a caballo no"], "duelo", x=.76, y=.60),
    mapa([(*LONLON, "Rancho Lon Lon", "poder")], ("Y para la huida del rancho", -.2), ("saltaba entre las llamas|fin", .4), [],
         titulo="Rancho Lon Lon", sub="El plan: en llamas", x=.74, y=.42),
    rel("Ingo, enloquecido", "ingo", "Ingo", "¿Pirómano?", x=.24, y=.52, tam=400, dur=4.2),
    ficha("Lo descartó porque Link tiene que volver", "Por qué no", "No puedes *volver* a un rancho que *ya quemaste*.",
          tipo="Miyamoto", a=("que ya quemaste|fin", .4), x=.27, y=.32),
    pv("Así que Ingo pasó de pirómano", "talon", "Talon, el dueño del rancho", tam=240, x=.84, y=.62, dur=3.4),
    *sello("pasó de pirómano a posadero", "BORRADO", "De pirómano a capataz"),

    # ================================================================ 4 / LA NAVI ROJA
    puesto("Número 4.", 4, "La Navi roja"),
    ficha("Al principio, para fijar a un enemigo", "Antes de Navi", "Un *triángulo al revés* sobre el enemigo. Al diseñador *no le gustó*.",
          tipo="La mira", a=("que volaba hasta él|fin", .3), x=.74, y=.34),
    rel("Así nació Navi", "navi", "Navi", "De navegación", x=.24, y=.52, tam=420, dur=4.4),
    ficha("En las imágenes de mayo de 1997", "Mayo de 1997", "Navi *roja* con un enemigo cerca. Y la *mira*, también roja.",
          tipo="Imágenes de prensa", a=("la mira también era roja|fin", .4), x=.74, y=.34),
    pv("En el juego final, las dos se volvieron amarillas", "link_nino", "Juego final: amarillas", tam=260, x=.16, y=.34, dur=3.4),
    pv("Y en el remake, cuando peleas", "switch2", "Remake: rojo otra vez", tam=280, x=.84, y=.30, dur=3.6),
    *sello("Volvió en el remake#3", "VOLVIÓ EN EL REMAKE", "Más suave, pero rojo"),

    # ================================================================ 3 / LAS PIEDRAS QUE SE APAGABAN
    puesto("Número 3.", 3, "Las piedras que se apagaban"),
    mg(O.piedras([_P("esmeralda_g"), _P("rubi_g"), _P("zafiro_g")],
                 [_P("med_bosque_g"), _P("med_fuego_g"), _P("med_agua_g")], titulo="El plan de 1997"),
       ("En el plan de 1997", -.2), ("El texto lo dice clarito", -.15),   # 12-dic: termina antes del texto beta (su «LA PUERTA SE ABRE» chocaba con la voz)
       ["perdían su brillo", "las medallas del Bosque", "del Fuego", "y del Agua"], "piedras", y=.48),
    beta(["精霊石がはまっているが、", "その輝きは失われている…", "剣の間への扉は開かない。"],
         ["Las piedras están en su sitio,", "pero *perdieron su brillo*.", "*La puerta no se abre*."],
         ("El texto lo dice clarito", -.1), ("La puerta no se abre|fin", .8), "piedras", etiqueta="TEXTO DE 1997", y=.30, x=.50),
    pv("hasta que Sheik te enseña el camino", "sheik", "Sheik te enseña el camino", tam=260, x=.16, y=.34, dur=3.6),
    pv("después del Templo del Bosque", "med_bosque_g", "Templo del Bosque", tam=200, x=.84, y=.34, dur=3.0),
    *sello("siguen en el código. Sobrevivió", "SOBREVIVIÓ", "Las escenas, en el código"),

    # ================================================================ 2 / UN ARWING EN HYRULE
    puesto("Número 2.", 2, "Un Arwing en Hyrule"),
    rel("hay una nave de Star Fox sesenta y cuatro", "arwing", "Arwing", "Dentro del cartucho de Ocarina", x=.76, y=.48, tam=500, dur=5.0),
    pv("Star Fox sesenta y cuatro", "starfox64", "Star Fox 64 (1997)", tam=280, x=.16, y=.32, dur=3.4),
    *filav("cae con tres tiros de la resortera", [("resortera", "3 tiros de resortera", None), ("bumeran", "O el bumerán", "o con el bumerán")],
           y=.64, tam=240, dur=3.8, xs=(.16, .32)),
    sil("para probar cómo volaba Volvagia", "volvagia", "Volvagia", "Templo del Fuego", lado="der", dur=5.0, encuadre=(0, .8)),
    ficha("en una versión del código, el Arwing salía al abrir un cofre", "Un cofre con nave", "En una versión del código, el Arwing *salía de un cofre*.",
          tipo="El código", a=("al abrir un cofre|fin", .4), x=.27, y=.32),
    ficha("llegaron a planear un duelo de verdad", "Link contra el Arwing", "Un duelo *en la Pradera de Hyrule*. Lo *rechazaron*.",
          tipo="Lo que contó un programador", a=("Lo rechazaron|fin", .4), x=.74, y=.34),
    *sello("el piloto nunca se fue a casa. Sobrevivió", "SOBREVIVIÓ"),

    # ================================================================ 1 / LAS MEDALLAS ERAN HECHIZOS
    puesto("Y el número 1.", 1, "Las medallas eran hechizos"),
    ficha("En el juego final, las seis medallas", "Juego final", "Las *coleccionas*… y se quedan en tu *menú*.", tipo="Las medallas",
          a=("se quedan en tu menú|fin", .3), x=.74, y=.34),
    mg(O.medallas(MEDALLAS_1997), ("En 1997 se equipaban", -.2), ("como el hada|fin", .8),
       ["La de Fuego lanzaba", "La de Hielo congelaba", "Y la de Viento", "La de Luz iluminaba", "La de Sombra",
        "Y la del Espíritu te convertía en Navi", "Podías volar"], "medallas 1997", y=.50),
    *filav("acabaron llamándose del Agua y del Bosque", [("med_agua_g", "Hielo → Agua", None),
                                                         ("med_bosque_g", "Viento → Bosque", None)],
           y=.62, tam=220, dur=3.8, xs=(.16, .32)),
    *_hasta(("Las medallas pasaron", -.4), filav("suenan mucho a lo que luego fueron", [("fuego_din", "Fuego de Din", "el Fuego de Din"),
                                                  ("viento_farore", "Viento de Farore", "el Viento de Farore")],
           y=.62, tam=220, dur=4.0, xs=(.68, .84))),
    mg(O.medallas(MEDALLAS_1997, titulo="Las medallas pasaron de arma…", remate="…A UN ADORNO EN EL MENÚ"),
       ("Las medallas pasaron de ser el arma", -.3), ("a un adorno en el menú|fin", 1.0),
       [("Las medallas pasaron", -.3 + .05 * k) for k in range(6)] + ["a un adorno"], "medallas adorno", y=.50),
    *sello("a un adorno en el menú. Borrado", "BORRADO", "El arma más poderosa", x=.17, y=.17),

    # ================================================================ CIERRE
    ficha("Ahora te toca a ti", "Te toca", "¿La medalla que te volvía *Navi*… o la leche de *diez mil rupias*?",
          tipo="Comenta", a=("Te leo en los comentarios|fin", .5), x=.50, y=.20),
    *filav("¿La medalla que te volvía Navi", [("med_espiritu_g", "La medalla del Navi", None),
                                              ("leche_g", "La leche de 10 000", "o la leche de diez mil rupias")],
           y=.70, tam=260, dur=4.4, xs=(.20, .80)),
    rel("lo que Nintendo le quitó al remake", "video_eliminado", "Lo que BORRARON del remake", "Míralo aquí", x=.72, y=.46, tam=560,
        dur=7.0),
]

# 12-dic: «si la voz nombra un sonido, se oye» → el silbido de la hoja de hierba (p9), debajo del narrador
SFX = {"hierba": ("A single short high-pitched whistle made by blowing on a blade of grass held between thumbs, outdoors, dry and close, no music", 2)}
PISTAS = [dict(sfx="hierba", en=("Silbaba con una hoja de hierba|fin", .05), vol=.7)]
