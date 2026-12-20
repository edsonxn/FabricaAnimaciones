# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «5 atrocidades de RENNALA que ignoraste al renacer» (SECUENCIA YT, Runa Caída, 19-dic-2026).
Molde: videos/er_zampaheces_atrocidades/efectos.py (ayudantes, tomas del Atlas y VENTANAS idénticos).
Reglas: docs/estilo_secuencia_yt.md § REGLA DE ORO y § Runa Caída · docs/estilo_atlas3d.md (Atlas 20-30 %, cargado al inicio).
- FICHAS = citas es-ES VERIFICADAS (EliteGuías, dossier.md). Diálogos de Rennala, Iji y el audio cortado de Blaidd: ES no
  verificado → `top` ARRIBA en paráfrasis, sin comillas.
- MG NUEVOS (R48, kit mg_er): luna_hechizo (p5_5) · precio_renacer (p3b_2) · memoria_olvido (p1_10-p1_11) · huevo_interior
  (p1b_1-p1b_3, RECREACIÓN propia del modelo de los archivos; nunca el render del dataminero, §R71).
- Comentarios: 6 en la voz, 6 tarjetas com_ (una por puesto, a media explicación; Bloodseeker en el cierre).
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


CON_CARA = {"rennala", "ranni", "ranni_retrato", "sellen", "seluvis", "blaidd", "iji_cara", "loretta", "miriel", "parches",
            "rellana", "radagon_cara", "bayle", "zampaheces"}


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


# Lugares: sin mapas 2D de reserva; los lugares los lleva el Atlas (sesión «runa-atlas», Gavilán).

# Comentarios (guion.py, cabecera; tarjetas en pegatinas/com_<id>.png). Cada uno UNA vez, cuando la voz lo lee (§R74).
C_NEKY, C_OSCAR, C_CILANTRO = "UgxScZnBLoqc1YYC5h94AaABAg", "UgzlWAV6z__7knyP5hh4AaABAg", "Ugwy34w4G_XtzLPHwR94AaABAg"
C_ALEXANDER, C_CASS, C_BLOOD = "Ugx4kvNpPefiVLgTagR4AaABAg", "Ugxvw2JaVWv8QQIOvwt4AaABAg", "Ugy5PYD-G5gRCXADtgl4AaABAg"

PISTAS = []

# Citas es-ES VERIFICADAS (EliteGuías = localización de España; dossier.md). Diálogos de Rennala, Iji y el audio cortado de
# Blaidd: ES NO VERIFICADO → la voz traduce y el rótulo `top` los PARAFRASEA sin comillas.
T_LUNA = ("La reina Rennala descubrió esta cautivadora luna cuando era joven y, más tarde, *acabó hechizando toda la "
          "Academia*.")
T_RELIQUIA = ("La joven astróloga observaba el cielo nocturno mientras caminaba. […] Fue entonces cuando se encontró con la luna "
              "llena y, con el tiempo, *la astróloga se convirtió en reina*.")
T_LUNAS = "En su infancia, ella y su hermana mayor Rennala conocieron estas lunas *acurrucadas la una junto a la otra*."
T_CASCO = ("Casco de los *caballeros hechizados* que en su día sirvieron a la familia real cariana. Los caballeros hechizados, "
           "ungidos por la Reina de la Luna, fueron héroes dignos de los más altos honores, pero *cayeron en desgracia con el "
           "declive de la familia real*.")
T_REPRESALIA = ("Esta era la manera en la que, *en secreto*, la familia real cariana se preparaba contra la *deslealtad en la "
                "Academia*. La luna y las estrellas tomarían un día caminos diferentes.")
T_TROL = ("Arma de los trols al servicio de la familia real cariana. *Los trols fueron llamados al servicio cuando la reina invocó "
          "el juramento que hicieron.* Son tratados como auténticos caballeros de Caria y luchan como iguales junto a sus "
          "camaradas humanos.")
