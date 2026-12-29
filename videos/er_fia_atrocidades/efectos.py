# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «5 atrocidades de FIA que ABRAZASTE sin saberlo» (SECUENCIA YT, Runa Caída, 28-dic-2026).
Molde: videos/er_sellen_atrocidades/efectos.py (ayudantes, tomas del Atlas y VENTANAS idénticos).
- Rótulos = RESUMEN nuestro, nunca cita. Los dos momentos en que SUENA el juego (intro y p1c) llevan su traducción parafraseada.
- MG NUEVOS (R48, kit mg_er): precio_abrazo (p5_4-p5_6) · marca_partida (p2_2) · capas_sueno (p2b_0) · orden_corregido (p1_4) ·
  alma_compartida (p1b_1).
- Ninguna tarjeta de comentario antes del puesto 5.  Revisión: hoja de fx con FAB_FX_FINAL=1 (previews/fx_NN.jpg, MÍRALAS TODAS)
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


CON_CARA = {"fia", "rogier", "lionel", "d_cazador", "d_hermano", "ranni_c", "godwyn_c", "gideon", "parches", "rellana"}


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
    return dict(tipo="mg", fn=_con_pie(E.puesto(arriba, titulo)), en=en, dur=dur, y=.80, sale=.45, nombre="puesto " + titulo, ver=1.4)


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


def _con_pie(fn):
    """`puesto` (y=.80) con un pie oscuro hasta el borde inferior: tapa el subtítulo en inglés del juego que se asomaba debajo (28-dic)."""
    import numpy as np
    H, up = 432, 91                                              # centro en 864 → el lienzo acaba justo en 1080
    v = np.clip((np.arange(H) - 262) / 60.0, 0, 1) * 238
    h_ = np.clip(np.minimum(np.arange(1920), 1919 - np.arange(1920)) / 300.0, 0, 1) ** .7
    pie = (v[:, None] * h_[None, :]).astype(np.float32)

    def f(dt, dur, marcas):
        a = fn(dt, dur, marcas)
        o = np.zeros((H, 1920, 4), a.dtype)
        esc = 1.0 if a.dtype == np.uint8 else (1.0 if a.max() > 1.5 else 1 / 255.0)
        k = max(0.0, min(1.0, dt / .4, (dur - dt) / .5))
        o[up:up + a.shape[0]] = a
        o[..., 3] = np.maximum(o[..., 3], (pie * k * esc).astype(a.dtype))
        return o
    return f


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
    return mg(_con_pie(E.puesto(arriba, titulo)), de, a, [], nombre, y=.80)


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
C_HANK, C_ELLIOT, C_RAUL = "Ugxkz8McdWCxTHpximt4AaABAg", "UgzgtvzudfiUbsPxW094AaABAg", "Ugw9DCGNrk0qUxWZvbN4AaABAg"
C_AXIO, C_NELTHER, C_BRYAN = "Ugyva3BBIthPxyQ-M2x4AaABAg", "UgybuzsNrE5sEhe1GO54AaABAg", "Ugw2kOnbqipXo_xFUMF4AaABAg"
C_EDER = "UgzvOb8BN1tr8r0fG-J4AaABAg"

PISTAS = []

