# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Super Mario 64: 12 cosas que Nintendo ELIMINÓ» (SECUENCIA YT, Crónicas del gaming, 9-dic-2026).
Kit translúcido de Mario 64 (nucleo/mg_mario64.py): `puesto` (banda con la Estrella), `ficha` (caja de diálogo), pegatinas
variadas del rotador (peg_anim / peg_estilos, tema n64) y mapas reales de VGMaps (tema mario64).
NUEVO en este guion (§R48, nucleo/mg_mario64.py):
- `sello(estado)` = BORRADO / QUEDA EN EL CÓDIGO / VOLVIÓ, se ESTAMPA tras cada puesto (con su ícono: x, cartucho, flecha).
- `codigo(lineas, ruta, resalta)` = lo que sobrevivió en el cartucho se TECLEA (nombres internos reales de TCRF:
  «fire bubble 2», Stage38 «Cave Dungeon», «UFO_catcher» / e_ufo, «monky_down», e_plfire con su `300`).
- `hud_llave()` = la MISMA textura del marcador en JP (llave), EU (Ü) y EE. UU. (garabato), en el gancho y de vuelta en el 2.
Comentarios reales: pegatinas/com_*.png (Cristopher, carlosodd23).
    FAB_FX_FINAL=1 python fab.py mario64_eliminado fx hoja    previews/fx_NN.jpg (MÍRALA)