T_LAGRIMA = ("*Entrañas* de una criatura mimética conocida como lágrima plateada. *Es a la vez sustancia y organismo vivo.* "
             "Material requerido por el huevo ámbar acunado por Rennala, Reina de la Luna Llena, para usar el poder del "
             "renacimiento.")
T_VAINA = ("La vaina endurecida que deja al mudar una forma de vida informe conocida como lágrima plateada. […] *La lágrima "
           "plateada se burla de la vida al renacer una y otra vez mediante la imitación.* Puede que, algún día, renazca como "
           "señor.")
T_CUADRO = ("Se dice que este pintor captó los paisajes que los acogidos por el abrazo de la muerte ven en sus últimos momentos. "
            "Tanto el alma del pintor como *los vestigios de los últimos momentos del muerto* se pueden descubrir visitando el "
            "lugar representado en él, incluso a día de hoy.")
T_TUNICA = ("Túnica que llevan los jóvenes eruditos, *los infantes que renacieron gracias al huevo ámbar* de la Reina Rennala, "
            "quien presidía la Academia de Raya Lucaria. Sin embargo, su renacer no está carente de imperfecciones y, por tanto, "
            "repiten el proceso hasta llegar a tener *una dependencia total y absoluta de él*. Para ellos, renacer es como "
            "dormir; y, *con cada despertar, la memoria cae en el olvido*.")

