# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «Los 20 DIÁLOGOS de Skyrim que cambian por lo que HICISTE» (SECUENCIA YT, Crónicas de Tamriel, 11-dic-2026).
REGLA DE ORO (tes_secretos_40) + receta de tes_tesoros_escondidos: pegatinas `pv()` variadas, peg_estilos (reliquia, camafeo),
mapas 2D con coordenadas UESP SOLO después del Atlas (el Kit Atlas va del gancho al 15, ≤ 30 % y nada en el último 30 %, §R64) y
4 MG NUEVOS de este video (R48), en nucleo/mg_tes.py:
  dialogo (caja de diálogo con su condición y menú de respuestas: Brynjolf, Serana, Heimskr, guardias, Delvin, Maven, Neloth,
  Constance, Galmar, Ulfric) · selector (la misma escena, distinta frase: Vulwulf, desnudo, escolta del Emperador, boda orca) ·
  curriculum (2 · Tsun en el puente). (pasaporte quedó en el kit pero no se usa: at_p18 ya hace la cédula tachada.)
Ventanas del Atlas (atlas/tomas/_lista.json): gancho 0,25-40,4 · p20 45,4-81,0 · p19 109,5-131,1 · p18 180,4-191,5 · p17 204,6-234,0 ·
p16 285,4-319,0 · p15 332,1-359,7: dentro solo el aviso del número (antes de que entre la toma) y nada grande.
    python fab.py tes_dialogos_cambian fx --seco      FAB_FX_FINAL=1 python fab.py tes_dialogos_cambian fx hoja
