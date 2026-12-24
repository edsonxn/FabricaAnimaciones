# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «15 cosas que haces MAL al subir de NIVEL en Skyrim» (SECUENCIA YT, Crónicas de Tamriel, 24-dic-2026).
REGLA DE ORO (tes_secretos_40) + receta de tes_builds_trampa: pegatinas variadas, tarjetas com_<id> con el id que va JUNTO a
cada nombre en el guion (§R74), UNA por puesto (dos en p7: un solo chiste), y 6 MG NUEVOS (R48) en nucleo/mg_tes.py:
  inerte (GANCHO y n.º 1: la habilidad sube, la cifra no) · monton (89 platos = 1 venta) · clases (velas que se apagan) ·
  solo_base (la cuchilla) · esfuerzo (muralla de 33 bloques) · relleno (las tres barras).
Del kit vuelve solo barras (datos nuevos). Ventanas del Atlas (atlas/_lista.json, Gavilán): dentro solo el aviso del número (y=.13).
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


def aviso(en, n, titulo, dur=3.0, y=.13):
    return dict(tipo="mg", fn=T.mision(f"Error · número {n}", titulo), en=en, dur=dur, y=y, sale=.4,
                nombre="aviso " + titulo, ver=1.4)


def mg(fn, de, a, marcas, nombre, y=.52, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


# ---------------------------------------------------------------- comentarios (≤ 10 días, ninguno usado antes; R46 + guion.py)
C_ROBE, C_USUARIO, C_HAROLD = "Ugyj4gBlYe41YTvkoH94AaABAg", "UgzU-FnenLP0HA7CcAx4AaABAg", "UgwzZMb1jwHCDzLPjxB4AaABAg"
C_JOHAN, C_EON, C_ROMEDI = "UgxXWiAAvyExv5KfbjJ4AaABAg", "Ugy7NQU8ANwanjm5XId4AaABAg", "UgxJ-Erp11Bx9MKU6A54AaABAg"
C_RONALD, C_MAGIC, C_APOCRIFO = "UgyMIN27Vk5uQdYeBjl4AaABAg", "UgxutMUuo9_DO7hlEbR4AaABAg", "UgzTA_OBXh5pgqH9z9l4AaABAg"

FX = [
    # ================= GANCHO (intro_0-2; Atlas at_gancho en intro_3)
    mg(T.inerte("Una habilidad de Skyrim, de 15 a 100", 25, None, (15, 100), remate=("NI UN PUNTO MÁS DE DAÑO", 3), etiqueta="Tu habilidad"),
       "En Skyrim hay una habilidad", ("Hay un entrenador que te cobra", -.1),
       [("En Skyrim hay una habilidad", 0), "que puedes subir de quince", ("y tus ataques", -.1), "ni un punto más"], "inerte gancho", y=.50),
    ficha("Hay un entrenador que te cobra", "El entrenador fantasma", "Cobra · da la clase · *no te sube nada*", "Error del juego · número 6",
          dur=4.4, rojo=True, x=.74),
    ficha("Y hay una curación completa", "La curación que tiras", "Una *completa* por cada nivel", "Número 3", dur=4.6, x=.26),
    mis("Hoy, quince cosas", "Sin mods · sin consola", "15 errores al subir de nivel", dur=5.0, y=.30),
    mis("Y quédate hasta el número uno", "El número uno", "Cien horas entrenando para nada", dur=4.6, y=.30),

    # ================= 15 · VENDER DE GOLPE
    aviso("Número quince. Vender todo", 15, "Vender todo de golpe", dur=2.6),
    mg(T.monton("Elocuencia: 89 platos para Belethor", 89, i_todo=0, i_uno=1, i_fin=2),
       "Le vendes a Belethor", ("Belethor vendería a su hermana", -.1),
       [("en un solo montón", -.6), "Véndelos de uno en uno", ("ochenta y nueve#2", .3)], "monton platos", y=.50),
    cam(("Belethor vendería a su hermana", .1), "belethor", "Belethor", dur=4.6, x=.16, y=.62, tam=340),

    # ================= 14 · CURARTE CON LA VIDA LLENA
    aviso("Número catorce. Curarte", 14, "Curarte con la vida llena", dur=2.8),
    ficha("Tus hechizos de curación solo enseñan", "Curarte con la barra llena", "Experiencia: *cero*", "Restauración", dur=6.0, rojo=True),
    ficha("La fragua quema", "La fragua de Carrera Blanca", "Te *quema* · te curas · la habilidad *sube*", "La Forja del Cielo no quema", dur=5.4,
          x=.26),
    mis("La medicina nórdica es así", "Medicina nórdica", "Paso uno: préndete fuego", dur=3.0, y=.80),

    # ================= 13 · INVOCAR AL AIRE (Atlas at_p13)
    aviso("Número trece. Invocar", 13, "Invocar al aire", dur=2.6),
    pv(("El cangrejo no te quiere matar", .1), "cangrejo", "Profesor de Conjuración", dur=4.6, x=.22, y=.56, tam=440, marco="pergamino"),

    # ================= 12 · ABRIR CERRADURAS LEGENDARIA (Atlas at_p12)
    aviso("Número doce. Hacer legendaria", 12, "Abrir cerraduras legendaria", dur=3.4),
    ficha("En este canal te dijimos", "Nos corregimos", "Legendarias: las que ya no uses · *esta no*", "Abrir cerraduras", dur=7.0, rojo=True),
    pv(("Eres el único ladrón", .1), "ganzua", "Se buscan candados nuevos", dur=4.8, x=.24, y=.60, tam=460, marco="estampilla"),

    # ================= 11 · MEZCLAR ARMADURA (Atlas at_p11)
    aviso("Número once. Mezclar", 11, "Mezclar ligera y pesada", dur=2.8),
    pv(("Casco de acero", .1), "casco_acero", "Casco de acero: pesada", dur=4.6, x=.19, y=.54, tam=440, marco="polaroid"),
    pv(("botas de cuero", .1), "botas_cuero", "Botas de cuero: ligera", dur=4.2, x=.81, y=.54, tam=440, marco="rasgado"),
    ficha("Y cuantas más piezas del mismo tipo", "Cuatro piezas iguales", "Enseñan *más* que tres", "En cada golpe que recibes", dur=5.6),
    pv(("El gigante cobra poco", .1), "gigante", "Tu profesor de armadura", dur=4.6, x=.82, y=.54, tam=440, marco="naipe"),

    # ================= 10 · SIGILO CON ARCO
    aviso("Número diez. Subir Sigilo", 10, "Sigilo con el arco", dur=2.8),
    mg(T.barras("Sigilo: experiencia por ataque furtivo", [(P("arco"), "Con el arco", 1, 0, T.HUESO), (P("daga_hierro"), "Cuerpo a cuerpo", 12, 1, T.ORO)],
                remate=("DOCE VECES MÁS", 2)),
       "Una flecha por la espalda", ("Y es una cantidad fija", -.1),
       [("Una flecha por la espalda", .2), "Pero un ataque furtivo", ("te da doce veces", .5)], "barras sigilo", y=.48),
    rel(("una daga daédrica", -.1), "daga_daedrica", "Daga daédrica", "Misma experiencia", dur=4.0, x=.22, y=.50, tam=420),
    rel(("que una de hierro", -.1), "daga_hierro", "Daga de hierro", "Misma experiencia", dur=3.4, x=.78, y=.50, tam=420),
    ficha("el bandido dormido enseña menos", "Bandido dormido", "Enseña *menos*: no cuenta como enemigo", "Un señor en su cama", dur=6.4, x=.74),
    pv(("el bandido dormido enseña menos", .5), "bandido_dormido", "Bandido dormido", dur=5.8, x=.25, y=.50, tam=560, marco="monitor"),
    com("Robe Firius está platinando", C_ROBE, dur=6.4, x=.30, y=.30),

    # ================= 9 · FORJAR COSAS GRANDES (Atlas at_p9, si va)
    aviso("Número nueve. Forjar", 9, "Forjar cosas grandes", dur=2.8),
    pv(("Y mejor que la daga es el anillo", .6), "anillo_oro", "2 anillos por lingote", dur=8.0, x=.82, y=.42, tam=480, marco="museo"),
    ficha("Lo que no da nada es fundir", "Fundir y curtir", "Experiencia de Herrería: *cero*", "Aunque fundas la mina entera", dur=6.0, rojo=True),
    com("Este video lo pidió Un Usuario Más", C_USUARIO, dur=8.0, x=.30, y=.30),
    rel(("Tú, bisutería", -.1), "anillo_oro", "Anillo de oro", "Bisutería para la guerra", dur=3.6, x=.78, y=.50, tam=400),

    # ================= 8 · EL MISMO SEGUIDOR (Atlas at_p8)
    aviso("Número ocho. Llevar siempre", 8, "Siempre el mismo seguidor", dur=2.8),
    cam(("Tu seguidor sube de nivel contigo", .1), "lydia", "Lydia", dur=5.0, x=.16, y=.62, tam=330, foco=(.5, .12, 3.0)),
    com("Harold llegó aquí por casualidad", C_HAROLD, dur=7.4, x=.30, y=.32),
    cam(("J'zargo siempre decía", .1), "jzargo", "J'zargo", dur=6.0, x=.17, y=.60, tam=360, foco=(.5, .10, 3.2)),

    # ================= 7 · POCIONES BARATAS (Atlas at_p7)
    aviso("Número siete. Hacer pociones", 7, "Pociones baratas", dur=2.8),
    ficha("Alquimia no aprende por cantidad", "Alquimia", "No aprende por cantidad: aprende por *precio*", dur=5.6),
    rel(("las huevas de salmón", -.1), "huevas", "Huevas de salmón", "Hearthfire · más del doble que el gigante", dur=7.0, x=.78, y=.50, tam=420),
    com("Ronald dice que esta voz", C_RONALD, dur=11.0, x=.30, y=.26),
    com("Y Magic pregunta", C_MAGIC, dur=5.4, x=.66, y=.60),
    mis("Cuando se pongan de acuerdo", "1940 · 2027", "Pónganse de acuerdo en el siglo", dur=4.6, y=.80),

    # ================= 6 · ENTRENADORES (Atlas at_p6)
    aviso("Número seis. Olvidarte", 6, "Olvidarte de los entrenadores", dur=2.8),
    mg(T.clases("Entrenadores: cinco clases por nivel", remate=("NO SE GUARDAN", 2)),
       "Cada nivel te da cinco clases", ("Los maestros te llevan hasta noventa", -.1),
       [("Cada nivel te da cinco clases", 0), "Si subes sin usarlas", "no se guardan"], "clases velas", y=.50),
    ficha("Si la habilidad está justo a cero", "Habilidad al 0 % de progreso", "Pagas, gastas la clase y *a veces no sube*", "Error del juego", dur=7.0,
          rojo=True),
    ficha("Dale un par de usos antes de pagar", "El arreglo", "Úsala *un par de veces* antes de pagar", dur=4.2, x=.26),
    com("Johan acaba de empezar", C_JOHAN, dur=5.6, x=.30, y=.30),
    ficha("tu Elocuencia no rebaja", "Elocuencia", "Rebaja en las clases: *ninguna*", dur=3.8, y=.47),

    # ================= 5 · TU MEJOR ESPADA
    aviso("Número cinco. Entrenar", 5, "Entrenar con tu mejor espada", dur=2.8),
    mg(T.solo_base("Tu espada perfecta", P("espada_daedrica_h"), "Espada daédrica", 14, [("Afilada", 10, 0), ("Fuego", 13, 1), ("Ventajas", 14, 2)], 3,
                   remate=("PEGA MÁS, ENSEÑA IGUAL", 4)),
       "La mejoraste en la piedra de afilar", ("Y es peor", -.1),
       [("en la piedra de afilar", -.3), "le pusiste fuego", "tienes todas las ventajas", "La experiencia sale del daño base", "no cuenta"], "solo_base espada", y=.50),
    ficha("Ni los ataques de poder", "Ataque de poder", "Pega más · enseña *lo mismo*", dur=4.4),
    com("Eon se va a hacer un khajiita", C_EON, dur=9.0, x=.32, y=.36, tam=820),
    ficha("Así que para entrenar", "Para entrenar", "Espada *buena*, sin afilar y sin encantar", dur=5.2, x=.26),

    # ================= 4 · LA MISMA HABILIDAD
    aviso("Número cuatro. Exprimir", 4, "Exprimir la misma habilidad", dur=2.8, y=.24),
    mg(T.esfuerzo("Una subida de habilidad", ("De 15 a 16", 16), ("De 90 a 91", 91), 33, remate=("33 VECES EL TRABAJO · MENOS DE 6 VECES EL PREMIO", 2)),
       "Pasar de quince a dieciséis", ("Si estás atascado de nivel", -.1),
       [("Pasar de quince a dieciséis", .6), "treinta y tres veces más uso", "por menos de seis veces"], "esfuerzo muralla", y=.50),
    ficha("Levanta esa habilidad", "La abandonada en 20", "Sube *antes* tu nivel que la que tienes en 90", dur=4.6, y=.47),
    ficha("Tienes la espada en cien", "Boletín de notas", "A una mano: *100* · Alteración: *15*", "No hizo la tarea", dur=6.0, rojo=True, x=.24, y=.62),
    com("Apócrifo dice que", C_APOCRIFO, dur=9.0, x=.30, y=.30),

    # ================= CAMPAÑA
    mis("Somos ocho mil doscientos cuarenta", "Somos 8 240", "Camino de diez mil", dur=3.8, y=.30),
    ficha("Y de cada siete personas", "6 de cada 7", "Ven esto y *no están suscritas*", dur=4.4),
    mis("Suscribirte no te sube", "Es gratis", "Suscríbete", dur=4.6, y=.30),

    # ================= 3 · SUBIR EN CUANTO AVISA
    aviso("Número tres. Subir", 3, "Subir en cuanto te avisa", dur=2.8, y=.24),
    mg(T.relleno("Al subir de nivel", 1, remate=("TAMBIÉN EN MITAD DE UN COMBATE", 2)),
       "Al subir de nivel, la salud", ("Y no hay prisa", -.1),
       [("Al subir de nivel, la salud", 0), "se llenan enteros", "en mitad de un combate"], "relleno barras", y=.50),
    ficha("Y no hay prisa", "El nivel se guarda", "Sin peso · *sin caducar*", "Hasta que abras el menú", dur=6.2),
    ficha("Te levantas entero", "Subir de nivel", "Salud *completa* · +10 de salud máxima", "La mejor poción del juego", dur=4.4, x=.26),
    mis("Pero nunca a alguien curarse", "El dragón", "Se curó por méritos propios", dur=3.6, y=.80),

    # ================= 2 · EMPEZAR DE CERO
    aviso("Número dos. Empezar", 2, "Empezar de cero", dur=2.8, y=.24),
    rel(("hay un libro negro", -.1), "suenos_vigilia", "Libro negro: Sueños en vigilia", "Templo de Miraak · Solstheim", dur=5.0, x=.76, y=.50, tam=520),
    ficha("Por un alma de dragón", "1 alma de dragón", "Vacías *un árbol* · recuperas *todos* sus puntos", "Sin bajar la habilidad", dur=7.6, x=.26),
    rel(("Y Miraak, al morir", .1), "miraak", "Miraak", "Deja por lo menos 6 almas", dur=5.0, x=.78, y=.40, tam=480),
    ficha("Lo único que no te devuelve", "Para siempre", "Salud, magia y aguante: *no se devuelven*", dur=6.0, rojo=True, x=.26),
    cam(("Hermaeus Mora, el dios", .1), "hermaeus", "Atención al cliente", dur=6.4, x=.17, y=.60, tam=340, foco=(.5, .5, 1.1)),

    # ================= 1 · DESTRUCCIÓN
    aviso("Y el número uno. Subir Destrucción", 1, "Subir Destrucción por el daño", dur=3.4),
    rel(("Tu proyectil ígneo hace", -.1), "proyectil_igneo", "Proyectil ígneo", "Habilidad 100: 25 de daño", dur=4.0, x=.78, y=.50, tam=440),
    mg(T.inerte("Destrucción: de 15 a 100", 25, None, (15, 100), coste=(36, 24, 2), remate=("EL DAÑO NO SE MUEVE", 3)),
       "El mismo proyectil ígneo", ("Con las espadas no pasa", -.1),
       [("El mismo proyectil ígneo", 0), ("El mismo proyectil ígneo", .8), "Subir Destrucción solo abarata", "El daño no se mueve"], "inerte destrucción", y=.50),
    ficha("cada nivel de A una mano", "A una mano", "+0,5 % de daño por *cada nivel*", "Con las espadas sí", dur=4.8),
    mg(T.barras("Daño de un hechizo de fuego", [(P("proyectil_igneo"), "Proyectil ígneo", 25, 0, T.HUESO), (None, "Con las dos ventajas", 37.5, 1, T.HUESO),
                                               (None, "Hechizo de nivel experto", 60, 2, T.ORO)]),
       "El daño está en otra parte", ("Y lanzar con las dos manos", -.1),
       [("El daño está en otra parte", .3), "que suman la mitad", "a los sesenta"], "barras hechizos", y=.48),
    ficha("Y lanzar con las dos manos", "Hechizo doble", "Magia: ×2,8 · experiencia: *la misma*", dur=7.0, rojo=True, x=.26),
    mis("lo único que destruye", "Escuela de Destrucción", "Solo destruye el precio", dur=3.2, y=.80),

    # ================= CIERRE
    mis("¿Cuál de estas estabas haciendo?", "Tu turno", "¿Cuál de las quince hacías?", dur=4.6, y=.14),
    com("Un saludo a Romedi", C_ROMEDI, dur=5.0, x=.225, y=.32),
    mis("Suscríbete, que vamos", "Camino de diez mil", "Suscríbete", dur=2.8, y=.30),
    pv(("Radio Yermo, nuestro canal", -.1), "radio_yermo", "Radio Yermo · canal hermano", dur=5.0, x=.74, y=.52, tam=420, marco="monitor"),
    mis("Nos vemos en Tamriel", "Crónicas de Tamriel", "Nos vemos en Tamriel", dur=3.0, y=.80),
]

# ---- SFX del JUEGO (nucleo/datos/sfx_juego/skyrim; lo que la voz cuenta que pasa, §R17)
PISTAS = [dict(sfx="mision_completada", en=e, vol=.20) for e in (
    "Número quince", "Número catorce", "Número trece", "Número doce", "Número once", "Número diez", "Número nueve", "Número ocho", "Número siete",
    "Número seis", "Número cinco", "Número cuatro", "Número tres", "Número dos")]
PISTAS += [dict(sfx="mision_iniciada", en="Y el número uno", vol=.22),
           dict(sfx="subir_nivel", en=("se llenan enteros", .0), vol=.34),
           dict(sfx="subir_nivel", en=("subes de nivel. Te levantas", .0), vol=.28),
           dict(sfx="mision_completada", en="Nos vemos en Tamriel", vol=.20)]
# SONIDO DE LAS TOMAS 3D (24-dic): iban mudas y un mazazo sin sonido no se perdona. (toma, s LOCAL del golpe, sonido, vol); piezas de la
# biblioteca (sfx/, sin gasto). Se resta el pico de cada audio para que el golpe caiga en su cuadro. Bajitos: la voz manda.
_PICO = dict(mazazo=.49, metal=.03, forja=.03, fuego=.38, cerrojo=.08, portal=.18, sanacion=.4, grieta=.03, piedra=.15, sello=.14, candado=.02,
             monedas=.1, pocion=.31, daga=.14)
_SON = [("at_gancho", 28.3, [(.2, "piedra", .22), (4.3, "piedra", .22), (6.55, "piedra", .24), (14.4, "sello", .30)]),
        ("at_p14", 84.6, [(.2, "piedra", .15), (3.3, "fuego", .19), (8.1, "sanacion", .30)]),
        ("at_p13a", 106.3, [(.2, "piedra", .2), (5.4, "portal", .34), (10.5, "portal", .25)]),
        ("at_p13b", 125.3, [(4.3, "metal", .26), (5.07, "metal", .26), (5.85, "metal", .26), (6.64, "metal", .26)]),
        ("at_p12", 154.0, [(.2, "piedra", .2), (1.95, "cerrojo", .42), (5.98, "candado", 1.4), (9.45, "candado", 1.4), (15.0, "candado", .8), (16.6, "monedas", .22)]),
        ("at_p11", 201.5, [(3.03, "mazazo", .16), (6.21, "mazazo", .16), (12.92, "mazazo", .12), (12.92, "metal", .28)]),
        ("at_p10", 229.4, [(4.47 + .322 * k, "metal", .18 + .006 * k) for k in range(0, 12, 2)] + [(8.93, "sello", .34), (12.1, "daga", .20)]),
        ("at_p9", 281.8, [(.2, "piedra", .2), (5.75, "fuego", .19), (7.69, "forja", .24), (9.2, "fuego", .19), (11.04, "forja", .28), (19.05, "monedas", .20)]),
        ("at_p8b", 379.4, [(8.99, "grieta", 1.1), (12.48, "grieta", 1.0)]),
        ("at_p7", 427.6, [(5.4, "pocion", .24), (7.4, "pocion", .28), (13.95, "fuego", .17)]),
        ("at_p6", 495.2, [(2.7, "forja", .18), (6.34, "sanacion", .20), (10.35, "portal", .24)])]
PISTAS += [dict(sfx=_n, en=round(_t0 + _s - _PICO[_n], 3), vol=round(_v, 3)) for _t, _t0, _ev in _SON for _s, _n, _v in _ev]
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
_TL = _json.load(open(_LA, encoding="utf-8")) if os.path.exists(_LA) else []
if isinstance(_TL, dict):   # {id: [de, a]} → lista con su mp4
    _TL = [dict(id=_i, de=_v[0], a=_v[1], mp4=f"videos/tes_nivel_mal/atlas/render/{_i}.mp4") for _i, _v in _TL.items()]
_TL.sort(key=lambda x: x["de"])
# U13: VENTANAS de clip real dentro de una toma (atlas/tomas/_ventanas.json, Gavilán): ahí se ve el clip del beat y la toma se
# retoma con `desde`; fundido .3 en cada ventana.
_VENT = os.path.join(_AQUI, "atlas", "tomas", "_ventanas.json")
VENTANAS = _json.load(open(_VENT, encoding="utf-8")) if os.path.exists(_VENT) else {}
# Solo las tomas que el Gavilán avisó como APROBADAS (revisor aparte §R78); un mp4 en render/ sin aviso puede ser de prueba.
APROBADAS = {"at_gancho", "at_p13a", "at_p13b", "at_p12", "at_p9", "at_p8a", "at_p8b", "at_p11", "at_p7", "at_p14", "at_p10", "at_p6"}   # se llena con los avisos del Gavilán (atlas/PLAN.md)
# mis efectos que sobran cuando la toma Atlas de ese tramo está aprobada (python _choques.py)
_QUITA = {"at_gancho": ["Y quédate hasta el número uno"], "at_p14": ["La fragua quema"],
          "at_p10": ["Una flecha por la espalda", "una daga daédrica", "que una de hierro"]}
_FUERA = {a for t in APROBADAS for a in _QUITA.get(t, [])}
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