"""
import os

import mg_mario64 as M
import peg_estilos as PE

_AQUI = os.path.dirname(os.path.abspath(__file__))
_PEG = os.path.join(_AQUI, "pegatinas")
_MAP = os.path.join(_AQUI, "mapas")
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
    """Pegatina con la siguiente combinación del rotador (marco + entrada + estancia + salida, nunca dos iguales seguidas)."""
    import peg_anim as PA
    return dict(tipo="mg", fn=PA.variado(_img(slug), titulo, tam, tema=TEMA, **anim), en=en, dur=dur, x=x, y=y, sale=.06,
                nombre="pegatina " + slug, ver=1.0)


def filav(en, items, y=.66, tam=300, dur=4.6, xs=(.14, .32, .50, .68)):
    return [pv(a or en, s, t, dur=dur, x=xs[i], y=y, tam=tam) for i, (s, t, a) in enumerate(items)]


def sil(en, slug, nombre=None, sub=None, dur=5.0, lado="izq", alto=820, encuadre=(0, .62)):
    fn = PE.silueta(_img(slug), nombre, sub, alto=alto, encuadre=encuadre, lado=lado, tema=TEMA)
    x, y = PE.pos_silueta(fn, lado)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.35, nombre="pegatina " + slug, ver=1.4)


def rel(en, slug, nombre=None, sub=None, dur=4.5, x=.76, y=.52, tam=460):
    return dict(tipo="mg", fn=PE.reliquia(_img(slug), nombre, sub, tam, tema=TEMA), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="pegatina " + slug, ver=1.2)


def cam(en, slug, nombre=None, dur=3.8, x=.16, y=.66, tam=300, foco=(.5, .25, 1.6)):
    return dict(tipo="mg", fn=PE.camafeo(_img(slug), nombre, tam, foco, tema=TEMA), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina " + slug, ver=1.0)


def leg(slug, titulo, lineas, de, a, marcas=(), sello=None, x=.22, y=.50, ancho=500, giro=3.5):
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
    return dict(tipo="mg", fn=M.puesto(num, titulo, arriba=f"Eliminado n.º {num}"), en=en, dur=dur, x=.5, y=.15, sale=.45,
                nombre=f"puesto {num}", ver=1.4)


def mg(fn, de, a, marcas, nombre, y=.52, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=5.0)


def sello(en, estado, sub=None, dur=3.2, x=.73, y=.30):
    """El veredicto del puesto: sello que se ESTAMPA (mg_mario64.sello) + destello."""
    return [dict(tipo="mg", fn=M.sello(estado, sub), en=en, dur=dur, x=x, y=y, sale=.35, nombre="sello " + estado, ver=1.2),
            dict(tipo="destello", en=en, dur=.3, fuerza=.35)]


def codigo(lineas, de, a, marcas, nombre, ruta, resalta=None, y=.56, x=.5):
    return mg(M.codigo(lineas, ruta=ruta, resalta=resalta), de, a, marcas, "código " + nombre, y=y, x=x)


def com(en, slug, dur=6.0, x=.30, y=.34, tam=760):
    """Comentario REAL del canal ENTERO y legible."""
    return dict(tipo="mg", fn=M.pegatina(_img("com_" + slug), None, tam, giro=-3.0), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina com_" + slug, ver=1.0)


def mapa(slug, puntos, de, a, marcas, titulo=None, sub=None, x=.74, y=.42, recorte=None, **kw):
    """Mapa REAL (VGMaps) en ventana; `puntos` en fracciones de la imagen ENTERA (rejilla), pasados al recorte."""
    import mg_mapa as MP
    ruta = next(os.path.join(_MAP, slug + e) for e in (".png", ".jpg") if os.path.exists(os.path.join(_MAP, slug + e)))
    if recorte:
        x0, y0, x1, y1 = recorte
        puntos = [((p[0] - x0) / (x1 - x0), (p[1] - y0) / (y1 - y0)) + tuple(p[2:]) for p in puntos]
    puntos = [p[:4] + ((_img(p[4]) if len(p) > 4 and p[4] else None),) if len(p) > 4 else p for p in puntos]
    fn = MP.mapa(ruta, puntos, "mario64", titulo=titulo, sub=sub, recorte=recorte, modo="ventana", **kw)
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.35, nombre="mapa " + slug, ver=3.0)


_C1, _C2 = "Ugz7Qt6FtqPq6gcXZt54AaABAg", "UgycaqjGNTJnrHSRBGR4AaABAg"

FX = [
    # ================================================================ GANCHO: LA LLAVE (MG nuevo desde el segundo 0)
    pv("Dentro de cada cartucho japonés", "caja_jp", "Super Mario 64 (Japón, 1996)", tam=300, x=.84, y=.28, dur=3.6),
    mg(M.hud_llave("Una textura del marcador"), ("hay una llave", -.3), ("hecha un garabato|fin", .8),
       ["hay una llave", "En la versión europea", "Y en la americana"], "llave del HUD", y=.60),
    pv("Nintendo la borró", "llave_boo", "La llave de Boo (beta)", tam=330, x=.16, y=.30, dur=3.4),
    ficha("Hoy te traigo 12 cosas", "12 cosas eliminadas", "Contadas por sus *creadores* y por lo que *sobrevivió* en el código.",
          tipo="Este video", a=("dentro del código|fin", .4), x=.27, y=.32),
    pv("contadas por sus propios creadores", "miyamoto", "Shigeru Miyamoto", tam=280, x=.84, y=.62, dur=3.8),

    # ================================================================ CONTEXTO: LOS TRES SELLOS
    *sello(("Borrado, si ya no queda nada", 0), "BORRADO", dur=6.4, x=.27, y=.26),
    *sello(("Queda en el código, si sobrevivió", 0), "QUEDA EN EL CÓDIGO", dur=4.6, x=.50, y=.55),
    *sello(("Y volvió, si Nintendo", 0), "VOLVIÓ", dur=2.8, x=.73, y=.80),
    *filav("Empezamos por un nivel", [("rainbow_ride", "Un nivel con nombre", None),
                                      ("yoshi_tejado", "Un personaje despedido", "Y terminamos con un personaje")],
           y=.62, tam=300, dur=4.6, xs=(.16, .84)),

    # ================================================================ 12 / EL SEGUNDO VOLCÁN
    puesto("Número 12. El segundo volcán", 12, "El segundo volcán"),
    pv("Rainbow Ride, el nivel de las alfombras", "rainbow_ride", "Rainbow Ride", tam=340, x=.84, y=.30, dur=4.2),
    codigo(["// Rainbow Ride: carpeta y notas del castillo", "stage: \"fire bubble 2\"",
            "// Lethal Lava Land en japonés:", "Fire Bubble Land"],
           ("En el código, su carpeta", -.2), ("se llama Fire Bubble Land|fin", .8),
           ["En el código, su carpeta", "lo llaman fire bubble dos", "Y en japonés, Lethal Lava Land", "se llama Fire Bubble Land"],
           "fire bubble", ruta="sm64 / levels / castle", resalta="fire bubble 2"),
    pv("Y en japonés, Lethal Lava Land", "lll", "Lethal Lava Land = Fire Bubble", tam=300, x=.86, y=.25, dur=3.8),
    ficha("O sea, el nivel más alto", "El plan original", "El nivel *más alto* del juego… iba a ser *lava* otra vez.",
          tipo="Rainbow Ride", a=("el segundo nivel de lava|fin", .4), x=.27, y=.32),
    *sello(("a las carpetas no les avisaron|fin", .1), "QUEDA EN EL CÓDIGO"),

    # ================================================================ 11 / CAVE DUNGEON
    puesto("En el 11, un nivel que no existe", 11, "El nivel que solo dejó su canción"),
    codigo(["map/stage38/sand.sou", "// octágono de arena, techo para colgarse", "// un espejo + 2 monedas que teletransportan",
            "nombre: \"Cave Dungeon\""],
           ("En los archivos del juego hay un nivel sin usar", -.2), ("la mazmorra de la cueva|fin", .6),
           ["el número 38", "Es un octágono de arena", "un espejo", "Su nombre en el código es Cave Dungeon"],
           "stage38", ruta="sm64 / map / stage38", resalta="Cave Dungeon"),
    rel("En el disco oficial de la banda sonora", "ost_disco", "Banda sonora oficial (1996)", "Pista: «Cave Dungeon»", x=.76,
        y=.48, tam=440, dur=5.2),
    pv("Su música se quedó a trabajar", "hmc", "Hazy Maze Cave", tam=320, x=.16, y=.30, dur=4.0),
    *sello(("Su música se quedó a trabajar", 0), "BORRADO", "Solo queda la canción", dur=2.8),

    # ================================================================ 10 / LA MÁQUINA DE PELUCHES
    puesto("Número 10. La máquina de peluches", 10, "La máquina de peluches bajo el agua"),
    pv("Número 10. La máquina de peluches", "ddd", "Dire, Dire Docks", tam=300, x=.84, y=.62, dur=4.0),
    codigo(["// lista de estrellas: Dire, Dire Docks", "Star 5", "0000, 0000, 0000", "UFO_catcher",
            "// sm64/include/tagdecode.h", "e_ufo"],
           ("En la lista de estrellas de la filtración", -.2), ("llamado U F O|fin", .8),
           ["En la lista de estrellas", "una estrella de Dire, Dire Docks", "no tiene coordenadas", "Solo una nota",
            "Y en el código hay un objeto", "llamado U F O"],
           "UFO catcher", ruta="sm64 / star / dire dire docks", resalta="UFO_catcher", y=.54),
    ficha("Puede que esa idea terminara", "¿La garra?", "Puede que terminara en los *postes que suben y bajan*: los de las "
          "*monedas rojas*.", tipo="Teoría", a=("los de las monedas rojas|fin", .4), x=.27, y=.30),
    ficha("Y en Jolly Roger Bay había cajas", "Gorra de Metal", "Cajas en el *fondo del mar*… que no se podían *abrir bajo el agua*.",
          tipo="Jolly Roger Bay", a=("no se podían abrir bajo el agua|fin", .3), x=.74, y=.30),
    *sello(("Borradas, con toda razón", -.1), "BORRADO", "Con toda razón", x=.27, y=.78),

    # ================================================================ 9 / EL CUADRO
    puesto("En el 9, el cuadro", 9, "El cuadro que cambió de país"),
    mapa("peachscastle", [(.88, .63, "Cuadro de Jolly Roger Bay", "meta", "cuadro_jrb")], ("En el 9, el cuadro", 3.9),  # tras el puesto (lo tapaba)
         ("no tiene marco dorado|fin", .2), [], titulo="Castillo de Peach", sub="Primer piso", x=.76, y=.42),
    *filav("En la versión japonesa, el cuadro", [("cuadro_jrb_jp", "Japón: burbujas, sin marco", None),
                                                  ("cuadro_jrb_us", "EE. UU.: barco con marco", "En Estados Unidos lo cambiaron")],
           y=.62, tam=330, dur=7.0, xs=(.15, .34)),
    ficha("Ese cuadro de burbujas tiene el mismo nombre", "El nombre interno", "Las *burbujas* comparten nombre con *Dire, Dire "
          "Docks*. Seguramente era de *ese* nivel.", tipo="En el código", a=("Seguramente era de ese otro nivel|fin", .3)),
    pv("Super Mario 64 DS volvió a poner", "caja_ds", "Super Mario 64 DS (2004)", tam=300, x=.16, y=.30, dur=3.6),
    *sello(("volvió a poner las burbujas|fin", .1), "VOLVIÓ", "Super Mario 64 DS"),

    # ================================================================ COM1: GRACIAS (Cristopher)
    com("En el video de los cincuenta secretos", _C1, dur=9.4),
    ficha("Gracias. Y tranquilo", "Medio de Rare", "La otra *mitad* es de Nintendo… que hoy viene a dar *explicaciones*.",
          tipo="Gracias", a=("hoy viene a dar explicaciones|fin", .3), x=.74, y=.66),

    # ================================================================ 8 / EL MINIMAPA
    puesto("Número 8. El minimapa", 8, "El minimapa"),
    ficha("En la feria de Nintendo de 1995", "Shoshinkai 1995", "Un *minimapa* arriba, como el que tendría *Ocarina of Time*. "
          "Se podía *prender y apagar*.", tipo="La demo", a=("Se podía prender y apagar|fin", .3), x=.27, y=.70),
    ficha("Mario empezaba con dos vidas", "La demo de 1995", "*2 vidas* en vez de 4 · marcador *plano*, con dibujitos sencillos.",
          tipo="Lo que cambió", a=("con dibujitos sencillos|fin", .3), x=.74, y=.30),
    pv("Al final, Nintendo quitó el minimapa", "castillo", "La pausa: la vista del nivel", tam=300, x=.84, y=.62, dur=4.0),
    pv("En 2004, Super Mario 64 DS lo puso", "nds", "Nintendo DS: el mapa abajo", tam=280, x=.16, y=.30, dur=3.6),
    *sello(("lo puso en la pantalla de abajo|fin", .1), "VOLVIÓ", "En la pantalla de abajo"),

    # ================================================================ 7 / EL PASTEL
    puesto("En el 7, el pastel", 7, "El pastel"),
    *filav("Recuerdas la carta de Peach", [("carta_peach", "La carta (Occidente)", None),
                                           ("carta_peach_jp", "La carta (Japón)", "Ven al castillo")],
           y=.62, tam=330, dur=5.0, xs=(.16, .84)),
    codigo(["\"THE SECRET AQUARIUM\"", "\"おいしいケーキ\"  // Pastel delicioso", "\"CASTLE SECRET STARS\""],
           ("Entre los textos borrados del juego", -.2), ("Pastel delicioso|fin", 1.2),
           ["Entre los textos borrados", "queda un título en japonés", "justo entre The Secret Aquarium y Castle Secret Stars"],
           "pastel", ruta="sm64 / texto / nombres de curso", resalta="おいしいケーキ"),
    ficha("Está asignado al mismo espacio", "Stage25", "La pantalla final del pastel tiene *mapa de choques*: un piso para "
          "*caminar*.", tipo="En el código", a=("como un nivel donde se camina|fin", .3), x=.74, y=.30),
    ficha("Otro dice que las estrellas de cien monedas", "Otro texto escondido", "La estrella de *100 monedas* te iba a *sacar* "
          "del nivel.", tipo="Texto sin usar", a=("te iban a sacar del nivel|fin", .3), x=.27, y=.30),
    pv("Nos prometieron un pastel", "final_mario", "El final: una pantalla", tam=320, x=.84, y=.62, dur=3.4),
    *sello(("Nos dieron una pantalla|fin", .1), "QUEDA EN EL CÓDIGO"),

    # ================================================================ 6 / LOS MONOS
    puesto("Número 6. La pandilla de monos", 6, "La pandilla de monos"),
    leg("tezuka", "Guía oficial japonesa, 1996", ["Más monos, en más zonas", "Y se les podía perseguir"],
        ("Takashi Tezuka contó", -.2), ("se podía perseguirlos|fin", .4), marcas=["había más monos"], sello=("TEZUKA", 1),
        x=.22, y=.50),
    cam("Miyamoto añadió que si había tres", "miyamoto", "Shigeru Miyamoto", x=.84, y=.30, tam=280, dur=4.0),
    ficha("Y Tezuka remató", "Tezuka", "«Si Mario atrapaba a uno, podía *tirarlo* por un *barranco* muy alto».",
          tipo="La entrevista", a=("por un barranco muy alto|fin", .3), x=.27, y=.30),
    codigo(["// animaciones de Ukiki", "monky_N_run", "monky_base_data", "monky_down   // sale volando"],
           ("Dentro del juego sobrevive una animación", -.2), ("monky down|fin", 1.0),
           ["Dentro del juego sobrevive", "una animación sin usar", "Ukiki saliendo volando", "Su nombre interno"],
           "monky_down", ruta="sm64 / anime / monky", resalta="monky_down", x=.36, y=.60),
    # la animación sin usar (gmdblue 195-203; a los 8,5 s ese video corta a Koopa, por eso va en ventana y no de fondo)
    dict(tipo="video", de=("Ukiki saliendo volando", -.6), a=("monky down|fin", 1.2), ruta=os.path.join(_AQUI, "extra",
         "ukiki_monky_down.mp4"), desde=.5, x=.80, y=.30, ancho=540, entra=.35, sale=.35, nombre="ventana monky_down"),
    sil("Hoy solo queda un mono", "ukiki", "Ukiki", "Te roba la gorra", lado="izq", dur=4.6, encuadre=(0, .8)),
    *sello(("Y ya te cae mal así|fin", .1), "QUEDA EN EL CÓDIGO"),

    # ================================================================ 5 / LA CARRERA CONTRA EL CONEJO
    puesto("En el 5, la carrera contra el conejo", 5, "La carrera contra el conejo"),
    rel("Esa carrera de Koopa el Rápido", "koopa_rapido", "Koopa el Rápido", "El sustituto", x=.78, y=.50, tam=420, dur=5.0),
    ficha("La idea original era competir contra un conejo", "Miyamoto", "Un conejo era *demasiado rápido*: estresaba. Perder "
          "contra una *tortuga* era más divertido.", tipo="La entrevista de 1996", a=("perder contra una tortuga|fin", .3),
          x=.27, y=.30),
    pv("Al principio, Mario también podía lanzar", "mips", "MIPS", tam=320, x=.84, y=.30, dur=4.0),
    ficha("Con un mes más, dijo Miyamoto", "Con un mes más", "Le habrían puesto la animación de lanzarlo *por las orejas*.",
          tipo="Miyamoto", a=("lanzarlo por las orejas|fin", .3), x=.27, y=.70),
    *sello(("la animación de MIPS siendo lanzado|fin", .1), "QUEDA EN EL CÓDIGO"),

    # ================================================================ COM2: KLUNGO (carlosodd23)
    com("Hablando de jefes que cambian", _C2, dur=10.0),
    ficha("Klungo tiene tres pociones", "Las pociones de Klungo", "*Crecer* · *invisible* · *clonarse*. El orden te toca *al azar*.",
          tipo="Banjo-Tooie", a=("el orden te toca al azar|fin", .3), x=.74, y=.66),
    ficha("Gracias por el dato", "Gracias", "Y por la *honestidad*, que en internet *escasea*.", tipo="Comentarios",
          a=("que en internet escasea|fin", .4), x=.27, y=.70),

    # ================================================================ 4 / UN NIVEL ENTERO
    puesto("Número 4. Un nivel entero", 4, "Un nivel entero"),
    codigo(["STAGE 1", "\"castle\"", "// video promocional japonés, 1995"],
           ("En el código se llama stage uno", -.4), ("stage uno, castle|fin", 1.4),
           ["En el código se llama", "stage uno, castle"], "stage1", ruta="sm64 / debug / select stage", resalta="castle", y=.62),
    ficha("Y hay una copia de ese nivel", "stage99", "Nivel de *prueba*: monedas sueltas y una *estrella* sobre una plataforma "
          "*azul*.", tipo="La copia", a=("arriba de una plataforma azul|fin", .3), x=.74, y=.30),
    rel("El huevo de Hoot, el búho", "hoot", "Hoot", "Su huevo: borrado", x=.80, y=.52, tam=420, dur=5.0),
    *sello(("que solo alcanzas con un huevo borrado|fin", .1), "QUEDA EN EL CÓDIGO", x=.27),

    # ================================================================ 3 / MARIO LANZABA FUEGO
    puesto("Número 3. Mario lanzaba fuego", 3, "Mario lanzaba fuego"),
    codigo(["e_plfire:", "    p_initialize(plfire)", "    p_sethitbox(100,300)", "extern void s_plfire(void)",
            "    s_posoffset_mother(player1stp,0,30,300);", "    s_fire_hitcheck(execstp);"],
           ("En el código hay un ataque del jugador", -.2), ("y daña a todo lo que toca|fin", .8),
           ["En el código hay un ataque", "Se llama player fire", "Aparece trescientas unidades", "delante de Mario",
            "y daña a todo", "lo que toca"],
           "player fire", ruta="sm64 / objetos sin usar / e_plfire", resalta="300);", y=.55),
    ficha("Nadie sabe cómo se veía", "Sin dibujo", "Se borró el *gráfico*. Solo quedó la parte que hace *daño*.",
          tipo="Lo que sobrevivió", a=("Solo quedó la parte que hace daño|fin", .3), x=.74, y=.30),
    pv("En Super Mario 64 nunca hubo flor de fuego", "mario", "Sin flor de fuego", tam=300, x=.16, y=.62, dur=4.0),
    *sello(("Pero el fuego llegó a programarse|fin", .1), "QUEDA EN EL CÓDIGO"),

    # ================================================================ 2 / LAS LLAVES DE BOO
    puesto("Número 2. Las llaves de Boo", 2, "Las llaves de Boo"),
    *filav("al derrotar a un Big Boo", [("big_boo", "Big Boo", None), ("llave_boo", "Salía una llave", "Salía una llave")],
           y=.62, tam=320, dur=5.2, xs=(.16, .84)),
    mg(M.linea_tiempo([("1995", "Primeros videos: las llaves"), ("Mar 1996", "Se cancelan las llaves"),
                       ("Jun 1996", "Sale el juego")], titulo="La cronología del desarrollo"),
       ("Según la cronología del desarrollo", -.2), ("antes de que saliera el juego|fin", .6),
       ["Según la cronología", "se cancelaron en marzo de 1996", "tres meses antes"], "cronología llaves", y=.70),
    ficha("en la casa embrujada hay un librero", "El librero", "Se mueve para abrirte paso. Todo apunta a que se abría con *la "
          "llave*.", tipo="Big Boo's Haunt", a=("ese librero se abría con ella|fin", .3), x=.74, y=.30),
    mg(M.hud_llave("Sigue en tu cartucho"), ("Y aquí vuelve el ícono del principio", -.2), ("Sigue en tu cartucho|fin", .6),
       ["En Japón sigue completo", "En Europa lo taparon", "Y en América, con un garabato"], "llave del HUD (regreso)", y=.58),
    *sello(("Sigue en tu cartucho|fin", .65), "QUEDA EN EL CÓDIGO", dur=2.3, x=.73, y=.62),  # arriba a la izq. pisaba al n.º 1

    # ================================================================ 1 / EL EVENTO DE YOSHI
    puesto("Y el número 1. El evento de Yoshi", 1, "El evento de Yoshi"),
    dict(tipo="destello", en="El evento de Yoshi", dur=.45, fuerza=.5),
    rel("subes al tejado del castillo", "yoshi_tejado", "Yoshi en el tejado", "100 vidas y un salto especial", x=.76, y=.50,
        tam=460, dur=5.6),
    cam("le preguntaron a Miyamoto", "miyamoto", "Miyamoto, 1996", x=.16, y=.30, tam=280, dur=4.4, foco=(.5, .3, 1.4)),
    ficha("Y respondió que sí", "Miyamoto", "«No nos gustó cómo quedó… pero sería un *desperdicio* no usar el *modelo*».",
          tipo="La entrevista de 1996", a=("lo pusieron al final|fin", .3), x=.74, y=.30),
    *filav("En la filtración apareció un modelo", [("yoshi_proto", "Yoshi viejo, sin texturas", None),
                                                    ("hoot", "El huevo era del búho", "Y el huevo sin usar")],
           y=.62, tam=320, dur=6.4, xs=(.16, .84)),
    *sello(("al que dejaron saludar en la salida|fin", .1), "BORRADO", "Despedido"),

    # ================================================================ CIERRE
    ficha("Ahora te toca a ti", "Tu turno", "¿Cuál de estas *12 cosas* te habría gustado *jugar*?", tipo="Comentarios",
          a=("Te leo en los comentarios|fin", .4), x=.74, y=.66),
    pv("aquí tienes lo que eliminó del remake", "video_eliminado", "Lo que Nintendo ELIMINÓ del remake", tam=560, x=.72, y=.50,
       dur=6.0),
]
ROTULOS = []
SFX = {}
PISTAS = []