FX = [
    # ================================================================ GANCHO · la lágrima, el huevo y el cementerio
    ban_p(("Le llevas una lágrima", -.1), ("Más hermoso. Una y otra", -.2), "Le llevas una lágrima", "Y ella te promete renacer", "lagrima"),
    ban_p(("Más hermoso. Una y otra", -.1), ("Casi todos lo hicimos", -.2), "Más hermoso", "Una y otra vez", "hermoso"),
    ban_p(("Casi todos lo hicimos", -.1), ("Y casi nadie se pregunta qué", -.2), "Casi todos lo hicimos",
          "Para cambiar de arma · para arreglar la primera partida", "todos"),
    ban_p(("Y casi nadie se pregunta qué", -.1), ("Uno de ellos acabó#1", -.2), "Los primeros que aceptaron",
          "Lo mismo que tú", "primeros"),
    ban_p(("Uno de ellos acabó#1", -.1), ("Hoy, cinco atrocidades", -.3), "Uno acabó en un cementerio",
          "Detrás de la casa de la reina", "cementerio"),

    # ---- introb · las cinco, la fila y Neky
    puesto(("Hoy, cinco atrocidades", 0), "Cinco atrocidades", "De Rennala, Reina de la Luna Llena", dur=3.8),
    ban_p(("La señora de la Academia", -.1), ("La que casi todos recuerdan", -.2), "La Academia de Raya Lucaria",
          "En Liurnia de los Lagos", "academia"),
    ban_p(("La que casi todos recuerdan", -.1), ("En el video del Zampaheces", -.2), "Una madre triste",
          "Sentada entre sus libros · eso recuerdas", "madre"),
    aba([("parches", "Parches"), ("sellen", "Sellen"), ("rennala", "Rennala")], ("En el video del Zampaheces", -.1),
        ("Y Neky, en el de Bayle", -.3), ["En el video del Zampaheces", "con Parches", "y con Sellen", "Pero la reina"],
        "votacion anterior", y=.56),
    com(("Y Neky, en el de Bayle", -.1), C_NEKY, dur=7.0),
    ban_p(("Neky, aquí está el otro", -.1), ("Empezamos por lo primero", -.3), "Neky, aquí está el otro",
          "Veinte minutos antes de volver a pedirlo", "neky"),
    ban_p(("Empezamos por lo primero", -.1), ("Número cinco", -.4), "Lo primero que hizo con su poder",
          "Mirar al cielo · y quedarse con lo que vio", "cielo"),

    # ================================================================ N.º 5 · LA REINA QUE HECHIZÓ UNA ESCUELA
    puesto(("Número cinco", -.1), "Número cinco", "La reina que hechizó una escuela", dur=3.8),
    ban_p(("La Academia de Raya Lucaria es la escuela", -.1), ("Un castillo de piedra azul", -.2), "La escuela de hechiceros",
          "La más importante de las Tierras Intermedias", "escuela"),
    ban_p(("Entras con una llave robada", -.1), ("En la segunda fase", -.3), "Llave robada · tejados · lobo rojo",
          "Y al final de todo, ella", "camino"),
    cam(("peleas contra el lobo rojo", -.2), "lobo_rojo", "Lobo rojo de Radagon", dur=3.6, x=.84, y=.40),
    ban_p(("En la segunda fase", -.1), ("Si la vences", -.2), "La segunda fase", "Gigante · sobre un mar de estrellas",
          "fase 2"),
    rel(("Si la vences, su recuerdo", -.2), "recuerdo_rennala_jefa", "Recuerdo de la Reina de la Luna Llena", "Se canjea",
        dur=4.0, x=.22, y=.48),
    ficha(("La reina Rennala descubrió", -.3), "Luna Llena de Rennala", T_LUNA, tipo="Hechizo", icono="luna_llena",
          a=("Hechizando#2", -.3)),
    # MG NUEVO luna_hechizo · p5_5 «Hechizando» → «Según la Reliquia» (MG_NUEVOS)
    ficha(("Según la Reliquia de la astrónoma", -.2), "Reliquia de la astrónoma", T_RELIQUIA, tipo="Talismán",
          icono="reliquia_astronoma", a=("Y no la descubrió sola", -.3)),
    ban_p(("Y terminó al frente de la escuela", -.1), ("Y no la descubrió sola", -.3), "De astróloga a reina",
          "Al frente de la escuela entera", "astrologa"),
    ficha(("las Lunas gemelas de Rellana", -.2), "Lunas gemelas de Rellana", T_LUNAS, tipo="Hechizo", icono="lunas_gemelas",
          a=("Rellana se fue lejos", -.1)),
    grande(("Rellana se fue lejos", -.2), "rellana", "Rellana", lado="izq", dur=4.4, tam=460),
    ban_p(("Rennala se quedó con la luna", -.1), ("Y no fue lo único", -.3), "Rennala se quedó con la luna",
          "Y con todo lo que la luna le daba", "luna"),
    ban_p(("Y no fue lo único que hechizó", -.1), ("Casi todo el mundo lo saquea", -.2), "Cerca de la Iglesia del cuco",
          "Un cadáver con armadura azul", "cadaver"),
    grande(("hay un cadáver con una armadura azul", -.2), "armadura_cariana", "Armadura de caballero cariano", lado="der", dur=4.0, tam=440),   # 20-dic: sin clip del cadáver (R69)
    ficha(("El Casco de caballero cariano", -.2), "Casco de caballero cariano", T_CASCO, tipo="Casco", icono="casco_cariano",
          a=("Caballeros hechizados. Héroes", .2)),
    peg(("Caballeros hechizados. Héroes", -.1), "armadura_cariana", "Caballero cariano", dur=4.6, x=.20, y=.55, tam=420),
    ban_p(("Caballeros hechizados. Héroes", -.1), ("Uno de ellos sigue ahí", -.2), "Héroes mientras ella brillaba",
          "Y cayeron con su casa", "heroes"),
    ban_p(("Uno de ellos sigue ahí", -.1), ("Lo más revelador viene", -.3), "Uno sigue ahí, tirado",
          "Dentro de la escuela que ella hechizó", "tirado"),

    # ---- p5b · Represalia de los Caria y Óscar Adrián
    grande(("Seluvis, el mago que sirve a Ranni", -.2), "seluvis", "Seluvis", lado="izq", dur=4.6, tam=460),
    ficha(("Esta era la manera en la que", -.3), "Represalia de los Caria", T_REPRESALIA, tipo="Hechizo", icono="represalia",
          a=("La familia real sabía", .3)),
    # 20-dic: banda «prestada» quitada: se encimaba con el rótulo «La escuela hechizada» de T5 (el rótulo ya lo dice)
    ban_p(("Y en vez de ganarse esa lealtad", -.1), ("Óscar Adrián nos propuso", -.3), "En vez de ganársela",
          "Un hechizo en secreto · para castigarla", "castigo"),
    com(("Óscar Adrián nos propuso", -.1), C_OSCAR, dur=8.0),
    ban_p(("Tu tema no va aparte", -.2), ("Número cuatro", -.4), "Óscar Adrián", "El lore de los sets · la mitad de este canal",
          "oscar"),

    # ================================================================ N.º 4 · EL JURAMENTO QUE NO SE ACABA CON LA MUERTE
    puesto(("Número cuatro", -.1), "Número cuatro", "El juramento que no se acaba con la muerte", dur=3.8),
    aba([("lobos_espectrales", "Lobos"), ("dragon_brillante", "Dragón"), ("troll", "Trol")],
        ("Agita el báculo", -.1), ("Al llamar al trol", -.3),
        ["Una manada de lobos", "Un dragón de piedra", "Y un trol gigante"], "invocaciones", y=.56),
    top(("Al llamar al trol", -.1), ("Juramentado#2", -.2), "Lo que grita la reina", "Ven, gigante juramentado", "juramentado"),
    ban_p(("Juramentado#2", -.1), ("Y la Espada de caballero trol", -.2), "Juramentado",
          "No está ahí porque quiera · está porque juró", "juro"),
    ficha(("Arma de los trols al servicio", -.3), "Espada de caballero trol", T_TROL, tipo="Arma",
          icono="espada_caballero_trol", a=("Como iguales. Suena bonito", .3)),
    ban_p(("Como iguales. Suena bonito", -.1), ("En el camino a Los cuatro", -.2), "Como iguales",
          "Convertidos en espectros azules", "espectros"),
    ban_p(("En el camino a Los cuatro campanarios", -.1), ("Y en la Mansión de los Caria, la casa", -.2),
          "Camino a Los cuatro campanarios", "Al norte del lago", "campanarios"),
    ban_p(("Y en la Mansión de los Caria, la casa", -.1), ("En esa misma mansión", -.2), "La Mansión de los Caria",
          "Muertos · y todavía de guardia", "guardia"),
    grande(("te espera Loretta", -.2), "loretta", "Loretta", lado="izq", dur=4.6, tam=480),
    ban_p(("En la casa de la reina, hasta los guardianes", -.1), ("Y cuando la reina pelea contigo", -.2),
          "Hasta los guardianes de la puerta", "Siguen sirviendo después de muertos", "loretta"),
    ban_p(("Y cuando la reina pelea contigo", -.1), ("Un juramento hecho en vida", -.2), "Ni los deja descansar",
          "Los saca para que te aplasten en su biblioteca", "descansar"),
    ban_p(("Un juramento hecho en vida", -.1), ("Y lo peor no llegó", -.3), "Un juramento hecho en vida",
          "Que para ella no se termina nunca", "nunca"),

    # ---- p4b · el audio cortado de Blaidd y Cilantro
    ban_p(("En los archivos de Elden Ring", -.1), ("Ven, Blaidd", -.3), "En los archivos del juego",
          "Un audio de Rennala que nunca se usó", "audio"),
    top(("Ven, Blaidd", -.1), ("Blaidd. El lobo", -.2), "Audio cortado · archivos del juego", "Ven, Blaidd · hijo mío", "blaidd"),
    grande(("Blaidd. El lobo que sirve", -.2), "blaidd", "Blaidd", lado="izq", dur=4.8, tam=480),
    cam(("Según Iji, el herrero gigante", -.2), "iji_cara", "Iji", dur=4.0, x=.84, y=.40),
    ban_p(("Según Iji, el herrero", -.1), ("Para Rennala, era un hijo", -.2), "Según Iji",
          "Creció junto a Ranni como un hermano", "iji"),
    ban_p(("Para Rennala, era un hijo más", -.1), ("Y en una versión del juego", -.2), "Para Rennala", "Era un hijo más",
          "hijo"),
    ban_p(("Lo que quedó en su lugar", -.1), ("Cilantro nos escribió", -.3), "Lo que quedó en su lugar",
          "Un caballero sabueso · sin una palabra", "sabueso"),
    com(("Cilantro nos escribió", -.1), C_CILANTRO, dur=7.0),
    ban_p(("Hasta su propia madre adoptiva", -.2), ("Número tres", -.4), "Cilantro",
          "Hasta su madre adoptiva lo tenía en la lista", "cilantro"),

    # ================================================================ N.º 3 · EL PRECIO DEL RENACER
    puesto(("Número tres", -.1), "Número tres", "El precio del renacer", dur=3.6),
    ban_p(("Después de la pelea, Rennala", -.1), ("Le hablas y te ofrece", -.2), "Después de la pelea",
          "Sentada, abrazada a su huevo", "sentada"),
    ban_p(("Le hablas y te ofrece renacer", -.1), ("Para eso tienes que darle", -.2), "Renacer",
          "Repartir de nuevo todos tus atributos", "renacer"),
    rel(("Para eso tienes que darle", -.2), "lagrima_larval", "Lágrima larvaria", "Lo que le das", dur=4.6, x=.22, y=.48),
    ficha(("Pero lee lo que le estás entregando", -.1), "Lágrima larvaria", T_LAGRIMA, tipo="Objeto", icono="lagrima_larval",
          a=("Entrañas.  No es una gema", .3)),
    ban_p(("No es una gema", -.1), ("Las lágrimas plateadas viven", -.3), "Entrañas",
          "Lo de dentro de un ser vivo · y el huevo lo requiere", "entranas"),
    ban_p(("Las lágrimas plateadas viven en Nokron", -.1), ("Son esas masas brillantes", -.2), "Nokron, la Ciudad Eterna",
          "Bajo tierra", "nokron"),
    peg(("Son esas masas brillantes", -.1), "lagrima_mimetica", "Lágrima plateada", dur=4.4, x=.18, y=.58, tam=400),
    ban_p(("Al fondo de Nokron", -.1), ("Casi todo el mundo la recuerda como", -.2), "Una copia exacta de ti",
          "Tu armadura · tus armas · tus hechizos", "copia"),
    grande(("Casi todo el mundo la recuerda como el jefe", -.2), "mimic_jefe", "Lágrima mimética", lado="izq", dur=4.6,
           tam=480),
    ban_p(("Pocos se paran a pensar", -.1), ("La lágrima plateada se burla", -.4), "La misma criatura",
          "La que le llevas a la reina en el bolsillo", "bolsillo"),
    ficha(("La lágrima plateada se burla", -.3), "Vaina de lágrima plateada", T_VAINA, tipo="Objeto", icono="vaina_lagrima",
          a=("Unas criaturas que también renacen", .3)),
    ban_p(("Unas criaturas que también renacen", -.1), ("Y el huevo de la reina se alimenta", -.2),
          "Criaturas que también renacen", "Y sueñan con ser señores", "suenan"),
    ban_p(("Y el huevo de la reina se alimenta", -.1), ("Y quién se las lleva", -.3), "Se alimenta de sus entrañas",
          "Para que tú cambies de arma", "alimenta"),

    # ---- p3b · quién se las lleva, y Alexander
    ban_p(("Rennala no sale nunca", -.1), ("En Necrolimbo, junto a la charca", -.2), "Las cazas tú",
          "Por todo el mapa", "cazas"),
    ban_p(("En Necrolimbo, junto a la charca", -.1), ("En el Reino de las Sombras salen", -.3), "Charca de Agheel",
          "Un noble que se vuelve oso rúnico", "oso"),
    peg(("se convierte en un oso rúnico", -.2), "oso_runico", "Oso rúnico", dur=4.0, x=.82, y=.36, tam=420),
    ban_p(("En el Reino de las Sombras salen", -.1), ("Cada vez que reparte", -.3), "Reino de las Sombras",
          "Ni carne ni espíritu · algo intermedio", "intermedio"),
    # MG NUEVO precio_renacer · p3b_2 (MG_NUEVOS)
    com(("Alexander nos escribió", -.1), C_ALEXANDER, dur=8.0),
    ban_p(("Alexander, te faltó una", -.2), ("Número dos", -.4), "Alexander, te faltó una",
          "La madre de Ranni · y te cobra en entrañas", "alexander"),

    # ================================================================ N.º 2 · LÁPIDAS, O RENACER
    puesto(("Número dos", -.1), "Número dos", "Lápidas, o renacer", dur=3.6),
    ban_p(("Cuando entras en la Gran Biblioteca", -.1), ("Rennala flota en el centro", -.2), "La Gran Biblioteca",
          "No empieza con un grito de guerra", "biblioteca"),
    ban_p(("Y llama a alguien", -.1), ("En inglés, la frase", -.2), "Llama a alguien", "Pero no a ti", "llama"),
    top(("Adónde huisteis", -.2), ("Y luego viene la línea", -.2), "Lo que dice al empezar",
        "Mis criaturas · salid de donde os escondéis", "criaturas"),
    top(("O preferís ser lápidas", -.2), ("Lápidas.  Sus criaturas", -.2), "La línea que casi nadie oye",
        "O lápidas · para renacer mejor", "lapidas"),
    ban_p(("Sus criaturas se le esconden", -.1), ("La que todo el mundo recuerda como una madre rota", -.2), "Dos opciones",
          "Salir · o morir para nacer mejor hechas", "opciones"),
    ban_p(("La que todo el mundo recuerda como una madre rota", -.1), ("Y ni derrotada deja", -.3), "La madre rota",
          "Amenaza con la tumba a los que huyen", "tumba"),
    grande(("Si haces la misión de Sellen", -.2), "sellen", "Sellen", lado="izq", dur=4.4, tam=460),
    top(("No temáis a la oscuridad", -.2), ("Y a ti también te mete", -.3), "Escondida tras una estantería",
        "Mi amado huevo está con nosotros · salid", "estanteria"),

    # ---- p2b · para siempre, y Cass
    top(("Y si renacieras otra vez", -.2), ("Para siempre.  No te ofrece", -.2), "Tu primer renacer",
        "Nacerás incontables veces · para siempre", "siempre"),
    ban_p(("No te ofrece una segunda oportunidad", -.1), ("Gracias. Por nacer", -.3), "Para siempre",
          "No una segunda oportunidad · no terminar nunca", "nunca termina"),
    top(("Gracias. Por nacer", -.2), ("Lo que para ti es cambiar de build", -.2), "Si vuelves muchas veces",
        "Gracias · por nacer de mi huevo una y otra vez", "gracias"),
    ban_p(("Lo que para ti es cambiar de build", -.1), ("Cass nos escribió", -.3), "Para ti, cambiar de build",
          "Para ella, otro hijo que vuelve a casa", "build"),
    com(("Cass nos escribió", -.1), C_CASS, dur=8.0, x=.70, y=.28),
    ban_p(("Cass, con Rennala la terapia", -.1), ("Número uno", -.4), "Cass", "La paciente es la que te rehace a ti",
          "cass"),

    # ================================================================ N.º 1 · LOS QUE OLVIDAN
    puesto(("Número uno", -.1), "Número uno", "Los que olvidan", dur=3.6),
    ban_p(("Los alumnos que flotan", -.1), ("Casi todos los ven como un escudo", -.2), "Túnica amarilla · gorra puntiaguda",
          "Los alumnos de Rennala", "alumnos"),
    peg(("Su ropa se puede conseguir", -.1), "gorra_erudito", "Gorra de erudito juvenil", dur=4.0, x=.18, y=.58, tam=380),
    ban_p(("En la primera fase", -.1), ("Los niños, literalmente", -.2), "La burbuja no se rompe a golpes",
          "Hay que golpear a los que brillan", "burbuja"),
    ban_p(("Los niños, literalmente, son su escudo", -.1), ("Para tenerla hay que resolver", -.3), "Son su escudo",
          "Y casi nadie se pregunta quiénes son", "escudo"),
    rel(("hay una pintura llamada Resurrección", -.2), "cuadro_resurreccion", "Cuadro «Resurrección»",
        "Cabaña del artista", dur=4.6, x=.22, y=.48),
    ficha(("Se dice que este pintor captó", -.3), "Cuadro «Resurrección»", T_CUADRO, tipo="Objeto clave",
          icono="cuadro_resurreccion", a=("El lugar es un cementerio", .3)),
    ban_p(("El lugar es un cementerio", -.1), ("Te plantas donde se pintó", -.2), "Un cementerio",
          "Detrás de la Mansión de los Caria", "cementerio caria"),
    cam(("al que solo llegas después de vencer a Loretta", -.2), "loretta", "Loretta", dur=3.4, x=.84, y=.40),
    ban_p(("Te plantas donde se pintó", -.1), ("Y junto a él quedan", -.2), "Donde se pintó el cuadro",
          "Un espíritu sentado entre las lápidas", "espiritu"),
    aba([("gorra_erudito", "Gorra"), ("tunica_erudito", "Túnica"), ("lagrima_larval", "Lágrima")],
        ("Y junto a él quedan los vestigios", -.1), ("La Túnica de erudito juvenil cuenta", -.3),
        ["Una gorra amarilla", "Una túnica", "Y una Lágrima larvaria"], "vestigios", y=.56),
    ficha(("Túnica que llevan los jóvenes", -.3), "Túnica de erudito juvenil", T_TUNICA, tipo="Armadura",
          icono="tunica_erudito", a=("Una dependencia total. Renacen mal", .3)),
    ban_p(("Infantes.  No son alumnos", -.1), ("Y la descripción sigue", -.2), "Infantes", "No son alumnos · son niños",
          "infantes"),
    ban_p(("Una dependencia total. Renacen mal", -.1), ("Y la última frase", -.2), "Una dependencia total",
          "Renacen mal · vuelven a renacer · no pueden parar", "dependencia"),
    # MG NUEVO memoria_olvido · p1_10-p1_11 (MG_NUEVOS)
    ban_p(("Ahora junta las piezas", -.1), ("Lo que sirve para renacer", -.2), "Junta las piezas",
          "Un cementerio · una lágrima a su lado", "piezas"),
    ban_p(("Lo que sirve para renacer", -.1), ("Y esa lágrima", -.2), "Lo que sirve para renacer",
          "Junto a alguien que ya no renació", "no renacio"),
    grande(("A Rennala. Para renacer tú", -.2), "rennala", "Rennala", lado="izq", dur=5.0, tam=500),
    ban_p(("A Rennala. Para renacer tú", -.1), ("Antes de la última parte", -.3), "Con la lágrima",
          "Que dejó uno de sus niños", "lagrima nino"),

    # ================================================================ CIERRE · la fila (votación ANTES de la revelación)
    com(("Y Bloodseeker pide", -.1), C_BLOOD, dur=8.0),
    cam(("Bloodseeker, Miriel", -.2), "miriel", "Miriel", dur=4.0, x=.84, y=.40),
    aba([("sellen", "Sellen"), ("parches", "Parches"), ("rellana", "Rellana")], ("Dinos en los comentarios", -.1),
        ("Cada comentario se lee", -.1), ["Sellen#4", "Parches#3", "o Rellana"], "votacion", y=.56),
    ban_p(("Cada comentario se lee", -.1), ("Y si este video", -.2), "Cada comentario se lee",
          "Y con ellos se decide lo que viene", "se lee"),
    ban_p(("Y si este video te hizo mirar", -.1), ("Ahora sí. El huevo", -.4), "Suscríbete",
          "A punto de llegar a los dos mil", "suscribete"),

    # ================================================================ p1b · EL HUEVO (última revelación)
    ban_p(("Ahora sí. El huevo", -.1), ("Pero en los archivos del juego hay otra", -.2), "El huevo",
          "Lo abraza durante toda la pelea", "huevo"),
    ban_p(("Pero en los archivos del juego hay otra", -.1), ("Zullie the Witch la abrió", -.3), "Otra versión del huevo",
          "La que se preparó para las cinemáticas", "cinematicas"),
    # MG NUEVO huevo_interior · p1b_1-p1b_3 (MG_NUEVOS)
    ban_p(("Si te gustan los secretos", -.1), ("Le llevaste las lágrimas", -.3), "Radio Yermo", "Lo mismo, con Fallout",
          "radio yermo"),
    peg(("en Radio Yermo, nuestro canal hermano", -.2), "radio_yermo", "Radio Yermo", dur=6.5, x=.80, y=.40, tam=380),
    ban_p(("Le llevaste las lágrimas", -.1), ("Para ellos, renacer es como dormir#2", -.2), "Le llevaste las lágrimas",
          "Aceptaste el abrazo · y volviste", "volviste"),
    ban_p(("Para ellos, renacer es como dormir#2", -.1), ("la memoria cae en el olvido#2", 2.5), "Renacer es como dormir",
          "Y con cada despertar · la memoria cae en el olvido", "final"),
]

