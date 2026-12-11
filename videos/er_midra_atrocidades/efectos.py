# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «5 atrocidades de Midra que ENCENDISTE tú sin saberlo» (SECUENCIA YT, Runa Caída, 10-dic-2026).
Molde: videos/er_lugares_pisaste/efectos.py (= efectos_lugares_ref.py; tomas del Atlas, VENTANAS y ayudantes idénticos).
Reglas: docs/estilo_secuencia_yt.md § REGLA DE ORO y § Runa Caída · docs/estilo_atlas3d.md (Atlas ≤ 15 % y solo al inicio).
- FICHAS en español = citas es-ES verificadas (_investigacion/dossier.md: [EG]/[ES-wiki]); erratas del juego se dejan tal cual
  («bsatón», «eefecto», «aún así»). Lo que solo existe en inglés (alma varada, avisos de Midra) va en inglés o en paráfrasis
  ARRIBA (top) sin comillas, y la voz traduce.
- PISTAS voz=True (sfx/, `post` en guion.py): s_midra_avisos (p1, «La de Midra. Escúchalo») · s_midra_basta (p1b, «por fin
  habla. Escúchalo»); fuentes en sfx/_fuentes.txt.
- MG NUEVOS (R48, kit mg_er): tres_avisos ×2 (gancho intro_1 y callback p1d_1) · receta_ciega (p4b) · espadon_interior (p3b) ·
  linea_perdida (p2b). Del kit con datos nuevos: uvas (p5b, callback al Sinluz), inquisicion (p3), recambio (p3c),
  recibo (p1d), expediente (cierre) — ninguno salió en Márika ni en Lugares (los 2 anteriores del canal).
- Mapas 2D de reserva (mapas/sombras.jpg): SOLO la región del Bosque del abismo (la casa no tiene posición publicada); si
  llega el Atlas (sesión «atlas-midra»), sus tomas van debajo y estos mapas se quitan donde choquen.
- Comentarios: 11 tarjetas com_ (Rafael SIN tarjeta: su comentario nombra su país; solo la voz y un rótulo).
  FAB_FX_FINAL=1 python fab.py er_midra_atrocidades fx hoja    previews/fx_NN.jpg (MÍRALAS TODAS)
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


CON_CARA = {"marika", "marika_reina", "melina", "miquella", "malenia", "radahn", "radagon", "messmer", "mohg", "morgott",
            "godfrey", "godrick", "ranni", "rykard", "midra", "jori", "nanaya", "enia", "rennala", "vyke", "bayle"}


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


def mg(fn, de, a, marcas, nombre, y=.50, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=marcas, x=x, y=y, sale=.4, nombre="MG " + nombre, ver=5.0)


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


# Lugares del mapa base (mapas/sombras.jpg; mapas/_fuentes.txt). La casa NO se marca (sin posición publicada).
M_BOSQUE = (.60, .64)      # Bosque del abismo: al este de la llanura de las Tumbas y al sur del Altiplano Sombrío (Fextralife)
M_LLANURA = (.40, .68)     # Llanura de las Tumbas (rótulo de región; medido en er_messmer_atrocidades)

# Comentarios (ESTADO.md; tarjetas en pegatinas/com_<id>.png). Cada uno UNA vez, cuando la voz lo lee.
C_GOMITA, C_RAUL, C_JESUS = "UgwAZ1rdQboNBp0K11h4AaABAg", "Ugw7Jh1-D8fr_r4NQ8N4AaABAg", "UgzyXITbRaCLOHkONFp4AaABAg"
C_JHON, C_ALDO, C_ALAN = "UgyjiVeYGeSxANR4RJJ4AaABAg", "UgyMdWmkXRQZ9HL6mmV4AaABAg", "UgwRWLMYLES2eySA9np4AaABAg"
C_JOTA, C_LUIFF, C_KEIBER = "UgygQ-KvO4XcUNd3rjR4AaABAg", "Ugw8oaKzdMbkAU2IO_R4AaABAg", "UgzUvVMZAuIgLb_29714AaABAg"
C_BEN, C_EDDY = "UgzMlI_y41vsKhwcHe94AaABAg", "UgzPvScNPpE1sLAe2MF4AaABAg"

# Los 2 diálogos ORIGINALES de Midra con la voz callada (regla del 31-oct-2026 y regla 10; cortes en sfx/, `post` en guion.py).
P_AVISOS = "La de Midra. Escúchalo|fin"
P_BASTA = "por fin habla. Escúchalo|fin"
PISTAS = [
    dict(sfx="s_midra_avisos", en=P_AVISOS, vol=1.0, voz=True),
    dict(sfx="s_midra_basta", en=P_BASTA, vol=1.0, voz=True),
    dict(sfx="s_midra_grito", en="Arriba, en la Cámara", vol=.55),   # 10-dic: «te recibe con un grito» se OYE (debajo de la voz, acaba antes de la traducción)
]

