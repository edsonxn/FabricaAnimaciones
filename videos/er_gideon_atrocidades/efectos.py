# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «5 atrocidades de GIDEON en las que fuiste su ESPÍA» (SECUENCIA YT, Runa Caída, 31-dic-2026).
Molde: videos/er_fia_atrocidades/efectos.py (ayudantes, tomas del Atlas y VENTANAS idénticos).
- Rótulos = RESUMEN nuestro, nunca cita. Donde SUENA el juego (intro y p1b_2) van con su traducción parafraseada.
- MG NUEVOS (R48, nucleo/mg_er_gideon.py): frasco_marioneta (p3b_2) · dia_que_lo_supo (p2_7-p2b_0) · interruptor_inutil (p2b_4) ·
  ojos_omnisciente (p1_2-p1_3) · tarifa_informes (p1b_0).
- Lo que cae dentro de una toma del Atlas va en `sin_toma`: solo sale si la toma no existe. Al llegar cada HUD, revisar qué NO rotula.
- Ninguna tarjeta de comentario antes del puesto 5.  Revisión sin GPU: _hoja_efectos.py → previews/ef_N.jpg
"""
import json
import os

import mg_er as E
import mg_er_gideon as G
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


CON_CARA = {"gideon", "nepheli", "hewg", "roderika", "seluvis", "ensha", "enia", "lectora", "kenneth", "malenia", "miquella", "mohg", "morgott",
            "rykard", "parches", "rellana", "sellen", "ranni", "rennala", "godrick", "lusat"}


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


def foto(en, slug, titulo, dur=5.0, x=.24, y=.55, tam=520, **kw):
    """Captura REAL del juego de pantallas/<slug>.jpg como tarjeta animada (cuando el Atlas tapa el clip)."""
    import peg_anim as PA
    return dict(tipo="mg", fn=PA.variado(_P(slug), titulo, tam, tema=TEMA, **kw), en=en, dur=dur, x=x, y=y, sale=.06,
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



# Comentarios (tarjetas en pegatinas/com_<id>.png). Cada uno UNA vez, cuando la voz lo lee (§R74).
C_ERWIN, C_REINIER, C_CARLOS = "UgydDuxh2jJbwmueMBd4AaABAg", "UgyjlJ2fQ1srGnq9AYp4AaABAg", "UgxB7ecNVEJ2MT4dT3h4AaABAg"
C_JORGE, C_OFM, C_VICTOR = "UgxfmMKhljlVUyVAebB4AaABAg", "UgxSce-DL3vkrzFpxLF4AaABAg", "Ugx7TJS6JJFXK1vpbyt4AaABAg"
C_HASPI = "UgyylfETJgIVveSthTt4AaABAg"

PISTAS = []


def hay_toma(pref):
    d = os.path.join(_AQUI, "atlas", "final")
    return os.path.isdir(d) and any(f.startswith(pref) and f.endswith(".mp4") for f in os.listdir(d))


def st(pref, fx):
    """Dentro de una toma del Atlas: solo sale si esa toma no existe todavía."""
    return None if hay_toma(pref) else fx


FX = [
    # ================================================================ GANCHO · se pone contento
    peg(("Acabas de contarle a Gideon", .1), "gideon", "Sir Gideon Ofnir", dur=4.4, x=.20, y=.52, tam=520, estancia="flota"),
    peg(("dónde está Miquella", -.1), "miquella", "Miquella", dur=4.0, x=.80, y=.50, tam=460, estancia="flota"),
    top(("Escucha qué contento", -.1), ("Llevaba toda la partida", -.3), "En tu pantalla, en resumen", "Te felicita encantado", "escucha 1"),
    st("T1", ban_p(("se lo encontraste tú", -.1), ("Te felicitó, te pagó", -.2), "Llevaba toda la partida buscándolo", "Se lo encontraste tú", "encontraste")),
    ban_p(("casi nadie lo oyó", -.3), ("Hoy, cinco atrocidades", -.2), "Lo que dijo después", "Casi nadie lo oyó", "nadie"),
    puesto(("Hoy, cinco atrocidades", 0), "Cinco atrocidades", "De Sir Gideon Ofnir, el Omnisciente", dur=4.6),
    ban_p(("En las cinco apareces tú", -.2), ("Y al final vamos a volver", -.2), "En las cinco", "Apareces tú", "apareces"),
    ban_p(("nos quedamos hasta que termine", -.1), ("Número cinco", -.4), "Esta vez", "Hasta que termine de hablar", "hasta"),

    # ================================================================ N.º 5 · EL REFUGIO QUE DEJÓ ARDER
    puesto(("Número cinco", -.1), "Número cinco", "El refugio que dejó arder", dur=3.8),
    st("T2", ban_p(("no puedes levantarle la mano", -.1), ("Es el único sitio", -.2), "La Mesa Redonda", "Prohibido pelear", "prohibido")),
    ban_p(("a la Forja de los Gigantes", -.1), ("Para eso habías subido", -.2), "Forja de los Gigantes", "El Árbol Áureo empieza a arder", "forja"),
    st("T2", ban_p(("se está quemando también", -.3), ("Hay fuego en los pasillos", -.2), "La Mesa Redonda", "También arde", "tambien")),
    # 31-dic fuera: la toma T2 ya enseña a Hewg en 3D ·  peg(("Hewg, el herrero, sigue", -.1), "hewg", "Hewg, el herrero", dur=3.8, x=.18, y=.50, tam=440, estancia="flota"),
    peg(("Roderika te pide", -.1), "roderika", "Roderika", dur=4.4, x=.82, y=.50, tam=440, estancia="flota"),
    st("T2", ban_p(("Si en esta casa hay alguien", -.1), ("Y te dice que no te preocupes", -.2), "El que lo sabe todo", "¿Tendrá un plan para sacarlos?", "plan")),
    ban_p(("ya cumplió con lo que tenía", -.2), ("Y que él se queda un rato", -.2), "Gideon, en resumen", "La Mesa Redonda ya cumplió", "cumplio"),
    ban_p(("todavía le faltan cosas", -.2), ("Se está quemando la casa", -.2), "Él se queda un rato más", "Le faltan cosas por aprender", "aprender"),
    # ---- p5b
    ban_p(("Ese fuego lo llevaste tú", -.1), ("Y el juego no dice que Gideon", -.2), "Lo justo", "Ese fuego lo llevaste tú", "justo 5"),
    ban_p(("Y el juego no dice que Gideon", -.1), ("Pero al otro lado", -.2), "¿Abandonó a alguien?", "El juego no lo dice", "abandono"),
    st("T3", ban_p(("De ellos, ni una palabra", -.1), ("Erwin nos escribió", -.3), "De Hewg y de Roderika", "Ni una palabra", "ni una")),
    com(("Erwin nos escribió", -.1), C_ERWIN, dur=8.0, x=.28, y=.34),
    foto(("Se nos quedó fuera una aldea", -.1), "aldea", "La aldea de los albináuricos", dur=6.4, x=.76, y=.50, tam=600, marco="museo", estancia="kenburns"),
    puesto(("Guárdate esa silla vacía", -.1), "Acuérdate de esto", "La silla vacía", dur=3.4),

    # ================================================================ N.º 4 · LA HIJA QUE ESCOGIÓ POR INGENUA
    puesto(("Número cuatro", -.1), "Número cuatro", "La hija que escogió por ingenua", dur=3.8),
    grande(("Nepheli Loux. La guerrera", -.1), "nepheli", "Nepheli Loux", lado="izq", dur=5.4, tam=560, estancia="flota"),
    cam(("contra Godrick en el Castillo", 0), "godrick", "Godrick", dur=3.4, x=.83, y=.40, tam=400, foco=(.62, .42, 1.3)),
    ban_p(("Pero no es su padre de sangre", -.1), ("Ella había perdido la gracia", -.2), "Su padre es Gideon", "Pero no de sangre", "sangre"),
    ban_p(("él la recogió, y la adoptó", -.1), ("Suena a la única", -.2), "Había perdido la gracia", "La recogió y la adoptó", "adopto"),
    puesto(("Porque era ingenua", -.1), "¿Por qué a ella?", "Porque era ingenua", dur=3.6),
    ban_p(("resulta muy útil", -.9), ("Además tenía con qué", -.2), "Quien se cree todo", "Resulta muy útil", "util"),
    ban_p(("nadie volvería a pisotear", -.1), ("Y ella se lo creyó", -.2), "Lo que le prometió", "Nadie pisoteará a los débiles", "promesa"),
    st("T4", ban_p(("Los muertos eran un encargo", -.1), ("Hay una anciana", -.2), "Aldea de los albináuricos", "Un encargo de su padre", "encargo")),
    st("T4", peg(("una Lectora de Dedos, que", -.1), "lectora", "Una Lectora de Dedos", dur=5.0, x=.80, y=.48, tam=480, estancia="flota")),
    st("T4", ban_p(("Habla de uno que todo lo oye", -.1), ("El juego no dice quién es", -.2), "Lo que cuenta la anciana, en resumen", "Mató, y no sacó nada de ello", "todo lo oye")),
    st("T4", ban_p(("El juego no dice quién es", -.1), ("Nepheli se enfrenta", -.2), "¿De quién habla?", "El juego no da el nombre", "sin nombre")),
    ban_p(("y ya no le servía", -.3), ("La encuentras en la planta baja", -.2), "Empezó a sospechar", "Ya no le servía", "no le servia"),
    # ---- p4b
    rel(("las cenizas del Rey de los halcones", -.1), "cenizas_halcon", "Rey de los halcones tormentosos", "Se lo llevas tú", dur=5.4, x=.78, y=.46),
    ban_p(("la verás gobernando en Velo", -.1), ("La muchacha que no servía", -.2), "Castillo de Velo Tormentoso", "Ahora manda ella", "gobierna"),
    peg(("junto al trono de Godrick", -.1), "kenneth", "Kenneth Haight, a su lado", dur=3.8, x=.82, y=.42, tam=380, estancia="flota"),
    ban_p(("se disculpa. Contigo", -.1), ("En el video del Sinluz, Reinier", -.2), "Se disculpa contigo", "Por el tiempo que te hizo perder", "disculpa"),
    com(("En el video del Sinluz, Reinier", -.1), C_REINIER, dur=7.0, x=.72, y=.34),
    ban_p(("el juego te permite matarla", -.1), ("Con su último aliento", -.2), "Una versión peor", "Puedes matarla tú", "matarla"),
    ban_p(("Le pide a su padre", -.1), ("La recogió por ingenua", -.2), "Sus últimas palabras, en resumen", "Padre, sé Señor del Círculo", "ultimas"),
    puesto(("La recogió por ingenua", -.1), "La recogió por ingenua", "Murió votando por él", dur=4.2),

    # ================================================================ N.º 3 · EL VENENO
    puesto(("Número tres", -.1), "Número tres", "El veneno que era para esa misma hija", dur=3.8),
    peg(("Seluvis, el hechicero que", -.1), "seluvis", "Seluvis", dur=4.6, x=.19, y=.52, tam=480, estancia="flota"),
    st("T5_antes", rel(("La Poción de Seluvis", -.1), "pocion_seluvis", "Poción de Seluvis", "Es para Nepheli", dur=5.4, x=.78, y=.46)),
    st("T5", ban_p(("Alguien quiere envenenar", -.1), ("Un padre tiene muchas", -.2), "Tú, a su padre", "Quieren envenenar a tu hija", "envenenar")),
    ban_p(("él no piensa meterse", -.1), ("Que en la Mesa Redonda no hay reglas", -.2), "Su respuesta, en resumen", "No piensa meterse", "no se mete"),
    ban_p(("no hay reglas para esas cosas", -.1), ("Y después, como quien pide", -.2), "En la Mesa Redonda", "No hay reglas para eso", "reglas"),
    st("T5", ban_p(("te pide el frasco", -.1), ("Y aquí mucha gente", -.2), "Y como quien pide la sal", "Te pide el frasco", "pide")),
    ban_p(("dijimos que dárselo a Gideon", -.1), ("Pues nos toca corregirnos", -.2), "Lo que dijimos en otro video", "Que era la opción decente", "decente"),
    puesto(("Para reírse de Seluvis", -.1), "¿Para qué lo quiere?", "Para reírse de Seluvis", dur=3.6),
    com(("Carlos nos corrigió el video", -.1), C_CARLOS, dur=7.0, x=.28, y=.34),
    cam(("Es un hechizo de su hija Ranni", 0), "ranni", "Ranni", dur=4.4, x=.80, y=.44, tam=440, foco=(.50, .50, 1.25)),
    # ---- p3b
    ban_p(("Si antes le habías preguntado", -.1), ("sale una frase", -.2), "Para que salga", "Pregúntale antes por Nepheli", "preguntale"),
    ban_p(("vale más entera", -.1), ("Vale más. Así se habla", -.2), "Se queja, en resumen", "Vale más entera que de marioneta", "entera"),
    puesto(("Vale más. Así se habla", -.1), "Como se habla de un caballo", "Vale más", dur=3.4),
    # MG NUEVO frasco_marioneta · p3b_2
    rel(("la de Dolores, una arquera", -.1), "marioneta_dolores", "Dolores", "Arquera · crítica y amiga de Gideon", dur=6.0, x=.22, y=.46),
    ban_p(("Hasta dónde supo Gideon", -.1), ("Lo justo: si le das", -.2), "¿Hasta dónde supo él?", "El juego no lo dice", "dolores"),
    ban_p(("Nepheli no se lo bebe", -.1), ("Se salva porque a su padre", -.2), "Lo justo", "Si le das el frasco, ella se salva", "justo 3"),
    ban_p(("Se salva porque a su padre", -.1), ("Jorge nunca ha jugado", -.2), "Se salva", "Porque el otro le caía peor", "peor"),
    com(("Jorge nunca ha jugado", -.1), C_JORGE, dur=8.0, x=.72, y=.34),
    # ---- p3c
    grande(("Ensha. El de la armadura", -.1), "ensha", "Ensha", lado="der", dur=5.2, tam=540, estancia="flota"),
    rel(("medio medallón secreto", -.1), "medallon_der", "Medio medallón secreto", "Te cuesta una emboscada", dur=4.6, x=.20, y=.46),
    ban_p(("Gideon te pide disculpas", -.1), ("Y para compensarte", -.2), "Ensha ha muerto", "Lo despacha en un momento", "despacha"),
    rel(("te dice dónde buscar la otra", -.1), "medallon_izq", "La otra mitad", "La compensación", dur=4.0, x=.80, y=.46),
    ban_p(("El juego no lo confirma", -.1), ("Pero cuando vuelves con", -.2), "Dice que Ensha se adelantó", "El juego no lo confirma", "cuenta"),
    ban_p(("tú has llegado más lejos", -.1), ("Ese fue el funeral", -.2), "Lo recuerda una última vez", "Tú has llegado más lejos que él", "mas lejos"),
    puesto(("Una comparación, y te la", -.1), "El funeral de su mano derecha", "Una comparación", dur=3.2),

    # ================================================================ N.º 2 · ESTABA TODO ROTO
    puesto(("Número dos", -.1), "Número dos", "Estaba todo roto, y te mandó a arreglarlo", dur=3.8),
    ban_p(("Reúne las Grandes Runas", -.1), ("Hablaba de ellos como", -.2), "Al principio te dijo", "Reúne runas · escucha a los Dedos", "principio"),
    st("T6", peg(("una anciana te fue traduciendo", -.1), "enia", "Enia, la que traduce", dur=4.6, x=.80, y=.48, tam=460, estancia="flota")),
    rel(("La Fortaleza divina de señor", -.1), "fortaleza_divina", "Fortaleza divina de señor", "Te la da Gideon", dur=5.2, x=.22, y=.46),
    cam(("cuando vences a Malenia", 0), "malenia", "Malenia", dur=4.0, x=.82, y=.42, tam=420, foco=(.60, .42, 1.15)),
    com(("Ofm la acaba de vencer", -.1), C_OFM, dur=7.0, x=.28, y=.34),
    ficha(("Léelo. Cuenta que", 0), "Fortaleza divina de señor", "Gideon tuvo una audiencia larguísima con los Dos Dedos. Y ahí lo entendió: *todo llevaba mucho tiempo roto.* Los Dedos, que ya solo temblaban. Y el Árbol Áureo.",
          tipo="Lo que cuenta, en resumen", icono="fortaleza_divina", a=("El hombre que te mandó", -.2)),
    ban_p(("El hombre que te mandó", -.1), ("El juego no dice qué día", -.3), "Te mandó a escucharlos", "Acabó sabiendo que estaban rotos", "sabiendo"),
    # MG NUEVO dia_que_lo_supo · p2_7 → p2b_0
    # ---- p2b
    ban_p(("con una pared de espinas", -.1), ("Ahí lo admite", -.2), "El Árbol te cerró el paso", "Ya no te quedaba otra", "espinas"),
    ban_p(("Los Dos Dedos están rotos", -.1), ("Y te anima a cometer", -.2), "Ahora sí lo admite", "Rotos, y desde hace mucho", "admite"),
    ban_p(("Quemar el Árbol", -.1), ("¿Te acuerdas de la silla", -.2), "Con su bendición", "Quemar el Árbol", "quemar"),
    foto(("En la capital cubierta de ceniza", -.1), "leyndell_ceniza", "Leyndell, capital de ceniza", dur=4.4, x=.24, y=.50, tam=560, marco="clasico", estancia="flota"),
    rel(("con el cetro en la mano", -.1), "cetro_gideon", "Cetro del Omnisciente", "Te estaba esperando", dur=4.4, x=.80, y=.46),
    ban_p(("te dice que nadie debe serlo", -.1), ("Que la reina Márika", -.2), "El que te enseñó el camino", "Nadie debe ser Señor", "nadie debe"),
    peg(("Que la reina Márika quiere", -.1), "marika", "La reina Márika", dur=4.4, x=.80, y=.44, tam=520, estancia="flota"),
    # MG NUEVO interruptor_inutil · p2b_4
    # ---- p2c
    rel(("Está escrito en la armadura", -.1), "armadura_gideon", "Armadura del Omnisciente", "Se la quitas al cadáver", dur=5.4, x=.22, y=.46),
    ban_p(("lo que vio lo hizo temblar", -.1), ("Solo da una pista", -.2), "Se asomó a la voluntad de Márika", "Y lo que vio lo hizo temblar", "temblar"),
    ban_p(("un final que no debería", -.1), ("El hombre que quería saberlo", -.2), "La única pista", "Un final que no debería ocurrir", "final"),
    puesto(("una vez, supo de más", -.1), "El que quería saberlo todo", "Supo de más", dur=3.0),
    com(("Víctor preguntó si este canal", -.1), C_VICTOR, dur=7.5, x=.72, y=.34),

    # ================================================================ CIERRE · la fila (≤ 10 s) y la suscripción
    aba([("parches", "Parches"), ("rellana", "Rellana"), ("midra", "La llama")], ("Ahí siguen Parches", -.1), ("Aquí el informe sí", -.2),
        ["Ahí siguen Parches", "Rellana, y la", "la llama frenética"], "votacion", y=.54),
    ban_p(("Y suscríbete", -.1), ("Número uno", -.4), "Suscríbete", "Pagamos con otro video", "suscribete"),

    # ================================================================ N.º 1 · MIQUELLA
    puesto(("Número uno", -.1), "Número uno", "Miquella, el que nadie encontraba", dur=4.0),
    ban_p(("vencer a Mohg, el Señor", -.1), ("Si te adelantaste", -.2), "Para que exista la charla", "Después de Mohg · antes de Maliketh", "ventana"),
    ban_p(("Si te adelantaste, la perdiste", -.1), ("A Gideon le faltaban cuatro", -.3), "Si te adelantaste", "La perdiste", "perdiste"),
    # MG NUEVO ojos_omnisciente · p1_2 → p1_3
    foto(("viste el capullo", -.1), "capullo", "El capullo de Miquella", dur=5.0, x=.24, y=.50, tam=560, estancia="kenburns"),
    ban_p(("Y fuiste a contárselo", -.1), ("Haspi hace justo", -.2), "Como un buen alumno", "Fuiste a contárselo", "alumno"),
    com(("Haspi hace justo", -.1), C_HASPI, dur=8.0, x=.28, y=.34),
    cam(("no se lo dice a Sellen", 0), "sellen", "Sellen", dur=3.6, x=.82, y=.40, tam=400, foco=(.50, .34, 1.8)),
    # ---- p1b · MG NUEVO tarifa_informes
    ban_p(("Pero si le hablas otra vez", -.1), ("Dice que, si Miquella", -.2), "Háblale otra vez", "Sigue pensando en voz alta", "otra vez"),
    ban_p(("todo irá bien", -.5), ("Y entonces dice esto", -.2), "Mientras siga dormido", "Todo irá bien", "ira bien"),
    top(("Escúchalo#1", .5), ("Que quizá sería más seguro", -.3), "En tu pantalla, en resumen", "Quizá sería más seguro destruirlo", "escucha 2"),
    # ---- p1c
    puesto(("más seguro destruirlo", -.2), "Quizá sería más seguro", "Destruirlo", dur=3.4),
    ban_p(("es lo único que sigue siendo", -.1), ("Seamos exactos", -.2), "¿Por qué?", "Lo único que no entiende", "misterio"),
    ban_p(("No lo hizo", -.1), ("Solo se lo planteó", -.2), "Seamos exactos", "No lo hizo", "no lo hizo"),
    ban_p(("Pero Gideon no sabía nada", -.1), ("No habló de lo que", -.2), "Si jugaste la expansión", "Gideon no sabía nada de eso", "expansion"),
    ban_p(("Habló de que no lo entendía", -.1), ("Y así encaja todo", -.2), "No habló de lo que hizo", "Habló de que no lo entendía", "no entendia"),
    ban_p(("Lo que ya no le sirve", -.1), ("Y lo que no entiende", -.1), "Lo que ya no le sirve", "Que arda", "arda"),
    ban_p(("Y lo que no entiende", -.1), ("Ese capullo llevaba", -.2), "Lo que no entiende", "Mejor que no exista", "no exista"),
    puesto(("Se la diste tú", -.2), "La dirección", "Se la diste tú", dur=2.2),
    ban_p(("Si te gustan los secretos", -.1), ("Te lo dejo aquí al final", -.2), "Crónicas de Tamriel", "Lo mismo, con Skyrim", "tamriel"),
    peg(("en Crónicas de Tamriel, nuestro", -.2), "cronicas_tamriel", "Crónicas de Tamriel", dur=6.0, x=.80, y=.40, tam=380),
    puesto(("te preguntaba siempre", -.3), "El que lo sabe todo no pregunta", "A ti te preguntaba siempre", dur=5.0),
]

# ---------------------------------------------------------------- MG NUEVOS (R48; nucleo/mg_er_gideon.py, 31-dic-2026)
MG_NUEVOS = [
    mg(G.frasco_marioneta(_G("pocion_seluvis"), _G("marioneta_nepheli"), ((_G("seluvis"), (.55, .4), 2.4), (_G("gideon"), (.45, .35), 1.5))),
       ("Y fíjate en esa palabra", -.2), ("En el sótano de Seluvis", -.4),
       ["El frasco no dice qué hace", "y Seluvis tampoco", "Pero Gideon reconoció", "O sea, que sabía muy bien"], "frasco marioneta"),
    mg(G.dia_que_lo_supo([(_P("mesa_redonda"), "La Mesa Redonda", (.5, .5), 1.0), (_G("godrick"), "Tu primera Gran Runa", (.62, .42), 1.5),
                          (_P("dos_dedos"), "Los Dos Dedos", (.5, .45), 1.1), (_G("morgott"), "Morgott", (.45, .33), 1.4)]),
       ("El juego no dice qué día", -.2), ("con una pared de espinas", -.3),
       ["El juego no dice qué día", "Pudo ser antes de conocerte", "o pudo ser después", ("Fue después de Morgott", .3), ("Fue después de Morgott", 1.0)], "dia que lo supo"),
    mg(G.interruptor_inutil([(_G("rykard"), "Rykard", (.5, .42), 1.0), (_G("malenia"), "Malenia", (.6, .4), 1.0), (_G("mohg"), "Mohg", (.5, .25), 1.5)]),
       ("Y empieza a lanzarte hechizos", -.2), ("Y por qué cambió de idea", -.5),
       ["El de Rykard", "El de Malenia", "El de Mohg", "de lo que tú le contabas", "Depende de a quién hayas matado", "se lo cuentes o no"], "interruptor inutil"),
    mg(G.ojos_omnisciente(_G("yelmo_gideon"), [(_G("radahn"), "Radahn", (.62, .22), 2.6), (_G("rykard"), "Rykard", (.5, .42), 1.0),
                                               (_G("morgott"), "Morgott", (.45, .33), 1.4), (_G("miquella"), "Miquella", (.5, .6), 1.2)]),
       ("A Gideon le faltaban cuatro", -.2), ("Bajaste al Palacio", -.3),
       ["De Radahn, de Rykard", "de Rykard y de Morgott", "de Morgott sabía", "era Miquella, el semidiós", ("y no daba con él", .9)], "ojos omnisciente"),
    mg(G.tarifa_informes([(_G("yelmo_ensha"), "Ensha, muerto por tu mano", _G("medallon_izq"), "Dónde está la otra mitad"),
                          (_G("malenia"), "Las raíces del Árbol Hierático", _G("fortaleza_divina"), "Fortaleza divina de señor"),
                          (_G("miquella"), "Dónde está Miquella", _G("ley_causalidad"), "Ley de causalidad")]),
       ("Gideon se pone contentísimo", -.2), ("Pero si le hablas otra vez", -.3),
       [("Gideon se pone contentísimo", .2), "Te felicita", "Te entrega la Ley de causalidad", "Coges el premio"], "tarifa informes"),
]
FX += MG_NUEVOS

CORTES = []             # cortes de clip EXTRA (medios/extra_*.mp4), DEBAJO de todo lo demás

FX = [d for d in FX if d]
# ---------------------------------------------------------------- TOMAS 3D del Kit Atlas (atlas/final/<n>.mp4 = render + HUD)
_LUGARES = {"T1": "capullo y despacho", "T2": "Mesa Redonda en llamas", "T3": "pasillo y silla", "T4": "aldea de los albináuricos", "T5": "despacho · el frasco",
            "T6": "los Dos Dedos"}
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

_NIV = json.load(open(os.path.join(_AQUI, "atlas", "sfx_niveles.json"), encoding="utf-8"))      # dB propios de cada archivo (_sfx_niveles.py, 1-ene)


def _vol_toma(ruta, v):     # ningún sonido de toma pasa de -23 dB (pasos, -26): la voz va a -12 y los efectos ≥ 7 dB debajo
    n = os.path.splitext(os.path.basename(ruta))[0]
    return round(min(v * .6, 10 ** (((-26 if "paso" in n else -23) - _NIV.get(n, -12)) / 20)), 3)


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
            PISTAS.append(dict(sfx=_nom, en=round(_t0 + _t, 3), vol=_vol_toma(_ruta, _v)))

if FALTAN:
    print("efectos.py: pantallas que aún no existen (cubiertas con su alternativa):", " ".join(sorted(set(FALTAN))))