FX = [
    # ================================================================ GANCHO · el abrazo que suena
    ban_p(("Escúchala#1", .5), ("Que estás caliente", -.3), "En tu pantalla: «Percibo… tu calidez…»", "Estás… muy caliente", "escucha 1"),
    ban_p(("Es un recibo", -.1), ("Porque en ese abrazo", -.2), "Suena a cariño", "Es un recibo", "recibo"),
    ban_p(("un poco de tu fuerza vital", -.1), ("Y tú pulsaste que sí", -.2), "Lo que te pidió", "Tu fuerza vital · tu voluntad", "pidio"),
    ban_p(("Y tú pulsaste que sí", -.1), ("Hoy, cinco atrocidades", -.2), "Sí", "Como todos", "si"),
    puesto(("Hoy, cinco atrocidades", 0), "Cinco atrocidades", "De Fia, la Consorte de los Finados", dur=4.4),
    ban_p(("vas a saber para qué quería", -.1), ("Número cinco", -.4), "¿Para qué quería tu calor?", "Lo dijo ella misma", "para que"),

    # ================================================================ N.º 5 · EL ABRAZO QUE TE COBRÓ
    puesto(("Número cinco", -.1), "Número cinco", "El abrazo que te cobró", dur=3.8),
    ban_p(("Te pide permiso", -.1), ("Te pregunta si te parece", -.2), "", "Te pide permiso para abrazarte", "permiso"),
    ban_p(("es un acto sagrado", -.1), ("Te tiene un momento", -.2), "¿Algo vulgar?", "En su tierra es sagrado", "sagrado"),
    sin_toma("T2_pasillo", rel(("La Bendición del baldaquino", -.1), "bendicion", "Bendición del baldaquino", "El regalo", dur=5.0, x=.22, y=.46)),
    ficha(("Ábrela en el inventario", 0), "Bendición del baldaquino", "Favor de una consorte, dado en una alcoba que es un templo. Aguantas mejor los golpes y olvidas el dolor. *En la muerte hay paz: ya no se siente nada.*",
          tipo="En resumen", icono="bendicion", a=("Es una descripción preciosa", -.2)),
    ban_p(("Y le falta un renglón", -.1), ("El renglón que falta", -.2), "", "Le falta un renglón", "renglon"),
    # MG NUEVO precio_abrazo · p5_4 (MG_NUEVOS); después, el icono REAL en el clip (28-dic)
    ban_p(("un cuadrito rojo", -.1), ("Sin texto. Sin", -.2), "El único aviso", "Un cuadrito rojo", "cuadrito"),
    ban_p(("Hubo quien jugó horas", -.1), ("sin saber de dónde", -.2), "Horas y horas", "Con el cuadrito encendido", "horas"),
    ban_p(("no se acumula. Diez", -.1), ("por mucho que lo jure", -.2), "No se acumula", "Diez abrazos: el mismo 5 %", "acumula"),
    ban_p(("gastando la bendición", -.1), ("Pero para gastarla", -.2), "Se quita así", "Gastando la bendición", "gastando"),
    # ---- p5b
    ban_p(("todavía arde dentro de ti", -.1), ("Hank nos escribió", -.2), "Ella lo nota", "Todavía arde dentro de ti", "arde"),
    com(("Hank nos escribió", -.1), C_HANK, dur=7.0, x=.775, y=.40, tam=690),
    ban_p(("Te avisó, antes del primer", -.1), ("Lo que nadie le preguntó", -.2), "Fia no te engañó", "Te avisó antes del primer abrazo", "aviso"),
    ban_p(("Para qué lo quería", -.1), ("Y la respuesta estaba", -.2), "Lo que nadie preguntó", "¿Para qué lo quería?", "nadie"),
    puesto(("Hablar en secreto", -.1), "La opción que casi nadie toca", "Hablar en secreto", dur=4.6),
    sin_toma("T3_velas", ban_p(("En su tierra recibía el calor", -.1), ("Y luego se acostaba junto#1", -.2), "Su oficio", "Reunir el calor de los campeones", "oficio")),
    sin_toma("T3_velas", ban_p(("Y luego se acostaba junto#1", -.1), ("Esa vez no pudo terminar", -.2), "Y dárselo todo a un muerto", "Para que volviera a vivir", "muerto")),
    sin_toma("T3_velas", ban_p(("Un muerto. Y campeones", -.1), ("Número cuatro", -.4), "Le faltan dos cosas", "Un muerto · y campeones", "faltan")),   # la toma lo cuenta con las dos velas

    # ================================================================ N.º 4 · LOS QUE LA ABRAZARON ANTES
    puesto(("Número cuatro", -.1), "Número cuatro", "Los que la abrazaron antes que tú", dur=3.8),
    sin_toma("T4_salen", ban_p(("En el Fondo de Raíz Profunda", -.1), ("Los Campeones de Fia", -.2), "Trono del Príncipe de la Muerte", "Fondo de Raíz Profunda", "trono")),
    ban_p(("cobra cuarenta mil runas", -.1), ("Pero mira bien al segundo", -.2), "Los Campeones de Fia", "40.000 runas", "runas"),
    sin_toma("T4_salen", grande(("Es Rogier", -.1), "rogier", "Rogier, el hechicero", lado="der", dur=5.6, tam=560)),
    cam(("contra Margit", 0), "margit", "Margit", dur=2.6, x=.82, y=.40, tam=400, foco=(.42, .30, 1.15)),
    cam(("Rogier también pasó por ese cuarto", 0), "rogier", "Rogier", dur=2.6, x=.16, y=.36, tam=360, foco=(.5, .13, 2.6)),   # revisor 3: se le nombra y no se veía (T5b)
    ban_p(("Y te dice que lloraba", -.1), ("Él ya no podía salir", -.2), "Se lo contaba a ella", "Y lloraba", "lloraba"),   # T5b_hilo no lo rotula (28-dic)
    ban_p(("para él eres un campeón", -.1), ("Quédate con esa palabra", -.1), "Te lo agradece", "Eres un campeón", "campeon"),
    puesto(("Quédate con esa palabra", -.1), "Quédate con esta palabra", "Campeón", dur=3.2),
    com(("Elliot nos pidió", -.1), C_ELLIOT, dur=7.0),
    ban_p(("Y es falso", -.1), ("Lo que lo está matando", -.2), "¿Fia enfermó a Rogier?", "Es falso", "falso"),
    ban_p(("De esa muerte, ella es inocente", -.1), ("El de la armadura redonda", -.2), "De esa muerte", "Fia es inocente", "inocente"),
    # ---- p4b
    grande(("Lionel, el Corazón de León", -.2), "lionel", "Lionel, el Corazón de León", lado="izq", dur=5.4, tam=540),
    ban_p(("desde ese día él sería su padre", -.1), ("Y tú lo mataste por unas runas", -.2), "Lionel, al conocerla", "Dijo que sería su padre", "padre"),   # T6_padre no lo rotula (28-dic)
    ban_p(("Y tú lo mataste por unas runas", -.1), ("Quieres saber dónde está", -.2), "", "Y tú lo mataste por unas runas", "mataste"),
    sin_toma("T6_padre", ban_p(("en la Iglesia inferior", -.1), ("Y sobre esa misma cama", -.2), "Iglesia inferior de la capital", "Leyndell", "iglesia")),
    sin_toma("T6_padre", rel(("El Vestido de la Consorte", -.1), "tunica_fia", "Vestido de la Consorte de los Finados", "El uniforme de su oficio", dur=6.0, x=.78, y=.46)),
    ban_p(("El juego no explica qué pasó", -.1), ("Quedan tres campeones", -.2), "¿Qué pasó en esa sala?", "El juego no lo explica", "sala"),   # T6_padre no lo rotula (28-dic)
    ban_p(("Son copias de otros jugadores", -.1), ("FromSoftware nunca", -.2), "Según quienes lo han estudiado", "Son copias de otros jugadores", "copias"),
    ban_p(("FromSoftware nunca lo ha", -.1), ("Raúl nos dejó", -.2), "Sin confirmar por FromSoftware", "Tu copia puede estar defendiéndola", "sin confirmar"),
    com(("Raúl nos dejó", -.1), C_RAUL, dur=6.5),

    # ================================================================ N.º 3 · LA DAGA
    puesto(("Número tres", -.1), "Número tres", "La daga que entregaste tú", dur=3.8),
    sin_toma("T7_daga", rel(("Tiene una Daga desgastada", -.1), "daga", "Daga desgastada", "Devuélvesela a su dueño", dur=5.6, x=.22, y=.46)),
    ban_p(("No te dice cómo se llama", -.1), ("Oro y plata, entrelazados", -.2), "¿De quién es?", "No te lo dice", "de quien"),   # T7_daga no lo rotula (28-dic)
    sin_toma("T7_daga", grande(("D, el cazador de los muertos#1", -.1), "d_cazador", "D, cazador de los muertos", lado="der", dur=5.4, tam=560)),
    ban_p(("ya se encarga él de devolverla", -.1), ("Descansas. Vuelves", -.2), "Sabe muy bien de quién es", "Ya se encarga él", "encarga"),   # T7_daga no lo rotula (28-dic)
    cam(("más allá de la forja de Hewg", -.1), "hewg", "Hewg, el herrero", dur=2.6, x=.80, y=.40, tam=420, foco=(.40, .42, 1.1)),
    ban_p(("hay una puerta abierta", -.1), ("D está en el suelo", -.2), "Pasada la forja de Hewg", "Una puerta que siempre estuvo cerrada", "puerta"),
    ban_p(("Celebra que por fin", -.1), ("Una marca en la carne", -.2), "No buscaba dinero", "Recuperó lo que era de su noble", "recupero"),
    ban_p(("Ya tiene la primera mitad", -.1), ("Axioguajas nos preguntó", -.2), "", "Ya tiene la primera mitad", "ya tiene"),
    # ---- p3b
    com(("Axioguajas nos preguntó", -.1), C_AXIO, dur=7.5),
    ban_p(("el juego no lo cuenta", -.1), ("Lo que sí sabemos es que", -.2), "¿Cómo lo mató?", "Ningún texto lo dice", "como"),
    ban_p(("La regla te frena a ti", -.1), ("Lo que sí está claro", -.2), "La regla de la Mesa Redonda", "Te frena a ti", "regla"),
    ban_p(("El único hilo que une", -.1), ("Antes de irse, Fia", -.2), "Entre Fia y D hay un solo hilo", "Tú", "hilo"),
    ban_p(("Que dejen en paz la muerte", -.1), ("Y pregunta quién puede", -.2), "El mensaje de Fia", "Dejen en paz la muerte de Godwyn", "mensaje"),
    ban_p(("Y pregunta quién puede", -.1), ("Y tiene un hechizo propio", -.2), "¿Quién se lo puede reprochar?", "Los débiles también quieren un rey", "debiles"),
    ban_p(("solo afecta a los Sinluz", -.1), ("Y lo peor llega mucho", -.2), "La Niebla de Fia", "Solo afecta a los Sinluz", "niebla"),
    ban_p(("volver a ensuciarse las manos", -.1), ("Con esas manos", -.2), "Quizá tenga que ensuciarse las manos", "Otra vez", "manos"),
    ban_p(("Y la dejaste", -.1), ("Número dos", -.4), "", "Y la dejaste", "dejaste"),

    # ================================================================ N.º 2 · EL AMIGO DENTRO DEL SUEÑO
    puesto(("Número dos", -.1), "Número dos", "El amigo al que mataste dentro de un sueño", dur=3.8),
    grande(("Godwyn el Dorado, el semidiós", -.1), "godwyn_c", "Godwyn el Dorado", lado="izq", dur=5.4, tam=540),
    # MG NUEVO marca_partida · p2_2 (MG_NUEVOS)
    ban_p(("La otra mitad está en Liurnia", -.1), ("El cuerpo que Ranni desechó", -.2), "Torre sagrada de Liurnia", "En lo más alto", "torre"),
    ban_p(("Subes hasta allí, te agachas", -.1), ("Y se lo llevas a Fia", -.2), "Sello maldito de la Muerte", "Se lo quitaste a un cadáver", "sello"),
    ban_p(("Empieza a decir: mi campeón", -.1), ("Y se corrige", -.1), "Así te llama", "Mi campeón…", "mi campeon"),
    ban_p(("Y se corrige", -.1), ("Entonces se acuesta", -.2), "Se detiene · se corrige", "Nuestro campeón", "nuestro campeon"),
    ban_p(("si quieres entrar en el Sueño", -.1), ("Dentro del sueño hay", -.3), "¿Entrar?", "Sueño de los Finados", "sueno"),
    # MG NUEVO capas_sueno · p2b_0 (MG_NUEVOS)
    # ---- p2b
    ban_p(("En español dice que Fortissax", -.1), ("Pues esa línea", -.2), "Texto en español, en resumen", "Luchó POR la muerte de su compañero", "por la muerte"),
    puesto(("Pues esa línea está mal", -.1), "Esa línea", "Está mal traducida", dur=3.0),
    ban_p(("Dice que luchó contra la Muerte", -.1), ("Que no podía ganar", -.2), "En japonés y en inglés", "Luchó CONTRA la Muerte, dentro de su amigo", "contra la muerte"),
    ban_p(("Que no podía ganar", -.1), ("Ese dragón no era", -.2), "No podía ganar", "Y la Muerte también se lo comió", "no podia"),
    ban_p(("Seguramente con invocaciones", -.1), ("Y no era el único", -.2), "Y entraste a quitarlo de en medio", "Seguramente con invocaciones", "invocaciones"),
    ban_p(("que llora por su señorito", -.1), ("y no pasar por esta", -.1), "La anciana Lectora de Dedos", "Debió morir de verdad", "anciana"),
    rel(("el Epitafio dorado", -.1), "epitafio", "Epitafio dorado", "La oración de un muchacho", dur=6.0, x=.78, y=.46),
    ban_p(("Pedían que lo dejaran terminar", -.1), ("Nelther nos escribió", -.2), "Los que lo querían", "Pedían que lo dejaran terminar", "terminar"),
    com(("Nelther nos escribió", -.1), C_NELTHER, dur=6.5),

    # ================================================================ N.º 1 · LA CRIATURA
    puesto(("Número uno", -.1), "Número uno", "La criatura", dur=3.8),
    rel(("La Runa reparadora del Príncipe", -.1), "runa_reparadora", "Runa reparadora del Príncipe de la Muerte", "Una pieza para otro final", dur=6.0, x=.22, y=.46),
    puesto(("La llamó hijo", -.1), "Ella nunca la llamó pieza", "La llamó hijo", dur=3.4),
    ban_p(("Nacería como una runa", -.1), ("Y te pidió a ti que", -.2), "No nacería como un niño", "Nacería como una runa", "naceria"),
    ban_p(("Y te pidió a ti que", -.1), ("La Orden Dorada empezó", -.3), "Te pidió que la llevaras", "Y que fueras Señor", "senor"),
    # MG NUEVO orden_corregido · p1_4 (MG_NUEVOS)
    ban_p(("El juego no lo enseña. Cambia", -.1), ("Pero hay algo que sí", -.2), "¿Qué le pasa al mundo?", "El juego no lo enseña", "mundo"),
    # ---- p1b
    ban_p(("Coge la runa, descansa", -.1), ("D tenía un hermano", -.3), "", "Coge la runa · descansa · vuelve", "vuelve"),
    # MG NUEVO alma_compartida · p1b_1 (MG_NUEVOS)
    grande(("Estaba en un acueducto", -.1), "d_hermano", "El hermano gemelo de D", lado="izq", dur=5.0, tam=520),
    rel(("la armadura del muerto, se la diste", -.2), "armadura_gemela", "Conjunto siamés", "Se lo diste tú", dur=5.0, x=.78, y=.46),
    ban_p(("Que la madre ha muerto", -.1), ("Luego se calma", -.2), "La bruja no dará a luz a nadie más", "La madre ha muerto", "madre"),
    ban_p(("D murió por una daga", -.1), ("Fia murió por una armadura", -.2), "D", "Murió por una daga que llevaste tú", "d murio"),
    ban_p(("Fia murió por una armadura", -.1), ("Y cobraste las dos", -.2), "Fia", "Murió por una armadura que llevaste tú", "fia murio"),
    puesto(("Y cobraste las dos", -.1), "Y cobraste", "Las dos veces", dur=2.6),
    ban_p(("Si la atacas, no se defiende", -.1), ("Bryan es nuevo", -.2), "No se defiende", "¿Nunca vamos a parar de arrasar a los débiles?", "no se defiende"),
    com(("Bryan es nuevo", -.1), C_BRYAN, dur=8.0),
    ban_p(("La otra media está en el suelo", -.1), ("Antes de la última, la fila", -.2), "Media razón", "La otra media se llamaba D", "media razon"),

    # ================================================================ CIERRE · la fila (≤ 10 s) y la suscripción
    com(("Eder pide a Parches", -.1), C_EDER, dur=5.0, x=.30, y=.28, tam=700),
    aba([("parches", "Parches"), ("rellana", "Rellana"), ("gideon", "Gideon")], ("Quién sigue?", -.1), ("Y suscríbete", -.2),
        ["¿Parches, Rellana", "Rellana", "o Gideon"], "votacion", y=.56),
    ban_p(("Y suscríbete", -.1), ("Ahora sí. Para qué", -.3), "Suscríbete", "Aquí sí avisamos del porcentaje", "suscribete"),

    # ================================================================ p1c-p1d · TU CALOR
    puesto(("Ahora sí. Para qué", -.1), "Ahora sí", "Para qué quería tu calor", dur=3.4),
    ban_p(("Recibía el calor de los campeones", -.1), ("Y luego se acostaba junto a un muerto, y se lo daba todo para hacer", -.2), "Recibía el calor de los campeones", "Lo guardaba", "guardaba"),
    ban_p(("Te dijo que estabas muy caliente#1", -.1), ("Te ofreció otro abrazo", -.2), "Muy caliente", "Campeón", "caliente campeon"),
    ban_p(("Era el trabajo", -.1), ("Y cuando ya va a acostarse", -.2), "No era una costumbre", "Era el trabajo", "trabajo"),
    ban_p(("Escúchala#2", .6), ("Que heredará tu calor", -.2), "En tu pantalla: «Quien heredará tu calidez, también»", "Heredará también tu calor", "escucha 2"),
    ban_p(("El tuyo", -.1), ("Esa runa no era solo", -.2), "", "El tuyo", "el tuyo"),
    ban_p(("También llevaba algo de ti", -.1), ("Si te gustan los secretos", -.2), "Godwyn · Fia", "Y algo de ti", "algo de ti"),
    ban_p(("Si te gustan los secretos", -.1), ("La primera vez que te abrazó", -.3), "Crónicas de Tamriel", "Lo mismo, con Skyrim", "tamriel"),
    peg(("en Crónicas de Tamriel, nuestro", -.2), "cronicas_tamriel", "Crónicas de Tamriel", dur=6.0, x=.80, y=.40, tam=380),
    puesto(("Era el ingrediente", -.1), "No era un cumplido", "Era el ingrediente", dur=5.0),
]