COLECCION = [("marika_cara", "Márika"), ("radagon_cara", "Radagon"), ("miquella", "Miquella"), ("malenia", "Malenia"),
             ("ranni", "Ranni"), ("melina", "Melina"), ("radahn", "Radahn"), ("morgott", "Morgott"), ("mohg_cara", "Mohg"),
             ("godrick", "Godrick"), ("godfrey", "Godfrey"), ("rykard", "Rykard"), ("messmer", "Messmer"),
             ("maliketh_cara", "Maliketh"), ("lugares_capilla", "Los lugares")]
_NC = [n for _, n in COLECCION]
MARCAS_COLECCION = ["de Márika, Radagon", "Miquella, Malenia", "Malenia, Ranni", "Ranni, Melina", "Melina, Radahn",
                    "Radahn, Morgott", "Morgott, Mohg", "Mohg, Godrick", "Godrick, Godfrey", "Godfrey, Rykard",
                    "Rykard, Messmer", "Messmer, Maliketh", "Maliketh, las tuyas", "y los lugares que pisaste"]

# Textos del Recuerdo en tres idiomas (dossier: [ES-wiki]/[EG], [EN-wiki], JP de la [EN-wiki]); copia literal.
RECUERDO_3 = (("Español", ("Mientras las púas doradas se le clavaban,", "Midra recordaba la súplica de Nanaya:", "«Resiste».")),
              ("English", ("As the golden barbs inflicted eternal agony upon him,", "Midra held fast to Nanaya's entreaty:",
                           "\"Endure.\"", "The word was a curse.")),
              ("日本語", ("黄金の逆棘のもたらす、永遠の苦痛の中で", "ミドラーは、ナナヤの言葉に縋っていた", "耐えてください",
                         "それは、呪いの言葉であった")))

