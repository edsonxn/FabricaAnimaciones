# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «15 DESAPARECIDOS de Skyrim que NUNCA fuiste a buscar» (SECUENCIA YT, Crónicas de Tamriel, 31-dic-2026).
6 MG NUEVOS (R48) en nucleo/mg_tes_casos.py: caso (firma, un cartel con sello por puesto) · hilo (p12, p11, p7) · anios (p5) · diario (p14) ·
gatillo (p2) · tablero (cierre, captura). Tarjetas com_<id> con el id que va JUNTO a cada nombre en el guion (§R74).
    fx --seco  ·  FAB_FX_FINAL=1 … fx hoja   (dentro de turno.py)
"""
import os

import mg_tes as T
import mg_tes_casos as K
import peg_estilos as PE

PE.recorte_fallido = lambda im: False      # las pegatinas de aquí ya traen transparencia real

CAMARA = {}
FUNDIDO = {}

_AQUI = os.path.dirname(os.path.abspath(__file__))
_FX, _FY = .76, .30
_PEG = os.path.join(_AQUI, "pegatinas")
TEMA_PEG = "tes"
MAPA = os.path.join(os.path.dirname(_AQUI), "_atlas_tamriel", "mapas", "skyrim_8k.jpg")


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


def aviso(en, n, titulo, dur=2.6, y=.21):
    return dict(tipo="mg", fn=T.mision(f"Desaparecido · número {n}", titulo), en=en, dur=dur, y=y, sale=.4,
                nombre="aviso " + titulo, ver=1.4)


def mg(fn, de, a, marcas, nombre, y=.52, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)



V, R = K.VERDE, K.ROJO
F0 = (.5, .36, 1.25)
# n: (nombre, foto|None = nadie sabe qué cara tiene, foco, falta en, pregunta, sello, color)
CASOS = {
    15: ("Leifnarr", None, F0, "Aserradero de Duramen", "Grosta, y enojada", "MURIÓ TRABAJANDO", R),
    14: ("Wyndelio", "wyndelius", F0, "Paraje de Ivar", "Nadie: les da miedo", "ERA EL FANTASMA", R),
    13: ("Ari y Niels", None, F0, "Bosque de Falkreath", "Valdr, su amigo", "NO VAN A SALIR", R),
    12: ("Firir", "nota_rota", (.5, .4, .9), "Una caravana", "Eydis… quizás", "SIN ENTREGAR", R),
    11: ("Fura Morrard", None, F0, "Soledad", "Angeline, su madre", "SIN CUERPO", R),
    10: ("Derkeeto", "derkeethus", F0, "Cruce de Agua Oscura", "Nadie subió", "ENCONTRADO VIVO", V),
    9: ("Isabelle", "isabelle", (.5, .3, 1.25), "Hibernalia", "Ranmir, y celoso", "IBA A VOLVER", R),
    8: ("Torkild", "torkild", F0, "Aldea Skaal", "Wulf, su hermano", "SE ENCONTRÓ UN OSO", R),
    7: ("Savela", None, F0, "Orfanato de Riften", "Selveni, su madre", "SIN RASTRO", R),
    6: ("Fjola", "fjola", (.52, .34, 1.4), "Su granja", "Christer, su marido", "ERA LA JEFA", V),
    5: ("Graciano Cerelio", "graciano_bloodmoon", (.48, .36, 1.25), "Roca del Cuervo", "Crescio, su bisnieto", "NO HUBO DERRUMBE", R),
    4: ("Svidi", "lynly", F0, "Riften", "Sibbi, desde la cárcel", "NO QUIERE VOLVER", V),
    3: ("Glover Mallory", "glover", F0, "La vida de Zafiro", "Nadie", "SE ESCONDIÓ", R),
    2: ("Varona Nelas", "varona", F0, "Tel Mithryn", "Neloth, por su té", "LA SALUDASTE", R),
    1: ("Haming", "haming", F0, "Helgen", "Nadie te lo pide", "SIGUE VIVO", V)}


def caso(n, en, sello, dur=6.2, x=.19, y=.50):
    """Cartel del puesto n: entra en `en`, el sello cae en `sello`; se queda `dur` s."""
    nom, slug, foco, falta, preg, tx, col = CASOS[n]
    return dict(tipo="mg", fn=K.caso(n, nom, P(slug) if slug else None, falta, preg, tx, 0, foco, col), en=en, dur=dur, marcas=[sello], x=x, y=y, sale=.35,
                nombre=f"cartel {n} {nom}", ver=1.6)


# ---------------------------------------------------------------- comentarios (ids copiados del guion, junto a cada nombre)
C_ORLANDO, C_JAGUAR, C_KIKI, C_GABRIEL = "Ugykcu1av5z_yigcdRN4AaABAg", "UgyYtN83qis2Cvvp3Ad4AaABAg", "UgyTbn3tpOTeqzGkFgZ4AaABAg", "UgyLw2RrV7FluNNHkHZ4AaABAg"
C_COSMIC, C_TECNO, C_GABI, C_LOBO = "UgwxnyjIPL51rqKyrc94AaABAg", "UgxKQ7DVRuvjxmgo1rl4AaABAg", "UgxRBmd67riupT9f2zV4AaABAg", "Ugyhhda2WNB7k7BeTUV4AaABAg"

FX = [
    # ================= GANCHO (Atlas at_gancho en intro_2)
    pv(("un niño ve pasar", .1), "haming", "El niño de Helgen", dur=4.4, x=.19, y=.54, tam=460, marco="aura", entrada="pop"),
    pv(("Uno era el fantasma", .0), "wyndelius", "El fantasma", dur=2.3, x=.19, y=.54, tam=450, marco="aura", entrada="cae"),
    pv(("Otra era la jefa", .1), "fjola", "La jefa", dur=2.6, x=.80, y=.54, tam=450, marco="aura", entrada="deslizar"),
    pv(("Y hay una mujer que se muere", .1), "varona", "Porque la saludaste", dur=3.4, x=.19, y=.54, tam=470, marco="aura", entrada="volteo"),
    rel(("robando cucharas", -.5), "cuchara", "Cuchara", "Valor: 1 · tu prioridad", dur=2.4, x=.84, y=.30, tam=420),

    # ================= 15 · LEIFNARR
    aviso("Número quince. Leifnarr", 15, "Leifnarr"),
    pv(("Se lo cuentas a Grosta", .3), "gralnach", "Gralnach, su hijo", dur=4.2, x=.80, y=.54, tam=420),
    caso(15, "El hombre se murió trabajando", ("Y aun así perdió", -.6), dur=4.6),

    # ================= 14 · WYNDELIO
    aviso("Número catorce. Wyndelio", 14, "Wyndelio"),
    rel(("Se toma una poción", .1), "pocion_filtro", "Filtro de fantasma", "Te hace brillar", dur=4.2, x=.80, y=.50, tam=440),
    rel(("mientras busca la garra", .2), "garra_zafiro", "Garra de zafiro", "Abre la puerta", dur=3.2, x=.19, y=.50, tam=440),
    mg(K.diario("El diario de Wyndelio", ("Cuando empezó", "Cuarta Era, año 200", 4, 200), ("Última página", "Primera Era, año 1050", 1, 1050), 0, 1, 2),
       ("Empezó en la Cuarta Era", -.3), ("Se disfrazó de muerto", -.2), [("Empezó en la Cuarta Era", 0), ("y la termina fechada", .3), ("Se equivoca por más", 0)], "diario Wyndelio", y=.50),
    caso(14, "Se disfrazó de muerto", "Y le funcionó demasiado bien", dur=5.6),

    # ================= 13 · LOS CAZADORES DE VALDR
    aviso("Número trece. Los dos", 13, "Los cazadores de Valdr"),
    pv(("Valdr está sentado y herido", .1), "valdr", "Valdr", dur=4.4, x=.80, y=.54, tam=440, marco="pergamino", estancia="flota"),
    pv(("Venían por una osa", .1), "oso", "Venían por esto", dur=2.6, x=.19, y=.54, tam=460),
    pv(("con unos sprigganes", .0), "spriggan", "Se toparon con esto", dur=4.4, x=.80, y=.54, tam=500),
    rel(("te regala su daga", .1), "daga_valdr", "Daga de la suerte", "Más golpes críticos", dur=4.6, x=.80, y=.50, tam=470),
    caso(13, "Dos amigos muertos", ("Dos amigos muertos", .9), dur=5.6),

    # ================= 12 · FIRIR
    aviso("Número doce. Firir", 12, "Firir"),
    pv(("Los falmer asaltaron", .1), "falmer", "Falmer", dur=4.2, x=.80, y=.54, tam=480),
    rel(("Se despide de su amor", .1), "nota_rota", "Nota rota", "«Eydis, mi amor»", dur=3.4, x=.19, y=.50, tam=520),
    mg(K.hilo("¿Es la misma Eydis?", MAPA, (.02, .26, .56), [
        (P("eydis"), "Eydis", (.2395, .5247), F0, 0, None, (-210, -10)), (P("skuli"), "Su hijo", (.2395, .5247), F0, 1, ("«EN LA GUERRA»", 2), (190, 40)),
        (None, "Firir", (.2645, .3347), F0, 3, None, (250, 10))], [(0, 2, 3, None, "EL JUEGO NO LO CONFIRMA")]),
       ("hay una Eydis", -.2), ("Y no puedes entregarle", -.2),
       [("hay una Eydis", 0), ("Le dice a su hijo", 0), ("está en la guerra", 0), ("El juego nunca confirma", -.4), ("Saca tú la cuenta", .1)], "hilo Eydis", y=.50),
    caso(12, "Y no puedes entregarle", ("no hay nada", -.2), dur=6.0),
    rel(("devolverle a una señora", .2), "cucharon", "Su cucharón", "Esto sí se puede", dur=4.6, x=.87, y=.50, tam=430),

    # ================= 11 · FURA
    aviso("Número once. Fura Morrard", 11, "Fura Morrard"),
    pv(("Su madre, Angeline", .1), "angeline", "Angeline, su madre", dur=4.4, x=.19, y=.54, tam=440),
    mg(K.hilo("Lo que nadie le dijo a la madre", MAPA, (.12, .10, .80), [
        (P("angeline"), "Angeline", (.331, .2001), F0, 0, None, (-150, 110)), (P("aldis"), "Capitán Aldis", (.331, .2001), F0, 1, ("LO SABE", 2), (300, -40)),
        (None, "Fura", (.5446, .4927), F0, 3, None, (250, -70))], [(0, 2, 3, 4, "NO VOLVIÓ")]),
       ("Nadie le dice nada", -.1), ("Hay que sacárselo", -.2),
       [("Nadie le dice nada", 0), ("Pero el capitán Aldis", 0), ("lo sabe", 0), ("La patrulla de Fura", 0), ("salió, y no volvió", .8)], "hilo Fura", y=.50),
    caso(11, ("Hay que sacárselo", .4), "No hay cuerpo que buscar", dur=10.4),
    com("Orlando nos dice que", C_ORLANDO, dur=7.6, x=.30, y=.30),
    pv(("que quieras otra botella", -.6), "skooma", "Una para Orlando", dur=2.6, x=.80, y=.54, tam=440, marco="rasgado", estancia="flota"),
    pv(("El capitán Aldis entrena", .1), "aldis", "Valor: 0 clases", dur=5.2, x=.19, y=.54, tam=440),

    # ================= 10 · DERKEETO
    aviso("Número diez. Derkeeto", 10, "Derkeeto"),
    ficha("La llave está al lado", "La llave", "Sobre una urna, *al lado de la reja*", "No hay que buscar más", dur=5.0),
    pv(("Hasta te puedes casar", -.2), "derkeethus", "Seguidor · y casadero", dur=2.6, x=.19, y=.54, tam=440),
    rel(("Si consigue ganzúas", .1), "ganzua", "Ganzúa", "Se escapa solo", dur=4.4, x=.80, y=.50, tam=500),
    com("Para Jaguar es su mejor", C_JAGUAR, dur=8.2, x=.30, y=.30),
    pv(("el perro Vigilancia", .0), "vigilancia", "Vigilancia · cuida la granja", dur=4.0, x=.80, y=.56, tam=400),
    pv(("y Meeko se quedó", .4), "meeko", "Meeko · niñero", dur=4.4, x=.50, y=.74, tam=340),
    caso(10, "En el pueblo sabían", "Y nadie subió ni", dur=6.6),

    # ================= 9 · ISABELLE
    aviso("Número nueve. Isabelle", 9, "Isabelle Rolaine"),
    pv(("un borracho que se llama Ranmir", .3), "ranmir", "Ranmir", dur=4.0, x=.19, y=.54, tam=440, marco="rasgado", estancia="flota"),
    pv(("Vex es una mujer", .0), "vex", "«Un tal» Vex", dur=4.2, x=.80, y=.54, tam=440, marco="naipe", estancia="flota"),
    rel(("con una carta para él", -.2), "carta_isabelle", "Su última carta", "«Pronto estaré en casa»", dur=4.6, x=.80, y=.50, tam=540),
    com("Kiki no entendió", C_KIKI, dur=7.4, x=.30, y=.30),
    pv(("si una espada te pareció", .0), "espada_vinculada", "Espada vinculada · 0 % miel", dur=4.4, x=.80, y=.56, tam=430),
    caso(9, "Ranmir lleva toda la partida", ("un ladrón que no existe", -.2), dur=4.2),

    # ================= 8 · TORKILD
    aviso("Número ocho. Torkild", 8, "Torkild"),
    pv(("Wulf busca a su hermano", .0), "wulf", "Wulf", dur=4.4, x=.19, y=.54, tam=440, marco="pergamino", estancia="flota"),
    pv(("y se convierte en hombre oso", -.1), "hombre_oso", "Hombre oso", dur=3.4, x=.80, y=.54, tam=500, marco="aura", entrada="pop"),
    ficha("No hay forma de curarlo", "Torkild", "Cura: *ninguna*", "Puedes encontrarlo ya muerto", dur=4.4, rojo=True),
    com("Gabriel cuenta que nunca", C_GABRIEL, dur=7.6, x=.30, y=.30),
    caso(8, "Todas las familias tienen", "Este se encontró un oso", dur=6.6),

    # ================= 7 · SAVELA
    aviso("Número siete. Savela", 7, "Savela"),
    pv(("Selveni está atrapada", .1), "selveni", "Selveni", dur=4.4, x=.80, y=.54, tam=440),
    mg(K.hilo("Fue por su hija, y ya no estaba", MAPA, (.44, .52, 1.0), [
        (P("selveni"), "Selveni", (.5719, .8167), F0, 0, None, (-30, -190)), (None, "Savela", (.89, .78), F0, 1, ("NO ESTÁ", 3), (-110, -210))],
        [(0, 1, 1, 3, "ORFANATO DE RIFTEN")]),
       ("La acusaron de nigromancia", .2), ("Y la niña no está en ninguna", -.2),
       [("La acusaron de nigromancia", .3), ("y mandó a su hija", 0), ("Cuando volvió por ella", 0), ("la niña ya no estaba", 0)], "hilo Savela", y=.50),
    ficha("No hay misión, ni pista", "Savela", "Misión: *no hay* · Pista: *no hay* · Final: *no hay*", dur=4.2, rojo=True),
    com("Cosmic Angel lleva más", C_COSMIC, dur=7.6, x=.30, y=.30),
    caso(7, "Y cuando sales de la cueva", ("Selveni también desaparece", .8), dur=6.6),

    # ================= 6 · FJOLA
    aviso("Número seis. Fjola", 6, "Fjola"),
    pv(("Christer está desesperado", .1), "christer", "Christer, el marido", dur=4.4, x=.19, y=.54, tam=440, marco="pergamino", estancia="flota"),
    mis(("líder bandido", -.7), "Lo que ves en pantalla", "Líder bandido", dur=3.6, y=.80),
    pv(("Era ella. Nadie", .0), "fjola", "Era ella", dur=3.6, x=.19, y=.54, tam=470, marco="aura", entrada="pop"),
    rel(("Te da su anillo de bodas", .0), "anillo_fjola", "Anillo de bodas", "Usado una vez", dur=4.6, x=.80, y=.50, tam=430),
    com("Tecnowaifu dice que deje", C_TECNO, dur=8.0, x=.30, y=.30),
    caso(6, "Christer pidió que rescataran", ("ella ya se había rescatado", .2), dur=6.2),

    # ================= 5 · GRACIANO
    aviso("Número cinco. Graciano", 5, "Graciano Cerelio"),
    pv(("Es Crescio, y busca", .0), "crescio", "Crescio, el bisnieto", dur=3.4, x=.19, y=.54, tam=440),
    mg(K.anios("La mina de Roca del Cuervo", 191, 0, 1, tarda=4.6, sub="AÑOS SIN\nBUSCARLO"),
       ("Graciano encontró un túmulo", .4), ("Y si jugaste a Morrowind", -.2), [("y no volvió a subir", -.6), ("noventa y un años", .5)], "años Graciano", y=.50),
    pv(("Graciano sale vivo", -.4), "graciano_bloodmoon", "Bloodmoon · 2003 · vivo", dur=4.4, x=.80, y=.54, tam=460, marco="monitor", estancia="flota"),
    com("Gabi escribió un comentario", C_GABI, dur=8.2, x=.30, y=.30),
    caso(5, "Una empresa que tapa", ("dos siglos", -.4), dur=6.8),

    # ================= 4 · SVIDI
    aviso("Número cuatro. Svidi", 4, "Svidi"),
    pv(("A esta la busca un preso", .3), "sibbi", "Sibbi Espino Negro, preso", dur=8.0, x=.865, y=.50, tam=430, marco="aura", estancia="flota"),
    pv(("Por eso huyó, y canta", .0), "lynly", "Lynly Estrella Entonada", dur=4.8, x=.19, y=.54, tam=450),
    ficha("si la delatas, no le pasa", "Si la delatas", "Le pasa: *nada*", "Si mientes: tampoco", dur=5.0),
    caso(4, "Te paga lo mismo", ("cómo duermes tú", -.9), dur=6.0),

    # ================= CAMPAÑA
    mis(("Ya somos casi nueve mil", .1), "Crónicas de Tamriel", "Camino de diez mil", dur=3.4, y=.30),
    dict(tipo="mg", fn=K.caso(16, "Tú", None, "La lista de suscritos", "Nosotros", "CASO ABIERTO", 0, F0, R), en=("técnicamente, el desaparecido", -.1), dur=5.2,
         marcas=[("Suscríbete, y cerramos", -.1)], x=.19, y=.50, sale=.35, nombre="cartel tú", ver=1.6),

    # ================= 3 · GLOVER
    mis("Número tres. El padre", "Desaparecido · número 3", "El padre de Zafiro", dur=2.6, y=.21),
    pv(("Zafiro es del Gremio", .1), "zafiro", "Zafiro", dur=4.4, x=.80, y=.54, tam=440),
    pv(("Su padre es Glover", .0), "glover", "Glover Mallory", dur=4.2, x=.19, y=.54, tam=440),
    rel(("Lo confiesa en una carta", .0), "carta_glover", "La carta del sótano", "Nunca la mandó", dur=5.0, x=.87, y=.50, tam=430),
    rel(("Y te regala una piedra", .0), "gema_zafiro", "Un zafiro", "De parte de Zafiro", dur=4.6, x=.80, y=.50, tam=420),
    caso(3, "Glover arma guerreros", ("Para decir hola", .3), dur=5.6),

    # ================= 2 · VARONA
    aviso("Número dos. Varona Nelas", 2, "Varona Nelas"),
    pv(("Es la que cuida al mago", .2), "varona", "Varona Nelas", dur=3.6, x=.19, y=.54, tam=440, marco="pergamino", estancia="kenburns"),
    pv(("Le lleva el té", -.2), "neloth", "Neloth, su jefe", dur=4.6, x=.80, y=.54, tam=450),
    pv(("con tres monstruos encima", -.3), "engendro_ceniza", "Engendro de ceniza ×3", dur=3.6, x=.80, y=.54, tam=450),
    mg(K.gatillo("La señal eres tú", P("varona"), F0, ("PARTIDA 1 · NUNCA LE HABLAS", "SIGUE VIVA"), ("PARTIDA 2 · LA SALUDAS", "MUERTA")),
       ("y la señal eres tú", -.2), ("Se lo cuentas a Neloth", -.2),
       [("y la señal eres tú", 0), ("sigue viva", 0), ("Hablas con ella una sola", 0), ("sales de Tel Mithryn", 0), ("y está muerta", 0)], "pulsos Varona", y=.50),
    rel(("¿Quién le va a hacer el té", .0), "canis", "Raíz de canis", "Su verdadera pérdida", dur=3.8, x=.80, y=.50, tam=460),
    caso(2, ("Es la única persona", -.2), ("por buena educación", -.7), dur=4.4),

    # ================= 1 · HAMING
    mis("Y el número uno. El niño", "Desaparecido · número 1", "El niño de Helgen", dur=2.8, y=.21),
    pv(("junto a su padre", -.2), "torolf", "Torolf, su padre", dur=3.4, x=.80, y=.54, tam=440),
    pv(("Su padre, malherido", .1), "torolf", "Malherido", dur=3.2, x=.19, y=.54, tam=440, marco="aura", entrada="deslizar"),
    pv(("Luego cae Alduin", .0), "alduin", "Alduin", dur=3.0, x=.19, y=.54, tam=500, marco="aura", entrada="cae"),
    pv(("en la choza de su abuelo", .0), "froki", "Froki, su abuelo", dur=4.2, x=.80, y=.54, tam=440, marco="museo", estancia="flota"),
    ficha("Nadie te lo pide", "Buscar a Haming", "Misión: *ninguna*", "Tu diario no dice nada", dur=5.4, rojo=True),
    caso(1, "Habla con él. Te dice", "Tú ya mataste treinta", dur=9.6),

    # ================= CIERRE
    mg(K.tablero("¿A cuál vas a ir a buscar?", [(n, P(c[1]) if c[1] else None, c[2], c[0], c[3], c[5], c[6]) for n, c in CASOS.items()]),
       ("¿A cuál de los quince", -.2), ("Un jugador de Brasil", -.1), [("Déjalo abajo", -.6)], "tablero captura", y=.50),
    com("Un jugador de Brasil", C_LOBO, dur=8.4, x=.30, y=.30),
    dict(tipo="mg", fn=T.pegatina(P("com_" + C_LOBO + "_b"), "", 700, giro=-3.0), en=("Y dice que creía", .0), dur=4.6, x=.28, y=.30, sale=.3,
         nombre="pegatina com_" + C_LOBO + " (sigue)", ver=1.0),
    pv(("Radio Yermo, nuestro canal", -.1), "radio_yermo", "Radio Yermo · Fallout", dur=5.6, x=.76, y=.54, tam=430, marco="monitor"),
    mis("Suscríbete. Y si ves", "Crónicas de Tamriel", "Suscríbete", dur=2.8, y=.30),
    mis("Nos vemos en Tamriel", "Crónicas de Tamriel", "Nos vemos en Tamriel", dur=2.6, y=.80),
]

# ---- SFX del JUEGO (nucleo/datos/sfx_juego/skyrim)
PISTAS = [dict(sfx="mision_iniciada", en=e, vol=.18) for e in (
    "Número quince", "Número catorce", "Número trece", "Número doce", "Número once", "Número diez", "Número nueve", "Número ocho", "Número siete",
    "Número seis", "Número cinco", "Número cuatro", "Número tres", "Número dos", "Y el número uno")]
PISTAS += [dict(sfx="mision_completada", en="Nos vemos en Tamriel", vol=.20), dict(sfx="lugar_descubierto", en=("Y el juego espera", 0), vol=.0)][:1]
SFX = {}
# golpe del sello en cada cartel, en su misma ancla (sfx/sello.mp3, de nuestra biblioteca)
_SELLOS = [d["marcas"][0] for d in FX if str(d.get("nombre", "")).startswith("cartel")]
PISTAS += [dict(sfx="sello", en=m, vol=.30) for m in _SELLOS]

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
    _TL = [dict(id=_i, de=_v[0], a=_v[1], mp4=f"videos/tes_desaparecidos/atlas/render/{_i}.mp4") for _i, _v in _TL.items()]
_TL.sort(key=lambda x: x["de"])
# U13: VENTANAS de clip real dentro de una toma (atlas/tomas/_ventanas.json, Gavilán): ahí se ve el clip del beat y la toma se
# retoma con `desde`; fundido .3 en cada ventana.
_VENT = os.path.join(_AQUI, "atlas", "tomas", "_ventanas.json")
VENTANAS = _json.load(open(_VENT, encoding="utf-8")) if os.path.exists(_VENT) else {}
# Solo las tomas que el Gavilán avisó como APROBADAS (revisor aparte §R78); un mp4 en render/ sin aviso puede ser de prueba.
APROBADAS = {_x["id"] for _x in _TL}   # _lista.json solo lleva tomas con ✔ del revisor
# mis efectos que sobran cuando la toma Atlas de ese tramo está aprobada: {id de la toma: [ancla `en` del efecto]}
# (31-dic, mirado en previews/tomas_*.jpg con _hoja_tomas.py: la toma ya lo enseña o trae el mismo letrero)
_QUITA = {
    "at_gancho": ["Uno era el fantasma", "Otra era la jefa", "Y hay una mujer que se muere"],
    "at_p14": ["mientras busca la garra", "Empezó en la Cuarta Era"],
    "at_p13": ["Venían por una osa", "con unos sprigganes", "te regala su daga"],
    "at_p12": ["Los falmer asaltaron", "Se despide de su amor", "hay una Eydis"],
    "at_p11": ["Nadie le dice nada"],
    "at_p10": ["La llave está al lado", "Hasta te puedes casar", "Si consigue ganzúas"],
    "at_p6": ["Christer está desesperado", "líder bandido", "Era ella. Nadie", "Te da su anillo de bodas"],
    "at_intro": ["un niño ve pasar"],
}
_FUERA = {a for x in _TL if os.path.exists(os.path.join(_RAIZ, x["mp4"])) for a in _QUITA.get(x["id"], [])}   # solo si la toma ya está dibujada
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
# Sonido de las tomas 3D: atlas/salida/<id>_sfx.json del Gavilán, solo de las aprobadas (volúmenes medidos con _nivel_fx.py)
_VOL_BASE = .45   # medido con _nivel_fx.py (29-dic): los golpes llegaban al nivel de la voz; así quedan ≥ 7 dB debajo
_VOL = {"at_cadena": .28, "at_pared_baja": .27, "at_osa_ruge": .27, "at_osa_avisa": .33, "at_spriggan_cura": .35}   # 31-dic: _nivel_fx, a ≥ 7 dB de la voz
# (los wav de atlas/sfx/listo se pasan a sfx/at_<nombre>.mp3 con _sonidos.py)
for _x in _TL:
    _j = os.path.join(_RAIZ, os.path.splitext(_x["mp4"])[0] + "_sfx.json")
    if _x["id"] in APROBADAS and os.path.exists(_j):
        for _s in _json.load(open(_j, encoding="utf-8")):
            _t, _n = _x["de"] + _s["t"], "at_" + os.path.splitext(os.path.basename(_s["sonido"]))[0]
            if any(_a <= _t < _b for _a, _b, *_ in VENTANAS.get(_x["id"], [])):
                continue                     # ahí se ve el clip real, no la toma
            PISTAS.append(dict(sfx=_n, en=round(_t, 3), vol=round(_s["volumen"] * _VOL.get(_n, _VOL_BASE), 3)))

