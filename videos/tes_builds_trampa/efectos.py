# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «10 BUILDS de Skyrim tan rotas que parecen TRAMPA» (SECUENCIA YT, Crónicas de Tamriel, 18-dic-2026).
REGLA DE ORO (tes_secretos_40) + receta de tes_parejas_nunca: pegatinas variadas (peg_anim, reliquia, camafeo), tarjetas
com_<id> con el id que va JUNTO a cada nombre en el guion (§R74), UNA por puesto, y 4 MG NUEVOS de este video (R48) en
nucleo/mg_tes.py:
  build (ficha de build: raza + ranuras de runas + contador) · suma_mal (velocímetro del error de suma ×3,05) ·
  filtro (la lluvia de daño que cada reja corta: de 1 000 entran 6) · recarga (anillo de recarga que pierde tajadas; ciclo).
Del kit, NINGUNO de los 2 videos anteriores (parejas, recompensas): fuera votos, triangulo, dote, informe, inversion, mal_bien,
paciencia, cascada, congelado, ficha_oculta, fijacion, multiplicador, niveles, nota, versiones. Vuelven barras y tope (con
datos nuevos). Ventanas del Atlas (atlas/_lista.json, Gavilán): dentro solo el aviso del número (y=.13); NADA de Atlas desde
el 70 %.
    fx --seco  ·  FAB_FX_FINAL=1 … fx hoja   (dentro de turno.py)