# ---------------------------------------------------------------- MG NUEVOS (R48; mg_er, 28-dic-2026)
MG_NUEVOS = [
    mg(E.precio_abrazo(_G("bendicion"), _G("fia"), rotulos=("Te abraza", "Lo llevas encima", "Lo gastas"), remate="Te lo cobra callado"), ("El renglón que falta", -.3),
       ("El objeto no te lo dice", -.1), ["Mientras lleves esa bendición", "tu vida máxima baja"], "precio abrazo", opaco=True),
    mg(E.marca_partida(_G("godwyn_c"), _G("ranni_c"), titulo="El sello de la Muerte, en dos", centro="El sello entero", remate="A Fia le falta la mitad", fotos_en=(.5, 3.2)),
       ("Porque esa misma noche", -.2), ("La otra mitad está en Liurnia", -.3),
       ["Una mitad quedó en la carne", "La otra, en la de ella", ("La otra, en la de ella", 1.4), ("La otra, en la de ella", 2.8)], "marca partida", opaco=True),
    mg(E.capas_sueno([_G("fia"), _P("raigambre"), _P("torre_godwyn")], ["Fia duerme", "El sueño", "Fortissax"], titulo="El Sueño de los Finados", remate="El que fue amigo de Godwyn"),
       ("Dentro del sueño hay", -.3), ("Rayos rojos, alas podridas", -.1),
       [("Dentro del sueño hay", -.2), ("Dentro del sueño hay", .7), "Fortissax. El que fue", "El que fue amigo de Godwyn"], "capas sueno", opaco=True),
    mg(E.orden_corregido(_G("runa_reparadora"), titulo="Lo que hace esa runa", rotulos=("La Muerte, encerrada", "Su runa la devuelve", "La vida en la muerte")), ("La Orden Dorada empezó", -.3),
       ("Y qué le pasa al mundo", -.3), ["La Orden Dorada empezó", "Esa runa hace lo contrario", "La mete otra vez en el Círculo", "para todos"], "orden corregido", opaco=True),
    mg(E.alma_compartida(_G("d_cazador"), _G("d_hermano"), nombres=("D", "Su gemelo"), corte="", remate="Jamás se vieron"), ("D tenía un hermano gemelo", -.3),
       ("Estaba en un acueducto", -.3), ["D tenía un hermano gemelo", "Dos cuerpos, dos mentes"], "alma compartida", opaco=True),
]
FX += MG_NUEVOS

CORTES = []             # cortes de clip EXTRA (medios/extra_*.mp4), DEBAJO de todo lo demás

FX = [d for d in FX if d]
# ---------------------------------------------------------------- TOMAS 3D del Kit Atlas (atlas/final/<n>.mp4 = render + HUD)
_LUGARES = {"T1_recibo": "Mesa Redonda", "T1b_ascua": "mapa · Fondo de Raíz Profunda", "T2_pasillo": "Mesa Redonda", "T3_velas": "cuarto de Fia",
            "T4_salen": "Trono del Príncipe de la Muerte", "T5_velo": "Castillo de Velo Tormentoso", "T5b_hilo": "cuarto de Fia",
            "T6_padre": "Iglesia inferior de la capital", "T7_daga": "Mesa Redonda", "T8_porton": "Mesa Redonda, tras la forja"}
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
