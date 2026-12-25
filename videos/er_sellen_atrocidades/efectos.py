# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «5 atrocidades de SELLEN, la maestra que ELEGISTE» (SECUENCIA YT, Runa Caída, 24-dic-2026).
Molde: videos/er_rennala_atrocidades/efectos.py (ayudantes, tomas del Atlas y VENTANAS idénticos).
- FICHAS = RESUMEN nuestro de la descripción (tipo «En resumen»), nunca rotulado como cita. Única frase literal: la de Sellen a
  Jerren (español de España, dp80fQFBVYk s 1032).
- MG NUEVOS (R48, kit mg_er): piedra_viva (p4_5) · cabeza_corte (p3b_2-p3b_3) · dos_senales (p2_1-p2_3) · semilla_magos
  (p1_2-p1_6) · nombre_amasijo (p1_7-p1_8).
- Ninguna tarjeta de comentario antes del puesto 5 (análisis 24-dic). Una por puesto.
  Revisión: hoja de fx con FAB_FX_FINAL=1 (previews/fx_NN.jpg, MÍRALAS TODAS)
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


def _ATLAS(prefijo):
    """¿ya existe el final de una toma del Atlas que empiece por `prefijo`? (entonces su mapa 2D de reserva se retira)"""
    d = os.path.join(_AQUI, "atlas", "final")
    return os.path.isdir(d) and any(f.startswith(prefijo) and f.endswith(".mp4") for f in os.listdir(d))


def _hay(slug):
    return os.path.exists(_P(slug))


def pto(xy, nombre, foto=None, tipo=None):
    return (xy[0], xy[1], nombre, tipo, foto) if foto else (xy[0], xy[1], nombre, tipo)


CON_CARA = {"rennala", "ranni", "sellen", "seluvis", "jerren", "thops", "azur", "lusat", "parches", "rellana", "fia"}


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


def _opaco(fn):
    """§R72 (16-dic, promesas 30 y 73): el panel de mg_er sale al 84 % (alfa 215); aquí se lleva a 100 % para que el clip de
    debajo no se transparente. Las letras ya eran opacas; el fundido de entrada y salida se conserva."""
    import numpy as np

    def g(dt, dur, marcas):
        im = fn(dt, dur, marcas)
        a = im[..., 3].astype(np.float32) * (255 / 215)
        im[..., 3] = np.minimum(a, 255).astype(np.uint8)
        return im
    return g


def sin_toma(toma, fx):
    """La toma del Atlas ya rotula eso (atlas/tomas/_hud.json): la pegatina solo sale si la toma no existe."""
    return None if os.path.exists(os.path.join(_AQUI, "atlas", "final", toma + ".mp4")) else fx


def mg(fn, de, a, marcas, nombre, y=.50, x=.5, opaco=False):
    return dict(tipo="mg", fn=_opaco(fn) if opaco else fn, de=de, a=a, marcas=marcas, x=x, y=y, sale=.4, nombre="MG " + nombre,
                ver=5.0)


def vid(slug, de, a, desde=0.0):
    """Corte de un clip EXTRA (medios/<slug>.mp4) a cuadro entero sobre el beat, para que la frase
    se vea justo cuando la voz la dice sin mover los beats (promesas 28, 47, 50, 69). Van DEBAJO de MG y pegatinas."""
    return dict(tipo="video", ruta=os.path.join(_AQUI, "medios", slug + ".mp4"), de=de, a=a, desde=desde, entra=.12, sale=.12,
                nombre="corte " + slug)


def foto(en, slug, titulo, dur=5.0, x=.24, y=.55, tam=520):
    """Captura REAL del juego de pantallas/<slug>.jpg como tarjeta animada (cuando el Atlas tapa el clip)."""
    import peg_anim as PA
    return dict(tipo="mg", fn=PA.variado(_P(slug), titulo, tam, tema=TEMA), en=en, dur=dur, x=x, y=y, sale=.06,
                nombre="foto " + slug, ver=1.0)


def ban_p(de, a, arriba, titulo, nombre):
    """Rótulo `puesto` abajo con inicio y fin anclados."""
    return mg(E.puesto(arriba, titulo), de, a, [], nombre, y=.80)