# ---------------------------------------------------------------- MG NUEVOS (R48; mg_er, 19-dic-2026)
MG_NUEVOS = [
    # p5_5: «Hechizando» — la luna sobre la Academia (sin la fila de caballeros: esos van con su casco en p5_8-p5_9)
    mg(E.luna_hechizo(caballeros=None), ("Hechizando#2", -.3), ("Según la Reliquia de la astrónoma", -.3),
       ["Hechizando#2", "No dice que la Academia", "Dice que la luna la hechizó"], "mg luna hechizo", y=.50, opaco=True),
    # p3b_2: cada renacer, una lágrima dentro del huevo
    mg(E.precio_renacer(n=4), ("Cada vez que reparte", -.3), ("Alexander nos escribió", -.3),
       ["Cada vez que reparte", ("Cada vez que reparte", 1.2), "una de esas criaturas", "termina dentro del huevo",
        "Y la reina ni siquiera"], "mg precio renacer", y=.50, opaco=True),
    # p1_10-p1_11: dormir = renacer, despertar = olvidar
    mg(E.memoria_olvido(), ("Para ellos, renacer es como dormir", -.3), ("Los niños que te tiran libros", -.3),
       ["Para ellos, renacer", "con cada despertar", "Cada vez que renacen, olvidan", "Y por eso vuelven a ella",
        "porque al despertar es lo único"], "mg memoria olvido", y=.50, opaco=True),
    # p1b_1-p1b_3: el huevo por dentro (RECREACIÓN propia; nunca el render del dataminero, §R71)
    mg(E.huevo_interior(), ("Zullie the Witch la abrió", -.3), ("Si te gustan los secretos", -.3),
       ["Y dentro había tres", "Tres de sus niños", "solo conserva unos mechones"], "mg huevo interior", y=.50, opaco=True),
]
FX += MG_NUEVOS

# cortes de clip EXTRA (medios/extra_*.mp4) para que la frase se vea en su segundo: DEBAJO de todo lo demás
CORTES = []

# lo que la voz nombra DENTRO de las tomas Atlas, como captura real a un lado (se ajusta con las tomas de Gavilán)
FX += []

FX = [d for d in FX if d]
# ---------------------------------------------------------------- TOMAS 3D del Kit Atlas (atlas/final/<n>.mp4 = render + HUD)
_LUGARES = {"T1_gancho": "Liurnia / Academia de Raya Lucaria / cementerio de la Mansión", "T2_academia": "Academia de Raya Lucaria",
            "T3_lunas": "Reino de las Sombras / Castillo de Ensis", "T4_caballeros": "Academia / Mansión de los Caria",
            "T5_represalia": "Tres Hermanas / Academia", "T6_juramento": "Los cuatro campanarios / Mansión de los Caria / Gran Biblioteca"}   # chequeo «lo nombrado se ve»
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