FX = [
    # ================================================================ GANCHO (0-44) · la casa que te pide que te vayas
    ban_p(("En lo más hondo del Reino", -.1), ("hay un bosque tan oscuro", -.2), "En lo más hondo", "Del Reino de las Sombras",
          "reino"),
    # (mapa 2D del bosque retirado: la toma T1_casa del Atlas hace ese recorrido, 10-dic)
    ban_p(("Cuando cruzas la puerta", -.1), ("Te lo dice tres veces", -.3), "Una voz desde dentro", "Te dice que te vayas",
          "vayas"),
    # MG NUEVO tres_avisos (gancho) · intro_1 → MG_NUEVOS
    puesto(("Era un hombre que llevaba", 0), "No era un jefe", "Era un hombre que aguantaba", dur=3.8),
    grande(("Y lo que aguantaba salió", 0), "midra", "Lo que aguantaba salió", lado="der", dur=4.0, tam=520),

    # ---- introb · las cinco y Gomita
    puesto(("Hoy, cinco atrocidades", 0), "Cinco atrocidades", "De la historia de Midra", dur=3.6),
    cam(("el Señor de la Llama Frenética. Y desde", -.6), "llama_midra", "Señor de la Llama Frenética", dur=3.4, x=.84, y=.40,
        foco=(.5, .5, 1.0)),
    ban_p(("el que menos culpa tiene", -.1), ("Las cometieron unos verdugos", -.2), "El que menos culpa tiene",
          "Midra", "culpa"),
    aba([("jori", "Verdugos"), ("nanaya", "Una esposa"), ("llama_emergente", "Una llama")], ("Las cometieron unos verdugos", -.2),
        ("Y alguien más, que en", -.2), ["unos verdugos con cuernos", "una esposa con una", "una llama que se come"], "culpables"),
    ban_p(("Y alguien más, que en", -.1), ("Gomita nos contó", -.3), "Y alguien más", "Lleva tu equipo", "tu equipo"),
    com(("Gomita nos contó", 0), C_GOMITA, dur=7.0),
    ban_p(("Gomita, pídele el control", -.1), ("Y una corrección, que es", -.4), "Gomita", "Pídele el control · y hazle caso",
          "gomita"),

    # ---- introc · Raúl (corrección justa) y Jesús
    com(("Y una corrección, que es", 0), C_RAUL, dur=9.0),
    ban_p(("La pusimos en el Primer paso", -.1), ("Gracias, Raúl", -.2), "Fe de erratas",
          "El primer paso · la capilla está aparte", "raul"),
    puesto(("La de hoy la marcamos", 0), "La de hoy", "Marcada con lupa", dur=3.0),
    com(("Y Jesús nos pidió", 0), C_JESUS, dur=7.0),
    ban_p(("Jesús, leído", -.1), ("Empezamos en el bosque", -.2), "Jesús, leído",
          "Ninguna alma pide con tu constancia", "jesus"),
    puesto(("Empezamos en el bosque", 0), "Empezamos", "En el bosque", dur=3.6),

    # ================================================================ N.º 5 · LOS ANCIANOS QUE MADURAN OJOS (145-206)
    puesto(("Número cinco. Los ancianos", 0), "N.º 5", "Los ancianos que maduran ojos", dur=4.0),
    None if _ATLAS("T2") else mapa("sombras", [pto(M_LLANURA, "Llanura de las Tumbas", None, None), pto(M_BOSQUE, "Bosque del abismo", _P("bosque_abismo"), "inicio")],
         ("Para llegar a la casa de Midra", -.2), ("Los ancianos intocables", -.3), ["Para llegar a la casa", "Bosque del abismo"],
         titulo="Bosque del abismo", sub="al este de la llanura de las Tumbas", ventana=True),
    grande(("Los ancianos intocables", 0), "anciano_intocable", "Anciano intocable", lado="der", dur=3.15, tam=560),
    ban_p(("Si te alcanzan", -.1), ("Casi todo el mundo cruzó ese", -.2), "Si te alcanzan", "La locura te llena hasta matarte",
          "alcanzan"),
    ban_p(("Casi todo el mundo cruzó ese", -.1), ("Y de todos los que rondan", -.2), "Casi todo el mundo", "Lo cruzó agachado",
          "agachado"),
    ban_p(("Y de todos los que rondan", -.1), ("La Exaltación del anciano", -.2), "Uno solo lleva un talismán",
          "El más cercano a la Iglesia en ruinas", "talisman"),
    ficha(("La Exaltación del anciano", -.2), "Exaltación del anciano",
          "Un talismán que representa la exaltación del anciano, cuya cabeza se asemeja a un *racimo de uvas maduras*. "
          "«Entrega tu locura a nuestro señor. Bendice a nuestros hermanos con uvas. *Asegúrate de que maduren del todo*».",
          tipo="Talismán", icono="exaltacion_anciano", a=("Uvas. Y la uva que", -.2)),

    # ---- p5b · la uva, la página y la cosecha
    rel(("Uva hinchada. Globo ocular", -.3), "uva_hinchada", "Uva hinchada", "la uva que sueltan", dur=4.4),
    ficha(("Globo ocular de la llama", -.2), "Uva hinchada",
          "Globo ocular de la *llama frenética* que se ha hinchado desde dentro. Material usado para crear objetos. Sumamente "
          "difícil de encontrar. Ostenta la marca de quemaduras de dactilograma, lo que demuestra que fue tocado directamente "
          "por *los Tres Dedos*.", tipo="Material", icono="uva_hinchada", a=("Que esas uvas son ojos", -.2)),
    mg(E.uvas(etiquetas=(("Las cuidan", 1), ("Maduran del todo", 4), ("Y las regalan", 6)), remate="Aquí nadie las arranca",
              titulo="La cosecha de los intocables"),
       ("Que esas uvas son ojos", -.2), ("En la casa de Midra, detrás", -.3),
       ["Que esas uvas son ojos", "Las cuidan, como fruta", "hasta que maduran", "Y luego las regalan", "aquí nadie las arranca"],
       "uvas cosecha", y=.48),
    puesto(("Y ahora, lo que te toca a ti. En la casa", 0), "Lo que te toca", "A ti", dur=2.8),
    ficha(("hay un cadáver con una Página", -.2), "Página de diario arrancada",
          "Una página arrancada de un diario. Incluye un pasaje escrito por *una mano temblorosa*. «Lo he tocado, pero solo una "
          "vez. Cuando me puso el bsatón en la cara, se lo aparté. Fue entonces cuando lo toqué. *Al anciano intocable*».",
          tipo="Objeto", icono="pagina_diario", a=("Apartarle el bastón de la cara", -.2)),
    ban_p(("Eso, en Elden Ring, tiene nombre", -.1), ("El que escribió esa página", -.2), "Apartarle el bastón",
          "Se llama parada", "parada"),
    ban_p(("Tú no lo cuentas", -.1), ("Jhonatan nos escribió", -.3), "Tú no lo cuentas",
          "Los paras · y te llevas sus uvas", "cosecha"),
    com(("Jhonatan nos escribió", 0), C_JHON, dur=7.0),
    ban_p(("Gracias, Jhonatan. Seguimos", -.1), ("Y esa cosecha tiene un uso", -.3), "Gracias, Jhonatan",
          "Aquí nadie pide a nadie que se vaya", "jhonatan"),
    puesto(("Lo inventó alguien que ya no", 0), "Esa cosecha tiene un uso", "Lo inventó alguien que no veía", dur=3.2),

    # ================================================================ N.º 4 · LA SERVIDUMBRE QUE SE QUEDÓ CIEGA (319-395)
    puesto(("Número cuatro. La servidumbre", 0), "N.º 4", "La servidumbre que se quedó ciega", dur=4.0),
    ban_p(("Aquella casa al fondo del bosque", -.1), ("Uno de ellos era su artesano", -.2), "Casa parroquial de Midra",
          "Tenía servidumbre", "casa"),
    rel(("Dejó tres manuales", -.2), "manual_artesano", "Manual de artesano lunático", "tres, con el mismo párrafo", dur=4.4),
    ficha(("Registro sobre las técnicas", -.2), "Manual de artesano lunático",
          "Registro sobre las técnicas de creación de un artesano que servía a *Midra*, maestro de la casa parroquial, y a "
          "*Nanaya*, su señora. *La llama frenética le quemó los ojos.*", tipo="Manual de creación", icono="manual_artesano",
          a=("Casi todo el mundo abre esos", -.2)),
    ban_p(("Nadie lee el párrafo", -.1), ("Y fíjate dónde están", -.2), "Nadie lee", "El párrafo de arriba", "parrafo"),
    ban_p(("Y fíjate dónde están", -.1), ("El juego no dice cómo salieron", -.2), "Dos de los tres, en el bosque",
          "El tercero, en un cuarto lleno de ratas", "manuales"),
    ban_p(("El juego no dice cómo salieron", -.1), ("Y la casa sigue habitada", -.2), "El juego no dice cómo salieron",
          "Solo que su dueño ya no veía", "no dice"),
    ban_p(("Y la casa sigue habitada", -.1), ("Y las primeras llamas que", -.2), "La casa sigue habitada",
          "Sus muertos lanzan la misma llama", "habitada"),
    ban_p(("Y las primeras llamas que", -.1), ("Lo que enseñan esos manuales", -.3), "Las primeras llamas",
          "Te las lanzan a la cara", "balcon"),

    # ---- p4b · la llama que derrite espíritus, la receta (MG NUEVO receta_ciega), Aldo y Alan
    ficha(("Uno de los objetos, la Llama", -.2), "Llama frenética emergente",
          "Piedra espiritual quemada por una llama frenética. […] *Los espíritus son eternos* y, aún así, la llama frenética "
          "acaba *derritiéndolos*. No es de extrañar que los cornamentados prohíban su uso, pues.",
          tipo="Objeto arrojadizo", icono="llama_emergente", a=("Algo eterno, derretido", -.1)),
    ban_p(("Algo eterno, derretido", -.1), ("Y ahora, lo tuyo: para", -.3), "Algo eterno, derretido",
          "Por eso estaba prohibida", "prohibida"),
    com(("Aldo nos escribió", 0), C_ALDO, dur=7.0),
    ban_p(("Gracias, Aldo", -.1), ("Y Alan nos dijo", -.3), "Gracias, Aldo", "Bayle tendrá que resistir un poco más", "aldo"),
    cam(("Bayle tendrá que resistir", 0), "bayle", "Bayle · en la fila", dur=3.4, x=.84, y=.40, foco=(.5, .4, 1.2)),
    com(("Y Alan nos dijo", 0), C_ALAN, dur=6.0),
    ban_p(("Alan, esta vez te equivocas", -.1), ("Y para ver cómo entraste", -.2), "Alan",
          "Esta vez, el involucrado eres tú", "alan"),
    puesto(("Y para ver cómo entraste", 0), "Para ver cómo entraste", "Hay que bajar a unas catacumbas", dur=3.4),

    # ================================================================ N.º 3 · LA CONDENA DORADA (496-575)
    puesto(("Número tres. La condena", 0), "N.º 3", "La condena dorada", dur=3.6),
    ban_p(("Para entrar en el Bosque del abismo", -.1), ("Al fondo te espera Jori", -.2), "Catacumbas de Luz Oscura",
          "La entrada al bosque", "catacumbas"),
    grande(("Al fondo te espera Jori", 0), "jori", "Jori, inquisidor anciano", lado="der", dur=4.4, tam=520),
    ban_p(("El bosque estaba prohibido", -.1), ("Y un detalle que el juego", -.2), "El bosque estaba prohibido",
          "Y él guardaba el paso", "prohibido"),
    puesto(("en sus archivos quedó un recuerdo", 0), "Contenido sin usar", "El recuerdo del inquisidor anciano", dur=4.6),
    ban_p(("Jori iba a ser un jefe", -.1), ("Lo dejaron fuera", -.2), "Jori iba a ser", "Jefe de recuerdo, como Midra", "jefe"),
    ficha(("Su arma es la Lanza", -.2), "Lanza bastón con pinchos",
          "Gran bastón de *Jori, inquisidor anciano*. Las *púas doradas* de la punta simbolizan la *tortura de la inquisición* "
          "y permiten blandirlo como una gran lanza.", tipo="Gran lanza", icono="lanza_jori",
          a=("Al llegar a la casa de Midra, lo primero", -.2)),
    ban_p(("lo primero que ves en la entrada", -.1), ("Casi todo el mundo la cruza", -.2), "En la entrada de la casa",
          "Diez cuerpos ensartados en púas doradas", "fila"),
    ban_p(("Casi todo el mundo la cruza", -.1), ("Púas doradas otra vez", -.2), "Casi todo el mundo",
          "La cruza corriendo hacia la gracia", "corriendo"),
    mg(E.inquisicion([("Lanza bastón con pinchos", _G("lanza_jori"), "Jori"), ("Diez ejecutados", None, "la entrada"),
                      ("Arcos dorados", _G("arcos_dorados"), "un encantamiento")],
                     remate="Púas · interrogatorios coactivos", titulo="Archivo de los cornamentados"),
       ("Púas doradas otra vez", -.2), ("Los cornamentados no mataron", -.2),
       ["Púas doradas otra vez", ("Púas doradas otra vez", .6), "Y los Arcos dorados", "interrogatorios coactivos"],
       "inquisicion cornamentados", y=.50),

    # ---- p3b · el espadón (ficha + MG NUEVO espadon_interior) y el cuerno
    puesto(("Hicieron algo peor", 0), "No lo mataron", "Hicieron algo peor", dur=3.0),
    ficha(("Espadón dorado que, en una ocasión", -.2), "Espadón de Maldición",
          "Espadón dorado que, en una ocasión, perforó el cuerpo de *Midra*, maestro de la casa parroquial. Lo usaron los "
          "cornamentados en *una maldición sin igual*. Las púas que perforan a la víctima *desde el interior* serpentean "
          "suavemente alrededor de la hoja.", tipo="Espadón", icono="espadon_maldicion", a=("Desde el interior. Le clavaron", -.1)),
    # MG NUEVO espadon_interior · p3b_2 → MG_NUEVOS
    ficha(("Lo dice el Cuerno dorado", -.2), "Cuerno dorado",
          "[…] Antaño se otorgaba a las inquisidoras *como un honor*.", tipo="Objeto", icono="cuerno_dorado",
          a=("Y en la biblioteca de la casa", -.2)),
    ban_p(("Torturar era un honor", -.1), ("Y en la biblioteca de la casa", -.2), "Torturar", "Era un honor", "honor"),
    ban_p(("Y en la biblioteca de la casa", -.1), ("En la casa hay un alma", -.3), "En la biblioteca, arriba",
          "Inquisidoras con sus candelabros", "biblioteca"),

    # ---- p3c · el alma varada (texto solo en inglés), la Mano enloquecida, Enia y el relevo (kit recambio)
    grande(("En la casa hay un alma", 0), "alma_varada", "Alma varada", lado="der", dur=4.0, tam=520),
    ficha(("Te lo ruego, para", -.2), "Alma varada · Casa parroquial",
          "I beg you stop. *Haven't I taken enough?* Are we not brethren, common in our line? And yet, you offer only "
          "cruelty... I ask; *what crime did great Midra commit?*", tipo="Diálogo · texto original en inglés",
          a=("Hermanos. Del mismo linaje", -.1), y=.74),   # no cortar la cabeza del alma
    ban_p(("Hermanos. Del mismo linaje", -.1), ("No fueron los únicos", -.2), "Los que lo condenaron",
          "Eran de su propio pueblo", "linaje"),
    ban_p(("No fueron los únicos", -.1), ("La Mano enloquecida. Guante", -.3), "En ese mismo bosque",
          "Te invade alguien con un guante", "invasor"),
    ficha(("La Mano enloquecida. Guante", -.2), "Mano enloquecida",
          "Guante cosido con la piel desollada de las víctimas de un *terrible baño de sangre*. […] Fabricado a partir del "
          "férreo y oscuro impulso de venganza de aquellos que fueron perseguidos como herejes *por sus propios hermanos*, es "
          "propio de los más oprimidos.", tipo="Puño", icono="mano_enloquecida", a=("Perseguidos por sus hermanos", -.1)),
    ban_p(("Perseguidos por sus hermanos", -.1), ("Cuando derrotas a Midra", -.3), "Ese guante, cosido con piel",
          "Acaba en tu mano", "guante"),
    cam(("Enia te cambia su recuerdo", -.2), "enia", "Enia", dur=3.6, x=.16, y=.40, foco=(.5, .3, 1.6)),
    ficha(("Con su habilidad, Ensartado", -.2), "Espadón de Maldición",
          "Habilidad única: *Ensartado dorado*. Da un salto antes de ensartar al enemigo desde arriba. Si tienes éxito, las púas "
          "del arma saldrán disparadas para *atormentar al enemigo desde dentro* […]. *La imagen recuerda extrañamente a la "
          "Orden Dorada.*", tipo="Espadón · habilidad", icono="espadon_maldicion", a=("Mataste al inquisidor", -.2)),
    mg(E.recambio(cadena=(("Jori", "inquisidor anciano"), ("Inquisidoras", "con candelabros"), ("Tú", "el nuevo inquisidor")),
                  cita="Mataste al inquisidor para poder entrar", flujo="púas doradas",
                  iconos=(_G("jori"), _G("cuerno_dorado"), _G("espadon_maldicion"))),
       ("Mataste al inquisidor", -.2), ("Antes del número dos", -.3),
       ["Mataste al inquisidor", "Y sales de la casa", "El nuevo inquisidor eres tú"], "recambio inquisidor", y=.48),

    # ================================================================ CAMPAÑA + N.º 2 · RESISTE (751-905)
    puesto(("ya pasamos de mil seiscientos", 0), "Más de 1 600", "Rumbo a los 2 000", dur=4.0),
    ban_p(("Midra tuvo que resistir", -.1), ("Número dos. Resiste", -.2), "Midra resistió una eternidad",
          "A ti te basta con un botón", "boton"),
    puesto(("Número dos. Resiste", 0), "N.º 2", "Resiste", dur=3.4),
    ban_p(("Midra no vivía solo", -.1), ("está Nanaya, la señora", -.2), "Midra no vivía solo",
          "Balcón del ala oeste", "ala oeste"),
    grande(("está Nanaya, la señora", 0), "nanaya", "Nanaya, la señora de la casa", lado="der", dur=4.6, tam=540),
    ban_p(("Y en los brazos acuna algo", -.1), ("A los dos los has visto", -.2), "En sus brazos", "Acuna algo", "acuna"),
    aba([("midra", "Midra"), ("nanaya", "Nanaya")], ("A los dos los has visto", -.2), ("Es una antorcha", -.3),
        ["A los dos los has visto", "Midra y Nanaya salen"], "retratos", x=.30, y=.50, tam=330),
    ban_p(("salen retratados en las pantallas", -.1), ("Es una antorcha", -.3), "Pantallas de carga",
          "Los mirabas sin saber quiénes eran", "carga"),
    ficha(("La Antorcha de Nanaya. Su", -.2), "Antorcha de Nanaya",
          "Una antorcha que vincula una llama moribunda de frenesí a *una pequeña columna vertebral*. En una tierra distante, "
          "de un pasado olvidado, nació un hombre *incapaz de ser el Señor de la Llama Frenética*. Lo único que queda de él "
          "está al cuidado de Nanaya.", tipo="Antorcha", icono="antorcha_nanaya", a=("Una columna vertebral. Lo único", -.1)),
    ban_p(("Una columna vertebral. Lo único", -.1), ("Y tú se la quitas", -.2), "Una columna vertebral",
          "De un hombre que fracasó", "columna"),
    ban_p(("Y tú se la quitas", -.1), ("Pero lo peor de Nanaya", -.3), "Tú se la quitas", "Porque es un arma", "arma"),

    # ---- p2b · lo que dijo Nanaya (MG NUEVO linea_perdida) y la antorcha que te enloquece
    rel(("Está en el Recuerdo del Señor", -.2), "recuerdo_midra", "Recuerdo del Señor de la Llama Frenética", "casi nadie lo lee",
        dur=4.4),
    ficha(("Mientras las púas doradas se le", -.2), "Recuerdo del Señor de la Llama Frenética",
          "Mientras las púas doradas se le clavaban, Midra recordaba la súplica de *Nanaya*: *«Resiste».*",
          tipo="Recuerdo", icono="recuerdo_midra", a=("Resiste. Con una espada", -.1)),   # §R69: deja ver a Midra en 100
    # MG NUEVO linea_perdida · p2b_2 → p2b_4 (MG_NUEVOS)
    ban_p(("Nanaya le pidió que aguantara", -.1), ("Y la antorcha que le quitaste", -.3), "Esa palabra",
          "Fue su condena: aguantar", "condena"),
    ficha(("Llama frenética debilitante", -.2), "Antorcha de Nanaya",
          "Habilidad única: *Llama frenética debilitante* […] Enloquece tanto a quienes quedan atrapados en su área de eefecto "
          "como *al usuario*.", tipo="Antorcha · habilidad", icono="antorcha_nanaya", a=("La empuñas, y la locura", 1.2)),

    # ---- p2c · Rafael (sin tarjeta) y Jotanovis
    ban_p(("Rafael nos contó", -.1), ("Y Jotanovis nos dijo", -.3), "Rafael",
          "Mejor que las Tierras Intermedias, confirmado", "rafael"),
    com(("Y Jotanovis nos dijo", 0), C_JOTA, dur=6.4, x=.22, y=.78, tam=620),   # abajo-izq: no tapar la cara de Nanaya
    ban_p(("prueba algo que nunca has hecho", -.1), ("Porque el número uno", -.2), "Cuarta vez", "Hazle caso, y vete", "vete"),
    puesto(("Porque el número uno es", 0), "El número uno", "Es lo que pasa cuando no te vas", dur=3.6),

    # ================================================================ N.º 1 · LO ENCENDISTE TÚ (943-1140)
    puesto(("Número uno. Lo encendiste", 0), "N.º 1", "Lo encendiste tú", dur=3.4),
    ban_p(("Libros quemados", -.1), ("Y desde que cruzas la puerta", -.2), "Casa parroquial de Midra",
          "Libros quemados · inquisidoras con candelabros", "dentro"),
    top((P_AVISOS, .3), ("Márchate. No te acerques. ¡No", -.4), "Midra, al verte entrar",
        "Te pide que te marches · que no te acerques", "avisos"),
    ban_p(("Y un alma varada de la casa", -.1), ("Tres avisos de Midra", -.3), "Un alma varada te da la bienvenida",
          "Invitado no deseado", "bienvenida"),
    ban_p(("Tres avisos de Midra", -.1), ("Arriba, en la Cámara de debate", -.2), "Tres avisos · uno de su sirviente",
          "Y tú sigues subiendo", "subiendo"),
    ban_p(("Arriba, en la Cámara de debate", -.1), ("Y ahí lo encuentras", -.2), "Cámara de debate",
          "Te recibe con un grito", "camara"),
    ban_p(("Y ahí lo encuentras", -.1), ("Le pegas. Y cuando", -.1), "Encorvado, débil", "Con la estaca en la cabeza", "debil"),
    top((P_BASTA, .3), ("Basta. He resistido", -.4), "Midra, vencido",
        "Dice que ya resistió bastante · y le pide perdón a Nanaya", "basta"),
    ban_p(("Resistió. Por la palabra", -.1), ("Y lo que por fin", -.2), "Resistió", "Por la palabra de Nanaya", "resistio"),
    puesto(("Fuiste tú", -.3), "Lo que lo hizo rendirse", "Fuiste tú", dur=2.2),   # no pisar «Ya no es el sabio Midra»
    ban_p(("Se arranca la estaca", -.1), ("Su encantamiento, La llama", -.2), "Ya no es el sabio Midra",
          "Es el Señor de la Llama Frenética", "senor"),
    ficha(("Su encantamiento, La llama", -.2), "La llama frenética de Midra",
          "El Señor de la Llama Frenética usará su *tormento y desesperación*, su aflicción, cada pecado y maldición. *Y lo "
          "quemará todo.* Pero Midra, al igual que otros antes que él, *era muy débil para llegar a señor*.",
          tipo="Encantamiento", icono="llama_midra", a=("Muy débil. Por eso resistía", -.1)),
    ban_p(("Muy débil. Por eso resistía", -.1), ("Te pidió tres veces", -.3), "Mientras él aguantaba",
          "Esa llama no salía", "aguantaba"),
    # MG NUEVO tres_avisos (callback) · p1d_1 → MG_NUEVOS
    mg(E.recibo("Encender la llama", "Midra", "Tú", "410 000 runas y su recuerdo", sello="COBRADO", titulo="Recibo"),
       ("Y encima, a ti te pagan", -.2), ("Esa es la atrocidad número uno", -.2),
       ["Y encima, a ti te pagan", ("Y encima, a ti te pagan", .9), ("Y encima, a ti te pagan", 1.8), "Cuatrocientas diez mil",
        "El que le cambias a Enia"], "recibo runas", y=.46),
    puesto(("Esa es la atrocidad número uno", 0), "Atrocidad N.º 1", "Un invitado no deseado la encendió", dur=4.6),

    # ================================================================ CIERRE (1141-1206) · el expediente y Luiff
    mg(E.expediente(acusado="Tú", sub="invitado no deseado", ritmo=.02, tmin=.4,
                    cargos=("Cosechaste los ojos de los ancianos", "Pusiste el ojo de la receta del ciego",
                            "Saliste con el espadón de los verdugos", "Le quitaste a Nanaya lo que acunaba",
                            "Encendiste la llama que él contenía")),
       ("Esa es la lista", -.2), ("La antorcha de Nanaya guarda", -.3),
       ["y tú cosechándolos", "y tú poniendo el ojo", "y tú saliendo con el", "y tú quitándole lo que", "Hasta que llegaste",
        ("Hasta que llegaste", 1.0)], "expediente tu", y=.48),
    ban_p(("Otros antes. Y uno después", -.1), ("Luiff nos escribió", -.3), "Otros antes", "Y uno después", "despues"),
    com(("Luiff nos escribió", 0), C_LUIFF, dur=7.0),
    puesto(("vas a sentir algo nuevo", .2), "Algo nuevo", "Culpa", dur=3.2),

    # ---- cierreb · votación, pedidos con broma a su favor, colección, Tamriel
    ban_p(("Y la votación", -.1), ("Bayle queda primero", -.2), "Bayle o Midra", "Ganó Midra", "votacion"),
    cam(("Bayle queda primero", -.2), "bayle", "Bayle · primero en la fila", dur=3.6, x=.84, y=.40, foco=(.5, .4, 1.2)),
    com(("Keiber pide las atrocidades", 0), C_KEIBER, dur=6.0),
    com(("Ben, que dice que contamos", 0), C_BEN, dur=6.4, x=.72),
    cam(("su destino yace bajo su luna", -.4), "rennala", "Rennala", dur=3.6, x=.16, y=.66, foco=(.5, .35, 1.4)),
    ban_p(("Keiber, sigue contando", -.1), ("Y Eddyson, en su quinto", -.2), "Rennala", "Ya tiene dos devotos", "rennala"),
    com(("Y Eddyson, en su quinto", 0), C_EDDY, dur=5.0),
    cam(("pide a Vyke", -.2), "vyke", "Vyke", dur=3.2, x=.84, y=.40, foco=(.5, .3, 1.4)),
    ban_p(("Eddyson, cinco veces", -.1), ("Cada comentario se lee", -.2), "Eddyson, cinco veces",
          "Midra se rindió con menos", "eddyson"),
    ban_p(("Cada comentario se lee", -.1), ("En el canal tienes", -.2), "Cada comentario se lee",
          "Y con ellos se decide lo que viene", "se lee"),
    carr(COLECCION, ("En el canal tienes", -.2), ("Suscríbete, que vamos por", 0), MARCAS_COLECCION, titulo="La colección"),
    puesto(("Suscríbete, que vamos por", 0), "Suscríbete", "Rumbo a los 2 000", dur=3.4),
    ban_p(("en Crónicas de Tamriel", -.3), ("Y la próxima vez que entres", -.2), "Nuestro canal hermano",
          "Crónicas de Tamriel · Skyrim", "tamriel"),
    ban_p(("Y la próxima vez que entres", -.1), ("Y la próxima vez que entres|fin", .8), "Si una voz te pide que te marches",
          "Márchate", "marchate"),
]