def top(de, a, arriba, titulo, nombre):
    """Rótulo `puesto` ARRIBA (y=.10): diálogos que solo existen en inglés, PARAFRASEADOS (nunca entre comillas)."""
    return mg(E.puesto(arriba, titulo), de, a, [], "arriba " + nombre, y=.10)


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



# Comentarios (guion.py, cabecera; tarjetas en pegatinas/com_<id>.png). Cada uno UNA vez, cuando la voz lo lee (§R74).
C_NSC, C_REY, C_RAFA = "UgxrnJru-yT_PZsV57R4AaABAg", "UgwL6iNBtiADRiKIIgR4AaABAg", "Ugw2iMqWUQXasjG4nch4AaABAg"
C_MAIN, C_SCOTT, C_XCASTER = "UgzKpAkNUO1Cn8JRhz54AaABAg", "UgzGiEGdGIulqJHFDe94AaABAg", "UgzQ5uoVAMBUxgmtU954AaABAg"
C_SAYOO, C_SUBA = "Ugy9gQa78S4pj-sZ3SJ4AaABAg", "UgzY4P2OS8frRoOHnR54AaABAg"

PISTAS = []

FX = [
    # ================================================================ GANCHO · la cabeza que llevas puesta
    ban_p(("Si terminaste la misión", -.1), ("El juego te lo dice en el nombre", -.2), "No es un casco", "Es una cabeza", "cabeza"),
    sin_toma("T1_cabeza", grande(("Cabeza de piedra refulgente de Lusat", -.2), "lusat_corona", "Cabeza de piedra refulgente de Lusat", lado="der", dur=5.0, tam=560)),
    ban_p(("Y alguien necesitaba su cuerpo", -.1), ("Hoy, cinco atrocidades", -.3), "Alguien necesitaba su cuerpo",
          "Y tú le dijiste dónde estaba", "cuerpo"),
    # ---- introb
    puesto(("Hoy, cinco atrocidades", 0), "Cinco atrocidades", "De la hechicera Sellen", dur=3.8),
    sin_toma("T2_paradas", grande(("La maestra amable del sótano", -.1), "sellen", "Sellen · tu primera maestra", lado="der", dur=5.0)),
    ban_p(("Ella misma te lo advirtió", -.1), ("En las cinco apareces tú", -.2), "Elige bien a tu maestro", "Te lo advirtió ella, el primer día", "advertencia"),
    ban_p(("En las cinco apareces tú", -.1), ("Número cinco", -.4), "En las cinco apareces tú", "En unas más que en otras", "apareces"),

    # ================================================================ N.º 5 · LO QUE NO TE CONTÓ
    puesto(("Número cinco", -.1), "Número cinco", "Lo que no te contó", dur=3.8),
    sin_toma("T3_sotano", ban_p(("Ruinas de una posta", -.1), ("Esa cara es una máscara", -.2), "Ruinas de una posta", "Necrolimbo", "posta")),
    sin_toma("T3_sotano", cam(("un Lunático calabezudo", -.2), "calabaza_loco", "Lunático calabezudo", dur=4.0, x=.84, y=.40)),
    sin_toma("T3_sotano", rel(("Esa cara es una máscara", -.1), "corona_bruja", "Una máscara de piedra", "Nunca ves lo que hay debajo", dur=5.0, x=.22, y=.46)),
    ban_p(("Te dice que la expulsaron", -.1), ("Casi todo el mundo pulsa que sí", -.2), "Expulsada de la Academia", "Bruja · apóstata", "expulsada"),
    ban_p(("Casi todo el mundo pulsa que sí", -.1), ("Más adelante, cuando encuentras", -.2), "Sí", "Querías el hechizo", "si"),
    ban_p(("por intentar restaurar la corriente", -.1), ("Quiere una magia sin tabúes", -.2), "La corriente primigenia", "Según ella, por eso la echaron", "corriente"),
    ban_p(("Quiere una magia sin tabúes", -.1), ("En japonés, esa misma línea", -.2), "Una magia sin tabúes", "Sin importar lo que haya que dar", "tabues"),
    ban_p(("En japonés, esa misma línea", -.1), ("Fíjate en lo que falta", -.2), "En japonés habla de sacrificios", "Y ninguno la hará retroceder", "sacrificios"),
    ban_p(("No menciona ni a una sola víctima", -.1), ("Quien sí las menciona", -.2), "Víctimas mencionadas: ninguna", "Te contó la mitad", "victimas"),
    sin_toma("T3b_thops", grande(("Quien sí las menciona es Thops", -.1), "thops", "Thops, el hechicero", lado="izq", dur=5.0, tam=540)),
    # ---- p5b
    sin_toma("T3c_catalejo", ban_p(("Para él era la hechicera más prometedora", -.1), ("Y entonces te cuenta de qué", -.2), "La más prometedora", "Así la recuerda Thops", "prometedora")),
    ban_p(("De hacerles algo impensable#1", -.1), ("Y te da el nombre", -.2), "La acusación", "Algo impensable, a otros hechiceros", "acusacion"),
    sin_toma("T3c_catalejo", puesto(("la Bruja Tallada#1", -.1), "Guarda este nombre", "La Bruja Tallada", dur=4.6)),
    ban_p(("La defiende", -.1), ("NSC cero cero seis", -.2), "Thops no se lo cree", "Y la defiende", "defiende"),
    com(("NSC cero cero seis", -.1), C_NSC, dur=7.0),
    ban_p(("te propone recorrer el camino juntos", -.1), ("Eres su cómplice", -.2), "¿Recorremos el camino juntos?", "Una opción de diálogo · nadie te obliga", "camino"),
    ban_p(("Eres su cómplice", -.1), ("Sellen no te mintió", -.2), "Ya no eres solo su aprendiz", "Eres su cómplice", "complice"),
    ban_p(("Sellen no te mintió", -.1), ("Número cuatro", -.4), "No te mintió", "Te contó la mitad", "mitad"),

    # ================================================================ N.º 4 · EL CUERPO DE OTRA PERSONA
    puesto(("Número cuatro", -.1), "Número cuatro", "El cuerpo de otra persona", dur=3.8),
    sin_toma("T4_cadenas", ban_p(("Es una proyección", -.1), ("Su cuerpo de verdad", -.2), "Es una proyección", "Tomabas clases con una imagen", "proyeccion")),
    sin_toma("T4_cadenas", ban_p(("debajo de las Ruinas de la Perdición", -.1), ("Y hay algo que casi nadie ha visto", -.2), "Ruinas de la Perdición de la Bruja", "Península del Llanto", "perdicion")),
    ban_p(("Tu maestra ya está ahí", -.1), ("Cuando muere Radahn", -.2), "Antes de que te lo pida", "Alguien la atormenta · el juego no dice quién", "atormentan"),
    cam(("Cuando muere Radahn", -.1), "radahn", "Radahn", dur=3.8, x=.84, y=.40, foco=(.5, .45, 1.0)),
    # MG NUEVO piedra_viva · p4_5 (MG_NUEVOS)
    ban_p(("Te pregunta si te da asco", -.1), ("El otro cuerpo está en Liurnia", -.2), "La descripción te habla", "Y te pregunta si te da asco", "asco"),
    # ---- p4b
    sin_toma("T5a_bodega", ban_p(("El otro cuerpo está en Liurnia", -.1), ("Es la bodega de Seluvis", -.2), "Tres Hermanas, Liurnia", "Un suelo falso · una bodega", "bodega")),
    sin_toma("T5a_bodega", peg(("una marioneta sentada", -.2), "sellen_marioneta", "La marioneta", dur=5.0, x=.80, y=.42, tam=480)),
    grande(("Es la bodega de Seluvis", -.1), "seluvis", "Seluvis", lado="izq", dur=4.8, tam=520),
    ban_p(("no quería volver a oír ese nombre", -.1), ("Ahora, la prueba", -.2), "No quería oír su nombre", "Eso te dijo a ti", "nombre"),
    sin_toma("T5b_nota", rel(("vende una nota por mil", -.1), "nota", "El secreto del preceptor", "Mil doscientas runas", dur=6.5, x=.22, y=.46)),
    sin_toma("T5b_nota", ban_p(("Cuenta quién visita ese lugar", -.1), ("La Bruja Tallada#2", -.3), "¿Quién visita la bodega?", "La nota lo cuenta", "quien visita")),
    sin_toma("T5b_nota", puesto(("La Bruja Tallada#2", -.1), "Visitaba la bodega a menudo", "La Bruja Tallada", dur=5.0)),
    com(("Rey Martillo nos contó", -.1), C_REY, dur=7.5),
    ban_p(("Y de quién era ese cuerpo", -.1), ("Solo sabemos lo que Sellen", -.2), "¿De quién era ese cuerpo?", "El juego no lo dice", "de quien"),
    ban_p(("Que es joven", -.1), ("Y te da las gracias", -.2), "Joven · con vigor · a la medida", "Eso celebra al abrir los ojos", "joven"),
    ban_p(("Una vez más. No era", -.1), ("Jerren, el cazador de brujas", -.2), "Una vez más", "No era la primera", "una vez mas"),
    grande(("Jerren, el cazador de brujas", -.1), "jerren", "Jerren, el cazador de brujas", lado="der", dur=5.0, tam=540),
    ban_p(("Te lo dice a ti", -.1), ("Número tres", -.4), "Te lo dijo a ti", "Con la piedra en tu bolsillo", "bolsillo"),

    # ================================================================ N.º 3 · LOS MAESTROS QUE SE VOLVIERON MATERIAL
    puesto(("Número tres", -.1), "Número tres", "Los maestros que se volvieron material", dur=3.8),
    sin_toma("T6_maestros", ban_p(("En la Aldea del ermitaño", -.1), ("Es Azur", -.2), "Aldea del ermitaño", "Monte Gelmir", "aldea")),
    grande(("Es Azur", -.1), "azur", "Azur · su primer maestro", lado="der", dur=5.0, tam=540),
    sin_toma("T6_maestros", grande(("El otro se llama Lusat", -.1), "lusat", "Maestro Lusat", lado="izq", dur=5.0, tam=540)),
    rel(("Y el objeto que rompe ese sello", -.1), "llave_sellia", "Rompesellos de Sellia", "Te lo da ella", dur=4.0, x=.78, y=.46),
    ban_p(("Te dice que necesita su cuerpo", -.1), ("Y cuando vuelves y le cuentas", -.2), "Necesita su cuerpo", "No a él", "necesita"),
    ban_p(("admitir los cuerpos de los dos", -.1), ("Hasta te paga", -.2), "Los cuerpos", "Así los llama", "cuerpos"),
    rel(("Unas Esquirlas de luz estelar", -.1), "esquirlas", "Esquirlas de luz estelar", "El pago", dur=5.5, x=.22, y=.46),
    # ---- p3b
    aba([("azur_tunica", "Su ropa"), ("azur_corona", "Su cabeza")], ("Queda su ropa, tirada", -.1), ("Vuelve a la cueva de Sellia", -.2),
        ["Queda su ropa", "queda su cabeza"], "azur", x=.76, y=.48, tam=330),
    aba([("lusat_tunica", "Su ropa"), ("lusat_corona", "Su cabeza")], ("La ropa de Lusat", -.1), ("No es una manera de hablar", -.2),
        ["La ropa de Lusat", "la cabeza de Lusat"], "lusat", x=.24, y=.48, tam=330),
    # MG NUEVO cabeza_corte · p3b_2-p3b_3 (MG_NUEVOS)
    com(("Rafa nos escribió", -.1), C_RAFA, dur=7.0),
    ban_p(("El juego no enseña quién separó", -.1), ("Lo que sí sabemos", -.2), "¿Quién separó las cabezas?", "El juego no lo enseña", "quien separo"),
    ban_p(("una sola persona dijo en voz alta", -.1), ("Y aquí entras tú", -.2), "Solo ella pidió los cuerpos", "Y los cuerpos son lo que falta", "solo ella"),
    ban_p(("Rompiste el sello con el objeto", -.1), ("Porque sube el daño", -.2), "Rompiste el sello · diste la dirección", "Y te pusiste lo que sobró", "aqui tu"),
    ban_p(("Porque sube el daño", -.1), ("Número dos", -.4), "", "Porque sube el daño", "sube"),

    # ================================================================ N.º 2 · EL ÚNICO QUE VENÍA A PARARLA
    puesto(("Número dos", -.1), "Número dos", "El único que venía a pararla", dur=3.8),
    # MG NUEVO dos_senales · p2_1 (MG_NUEVOS)
    grande(("Del otro lado está Jerren", -.1), "jerren", "Jerren", lado="der", dur=4.6, tam=500),
    ban_p(("Le había jurado a la familia real", -.1), ("La mayoría toca la dorada", -.2), "Juró acabar con ella", "Magos muertos por su mano: incontables", "juro"),
    ban_p(("La mayoría toca la dorada", -.1), ("Entras en la pelea", -.2), "Es tu maestra", "Y él, un viejo que apenas conoces", "mayoria"),
    ban_p(("Le avisa que su trabajo ha terminado", -.1), ("Únete a la escuela para reflexionar sobre tu error#1", -.3), "Su trabajo ha terminado", "Gracias por romperle los grilletes", "trabajo"),
    puesto(("Únete a la escuela para reflexionar sobre tu error#1", 0), "Sellen a Jerren", "«Únete a la escuela para reflexionar sobre tu error.»", dur=5.0),
    ban_p(("Le dice que pase a formar parte", -.1), ("The Main Man", -.3), "En japonés: que forme parte de la clase", "No que entre: que forme parte", "forme parte"),
    # ---- p2b
    com(("The Main Man nos escribió", -.1), C_MAIN, dur=7.0),
    ban_p(("se llama español de América", -.1), ("Cuando Jerren cae", -.2), "Español de América", "Quinientos años diciendo la zeta como ese", "seseo"),
    ban_p(("expulsar a la familia real cariana", -.1), ("Y la reina?", -.2), "El plan desde el principio", "Echar a los Caria · devolver la corriente", "plan"),
    grande(("Rennala, la que perdió", -.1), "rennala", "Rennala", lado="izq", dur=4.6, tam=560),
    ban_p(("Una enferma, echada", -.1), ("Scott nos escribió", -.2), "", "La puerta la abriste tú", "puerta"),
    com(("Scott nos escribió", -.1), C_SCOTT, dur=7.5),
    ban_p(("Ya te ve como Señor del Círculo", -.1), ("Y si no llegas a gobernar", -.2), "Señor del Círculo", "Te promete la Academia entera", "senor"),
    ban_p(("hasta sus alumnos más torpes", -.1), ("Dicho por una maestra", -.2), "Siempre habrá sitio a su lado", "Hasta para los más torpes", "sitio"),
    ban_p(("Dicho por la Bruja Tallada", -.1), ("Número uno#2", -.4), "¿Qué clase de sitio?", "Pregunta la Bruja Tallada", "que sitio"),

    # ================================================================ N.º 1 · LA ESCUELA
    puesto(("Número uno#2", -.1), "Número uno", "La escuela", dur=3.8),
    ban_p(("Casi todo el mundo la archiva igual", -.1), ("En la Academia, en una sala", -.2), "¿Un monstruo raro?", "¿Una escultura que se mueve?", "monstruo"),
    rel(("El Talismán de amalgama de magos", -.1), "talisman_escuela", "Talismán de amalgama de magos", "Aumenta la potencia de los hechizos", dur=6.0, x=.22, y=.46),
    # MG NUEVO semilla_magos · p1_3-p1_6 · nombre_amasijo · p1_7-p1_8 (MG_NUEVOS)
    # ---- p1b
    ban_p(("Vuelve a la Península del Llanto", -.1), ("Una bola de cabezas. Y aquí", -.3), "Encima de su celda", "Ruinas de la Perdición de la Bruja", "encima"),
    ban_p(("Ningún texto dice que Sellen", -.1), ("Pero la acusaron de hacerles", -.2), "Lo que NO está escrito", "Que ella hiciera todas · ni la primera", "justos"),
    ban_p(("Y su sueño era la única escuela", -.1), ("Xcaster nos escribió", -.2), "", "La única escuela que lo llama ciencia", "ciencia"),
    com(("Xcaster nos escribió", -.1), C_XCASTER, dur=7.0, x=.75, y=.24),

    # ================================================================ CIERRE · la fila (≤ 10 s) y la suscripción
    com(("Sayoo pidió este video", -.1), C_SAYOO, dur=4.4, x=.30, y=.28, tam=700),
    aba([("parches", "Parches"), ("rellana", "Rellana"), ("fia", "Fia")], ("Quién sigue?", -.1), ("Y Subatómico empezó", -.2),
        ["Parches", "Rellana", "o Fia"], "votacion", y=.56),
    com(("Y Subatómico empezó", -.1), C_SUBA, dur=5.0, x=.30, y=.30),
    ban_p(("Haz lo mismo y suscríbete", -.1), ("Ahora sí. Jerren", -.4), "Suscríbete", "Aquí nadie te saca nada del pecho", "suscribete"),

    # ================================================================ p1c-p1e · LA ÚLTIMA BOLA
    ban_p(("tiene todo lo que pidió", -.1), ("Sal de la biblioteca", -.2), "Tiene todo lo que pidió", "Y los dos cuerpos, si se los diste", "todo"),
    ban_p(("Sal de la biblioteca", -.1), ("Rennala está otra vez", -.2), "", "Sal · descansa · vuelve a entrar", "sal"),
    grande(("Es Sellen. Te llama", -.1), "sellen_bola", "Sellen", lado="izq", dur=6.0, tam=560),
    ban_p(("El juego no dice quién se lo hizo", -.1), ("Solo hay una condición", -.2), "¿Quién se lo hizo?", "El juego no lo dice", "quien hizo"),
    ban_p(("Si nunca le cuentas dónde está", -.1), ("La última pieza la pusiste tú", -.2), "Sin Lusat, esto no pasa", "Se queda entera, esperando", "condicion"),
    ban_p(("La última pieza la pusiste tú", -.1), ("Y todavía le puedes comprar", -.2), "", "La última pieza la pusiste tú", "pieza"),
    ban_p(("Y todavía le puedes comprar", -.1), ("Si te gustan los secretos", -.2), "La tienda sigue abierta", "Dentro de la bola, te sigue enseñando", "tienda"),
    ban_p(("Si te gustan los secretos", -.1), ("Quiso una magia sin tabúes", -.3), "Crónicas de Tamriel", "Lo mismo, con Skyrim", "tamriel"),
    peg(("en Crónicas de Tamriel, nuestro", -.2), "cronicas_tamriel", "Crónicas de Tamriel", dur=6.0, x=.80, y=.40, tam=380),
    ban_p(("Quiso una magia sin tabúes", -.1), ("Y acabó en la única clase", -.2), "Costara lo que costara", "Y costó", "costara"),
    puesto(("Únete a la escuela, para reflexionar sobre tu error#2", 0), "Únete a la escuela", "Para reflexionar sobre tu error", dur=5.0),
]