"""
import os

import mg_tes as T
import peg_estilos as PE

CAMARA = {}
FUNDIDO = {}

_AQUI = os.path.dirname(os.path.abspath(__file__))
_FX, _FY = .76, .30
_PEG = os.path.join(_AQUI, "pegatinas")
_MAP = os.path.join(_AQUI, "mapas")
TEMA_PEG = "tes"
TEMA_MAPA = "tes"


def P(slug):
    return os.path.join(_PEG, slug + ".png")


# ---------------------------------------------------------------- helpers (de tes_tesoros_escondidos)
def pv(en, slug, titulo, dur=4.0, x=.17, y=.62, tam=400, **anim):
    import peg_anim as PA
    fn = PA.variado(P(slug), titulo, tam, tema=TEMA_PEG, **anim)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.06, nombre="pegatina " + slug, ver=1.0)


def _pres(fn, de, a, marcas, nombre):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=.5, y=.5, sale=.06, nombre=nombre, ver=4.0)


def carr(fotos, de, a, marcas, titulo=None, marco="carta"):
    import presenta as PR
    return _pres(PR.carrusel([(P(s), n) for s, n in fotos], tema=TEMA_PEG, marco=marco, titulo=titulo), de, a, marcas, "carrusel")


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


def aviso(en, n, titulo, dur=3.0):
    return dict(tipo="mg", fn=T.mision(f"Diálogo escondido · número {n}", titulo), en=en, dur=dur, y=.13, sale=.4,
                nombre="aviso " + titulo, ver=1.4)


def mg(fn, de, a, marcas, nombre, y=.52, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


def dlg(npc, slug, linea, de, a, marcas, condicion=None, opciones=None, elegida=0, y=.62, x=.5, ancho=1560):
    """★ NUEVO (R48): la caja de diálogo con su condición, abajo para dejar ver al PNJ del clip."""
    return mg(T.dialogo(npc, P(slug), linea, condicion, opciones, elegida, ancho=ancho), de, a, marcas, "diálogo " + npc, y=y, x=x)


def mapa(img, titulo, puntos, de, a, marcas, sub, ventana=False, x=.70, y=.42, sin_sub=False, **kw):
    import mg_mapa as MP
    fn = MP.mapa(os.path.join(_MAP, img), puntos, TEMA_MAPA, titulo=titulo, sub=None if sin_sub else sub, modo="ventana" if ventana else "pantalla", **kw)
    if ventana:
        return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.35, nombre="mapa " + sub, ver=3.0)
    e = .05 if kw.get("entrada") else .5
    return dict(tipo="pantalla", fn=fn, de=de, a=a, marcas=list(marcas), entra=e, sale=e, nombre="mapa " + sub, ver=4.0)


def pt(xy, nombre, tipo, foto=None):
    return (xy[0], xy[1], nombre, tipo) + ((P(foto),) if foto else ())


# ---------------------------------------------------------------- coordenadas (mapas/skyrim.jpg; las de tes_* calibradas con UESP)
RIFTEN, VENTALIA, LUCERO = (.887, .783), (.792, .402), (.555, .198)
MARKARTH = (.105, .49)                 # escudo de la ciudad en skyrim_rejilla.jpg (_coords_uesp.CIUDADES de tes_tesoros_escondidos)

# ---------------------------------------------------------------- comentarios (≤ 10 días, ninguno usado antes; R46 + ESTADO.md)
C_SOLTECNO, C_SPATA, C_OLDMAN = "UgwSEBE9IGFjNnfWR3F4AaABAg", "UgyERxyDDHC0dq1dS_94AaABAg", "UgyEO1Tq7nAwkR6AY3h4AaABAg"
C_CESARU, C_BENJA, C_MAGO = "UgwzKS-wQTSxoHHNPUF4AaABAg", "Ugw1aaGXTeHBshMOYCd4AaABAg", "UgxPcwqqUtqmTaMnUpt4AaABAg"
C_KURAY, C_DANIEL, C_CESARG = "UgxLjP_VSjD3VWttSaR4AaABAg", "UgyDyF5RRSVox8fkfAF4AaABAg", "Ugwo9jaNN0Yu1EgsBuZ4AaABAg"
C_ENRIQUE, C_ORDEN = "UgzS-otEMM3GEAVOnE54AaABAg", "UgyO56bBSH5XnD_WJTp4AaABAg"

FX = [
    # ================= GANCHO (0-40; Atlas at_gancho 0,25-40,4: nada grande encima)
    mis("Hoy, veinte diálogos", "Crónicas de Tamriel", "20 diálogos que cambian por lo que hiciste", dur=4.2, y=.80),

    # ================= 20 · HADVAR (Atlas at_p20 45,4-81,0)
    aviso("Número veinte", 20, "Hadvar sabe de dónde vienes", dur=4.6),
    ficha("El Imperio tiene presupuesto", "Lista de presos de Helgen", "Tu nombre: *no aparece* · tu ejecución: *sigue en pie*",
          "Hadvar la lee en voz alta", dur=5.4, rojo=True),
    cam("Soltecno nos contó", "hadvar", "Hadvar", dur=3.4, x=.16, y=.70),
    com(("Soltecno nos contó", .3), C_SOLTECNO, dur=7.4, x=.32, y=.32),
    mis("Soltecno, aquí tienes nueve más", "Para tu próxima partida", "Diez razas · diez frases", dur=3.6, y=.80),

    # ================= 19 · BRYNJOLF (Atlas at_p19 109,5-131,1)
    aviso("Número diecinueve", 19, "Brynjolf te cuenta las monedas", dur=3.8),
    dlg("Brynjolf", "brynjolf", "¿Estás loco? ¡Esto no es la Hermandad Oscura! Aquí no matamos a nadie, nunca.",
        "Y si en ese primer encargo", ("Brynjolf no adivina nada", -.2), ["Y si en ese primer encargo", "te regaña"],
        condicion="Si matas en su encargo"),
    mis("Brynjolf no adivina nada", "Gremio de Ladrones", "Auditoría antes del robo", dur=4.4, y=.30),

    # ================= 18 · EL NÓRDICO DE LA ABEJA Y EL AGUIJÓN (Atlas at_p18 180,4-191,5)
    aviso("Número dieciocho", 18, "El nórdico que te quita la patria", dur=3.6),
    pv("En La Abeja y el Aguijón", "abeja_aguijon", "La Abeja y el Aguijón", dur=3.6, x=.80, y=.30, tam=380, marco="carta"),
    # ★ NUEVO (R48) · selector: la misma posada, distinta frase según tu raza
    mg(T.selector("Vulwulf Nieve Calzada · según tu raza",
                  [("Nórdico", "¡Un hermano! Confío en que le estés plantando cara al Imperio.", 0),
                   ("Imperial", "Sé breve; solo aguanto tu peste un rato.", 1)], retrato=P("vulwulf")),
       "Si eres nórdico, te abraza", ("Lo escondido", -.3), ["Si eres nórdico, te abraza", "Si eres imperial"], "selector Vulwulf",
       y=.62),
    # (la cédula NÓRDICO → VAMPIRO ya la cuenta at_p18 hasta 191,5: aquí solo el remate, sin repetir la forma; §R58)
    mis(("Te muerde un vampiro, y Skyrim", .6), "Trámites para dejar de ser nórdico", "Cero · ni una ventanilla", dur=6.0, y=.30),

    # ================= 17 · AELA (Atlas at_p17 204,6-234,0)
    aviso("Número diecisiete", 17, "Aela no quiere curarse", dur=3.6),
    ficha("Es la única del Círculo", "Aela la Cazadora", "Licantropía: *la quiere* · cura: *no, gracias*", "El Círculo de los Compañeros",
          dur=5.6),

    # ================= CRÍTICA 1 (Oldmandan) + gracias (Spatandeacero)
    com("Spatandeacero dice", C_SPATA, dur=6.0, x=.30, y=.32),
    com("Oldmandan nos escribió", C_OLDMAN, dur=7.6, x=.32, y=.32),
    mis("con la misma estructura", "Oldmandan · repertorio", "5 insultos · 1 sola plantilla", dur=4.0, y=.30),
    cam("Hasta Nazeem tiene más variedad", "nazeem", "Nazeem", dur=3.6, x=.16, y=.70),
    mis("Tu comentario no trae ni una", "Frases comprobables en su comentario", "Cero", dur=3.6, y=.30),

    # ================= 16 · ISRAN (Atlas at_p16 285,4-319,0)
    aviso("Número dieciséis", 16, "Isran y el pequeño accidente", dur=3.8),
    mis(("El hombre que caza vampiros", .1), "Fuerte de la Guardia del Alba", "«Un pequeño accidente»", dur=6.0, y=.30),
    cam(("El hombre que caza vampiros", .3), "isran", "Isran", dur=5.6, x=.16, y=.70),

    # ================= 15 · HARKON (Atlas at_p15 332,1-359,7)
    aviso("Número quince", 15, "Harkon, el vampiro esnob", dur=3.6),
    ficha("El esnobismo vampírico existe", "Vampirismo de cueva", "Para Harkon: *de imitación* · el de su sangre: *el auténtico*",
          "Castillo Volkihar", dur=6.2),
    cam(("El esnobismo vampírico existe", .4), "harkon", "Harkon", dur=5.4, x=.16, y=.70),

    # ================= 14 · SERANA
    aviso("Número catorce", 14, "Serana te pregunta si estás casado", dur=3.4),
    pv("Frente al Castillo Volkihar", "castillo_volkihar", "Castillo Volkihar", dur=3.8, x=.80, y=.32, tam=420, marco="pergamino"),
    dlg("Serana", "serana", "¿Te sientes solo? ¿Hay gente en tu vida?", "Y en un momento te pregunta", ("Y Serana se lo cree", -.1),
        ["Si no lo estás", "Y en un momento te pregunta", "aparece una opción"],
        condicion="Si no estás casado",
        opciones=["Háblame de tu familia.", "Estoy casado. (Mentira)", "No, no hay nadie."], elegida=1),
    mis("Y Serana se lo cree", "Serana", "«Oh, ni lo sabía. ¿Es un hogar feliz?»", dur=5.0, y=.30),
    mis("El juego registra que le mentiste", "Queda en el registro", "Le mentiste a una vampira de miles de años", dur=5.2, y=.80),
    com("César preguntó", C_CESARU, dur=7.0, x=.24, y=.20, tam=640),
    cam(("Serana no es una de ellas", -.2), "serana", "Serana", dur=4.0, x=.84, y=.70),

    # ================= 13 · HEIMSKR
    aviso("Número trece", 13, "Heimskr confiesa", dur=3.0),
    pv("Heimskr predica a gritos", "heimskr", "Heimskr", dur=4.0, x=.80, y=.36, tam=360, marco="carta"),
    dlg("Heimskr", "heimskr", "Oh, sí, muchas veces. Pero el gran Talos fue mi guardián. De no ser por Talos, y unos modestos sobornos "
        "a los carceleros adecuados, no estaría hoy ante ti, resplandeciente en mi fe.",
        "Y si le preguntas si los imperiales", ("Fe inquebrantable", -.2),
        ["Pero si los Capas de la Tormenta", "Oh, sí, muchas veces"], condicion="Si los Capas toman Carrera Blanca", y=.60),
    ficha("Fe inquebrantable", "La fe de Heimskr", "Protección: *Talos* · refuerzo: *sobornos a los carceleros*", "Carrera Blanca",
          dur=4.6),

    # ================= 12 · DESNUDO
    aviso("Número doce", 12, "Paseas desnudo", dur=3.0),
    mis("Quítate la ropa en un pueblo", "Una frase por cada tipo de voz", "Los vecinos opinan", dur=3.6, y=.30),
    mg(T.selector("Paseas desnudo · cada voz su frase",
                  [("Borracho", "O estoy borracho, o vas desnudo, o puede que sean las dos cosas a la vez.", 0),
                   ("Niños", "¡Desnudo! ¡Desnudo, desnudo, desnudo!", 1),
                   ("Comandante", "Ponte algo de ropa, maldito idiota.", 2),
                   ("Elfo oscuro", "No eres tan atractivo como te crees.", 3)]),
       "El borracho", ("Benjamín nos dice", -.3), ["El borracho", "Los niños", "Y un comandante", "Te hace una crítica estética"],
       "selector desnudo", y=.64),
    com("Benjamín nos dice", C_BENJA, dur=6.4, x=.32, y=.32),
    mis("Benjamín, camina, pero vestido", "Consejo del canal", "Camina, pero vestido", dur=3.4, y=.80),

    # ================= 11 · AEGISBANE (Muiri vive en Markarth; Alain y el martillo, de Ventalia)
    aviso("Número once", 11, "El guardia que resuelve un caso cerrado", dur=3.4),
    cam("Muiri te pide", "muiri", "Muiri · Markarth", dur=3.6, x=.16, y=.70),
    mapa("skyrim.jpg", "Un encargo de la Hermandad",
         [pt(MARKARTH, "Markarth · Muiri", "inicio", "muiri"), pt(VENTALIA, "Ventalia · el martillo", "meta", "alain")],
         ("Muiri te pide", 1.2), ("Quédatelo", -.2), ["matar a Alain", "Alain lleva encima un martillo"], "De Markarth a Ventalia",
         ventana=True, ancho=1100, x=.66, y=.44, sin_sub=True),
    rel("Quédatelo", "aegisbane", "Aegisbane", "Reliquia del clan Shatter-Shield", dur=2.4, x=.24, y=.30, tam=440),
    dlg("Guardia de Ventalia", "guardia_ventalia", "Ese martillo es la reliquia del clan. Lo último que supe es que lo robaron un par de "
        "estafadores. Alain y... Muiri. Sí.", "Los guardias lo reconocen", ("El guardia acaba de resolver", .4),
        ["Quédatelo", "Ese martillo"], condicion="Si llevas Aegisbane"),
    mis(("El guardia acaba de resolver", .4), "Caso del martillo robado", "Resuelto · tú ya lo habías cerrado", dur=5.4, y=.30),

    # ================= 10 · DELVIN
    aviso("Número diez", 10, "Delvin y los amigos de todas partes", dur=3.4),
    cam("te toca hablar con Delvin", "delvin", "Delvin Mallory", dur=3.4, x=.16, y=.64),
    dlg("Delvin Mallory", "delvin", "Ya veo. Pues vaya, estás haciendo amigos por todas partes, ¿no es así? ¿Y qué tal le va a la buena "
        "de Astrid últimamente? Dile que pase un día, y nos tomamos algo.", "Y Delvin entiende", ("Y es que Delvin y Astrid", .3),
        ["Si eres del Gremio de Ladrones", "Ya veo"], condicion="Si eres del Gremio y de la Hermandad", y=.60),
    cam("Y es que Delvin y Astrid", "astrid", "Astrid", dur=3.8, x=.84, y=.70),
    mis("El crimen organizado de Skyrim", "Crimen organizado de Skyrim", "Oficina pequeña · todos se deben favores", dur=5.4, y=.30),

    # ================= 9 · LA ARMADURA DE LA ESCOLTA
    aviso("Número nueve", 9, "La armadura del Emperador", dur=3.4),
    pv("la Penitus Oculatus", "penitus", "Penitus Oculatus", dur=3.0, x=.80, y=.26, tam=380, marco="carta"),
    mg(T.selector("Los guardias y la armadura de la escolta",
                  [("Antes del asesinato", "¿Eres de la escolta del Emperador? No te envidio el trabajo.", 0),
                   ("Después", "¿Eres de la escolta del Emperador? No eres muy bueno en tu trabajo, ¿verdad?", 1),
                   ("En Soledad", "Espera, te conozco. Entraste en la Torre del Emperador, justo antes de que mataran a su doble.", 2)],
                  retrato=P("emperador"), nota=("Al que mataste tú", 3)),
       "los guardias te dicen", ("Y técnicamente", .2), ["los guardias te dicen", "Después del asesinato", "Y en Soledad hay otra",
                                                         "Al que mataste tú"], "selector escolta", y=.60),
    mis("Y técnicamente, el guardia tiene razón", "Veredicto", "El guardia tiene razón", dur=3.4, y=.30),

    # ================= CRÍTICA 2 (Mago Dragón)
    com("Mago Dragón nos escribió", C_MAGO, dur=7.0, x=.30, y=.32),
    mis("nos dejaste cinco comentarios seguidos", "Mago Dragón · ese mismo día", "5 comentarios seguidos", dur=4.0, y=.30),
    mis("ya sabemos quién lleva la cuenta", "Quién se arde con los comentarios", "Ya sabemos quién lleva la cuenta", dur=3.6, y=.80),

    # ================= 8 · EL SANTUARIO DE LUCERO DEL ALBA
    aviso("Número ocho", 8, "Las obras del santuario", dur=3.4),
    mapa("skyrim.jpg", "Obras en el santuario",
         [pt(RIFTEN, "Riften · Delvin", "inicio", "delvin"), pt(LUCERO, "Lucero del Alba", "meta", "santuario_lucero")],
         "puedes pagar a Delvin", ("Y Delvin se emociona", -.2), ["reformar el santuario", "Entrada secreta"], "De Riften a Lucero del Alba",
         ventana=True, ancho=1100, x=.66, y=.44, sin_sub=True),
    dlg("Delvin Mallory", "delvin", "Esa es la Hermandad que conozco y quiero. ¿Esto es por trabajo, o es por placer? Bueno, qué más da, "
        "ya me encargo yo.", "Y Delvin se emociona", ("Mientras, en el pueblo", -.2), ["Y Delvin se emociona", "Esa es la Hermandad"]),
    dlg("Guardia de Lucero del Alba", "guardia_ventalia", "Ha entrado y salido mucha gente por esa puerta. Y se oyen ruidos; yo diría "
        "que son obras, pero eso sería una locura, ¿verdad?", "un guardia mira la puerta negra", ("Los asesinos más temidos", -.2),
        ["Mientras, en el pueblo", "Ha entrado y salido"], condicion="Si reformas el santuario", y=.60),
    ficha("Los asesinos más temidos", "Reforma del santuario", "Contratista: *Delvin Mallory* · cámara de tortura: *5000 monedas*",
          "Lucero del Alba", dur=5.6),

    # ================= CAMPAÑA
    mis("Por cada suscriptor que ve este canal", "Por cada suscriptor que nos ve", "Más de 6 que aún no lo son", dur=5.4, y=.30),
    mis("Somos más de siete mil", "Crónicas de Tamriel", "De 7 690 a 10 000", dur=4.6, y=.30),

    # ================= 7 · MAVEN
    aviso("Número siete", 7, "Maven te nombra thane", dur=3.4),
    cam("Casi todos conocen a Maven", "maven", "Maven Espino Negro", dur=4.0, x=.16, y=.70),
    dlg("Maven Espino Negro", "maven", "Si crees que puedes robarme el trono ganándote al pueblo, te equivocas. Pero como no me convendría "
        "hacerte desaparecer, prefiero tenerte de mi lado.", "te nombra thane, a su manera", ("El único nombramiento", -.2),
        ["si el Imperio se queda con la Grieta", "Si crees que puedes"], condicion="Si el Imperio gana la Grieta", y=.60),
    mis("El único nombramiento de Skyrim", "Thane de la Grieta", "Amenaza de muerte incluida", dur=5.0, y=.30),
    com("Kuray nos contó", C_KURAY, dur=7.0, x=.32, y=.32),

    # ================= 6 · NELOTH
    aviso("Número seis", 6, "Neloth y el Archimago", dur=3.4),
    pv("en su torre de Tel Mithryn", "tel_mithryn", "Tel Mithryn · Solstheim", dur=3.8, x=.80, y=.32, tam=420, marco="pergamino"),
    dlg("Neloth", "neloth", "¿Hibernalia? ¿Ese colegito que se está cayendo al Mar de los Fantasmas? Recuperaste el Bastón de Magnus. "
        "Impresionante. Talvas terminará su aprendizaje en un par de décadas. Ven a verme entonces.",
        "Si ya eres Archimago", ("Eres la máxima autoridad", -.2), ["Si ya eres Archimago", "Ese colegito"],
        condicion="Si ya eres Archimago", y=.60),
    mis("Neloth te pone en lista de espera", "Lista de espera de Neloth", "1.º Talvas, su becario · 2.º el Archimago", dur=5.0, y=.30),
    cam(("Detrás de su becario", -.3), "talvas", "Talvas", dur=3.4, x=.84, y=.70),
    com("Daniel nos sigue", C_DANIEL, dur=7.4, x=.32, y=.32),

    # ================= 5 · LA BODA ORCA
    aviso("Número cinco", 5, "La boda orca", dur=3.0),
    pv("en el Templo de Mara", "templo_mara", "Templo de Mara · Riften", dur=3.8, x=.80, y=.32, tam=420, marco="carta"),
    mg(T.selector("Tu pareja orca, en el Templo de Mara",
                  [("Antes de la boda", "Nunca pensé que me casaría bajo un dios nórdico. Pero contigo, se siente bien.", 0),
                   ("En la boda", "Esta ceremonia es muy distinta a una boda orca: aquí corre mucha menos sangre.", 1)],
                  retrato=P("ghorbash"), nota=("Lo dice con nostalgia", 2)),
       "Antes de la boda te dice", ("César García", -.3), ["Antes de la boda", "Y en la boda", "Lo dice con nostalgia"],
       "selector boda orca", y=.60),
    com("César García nos contó", C_CESARG, dur=6.6, x=.32, y=.32),
    cam("se casó con Rigel", "rigel", "Rigel Brazo Fuerte", dur=4.4, x=.84, y=.70),

    # ================= 4 · EL GUARDIA ENFERMO
    aviso("Número cuatro", 4, "El guardia que estaba enfermo", dur=3.2),
    mis("Pero puedes denunciarla", "Otra forma de terminar", "Denuncias a la Hermandad Oscura", dur=3.8, y=.30),
    dlg("Guardia", "guardia_soledad", "Sabes, yo podría haber entrado en ese santuario y acabar con todos. Pero ese día estaba... enfermo.",
        "Y otro te cuenta", ("La flecha en la rodilla", -.2), ["Pero puedes denunciarla", "Sabes, yo podría"],
        condicion="Si destruyes la Hermandad"),
    mis("La flecha en la rodilla tiene un primo", "Excusas de guardia", "Flecha en la rodilla · resfriado oportuno", dur=5.0, y=.30),

    # ================= 3 · CONSTANCE
    dict(aviso("Número tres", 3, "«Soy asesino»", dur=3.0), y=.40),
    cam("tiene que matar a Grelod", "grelod", "Grelod la Amable", dur=3.8, x=.16, y=.70),
    pv("Luego Constance", "orfanato", "Orfanato de Riften", dur=3.6, x=.80, y=.32, tam=400, marco="carta"),
    dlg("Constance Michel", "constance", "¿Qué? ¿Qué clase de broma es esta? No me hagas perder el tiempo. Vuelve cuando quieras hablarlo "
        "en serio.", "Y las respuestas dependen", ("Dile que eres Sangre de dragón", -.2),
        ["y si eres de la Hermandad, asesino", "Dile que eres asesino", "Y las respuestas dependen"],
        condicion="Si eres de la Hermandad", opciones=["Soy Sangre de dragón.", "Soy aventurero.", "Soy asesino."], elegida=2),
    mis("Dile que eres Sangre de dragón", "Constance Michel", "«¡Por Shor, lo dices en serio!»", dur=4.6, y=.30),
    mis("El único requisito para adoptar", "Requisito para adoptar en Riften", "Que alguien asesine a la directora", dur=5.0, y=.80),

    # ================= 2 · TSUN
    aviso("Número dos", 2, "Tsun te pide el currículum", dur=3.0),
    pv("Tsun guarda el puente", "sala_valor", "Salón del Valor · Sovngarde", dur=4.0, x=.80, y=.32, tam=420, marco="pergamino"),
    # ★ NUEVO (R48) · curriculum: la solicitud que Tsun palomea… y rompe
    mg(T.curriculum("Solicitud para cruzar el puente", P("tsun"),
                    [("Sangre de dragón", 0), ("Heraldo de los Compañeros", 1), ("Archimago", 2),
                     ("Escucha de la Hermandad Oscura", 3), ("Ruiseñor del Gremio de Ladrones", 4)],
                    rechazo=(4, "Rechazado", 5), remate=("Shor no te conoce", 6)),
       "Además de Sangre de dragón", ("Y el número uno", -.4),
       ["Además de Sangre de dragón", "Heraldo de los Compañeros", "Archimago", "Escucha de la Hermandad", "o Ruiseñor del Gremio",
        "te lo rompe en la cara", "Shor no te conoce"], "currículum Tsun", y=.52),

    # ================= 1 · GALMAR Y ULFRIC EN SOVNGARDE
    aviso("Y el número uno", 1, "Los que mataste te esperan en Sovngarde", dur=4.4),
    mis("ganas la guerra del lado del Imperio", "Batalla de Ventalia", "Mueren Ulfric y Galmar", dur=4.4, y=.40),
    pv("Y cuando llegas a Sovngarde", "sovngarde", "Sovngarde", dur=3.6, x=.80, y=.32, tam=440, marco="pergamino"),
    dlg("Galmar Puño de Piedra", "galmar_cara", "Sangre de dragón, ¿hasta en la muerte me sigues los pasos? Maldito sea tu nombre por todos los "
        "hijos de Skyrim.", "Galmar te reconoce", ("Ulfric, en cambio", -.2), ["ganas la guerra del lado del Imperio", "Sangre de dragón, ¿hasta"],
        condicion="Si los mataste en la guerra"),
    dlg("Ulfric Capa de la Tormenta", "ulfric", "Y así, en la muerte, demasiado tarde, aprendo la verdad: alimentado por la guerra, creció "
        "el poder de Alduin.", "Ulfric, en cambio", ("Pero cuando derrotas a Alduin", -.2), ["Ulfric, en cambio", "Y así, en la muerte"],
        y=.66),
    dlg("Galmar Puño de Piedra", "galmar_cara", "En vida fuimos enemigos, pero la eternidad es demasiado larga para guardar rencor. Héroe de los "
        "nórdicos te nombro, Sangre de dragón.", "Pero cuando derrotas a Alduin", ("Ulfric descubre en el más allá", -.2),
        ["Pero cuando derrotas a Alduin", "En vida fuimos enemigos"], condicion="Tras derrotar a Alduin"),
    mis("te perdona esa misma tarde", "Rencor eterno de Galmar", "Duró una tarde", dur=4.4, y=.30),

    # ================= CIERRE
    carr([("hadvar", "20 · Hadvar"), ("galmar_cara", "1 · Galmar")], "Este es el top", ("Cuántas habías oído", -.2),
         ["De la carreta de Helgen", "al puente de Sovngarde"], titulo="De Helgen a Sovngarde"),
    mis("Déjalo en los comentarios", "Tu turno", "¿Cuántas habías oído?", dur=4.4, y=.14),
    com("Y Enrique pide", C_ENRIQUE, dur=4.6, x=.30, y=.30),
    com("y La Orden doce", C_ORDEN, dur=5.4, x=.36, y=.56),
    mis("Suscríbete, que vamos", "Faltan 2 310 para diez mil", "Suscríbete", dur=3.2, y=.30),
    pv("Radio Yermo, nuestro canal hermano", "radio_yermo", "Radio Yermo · canal hermano", dur=6.0, x=.72, y=.50, tam=520, marco="monitor"),
    ficha("es todo Fallout", "Radio Yermo", "Todo *Fallout*", "Canal hermano · enlace en la descripción", dur=4.4, x=.26),
    mis("Nos vemos en Tamriel", "Crónicas de Tamriel", "Nos vemos en Tamriel", dur=3.0, y=.30),
]

# ---- SFX del JUEGO (copiados de nucleo/datos/sfx_juego/skyrim a sfx/) y de la biblioteca (lo que la voz cuenta que pasa)
PISTAS = [dict(sfx="mision_completada", en=e, vol=.20) for e in (
    "Número veinte", "Número diecinueve", "Número dieciocho", "Número diecisiete", "Número dieciséis", "Número quince", "Número catorce",
    "Número trece", "Número doce", "Número once", "Número diez", "Número nueve", "Número ocho", "Número siete", "Número seis",
    "Número cinco", "Número cuatro", "Número tres", "Número dos")]
PISTAS += [dict(sfx="lugar_descubierto", en=e, vol=.22) for e in (
    "En La Abeja y el Aguijón", "Llegas al Fuerte de la Guardia del Alba", "en su torre de Tel Mithryn", "Y cuando llegas a Sovngarde")]
PISTAS += [dict(sfx="monedas", en="Con quinientas monedas o más", vol=.26),
           dict(sfx="monedas", en="unos modestos sobornos", vol=.22),
           dict(sfx="monedas", en="la de cinco mil monedas", vol=.24),
           dict(sfx="obras", en="Y se oyen ruidos", vol=.30),
           dict(sfx="grito", en="Y un comandante te grita", vol=.20),
           dict(sfx="subir_nivel", en="Y el número uno. Los enemigos", vol=.24),
           dict(sfx="mision_iniciada", en="se abre una misión que solo existe para ti", vol=.22),
           dict(sfx="mision_completada", en="Este es el top", vol=.22)]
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

# ---- TOMAS ATLAS 3D (atlas/_lista.json, sesión atlas-dialogos): capa de video ABAJO de todos los FX. Cada mp4 dura exacto su ventana;
# fundido .4 s salvo que toque otra toma.
_RAIZ = os.path.dirname(os.path.dirname(_AQUI))
_LA = os.path.join(_AQUI, "atlas", "_lista.json")
_TL = sorted(_json.load(open(_LA, encoding="utf-8")), key=lambda x: x["de"]) if os.path.exists(_LA) else []
TOMAS = []
for _i, _x in enumerate(_TL):
    _en = 0.0 if _i and _TL[_i - 1]["a"] > _x["de"] - .05 else .4
    _sa = 0.0 if _i + 1 < len(_TL) and _TL[_i + 1]["de"] < _x["a"] + .05 else .4
    TOMAS.append(dict(tipo="video", ruta=os.path.join(_RAIZ, _x["mp4"]), de=_x["de"], a=_x["a"], desde=0.0, entra=_en, sale=_sa,
                      nombre="toma 3D " + _x["id"]))
FX = TOMAS + FX