# ---------------------------------------------------------------- MG NUEVOS (R48; mg_er, 10-dic-2026)
MG_NUEVOS = [
    # gancho: la puerta, tus huellas que no paran y los tres avisos (intro_1)
    mg(E.tres_avisos(remate="Y tú sigues caminando"), ("Te lo dice tres veces", -.3), ("Lo que había al final", -.2),
       ["Que te marches", "Que no te acerques", "Que la locura brota", "Sigues caminando", ("Sigues caminando", .7)],
       "mg tres avisos (gancho)", y=.48),
    # p4b: la receta del ciego (le falta un ojo)
    mg(E.receta_ciega(ingredientes=(("Piedra espiritual", None), ("Uva hinchada", _G("uva_hinchada"))),
                      resultado=("Llama frenética emergente", _G("llama_emergente")), remate="Un ojo. Lo pones tú.",
                      titulo="Manual de artesano lunático"),
       ("Y ahora, lo tuyo: para", -.3), ("Aldo nos escribió", -.3),
       ["un criado al que la llama", "te pide una piedra espiritual", "Y una Uva hinchada", "tienes que poner tú un ojo",
        "No se encuentra. Se cosecha", "Del racimo que cosechaste"], "mg receta ciega", y=.48),
    # p3b: el espadón que abre púas por dentro
    mg(E.espadon_interior(icono=_G("espadon_maldicion"), remate="Desde el interior"),
       ("Desde el interior. Le clavaron", -.3), ("Por eso, cuando lo encuentras", -.1),   # 10-dic: 072 = Midra con la estaca, a la vista
       ["Le clavaron una espada", "que abre púas por dentro", ("y lo dejaron vivo", -.3), ("y lo dejaron vivo", .5),
        ("Por eso, cuando lo encuentras", -1.0)], "mg espadon interior", y=.48),
    # p2b: la línea que en español no aparece
    mg(E.linea_perdida(RECUERDO_3), ("En español, el texto solo dice", -.3), ("Nanaya le pidió que aguantara", -.3),
       ["En español, el texto solo dice", "terminan con una línea más", "en la versión española no aparece",
        "Si jugaste en español"], "mg linea perdida", y=.46),
    # p1d: callback de los tres avisos (te pidió tres veces; la llama nace delante de ti)
    mg(E.tres_avisos(titulo="Te lo pidió tres veces", remate="Y tú no te fuiste"), ("Te pidió tres veces", -.3),
       ("Y encima, a ti te pagan", -.3),
       ["Te pidió tres veces", ("Te pidió tres veces", .6), ("Te pidió tres veces", 1.2), "nació delante de ti",
        "porque tú no te fuiste"], "mg tres avisos (callback)", y=.48),
]
FX += MG_NUEVOS

FX = [d for d in FX if d]
# ---------------------------------------------------------------- TOMAS 3D del Kit Atlas (atlas/final/<n>.mp4 = render + HUD)
_LUGARES = {"T1_casa": "Casa parroquial de Midra", "T2_ancianos": "Bosque del abismo", "T3_manuales": "Casa parroquial de Midra", "T4_jori": "Catacumbas de Luz Oscura / Jori", "T5_fila": "Entrada de la casa parroquial"}   # lo llena la sesión del Atlas para el chequeo «lo nombrado se ve»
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
FX = TOMAS + FX   # las tomas van debajo de las pegatinas/MG que caigan encima

if FALTAN:
    print("efectos.py: pantallas que aún no existen (cubiertas con su alternativa):", " ".join(sorted(set(FALTAN))))