"""
import os

import mg_tes as T
import peg_estilos as PE

CAMARA = {}
FUNDIDO = {}

_AQUI = os.path.dirname(os.path.abspath(__file__))
_FX, _FY = .76, .30
_PEG = os.path.join(_AQUI, "pegatinas")
TEMA_PEG = "tes"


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


def aviso(en, n, titulo, dur=3.0):
    return dict(tipo="mg", fn=T.mision(f"Build · número {n}", titulo), en=en, dur=dur, y=.13, sale=.4,
                nombre="aviso " + titulo, ver=1.4)


def mg(fn, de, a, marcas, nombre, y=.52, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


# ---------------------------------------------------------------- comentarios (≤ 10 días, ninguno usado antes; R46 + ESTADO.md)
C_MARIANO, C_POKETHOR, C_DAVI = "UgxLeE0SzPvCzhZsGy14AaABAg", "UgzYBWxDqNdCPU455jd4AaABAg", "Ugz4fzIhRNVn2e5MPpx4AaABAg"
C_REY, C_FRANCISCO, C_ARPEGIUS = "Ugx76SB8fqlgGnbtN0Z4AaABAg", "UgwiYukNM3_BGstJf3F4AaABAg", "Ugw2jd9yV4dtngHRbkN4AaABAg"
C_XAVIER, C_VIRGINIA = "UgxtBsp4RUNQQaswXiV4AaABAg", "UgwDwZrBtAeXm1Anl_Z4AaABAg"

FX = [
    # ================= GANCHO (intro_0-1; Atlas at_gancho desde intro_2) — la mejor animación del video: el error de suma
    mg(T.suma_mal("El error de suma de Skyrim", [("Ventaja 1", "Ráfaga doble · +35 %", 1.35, 0), ("Ventaja 2", "Furia elemental · ×1,7", 2.05, 1)],
                  (2.05, "Lo justo: ×2,05", 2), (3.05, "Tus espadas: ×3,05", 3)),
       "En Skyrim hay un error de suma", ("Hay un escudo que para", -.1),
       [("Juntas dos ventajas", .1), ("ventajas de velocidad", .4), "y el juego las suma mal", "tus espadas van más rápido"], "suma_mal gancho", y=.50),
    rel("Hay un escudo que para entero", "anulador", "Anulador de hechizos", "Para el aliento de un dragón", dur=3.4, x=.24, y=.52, tam=440),
    pv(("Y un hombre lobo que se transforma", .2), "anillo_hircine", "Anillo de Hircine", dur=3.6, x=.80, y=.50, tam=400, marco="vitral"),
    mis("Quédate hasta el número uno", "El número uno", "La bestia más fuerte del juego", dur=4.0, y=.30),

    # ================= 10 · EL GATO BOXEADOR (Atlas: La Ratonera en p10_2)
    aviso("Número diez. El gato boxeador", 10, "El gato boxeador", dur=3.4),
    mg(T.barras("Daño sin armas", [(None, "Puño humano", 4, 0, T.HUESO), (None, "Lo que dice el juego: ×4", 16, 1, T.GRIS),
                                    (P("khajiit"), "Garras de khajiita: ×5,5", 22, 2, T.ORO)], remate=("MENTIRA DEL JUEGO", 2)),
       "Un khajiita sin armas", ("Bajo Riften, en La Ratonera", -.1),
       [("Un khajiita sin armas", .2), "cuatro veces más que un puño humano", "pegan cinco veces y media"], "barras garras", y=.48),
    # Gavilán (18-dic): el dato de p10_3/p10_4 lo cuenta la toma at_p10 en 3D → la ficha de build va de RESUMEN en p10_5 (sin Atlas)
    mg(T.build("El gato boxeador", (P("khajiit"), "Khajiita"),
               [(P("guantes_pugil"), "Guantes del púgil", "+10 de daño en cada puñetazo", 0),
                (P("piedra_guerrero"), "Puños de acero", "El guantelete daédrico suma 18", 1),
                (P("ratonera"), "Nadie te desarma", "Ni el grito de los draugr", 2)], total=(50, "por golpe · 100 en sigilo", 3),
               remate=("LAS VENTAJAS DE «A UNA MANO» NO SUMAN", 4)),
       "Eso sí: las ventajas de A una mano", ("Número nueve. El berserker", -.2),
       [("Eso sí: las ventajas", 0), ("Eso sí: las ventajas", .5), ("Eso sí: las ventajas", 1.0), ("Eso sí: las ventajas", 1.6),
        "no sirven para los puños"], "build gato", y=.50),

    # ================= 9 · EL BERSERKER (Atlas: Túmulo de Kolbjorn en p9_2)
    aviso("Número nueve. El berserker", 9, "El berserker", dur=3.4),
    cam(("Un orco con hacha", .1), "orco", "Orco", dur=3.2, x=.16, y=.66),
    ficha("Su poder racial, la Ira del berserk", "Ira del berserk", "*Doble* de daño · recibes la *mitad*", "60 segundos · una vez al día",
          dur=5.4),
    # Gavilán: la barra de aguante que no se mueve la cuenta at_p9 en 3D (p9_3) → Limpieza va de resumen en p9_4
    ficha("Y un error que nadie arregló", "Limpieza + libro negro", "Golpea a *todos* alrededor · *30 s* sin gastar aguante",
          dur=3.6, x=.26),
    ficha("con hacha orca", "Hacha orca · Desmembramiento", "Sangrado de *8 s*: el doble que cualquier otra",
          "Error sin arreglar", dur=5.0, rojo=True),
    com("Mariano dice que casarse", C_MARIANO, dur=6.0, x=.30, y=.30),
    mis("El que pierde el tiempo es el soltero", "Dormir junto a tu pareja", "+15 % de experiencia", dur=3.6, y=.18),

    # ================= 8 · EL ARSENAL DE OBLIVION (Atlas: Fuerte Amol en p8_2)
    aviso("Número ocho. El arsenal de Oblivion", 8, "El arsenal de Oblivion", dur=3.4),
    cam(("Un bretón con Arco vinculado", .1), "breton", "Bretón", dur=3.0, x=.16, y=.66),
    rel(("Lo invocas de la nada", .1), "arco_ligado", "Arco vinculado", "100 flechas daédricas · no pesa", dur=4.0, x=.78, y=.50, tam=440),
    # Gavilán: p8_3 (cárcel/Cidhna/embajada) y p8_4 (flechas de hueso de dragón) van en at_p8 → resumen en p8_5
    mg(T.build("El arsenal de Oblivion", (P("breton"), "Bretón"),
               [(P("arco_ligado"), "Arco vinculado", "No pesa · trae 100 flechas daédricas", 0),
                (P("arco_ligado"), "Vinculación mística", "48 por disparo al nivel uno", 1),
                (P("mina_cidhna"), "Donde te lo quitan todo", "Cárcel · mina Cidhna · embajada thalmor", 2)],
               remate=("SIN PARCHE: ESPANTA A LOS NO MUERTOS", 3)),
       "Y sin el parche no oficial", ("Pokethor se ofreció", -.2),
       [("Y sin el parche no oficial", 0), ("Y sin el parche no oficial", .5), ("Y sin el parche no oficial", 1.0),
        "el arco espanta a los no muertos"], "build arsenal", y=.50),
    com("Pokethor se ofreció", C_POKETHOR, dur=7.0, x=.30, y=.30),
    mis("Apunta este en tu lista", "Rol número 21", "El preso armado", dur=3.4, y=.80),

    # ================= 7 · EL CAZADOR DEL ALBA (Atlas: Fuerte Guardia del Alba en p7_2)
    aviso("Número siete. El cazador del Alba", 7, "El cazador del Alba", dur=3.4),
    mg(T.barras("Daño base", [(None, "Arco daédrico", 19, 0, T.HUESO), (P("ballesta"), "Ballesta básica", 19, 1, T.ORO),
                               (P("ballesta"), "Ballesta enana mejorada", 22, 1, T.ORO)]),
       "Con Dawnguard llegan las ballestas", ("En el Fuerte Guardia del Alba", -.1),
       ["Con Dawnguard llegan las ballestas", "ya pega diecinueve"], "barras ballesta", y=.48),
    cam(("Gunmar te forja la ballesta", -.1), "gunmar", "Gunmar", dur=3.0, x=.84, y=.66),
    # Gavilán: las 4 dianas que caen 3 (p7_3) van en at_p7 → la ballesta se resume en el tope de p7_4
    mg(T.tope("Ballesta enana mejorada · ignora el 50 %", [("Armadura que sirve en el juego", 667, "80 %"), ("La que necesitarías", 1334, "×2")],
              tope_=667, maximo=1400, remate=("EL DOBLE DEL MÁXIMO", 1)),
       "Para aguantarla como si nada", ("Davi nos escribe desde Brasil", -.1),
       [("Para aguantarla como si nada", .1), "el doble de la armadura máxima"], "tope ballesta", y=.48),
    com("Davi nos escribe desde Brasil", C_DAVI, dur=8.0, x=.30, y=.30),
    mis("Brasil es el país que más se queda", "Obrigado, Brasil", "El país que más se queda viendo", dur=4.0, y=.80),

    # ================= 6 · EL PETRIFICADOR (Atlas: piedra ofidia p6_2 + Ahzidal p6_3)
    aviso("Número seis. El petrificador", 6, "El petrificador", dur=3.4),
    cam(("Un alto elfo con Parálisis masiva", .1), "alto_elfo", "Alto elfo", dur=3.0, x=.16, y=.66),
    rel(("el hechizo maestro de Alteración", .1), "paralisis_masiva", "Parálisis masiva", "Con Estabilidad: 22 segundos", dur=4.6,
        x=.78, y=.50, tam=440),
    ficha("Lo que nadie te dijo", "Robar a un paralizado", "Cualquier cosa · aunque marque *0 %*", "Mientras se levanta",
          dur=5.4),
    ficha("Pero dragones, autómatas", "Inmunes a la parálisis", "Dragones · autómatas · fantasmas · esqueletos",
          "Medio Skyrim", dur=5.0, rojo=True, x=.26),
    com("Rey Martillo cuenta", C_REY, dur=7.4, x=.30, y=.30),
    mis("el jarl no te da una misión", "Nivel 70 · el jarl", "Te pide protección", dur=3.4, y=.80),

    # ================= 5 · EL EJÉRCITO DEL SANGRE DE DRAGÓN (Atlas: Vigilia de Saering p5_1, piedra ritual p5_4)
    aviso("Número cinco. El ejército", 5, "El ejército del Sangre de Dragón", dur=3.6),
    mis("Y si no lo montas, no se va", "Tu dragón", "Pelea a tu lado", dur=3.4, y=.30),
    rel("Súmale a Durnehviir", "durnehviir", "Durnehviir", "Invoca a tres guerreros espectrales", dur=4.4, x=.78, y=.50, tam=460),
    pv(("Y con Aspecto de dragón", .1), "aspecto_dragon", "Aspecto de dragón", dur=5.0, x=.22, y=.50,
       tam=420, marco="pergamino"),
    ficha("Su punto débil: si un draugr", "Punto débil", "Un draugr le grita a tu dragón: *te caes al vacío*", dur=4.8,
          rojo=True),
    com("Francisco dice que nos equivocamos", C_FRANCISCO, dur=8.0, x=.30, y=.34),
    ficha("Francisco, eso no es una prueba", "Build número cero", "Sala de trucos + poción de *10 000*",
          "El experimento que todavía no hace", dur=6.4, rojo=True),

    # ================= 4 · LA VOZ
    aviso("Número cuatro. La voz", 4, "La voz", dur=3.2),
    rel("Los Barbas Grises meditan", "barbas_grises", "Los Barbas Grises", "Años entre grito y grito", dur=3.8, x=.78, y=.50, tam=440),
    mg(T.recarga("Fus Ro Dah · la espera entre gritos", 45, [("Amuleto de Talos", .2, 0), ("Bendición de Talos", .2, 1),
                                                             ("Aspecto de dragón", .2, 2)], remate=("CADA 18 SEGUNDOS", 3)),
       "Tres cosas le restan", ("Y la bendición, en su descripción", -.1),
       ["el Amuleto de Talos", "la bendición de Talos#1", "la tercera palabra", "sesenta por ciento menos"], "recarga voz", y=.50),
    ficha("Y la bendición, en su descripción", "Bendición de Talos", "La descripción dice *0 %* · resta *20 %*", "Error del texto",
          dur=8.0, rojo=True, x=.50, y=.84),     # 19-dic: abajo, tapa la línea de Heimskr del clip del altar (§R71)
    rel("Y la máscara Morokei", "morokei", "Morokei", "Debía acelerar tus gritos", dur=4.6, x=.24, y=.52, tam=440),
    rel(("viajas al pasado por Konahrik", -.1), "konahrik", "Konahrik", "Bajo el 15 % de salud: llamas y curación", dur=6.0,
        x=.78, y=.50, tam=460),
    pv(("Y con un libro negro de Solstheim", .1), "libro_negro", "Libro negro", dur=4.6, x=.22, y=.52,
       tam=440, marco="estampilla"),

    # ================= CAMPAÑA
    mis("Somos siete mil novecientos", "Faltan 2 100 para diez mil", "Suscríbete", dur=4.6, y=.30),
    com("Arpegius volvió a jugar Skyrim", C_ARPEGIUS, dur=5.0, x=.30, y=.30),
    ficha("suscribirte no es trampa", "Suscribirte", "*No es trampa* · no lo arregla ningún parche", dur=4.2),

    # ================= 3 · EL MURO
    aviso("Número tres. El muro", 3, "El muro", dur=3.2),
    rel(("El Anulador de hechizos", .1), "anulador", "Anulador de hechizos", "Recompensa de Peryite", dur=4.0, x=.78, y=.50, tam=440),
    cam(("lo ganas matando a Orchendor", .1), "orchendor", "Orchendor", dur=3.6, x=.16, y=.66),
    ficha("Al bloquear, levanta una custodia", "Custodia de 50", "Sin gastar magia · el aliento son *muchos golpes chicos*",
          "Por eso lo para entero", dur=7.0, x=.26),
    mg(T.filtro("De cada mil puntos de daño", 1000, [("Armadura al tope", "-80 %", 200, 0), ("Piel de dragón", "-80 %", 40, 1),
                                                    ("Y bloqueas", "-85 %", 6, 2)], remate=("TE ENTRAN SEIS", 3)),
       "Contra lo físico", ("Y el Fus Ro Dah de los draugr", -.1),
       ["armadura al tope", "y Piel de dragón", "Y si además bloqueas", "te entran seis"], "filtro muro", x=.40, y=.50),
    mis("ni siquiera te mueve", "Fus Ro Dah de los draugr", "Ni te mueve", dur=3.0, y=.80),
    ficha("Su punto débil: matas", "Punto débil", "Matas a velocidad de *tortuga con escudo*", "Lo que te mata: el aburrimiento",
          dur=5.4, rojo=True),
    com("Xavier nos recuerda", C_XAVIER, dur=6.0, x=.30, y=.30),
    pv(("la del corcel, para que la armadura", -.1), "corona_eterea", "Corona etérea", dur=5.0, x=.80, y=.50, tam=420,
       marco="naipe"),

    # ================= 2 · EL TORBELLINO
    aviso("Número dos. El torbellino", 2, "El torbellino", dur=3.2),
    cam(("Un guardia rojo con dos espadas", .1), "guardia_rojo", "Guardia rojo", dur=3.4, x=.16, y=.66),
    rel(("En el Cráter del Diente de Dragón", .1), "crater", "Cráter del Diente de Dragón", "El Confín · junto a un dragón", dur=4.0,
        x=.78, y=.50, tam=460),
    pv(("la primera palabra de Furia elemental", .1), "furia_elemental", "Furia elemental · ×1,7 durante 15 s", dur=4.6, x=.22,
       y=.52, tam=400),
    mg(T.suma_mal("Ráfaga doble + Furia elemental", [("Ráfaga doble", "+35 % de velocidad", 1.35, 0), ("Furia elemental", "×1,7 durante 15 s", 2.05, 0)],
                  (2.05, "Deberías: el doble", 1), (3.05, "El juego te da el triple", 2), sello="TRAMPA DEL JUEGO"),
       "Y aquí está la trampa", ("Con el amuleto y la bendición", -.1),
       ["juntas las dos", "Deberías quedarte en el doble", "El juego te da el triple"], "suma_mal torbellino", y=.50),
    mg(T.recarga("Furia elemental · con el amuleto y la bendición", 18, ciclo=(15, 3, 0)),
       "Con el amuleto y la bendición", ("Y el juego solo revisa", -.1), ["se recarga en dieciocho segundos"], "recarga ciclo", y=.50),
    ficha("Y el juego solo revisa tu mano izquierda", "Furia elemental", "Solo revisa la *mano izquierda*",
          "La derecha puede ir encantada con fuego", dur=5.6, x=.26),
    com("Virginia dice que no hagamos caso", C_VIRGINIA, dur=7.0, x=.30, y=.30),
    mis("Y el Profeta no agradece casi nada", "El Profeta", "Gracias, Virginia", dur=3.4, y=.80),

    # ================= 1 · EL LOBO DE HIRCINE
    aviso("Y el número uno. El lobo de Hircine", 1, "El lobo de Hircine", dur=3.6),
    rel(("en la Gruta del Hombre Hinchado", -.1), "gruta", "Gruta del Hombre Hinchado", "Al norte de Falkreath", dur=4.0, x=.24, y=.52,
        tam=440),
    cam(("Si te pones del lado de Sinding", .1), "sinding", "Sinding", dur=3.0, x=.84, y=.66),
    rel(("te quedas su anillo", .1), "anillo_hircine", "Anillo de Hircine", "Transformaciones ilimitadas", dur=4.2, x=.22, y=.50,
        tam=440),
    rel(("te quedas también la Piel del salvador", -.1), "piel_salvador", "Piel del salvador", "Si lo salvas y después lo matas",
        dur=3.2, x=.78, y=.50, tam=460),
    mg(T.barras("Daño del zarpazo", [(P("hircine"), "La bestia, nivel 50", 80, 0, T.HUESO), (None, "Todas las ventajas", 160, 1, T.HUESO),
                                      (P("anillo_sed"), "Anillo de sed de sangre", 240, 2, T.ORO)]),
       "Con todas las ventajas de la bestia", ("La forma dura dos minutos", -.1),
       [("Con todas las ventajas de la bestia", .2), "a ciento sesenta", "a doscientos cuarenta"], "barras zarpazo", y=.48),
    ficha("La forma dura dos minutos y medio", "Forma de bestia", "*2:30* · +30 s por cada cadáver",
          "Con el anillo: te vuelves a transformar", dur=6.4, x=.26),
    mg(T.build("Lo que la bestia conserva", (P("hircine"), "La bestia"),
               [(None, "Manto de llamas", "Te sigue quemando a todos", 0), (P("piedra_noble"), "Piel de ébano · piedra del noble", "Siguen activas", 1),
                (P("aspecto_dragon"), "Aspecto de dragón", "Escamas de dragón sobre el pelo", 2)]),
       "Lo que nadie sabe", ("Un hombre lobo en llamas", -.1),
       ["El manto de llamas", "La Piel de ébano", "Y el Aspecto de dragón"], "build bestia", y=.50),
    mis("no se le atribuyen", "Crímenes de la bestia", "No se te atribuyen", dur=3.6, y=.80),
    ficha("Y la ironía", "La ironía", "La bestia *no tiene* garras de khajiita", "El n.º 10 aquí pega menos", dur=5.4, rojo=True),

    # ================= CIERRE
    mis("Ya habíamos hecho las diez builds", "Las que se quedaron fuera", "Varias son peores", dur=4.4, y=.30),
    mis("¿Cuál es tu build?", "Tu turno", "¿Cuál de estas te parece trampa?", dur=5.0, y=.14),
    mis("Suscríbete, que vamos", "Faltan 2 100 para diez mil", "Suscríbete", dur=3.2, y=.30),
    pv(("Runa Caída, nuestro canal hermano", -.1), "runa_caida", "Runa Caída · canal hermano", dur=6.0, x=.72, y=.58, tam=420, marco="monitor"),
    ficha("es todo Elden Ring", "Runa Caída", "Todo *Elden Ring*", "Canal hermano · enlace en la descripción", dur=3.4, x=.26),
    mis("Nos vemos en Tamriel", "Crónicas de Tamriel", "Nos vemos en Tamriel", dur=3.0, y=.80),
]

# ---- SFX del JUEGO (nucleo/datos/sfx_juego/skyrim; lo que la voz cuenta que pasa, §R17)
PISTAS = [dict(sfx="mision_completada", en=e, vol=.20) for e in (
    "Número diez. El gato", "Número nueve", "Número ocho", "Número siete", "Número seis", "Número cinco", "Número cuatro", "Número tres",
    "Número dos")]
PISTAS += [dict(sfx="mision_iniciada", en="Y el número uno", vol=.22),
           dict(sfx="grito", en="tu Fus Ro Dah desintegra", vol=.30),
           dict(sfx="grito", en="Y el Fus Ro Dah de los draugr", vol=.28),
           # §R17: la voz nombra el grito → se oye (chequeo 19-dic)
           dict(sfx="grito", en=("ni el grito de los draugr", .2), vol=.24),
           dict(sfx="grito", en=("le grita a tu dragón", .2), vol=.24),
           dict(sfx="grito", en=("entre grito y grito", .2), vol=.20),
           dict(sfx="grito", en=("acelerar tus gritos", .2), vol=.20),
           dict(sfx="subir_nivel", en="ya va por encima de setenta", vol=.20),
           dict(sfx="mision_completada", en="Nos vemos en Tamriel", vol=.20)]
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

# ---- TOMAS ATLAS 3D (atlas/_lista.json, Gavilán): capa de video ABAJO de todos los FX. Cada mp4 dura exacto su ventana;
# fundido .4 s salvo que toque otra toma.
_RAIZ = os.path.dirname(os.path.dirname(_AQUI))
_LA = os.path.join(_AQUI, "atlas", "_lista.json")
_TL = sorted(_json.load(open(_LA, encoding="utf-8")), key=lambda x: x["de"]) if os.path.exists(_LA) else []
# U13: VENTANAS de clip real dentro de una toma (atlas/tomas/_ventanas.json, Gavilán): ahí se ve el clip del beat y la toma se
# retoma con `desde`; fundido .3 en cada ventana.
_VENT = os.path.join(_AQUI, "atlas", "tomas", "_ventanas.json")
VENTANAS = _json.load(open(_VENT, encoding="utf-8")) if os.path.exists(_VENT) else {}
# Solo las tomas que el Gavilán avisó como APROBADAS (revisor aparte §R78); un mp4 en render/ sin aviso puede ser de prueba.
APROBADAS = {"at_p5b", "at_p10", "at_p8", "at_p7", "at_p6", "at_gancho", "at_p9", "at_p5a"}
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