# ---------------------------------------------------------------- MG NUEVOS (R48; mg_er, 24-dic-2026)
MG_NUEVOS = [
    mg(E.piedra_viva(_G("piedra_primigenia"), _G("corona_bruja"), destino="Otro cuerpo compatible"), ("La Piedra refulgente atávica", -.3),
       ("Y al final de la descripción", -.3), ["Parece que está viva", "tiene vasos sanguíneos", "el alma de una hechicera",
       "Si la pones en otro cuerpo", "vuelve a la vida"], "piedra viva", opaco=True),
    mg(E.cabeza_corte(_G("lusat_corona")), ("No es una manera de hablar", -.3), ("Rafa nos escribió", -.3),
       ["del cerebro", "y del cráneo", "Y ahora que se lo quitaron", "prácticamente muerto", "O sea, que todavía no"], "cabeza corte", opaco=True),
    mg(E.dos_senales(fotos=(_G("jerren"), _G("sellen")), izq=("Contra ella", "con Jerren"), der=("Junto a Sellen", "tu maestra"), voto="¿Cuál tocaste?"),
       ("Delante de la Gran Biblioteca aparecen", -.3), ("Del otro lado está Jerren", -.3),
       ["Una roja, para pelear", "Una dorada, para pelear", ("El juego te lo pregunta", 60), "El juego te lo pregunta"], "dos senales", opaco=True),
    mg(E.semilla_magos([_G("mascara_olivinus"), _G("mascara_lazuli")], _G("talisman_escuela")), ("Son magos. Hechiceros", -.3),
       ("Ahora, el nombre", -.3), ["Son magos. Hechiceros", "Una semilla de estrella", "Y en inglés, ese talismán", "Graven School"], "semilla magos", opaco=True),
    mg(E.nombre_amasijo(_G("corona_bruja"), _G("masa_eruditos")), ("Ahora, el nombre", -.3), ("Vuelve a la Península del Llanto", -.3),
       ["En España se tradujo", "En Latinoamérica, como", "Pero en japonés no esculpe", "La bruja del amasijo", "Era la acusación"], "nombre amasijo", opaco=True),
]
FX += MG_NUEVOS
# «Mira las caras de cerca» = el juego, no la animacion: ventana de clip real sobre semilla_magos (24-dic)
FX.append(dict(tipo="video", ruta=os.path.join(_AQUI, "medios", "scene-111.mp4"), de=("Mira las caras de cerca", -.1), a=("Y en inglés, ese talismán", -2.8), desde=4.25, entra=.3, sale=.3, nombre="corte mascaras de cerca"))

CORTES = []             # cortes de clip EXTRA (medios/extra_*.mp4), DEBAJO de todo lo demás

FX = [d for d in FX if d]
# ---------------------------------------------------------------- TOMAS 3D del Kit Atlas (atlas/final/<n>.mp4 = render + HUD)
_LUGARES = {"T1_cabeza": "Lusat / Escondrijo de Sellia", "T2_paradas": "Sellen / las cinco paradas", "T3_sotano": "Ruinas de una posta / Necrolimbo", "T3b_thops": "Thops / Liurnia / Academia de Raya Lucaria", "T3c_catalejo": "Thops / Sellen / hechiceros de la Academia", "T4_cadenas": "Ruinas de la Perdición de la Bruja / Península del Llanto", "T5a_bodega": "bodega de Seluvis / Tres Hermanas", "T5b_nota": "Seluvis / Liurnia / Bruja Tallada", "T6_maestros": "Azur / Lusat / Monte Gelmir / Caelid"}   # chequeo «lo nombrado se ve»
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


# U13 (3-dic, lote 2): VENTANAS de clip real dentro de una toma (atlas/tomas/_ventanas.json, lo escribe atlas/tomas.py).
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
FX = TOMAS + CORTES + FX   # las tomas van debajo de las pegatinas/MG que caigan encima

# SFX de las tomas Atlas (atlas/render/<toma>_sfx.json = [[s LOCAL de la toma, ruta, vol]]; Gavilán; trato de wow_16dic)
for _nm, (_t0, _t1) in _ORD:
    _js = os.path.join(_AQUI, "atlas", "render", _nm + "_sfx.json")
    if not os.path.exists(_js):
        continue
    for _t, _ruta, _v in json.load(open(_js, encoding="utf-8")):
        _nom = f"{_nm}_{os.path.splitext(os.path.basename(_ruta))[0]}"
        _mp3 = os.path.join(_AQUI, "sfx", _nom + ".mp3")
        if not os.path.exists(_mp3) and os.path.exists(_ruta):
            import subprocess as _sp
            _sp.run(["ffmpeg", "-v", "error", "-y", "-i", _ruta, "-ar", "44100", _mp3])
        if os.path.exists(_mp3):
            PISTAS.append(dict(sfx=_nom, en=round(_t0 + _t, 3), vol=round(_v * .6, 2)))

if FALTAN:
    print("efectos.py: pantallas que aún no existen (cubiertas con su alternativa):", " ".join(sorted(set(FALTAN))))
