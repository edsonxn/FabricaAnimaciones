# -*- coding: utf-8 -*-
"""PROMESAS VISUALES (R33/R34/R35) de fo_mojave_despues — copiado de wow_bandas_9dic/_promesas.py y adaptado (3-dic-2026):
  - promesas.md: PROMESAS EXPLÍCITAS (cada frase donde la voz describe o manda ver algo concreto: personaje, lugar, objeto,
    suceso, número) con el segundo EXACTO del fragmento, el beat (clip scene-NNN), lo que la capa enseña en ese momento y el
    veredicto mirado a mano (VISTO) + la tabla frase por frase.
  - previews/promesas_NN.jpg: el cuadro real (clip + capa de efectos) de cada promesa explícita en su segundo (12 por hoja).
  - escenas.md + previews/escenas_NN.jpg: los SUCESOS que la voz cuenta (R35) con tres cuadros seguidos (t, t+1, t+2) para
    ver si hay movimiento, y cuánto cambia el cuadro (dif. media de píxeles).
    python _promesas.py            (desde la carpeta del video)   ·   python _promesas.py --md   (solo los .md, sin cuadros)
Ventanas de las tomas 3D T7-T11 (otro hilo): lo que cae dentro sale «pendiente toma Tn» (no se arregla aquí)."""
import os
import sys

import cv2
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "nucleo"))
sys.path.insert(0, AQUI)   # el efectos.py del video, no nucleo/efectos.py

import json  # noqa: E402

import secuencia_fx as SF  # noqa: E402

capa = SF.cargar()
S = capa.S
tl = json.load(open("timeline.json", encoding="utf-8"))
FRASES = [(f["key"], f["t0"], f["t1"], f["texto"]) for e in tl["escenas"] for f in e["frases"]]
WORDS = {f["key"]: f["words"] for e in tl["escenas"] for f in e["frases"]}
mmss = lambda t: f"{int(t // 60)}:{t % 60:04.1f}"

PENDIENTES = {}   # 3-dic 16:50: T7-T11 ya renderizadas e integradas; sus 8 promesas (71, 72, 79, 80, 99, 130, 131, 138) miradas a mano en el cuadro final


def pendiente(t):
    return next((n for n, (a, b) in PENDIENTES.items() if a <= t < b), None)


def t_de(key, frag):
    """Segundo GLOBAL de la primera palabra de `frag` dentro de la frase `key` (la voz ya transcrita en timeline.json)."""
    ws = WORDS[key]
    pal = [SF._norm(w["w"]) for w in ws]
    ag = [w for w in (SF._norm(x) for x in frag.split()) if w]
    for i in range(len(pal) - len(ag) + 1):
        if all(pal[i + j] == ag[j] for j in range(len(ag))):
            return ws[i]["s"]
    raise SystemExit(f"_promesas: la frase {key} no dice «{frag}»")


def que_se_ve(t0, t1, con_rango=False):
    """FX visibles durante [t0, t1) (sin el fondo de marca)."""
    out = []
    for d in capa.fx:
        if d["tipo"] in ("mg", "pantalla", "imagen", "video") and d["de"] < t1 and d["a"] > t0:
            n = d.get("nombre") or d["tipo"]
            if d["tipo"] == "imagen":
                n = "tooltip/ficha de interfaz"
            out.append((n, d) if con_rango else n)
    if not con_rango:
        out += [f"rótulo «{r['texto']}»" for r in capa.rot if r["de"] < t1 and r["a"] > t0]
    return out


# PROMESAS EXPLÍCITAS: (frase, fragmento literal de la voz, qué debe enseñarlo, clave en lo que enseña la capa).
# clave «clip» = lo enseña el clip del beat (se mira en la hoja: veredicto en VISTO). Claves con «|» = cualquiera vale.
EXPL = [
    ("intro_0", "con vista al Strip", "clip del Strip de noche", "clip"),
    ("intro_1", "la RNC, la Legión de César", "tragaperras de los cuatro finales", "tragaperras"),
    ("intro_2", "la serie de Prime Video volvió", "toma T1 (el Mojave de los cuatro)", "toma 3d t1"),
    ("intro_4", "Una capital borrada por una bomba", "la bomba sobre Shady Sands (serie)", "c1_caida"),
    ("intro_4", "Un robot que pasó diez años", "Víctor con la cara", "c5_victor"),
    ("intro_4", "Y una nota de César", "el Legado (serie)", "c13_legado"),
    ("linea_0", "le disparan al Mensajero en Goodsprings", "Benny en el cementerio (cinemática)", "clip"),
    ("linea_0", "la Segunda Batalla de la Presa Hoover", "la batalla de la presa", "clip"),
    ("linea_1", "La segunda temporada de la serie pasa en julio", "regla de fechas 2281 → 2296", "escala fechas"),
    ("linea_1", "ni Fallout cuatro ni Fallout setenta y seis", "aviso: Fallout 4 y 76, cero", "fallout 4 y 76"),
    ("linea_2", "está rehaciendo New Vegas", "portada de New Vegas · REMAKE", "i_fnv"),
    ("c1_1", "Shady Sands es la capital de la RNC", "toma T2 (Shady Sands al oeste)", "toma 3d t2"),
    ("c1_2", "Hank MacLean manda al centro", "Hank MacLean con la cara", "c1_hank"),
    ("c1_2", "a un caravanero con la mente controlada", "el caravanero / la bomba (serie)", "clip"),
    ("c1_2", "mete a su hijo en un refrigerador", "Maximus niño junto al refrigerador (serie)", "clip"),
    ("c1_2", "es Maximus", "Maximus con la cara", "c1_maximus"),
    ("c1_3", "Una pizarra del Refugio cuatro", "tragaperras de las fechas", "tragaperras fechas"),
    ("c1_3", "Todd Howard dijo", "Todd Howard con la cara", "c1_todd"),
    ("c1_3", "el Necrófago dice que pasó", "el Necrófago con la cara", "c1_necrofago"),
    ("c1_4", "Orion nos escribió", "tarjeta del comentario", "com_"),
    ("c1_4", "la Guía de supervivencia del Yermo", "la Guía de supervivencia", "c1_guia"),
    ("c1_5", "en el Campamento McCarran", "el Campamento McCarran", "clip"),
    ("c1_5", "el jefe de científicos de la RNC", "Hildern con la cara", "c1_hildern"),
    ("c1_5", "pasaría hambre hacia dos mil", "objetivo: hambre hacia 2291", "hambre"),
    ("c2_1", "En su mejor final, la RNC", "escala de la RNC", "escala rnc"),
    ("c2_2", "el Campamento Golf está abandonado", "el Campamento Golf", "clip|c2_golf"),
    ("c2_2", "cerca de Primm queda un puesto", "toma T3 (el puesto de Primm)", "toma 3d t3"),
    ("c2_3", "el Necrófago vende su posición", "toma T3 (diana + Lucy)", "toma 3d t3"),
    ("c2_4", "un ranger veterano dispara", "el ranger veterano (cara) + clip del disparo", "c2_ranger"),
    ("c2_4", "desde el techo del Silver Rush", "el Silver Rush", "c2_silver_rush"),
    ("c2_4", "entra una columna de la RNC", "la RNC marchando (serie)", "clip"),
    ("c2_4", "con Rodríguez al frente", "Rodríguez con la cara", "c2_rodriguez"),
    ("c2_5", "Freeside ya tiene oficina", "Freeside", "c2_freeside"),
    ("c2_5", "un cartel que ofrece viales", "terminal de los créditos", "terminal"),
    ("c3_1", "los Securitrones del señor House", "un securitrón", "c3_securitron"),
    ("c3_1", "adentro todo brillaba", "el Strip iluminado", "c3_strip"),
    ("c3_2", "esos Securitrones están hechos pedazos", "securitrones destrozados (serie)", "clip"),
    ("c3_2", "junto a Reyes de Freeside", "los Reyes", "c3_reyes"),
    ("c3_2", "el Strip está vacío e irradiado", "el Strip vacío (serie) + aviso", "strip · 2296"),
    ("c3_2", "de Gomorra sale una garra mortal", "Gomorra + la garra mortal", "c3_gomorra"),
    ("c3_3", "En el Atomic Wrangler, el cantinero", "toma T4 (Wrangler, Jeff)", "toma 3d t4"),
    ("c3_3", "otro cambio de gerencia", "toma T4 (gerencias)", "toma 3d t4"),
    ("c3_4", "alguien las soltó sobre Las Vegas", "objetivo: ¿quién soltó las garras?", "soltó las garras"),
    ("c3_5", "Mauri nos escribió", "tarjeta del comentario", "com_"),
    ("c3_5", "date una vuelta por Quarry Junction", "Quarry Junction", "c3_quarry"),
    ("c4_1", "New Vegas les daba siete finales", "Papá Khan con la cara", "c4_papakhan"),
    ("c4_2", "una banda de Khan ocupa Novac", "Novac", "c4_novac"),
    ("c4_2", "cuelga al Necrófago en la alberca", "el Necrófago colgado en la alberca (serie)", "clip"),
    ("c4_3", "Lucy les dispara desde la boca", "Dinky + Lucy disparando", "c4_dinky"),
    ("c4_3", "donde Boone esperaba", "Boone con la cara", "c4_boone"),
    ("c4_4", "como las cucarachas, siempre sobreviven", "toma T5 (Khan y Novac)", "toma 3d t5"),
    ("c5_1", "Víctor es el Securitrón vaquero", "Víctor (cara + clip)", "c5_victor"),
    ("c5_2", "aparece en el Campamento Golf", "Víctor", "clip"),
    ("c5_2", "me pasé los últimos diez años", "holocinta con la cita", "holocinta"),
    ("c5_3", "hay Securitrones destrozados por todos lados", "securitrones destrozados (serie)", "clip"),
    ("c5_3", "Víctor saluda a Cooper Howard", "Cooper Howard con la cara", "c5_cooper"),
    ("c5_3", "en el Lucky treinta y ocho", "el Lucky 38", "c5_lucky38"),
    ("c5_4", "Y Justin Theroux", "Justin Theroux con la cara", "c5_theroux"),
    ("c6_1", "en ese cementerio", "el cementerio de Goodsprings", "c6_cementerio"),
    ("c6_1", "cuando Benny le dispara", "Benny (cara) + el disparo", "c6_benny"),
    ("c6_1", "y despiertas en la casa", "toma T6 (tumba → casa de Mitchell)", "toma 3d t6"),
    ("c6_2", "Goodsprings no sale ni una vez", "aviso: Goodsprings 0", "goodsprings"),
    ("c6_2", "Primm sí, en los créditos", "Primm", "c6_primm|clip"),   # 4-dic: Primm se ve en el clip de los créditos (beat 055)
    ("c6_2", "el Bison Steve, el Mojave Express", "botín de los créditos", "botín"),
    ("c6_3", "Un guiño a Primm Slim", "Primm Slim", "c6_slim"),
    ("c6_4", "el Goodsprings de verdad existe", "Goodsprings, Nevada", "c6_goodsprings"),
    ("c6_4", "Walton Goggins", "Walton Goggins con la cara", "c6_goggins"),
    ("c6_4", "y Aaron Moten", "Aaron Moten con la cara", "c6_moten"),
    ("c7_1", "luz y agua para el Mojave", "la presa Hoover", "c7_presa"),
    ("c7_1", "La Segunda Batalla tiene cuatro desenlaces", "terminal de los cuatro desenlaces", "terminal"),
    ("c7_2", "La presa solo aparece en un cartel borroso", "cartel + bola de nieve (toma T7)", "toma 3d t7"),
    ("c7_3", "Lo más cerca es el Campamento McCarran", "McCarran en los créditos (toma T7)", "toma 3d t7"),
    ("c7_4", "de las seis turbinas solo funcionan cuatro", "turbinas (pegatina + rejilla 4/6)", "c7_turbinas|rejilla"),
    ("c7_4", "los legionarios llevan máscara", "legionario enmascarado", "c7_legionario"),
    ("c8_1", "el búnker de Hidden Valley", "Hidden Valley", "c8_hidden"),
    ("c8_1", "después de perder Helios One", "Helios One", "c8_helios"),
    ("c8_1", "enterrado bajo los escombros", "escala de la Hermandad", "escala hermandad"),
    ("c8_2", "Ni un paladín", "escala: NI UN PALADÍN", "escala hermandad"),
    ("c8_3", "La Hermandad desentierra el Área", "Área 51 (toma T8)", "toma 3d t8"),
    ("c8_4", "con un dirigible derribado", "el dirigible (toma T8)", "toma 3d t8"),
    ("c8_5", "Un oyente nos escribió", "tarjeta del comentario", "com_"),
    ("c8_5", "cómo un niño de Fallout tres llegó a Elder", "Arthur Maxson con la cara", "c8_maxson"),
    ("c8_6", "por qué el Área cincuenta y uno", "el Área 51 (serie)", "c8_area51"),
    ("c8_6", "Josh Sawyer, el director", "Josh Sawyer con la cara", "c8_sawyer"),
    ("c8_6", "ya estaban en Mothership Zeta", "Mothership Zeta", "c8_zeta"),
    ("c9_1", "Los Boomers", "los Boomers", "c9_boomers"),
    ("c9_1", "se les ve volar", "el bombardero de los Boomers volando", "clip"),
    ("c9_2", "Los Seguidores del Apocalipsis", "los Seguidores", "c9_seguidores"),
    ("c9_2", "un niño llamado Edward Sallow", "César (Edward Sallow) con la cara", "c13_cesar"),
    ("c9_3", "Servibot, el robot", "Servibot (Sí Señor)", "c9_servibot"),
    ("c9_4", "Lo contrario de Cristian", "tarjeta del comentario", "com_"),
    ("c9_5", "el gran desaparecido: el Mensajero", "el Mensajero", "c9_mensajero"),
    ("c9_5", "Quince diapositivas finales", "antes/después del Mensajero", "antes/después el mensajero"),
    ("c9_6", "el camino del Mensajero había llegado", "objetivo con la frase final", "camino del mensajero"),
    ("c10_1", "Joshua Graham, el Hombre Quemado", "Joshua Graham con la cara", "c10_graham"),
    ("c10_1", "Ulysses y la Divisoria", "Ulysses con la cara", "c10_ulysses"),
    ("c10_1", "El Gran Vacío", "el Gran Vacío", "c10_gran_vacio"),
    ("c10_1", "La Sierra Madre", "la Sierra Madre", "c10_sierra"),
    ("c10_2", "el mapa de un tal Quintus", "el mapa de Quintus (toma T9)", "toma 3d t9"),
    ("c10_3", "Joseph nos felicitó", "tarjeta del comentario", "com_"),
    ("c10_3", "un mapa de fondo, unos segundos", "aviso MAPA DE QUINTUS", "mapa de quintus"),
    ("c10_4", "De Joshua Graham solo hay fotos", "Joshua Graham + aviso del rodaje", "rodaje"),
    ("c11_1", "el Refugio veintiuno es un hotel", "el Refugio 21", "c11_refugio21"),
    ("c11_1", "Sarah Weintraub te avisa", "Sarah Weintraub con la cara", "c11_weintraub"),
    ("c11_2", "el letrero de Refugio veintiuno Hotel", "antes/después del Refugio 21", "antes/después refugio 21"),
    ("c11_3", "una bóveda de gestión de Vault-Tec", "la bóveda de Vault-Tec (serie)", "c11_boveda"),
    ("c11_3", "a media milla de profundidad", "contador: media milla", "contador"),
    ("c11_4", "Ahí trabaja Hank MacLean", "Hank MacLean con la cara", "c1_hank"),
    ("c11_4", "le lavan el cerebro a Biff", "Biff con la cara", "c2_biff|c11_biff_lavado"),
    ("c11_4", "las cápsulas vacías de Barb", "Barb con la cara", "c11_barb"),
    ("c11_4", "y Janey Howard", "Janey con la cara", "c11_janey"),
    ("c11_4", "Colorado fue buena idea", "aviso: la postal", "la postal"),
    ("c11_5", "Guanaguaro se fijó", "tarjeta del comentario", "com_"),
    ("c11_5", "el veintidós, el de las plantas", "el Refugio 22", "c11_refugio22"),
    ("c11_5", "las plantas te atacan", "las plantas del Refugio 22 atacando", "clip"),
    ("subs_1", "De cada cien personas", "botín de audiencia", "botín"),
    ("subs_1", "más rato que Víctor", "Víctor con la cara", "c5_victor"),
    ("c12_1", "los Remanentes del Enclave", "los Remanentes", "c12_remanentes"),
    ("c12_2", "el Enclave es el que paga todo", "el Enclave", "c12_vertibird"),
    ("c12_2", "en las Montañas Rocosas", "aviso: Montañas Rocosas", "rocosas"),
    ("c12_3", "House revela quién las soltó", "House IA con la cara", "c14_house_ia"),
    ("c12_3", "los inversores. El Enclave", "objetivo cumplido", "soltó las garras"),
    ("c12_4", "en una iglesia de adobe", "la iglesia de adobe (serie)", "clip"),
    ("c12_4", "un supermutante encapuchado", "el supermutante encapuchado (serie)", "c12_mutante"),
    ("c12_5", "es la de Ron Perlman", "Ron Perlman con la cara", "c12_perlman"),
    ("c12_5", "te dice que la guerra nunca cambia", "aviso «La guerra nunca cambia»", "guerra nunca cambia"),
    ("c13_1", "si César sobrevive", "César con la cara", "c13_cesar"),
    ("c13_1", "el Legado se corona", "el Legado con la cara", "c13_legado|c13_lanius"),
    ("c13_1", "el sucesor: Lanius", "Lanius", "c13_lanius"),
    ("c13_2", "La Legión está en guerra civil", "dos Césares (toma T10)", "toma 3d t10"),
    ("c13_3", "el esqueleto de Edward Sallow", "el esqueleto con la nota (toma T10)", "toma 3d t10"),
    ("c13_4", "el Legado que interpreta Macaulay Culkin", "el Legado con la cara", "c13_legado"),
    ("c13_4", "yo soy César, yo soy la Legión", "holocinta con la nota", "holocinta"),
    ("c13_5", "el Legado se come la nota", "el Legado se come la nota (serie)", "clip"),
    ("c13_5", "se proclama César", "objetivo: proclamarse César", "proclamarse"),
    ("c13_6", "Hertt nos dijo", "tarjeta del comentario", "com_"),
    ("c13_7", "¿Y Lanius?", "aviso + Lanius", "lanius"),
    ("c14_1", "setenta y siete cabezas nucleares", "las 77 ojivas (toma T11)", "toma 3d t11"),
    ("c14_2", "En su final del juego, House gobierna", "House con la cara", "c14_house"),
    ("c14_3", "el Necrófago entra al Lucky", "el Necrófago en el Lucky 38 (serie)", "clip"),
    ("c14_3", "aparece House en la pantalla", "terminal + House en pantalla", "terminal"),
    ("c14_4", "envenenado, baleado y apaleado", "las tres muertes tachadas", "envenenado"),
    ("c14_5", "Lo que volvió es una copia", "House IA con la cara", "c14_house_ia"),
    ("c14_6", "Jorge nos pidió", "tarjeta del comentario", "com_"),
    ("c14_7", "House parpadea en un monitor", "House en un monitor (serie)", "clip"),
    ("c14_7", "dentro de un Pip-Boy", "el Pip-Boy", "c14_pipboy"),
    ("c14_7", "la Legión entra a New Vegas", "la Legión", "clip"),
    ("c14_7", "La tercera temporada todavía no tiene fecha", "aviso: T3 sin fecha", "temporada 3"),
    ("cierre_0", "la RNC recluta necrófagos", "divisas de las victorias", "divisas"),
    ("cierre_1", "con qué final terminaste", "objetivo: comenta", "comenta"),
    ("cierre_2", "en Crónicas de Tamriel", "tarjeta del canal hermano", "tamriel_canal"),
    # 3-dic: añadida al final para no mover la numeración de las filas ya miradas
    ("c6_5", "hasta el Necrófago fue de visita", "Walton Goggins en la fiesta de Goodsprings (foto real, cara)", "c6_goggins_gs"),
]

# Veredicto mirado a mano en previews/promesas_NN.jpg (fragmento → nota). Lo que no está aquí sale «mirar hoja».
# 3-dic (subagente de promesas): mirado a mano en las hojas, por FILA de EXPL (= número de promesas.md)
_BIEN = ("1-3,5-7,9-13,15-21,23-25,27-28,30-36,38,41-47,50-52,54,56-65,67,69-70,74-78,81-98,100-101,103-104,106-114,"
         "116-122,125-129,132-133,136-137,139,142-144,146,148-151")
_VISTO_FILA = {
    4: "bien · 3-dic: pegatina de la bomba más grande (tam 440)",
    8: "bien · 3-dic: pegatina l_batalla_presa (antes solo Benny)",
    14: "bien · 3-dic: clip nuevo WcAzGat2Ak4@89 (la bomba en la carreta)",
    22: "bien · 3-dic: pegatina c7_mccarran",
    26: "bien · 3-dic: pegatina c2_golf (sale antes de T3)",
    29: "bien · 3-dic: clip nuevo 9nqq_d0zNpE@13 (dispara desde el techo)",
    37: "bien · 3-dic: clip nuevo MosZTqWsFs4@191.8 (serie T2 E4): un Securitrón hecho pedazos sobre la chatarra",
    39: "bien · 3-dic: clip nuevo B6yhUdWa5U0@162 (el Strip de noche)",
    40: "bien · 3-dic: la garra sale de Gomorra en el clip nuevo",
    48: "bien · 3-dic: clip nuevo mqLhrQQ3l6s@10 (el Necrófago colgado en el motel)",
    49: "bien · 3-dic: clip nuevo mqLhrQQ3l6s@58 (Lucy en la boca de Dinky)",
    53: "bien · 3-dic: clip nuevo 9KGEYWHEnGQ@49 (la pantalla-cara de Víctor)",
    55: "bien · 3-dic: clip corto extra_entrada_strip (MosZTqWsFs4 182,7): la puerta «The Strip» con chatarra de robots; "
        "luego el beat sigue con Cooper",
    66: "bien · 3-dic: foto REAL del Pioneer Saloon (Wikimedia Commons, Gayinspandex1, CC BY-SA 4.0); la del juego "
        "pasa a «en el pueblo del juego», rotulada",
    152: "bien · 3-dic: foto real de Goggins en la fiesta de Goodsprings 2025 (Fallout Wiki), cara visible",
    68: "bien · 3-dic: sin la placa azul de Prime (VuYKsom2og8@4.7)",
    73: "bien · 3-dic: clip sin el menú de diálogo (niw5xOOYdRw@407.6); turbinas = pegatina + rejilla",
    102: "bien · 3-dic: pegatina c10_graham",
    105: "bien · 3-dic: pegatina c11_vault21_letrero (el letrero Vault 21 Hotel antes de la guerra, serie) + MG antes/después",
    115: "bien · 3-dic: clip del JUEGO RkHXBVVIP4Q@763 (Refugio 22, portador de esporas entre las plantas) + pegatina c11_planta",
    123: "bien · 3-dic: clip nuevo o4QjIfpIMgo@21 (iglesia con las letras tachadas)",
    124: "bien · 3-dic: clip nuevo o4QjIfpIMgo@86 (plano/contraplano supermutante-Necrófago)",
    134: "bien · 3-dic: clip nuevo PraiQbJeevo@44 (lee, se come la nota, apuñala)",
    135: "bien · 3-dic: clip nuevo PraiQbJeevo@103 (el Legado con el laurel)",
    140: "bien · 3-dic: clip nuevo 38PFwd8du1w@24 (escalera del Lucky 38)",
    141: "bien · 3-dic: clip nuevo 38PFwd8du1w@232 (House aparece en la pantalla)",
    145: "bien · 3-dic: clip nuevo 2nQ8GO8V8bc@111 («SIGNAL LOST» + rumbo a Colorado)",
    147: "bien · 3-dic: clip nuevo W3TreTrgc0I@130 (la Legión marcha)",
    71: "bien · 3-dic 16:50: T7, aviso «EN LA SERIE: UN CARTEL BORROSO» + foto de la presa rotulada «EN EL JUEGO», luego la bola de nieve",
    72: "bien · 3-dic 16:50: T7, losa de McCarran «créditos del episodio 4» + foto «McCarran · en el juego»",
    79: "bien · 3-dic 16:50: T8, turbinas y hangares que salen de la arena del Área 51",
    80: "bien · 3-dic 16:50: T8, fuego cruzado y un dirigible que cae de morro",
    99: "bien · 3-dic 16:50: T9, hoja de calco «TEMPORADA 2 · EPISODIO 3» con el Gran Vacío y la cara de Quintus",
    130: "bien · 3-dic 16:50: T10, la tierra de la Legión se parte en dos con dos pendones",
    131: "bien · 3-dic 16:50: T10, el esqueleto sale del muro con su armadura y la nota",
    138: "bien · 3-dic 16:50: T11, ojivas que caen hacia Las Vegas y el contador",
}


def _filas(txt):
    out = []
    for x in txt.split(","):
        a, _, b = x.partition("-")
        out += list(range(int(a), int(b or a) + 1))
    return out


VISTO = {EXPL[n - 1][1]: "bien" for n in _filas(_BIEN)}
VISTO.update({EXPL[n - 1][1]: v for n, v in _VISTO_FILA.items()})

# SUCESOS que la voz cuenta (R35): (frase, fragmento, suceso, clip que debería enseñarlo)
ESCENAS = [
    ("linea_0", "le disparan al Mensajero", "Benny le dispara al Mensajero (2281)", "cinemática de Benny en el cementerio"),
    ("c1_2", "a un caravanero con la mente controlada", "la bomba sobre Shady Sands (serie T1)", "flashback de la serie"),
    ("c1_2", "mete a su hijo en un refrigerador", "Maximus niño y el refrigerador (serie T1)", "flashback de la serie"),
    ("c2_4", "un ranger veterano dispara", "el ranger dispara el rifle antimaterial (serie T2 E8)", "clip de la serie"),
    ("c2_4", "entra una columna de la RNC", "la columna de la RNC entra por la puerta este (serie)", "clip de la serie"),
    ("c3_2", "de Gomorra sale una garra mortal", "la garra mortal sale de Gomorra (serie)", "clip de la serie"),
    ("c4_2", "cuelga al Necrófago en la alberca", "los Khan cuelgan al Necrófago en Novac (serie)", "clip de la serie"),
    ("c4_3", "Lucy les dispara desde la boca", "Lucy dispara desde la boca de Dinky (serie)", "clip de la serie"),
    ("c6_1", "cuando Benny le dispara", "Benny le dispara al Mensajero", "cinemática de New Vegas"),
    ("c7_1", "luz y agua para el Mojave", "la presa Hoover soltando agua", "cinemática / juego"),
    ("c8_4", "con un dirigible derribado", "el dirigible derribado (serie)", "pendiente toma T8"),
    ("c9_1", "se les ve volar", "el bombardero de los Boomers sobre el desierto", "juego (final de los Boomers)"),
    ("c11_5", "las plantas te atacan", "las plantas del Refugio 22 atacan", "juego"),
    ("c12_4", "un supermutante encapuchado anuncia", "el supermutante encapuchado en la iglesia (serie T2 E6)", "clip de la serie"),
    ("c13_5", "el Legado se come la nota", "el Legado se come la nota y apuñala al legionario (serie T2 E8)", "clip de la serie"),
    ("c14_1", "House desactivó cincuenta y nueve", "los láseres del Lucky 38 derriban ojivas", "pendiente toma T11"),
    ("c14_3", "conecta un diodo", "el Necrófago conecta el diodo y aparece House (serie)", "clip de la serie"),
    ("c14_7", "House parpadea en un monitor", "House parpadea con la señal perdida (serie T2 E8)", "clip de la serie"),
]
VISTO_ESC = {   # fragmento → (se ve: sí/no/parcial, en movimiento: sí/no, nota) · mirado a mano el 3-dic
    "le disparan al Mensajero": ("sí", "sí", "cinemática de Benny (juego)"),
    "a un caravanero con la mente controlada": ("sí", "sí", "3-dic: WcAzGat2Ak4@89, el caravanero y la bomba en la carreta "
                                                "(la explosión no: la voz aún no la cuenta)"),
    "mete a su hijo en un refrigerador": ("sí", "sí", "Maximus niño (serie)"),
    "un ranger veterano dispara": ("sí", "sí", "3-dic: 9nqq_d0zNpE@13, con el fogonazo"),
    "entra una columna de la RNC": ("sí", "sí", "clip de la serie"),
    "de Gomorra sale una garra mortal": ("sí", "sí", "3-dic: B6yhUdWa5U0@162 (de noche, la garra ante Gomorra)"),
    "cuelga al Necrófago en la alberca": ("sí", "sí", "3-dic: mqLhrQQ3l6s@10, la soga y la horca del motel (la alberca no se ve)"),
    "Lucy les dispara desde la boca": ("sí", "sí", "3-dic: mqLhrQQ3l6s@58, Lucy entre los dientes de Dinky"),
    "cuando Benny le dispara": ("sí", "sí", "cinemática de New Vegas"),
    "luz y agua para el Mojave": ("sí", "sí", "3-dic: BxOiVxTB0KY@151 (el agua); la batalla pasa a scene-062 = -PPN1acZ8k8@62"),
    "se les ve volar": ("sí", "sí", "B-29 de los Boomers (juego)"),
    "las plantas te atacan": ("sí", "sí", "3-dic: RkHXBVVIP4Q@763, Refugio 22 del juego: un portador de esporas bruto entre "
                              "las plantas + pegatina c11_planta"),
    "un supermutante encapuchado anuncia": ("sí", "sí", "3-dic: o4QjIfpIMgo@86, plano/contraplano con el Necrófago"),
    "el Legado se come la nota": ("sí", "sí", "3-dic: PraiQbJeevo@44, lee, se come la nota y apuñala"),
    "conecta un diodo": ("sí", "sí", "3-dic: inserto extra_diodo (créditos) + 38PFwd8du1w@232, el Necrófago y House en la pantalla"),
    "House parpadea en un monitor": ("sí", "sí", "3-dic: 2nQ8GO8V8bc@111, «SIGNAL LOST» y el Necrófago rumbo a Colorado"),
}


def _proms():
    out = []
    for k, frag, debe, clave in EXPL:
        t = t_de(k, frag)
        ve = que_se_ve(t - .3, t + 2.5, con_rango=True)
        nombres = list(dict.fromkeys(n for n, _ in ve))
        txt = " · ".join(nombres).lower()
        alt = [c for c in clave.lower().split("|") if c != "clip"]
        hit = next((d for n, d in ve for c in alt if c in n.lower()), None)
        pend = pendiente(t)
        if pend and clave.startswith("toma 3d"):
            ok = f"pendiente toma {pend}"
        elif hit is not None:
            ok = "sí (capa)"
        elif "clip" in clave.split("|"):
            ok = "clip: mirar hoja"
        else:
            ok = "FALTA"
        if pend and not ok.startswith("pendiente"):
            ok += f" · en ventana {pend}"
        # cuadro: con el FX que lo cumple a medio camino de su entrada; si no, 1 s después del fragmento
        tf = max(t + .4, min(hit["de"] + 1.3, (hit["de"] + hit["a"]) / 2)) if hit is not None else t + 1.0
        out.append(dict(k=k, frag=frag, debe=debe, clave=clave, t=t, tf=tf, ve=nombres, ok=ok, beat=capa.beat_en(t + .05)["id"]))
    return out


def md(ps):
    with open("promesas.md", "w", encoding="utf-8") as f:
        f.write("# Promesas visuales — fo_mojave_despues\n\nGenerado por `_promesas.py` (R33/R34). Segundo = el de la primera palabra "
                "del fragmento; «lo que enseña la capa» = FX visibles de −0,3 s a +2,5 s; cuadro en `previews/promesas_NN.jpg` "
                "(número = fila). «visto» = mirado a mano en la hoja. Ventanas T7-T11 = tomas 3D que se diseñan en otro hilo.\n\n"
                "## PROMESAS EXPLÍCITAS (lo que la voz manda ver)\n\n| # | la voz | s | beat | debe enseñarlo | en la capa | auto | visto |\n"
                "|---|---|---|---|---|---|---|---|\n")
        for i, p in enumerate(ps):
            v = VISTO.get(p["frag"], "")
            f.write(f"| {i + 1} | {p['k']}: «{p['frag']}» | {mmss(p['t'])} | {p['beat'][6:]} | {p['debe']} | "
                    f"{' · '.join(p['ve']) or 'solo el clip'} | {p['ok']} | {v} |\n")
        falta = [i + 1 for i, p in enumerate(ps) if p["ok"].startswith("FALTA") or VISTO.get(p["frag"], "").startswith("MAL")]
        pend = [i + 1 for i, p in enumerate(ps) if p["ok"].startswith("pendiente")]
        f.write(f"\n**Resumen:** {len(ps)} promesas · FALTA/MAL: {falta or 'ninguna'} · pendientes de toma 3D: {pend}\n\n")
        f.write("## Frase por frase\n\nUna fila por frase: qué se ve mientras la dice (clip del beat + capa de efectos).\n\n"
                "| # | frase | s | beat | lo que se ve |\n|---|---|---|---|---|\n")
        for i, (k, t0, t1, tx) in enumerate(FRASES):
            b = capa.beat_en(t0 + .3)["id"]
            ve = " · ".join(dict.fromkeys(que_se_ve(t0, t1))) or "solo el clip"
            pend = " **(ventana " + ", ".join(n for n, (a, z) in PENDIENTES.items() if a < t1 and z > t0) + ")**" \
                if any(a < t1 and z > t0 for a, z in PENDIENTES.values()) else ""
            f.write(f"| {i + 1} | {k}: {tx[:70]}… | {mmss(t0)} | {b[6:]} | {ve}{pend} |\n")
    print("promesas.md:", len(ps), "promesas ·", len(FRASES), "frases")


def md_escenas(dif):
    with open("escenas.md", "w", encoding="utf-8") as f:
        f.write("# Escenas en movimiento — fo_mojave_despues (R35)\n\nSucesos que cuenta la voz y que vale la pena VER pasar. "
                "Cuadros en `previews/escenas_NN.jpg` (t, t+1 s, t+2 s del fragmento; dif = cambio medio de píxeles entre "
                "cuadros, ≈ 0 = imagen quieta).\n\n| # | s | frase | suceso | clip (beat · fuente) | dif | se ve | en movimiento | nota |\n"
                "|---|---|---|---|---|---|---|---|---|\n")
        for i, (k, frag, suc, deb) in enumerate(ESCENAS):
            t = t_de(k, frag)
            b = capa.beat_en(t + .05)
            fu = json.load(open("fuentes.json", encoding="utf-8")).get(b["id"], {})
            ve, mov, nota = VISTO_ESC.get(frag, ("?", "?", "mirar hoja"))
            pend = pendiente(t)
            if pend and ve == "?":
                ve, mov, nota = "pendiente", "-", f"pendiente toma {pend}"
            f.write(f"| {i + 1} | {mmss(t)} | {k}: «{frag}» | {suc} | {b['id'][6:]} · {fu.get('video', '?')}@{fu.get('desde', '?')} | "
                    f"{dif.get(frag, '-')} | {ve} | {mov} | {nota} |\n")
    print("escenas.md:", len(ESCENAS), "escenas")


def _legible(r):   # toma a medio escribir (render en curso) = «moov atom not found»: se salta como si faltara
    if not os.path.exists(r):
        return False
    c = cv2.VideoCapture(r)
    ok = c.isOpened() and c.read()[0]
    c.release()
    return ok


def cuadro(t, mw=480, mh=270):
    kb = next((j for j, b in enumerate(capa.bs) if b["t0"] <= t < b["t1"]), len(capa.bs) - 1)
    b = capa.bs[kb]
    f = capa.aplicar(capa.envolver(S._fuente(b, kb, True, capa), b).cuadro(t), t)
    return cv2.resize(f, (mw, mh), interpolation=cv2.INTER_AREA), b


def rotulo(m, txt):
    mh, mw = m.shape[:2]
    cv2.rectangle(m, (0, mh - 24), (mw, mh), (20, 18, 18), -1)
    cv2.putText(m, txt.encode("ascii", "replace").decode(), (5, mh - 7), cv2.FONT_HERSHEY_SIMPLEX, .42, (90, 214, 255), 1,
                cv2.LINE_AA)


def hojas(minis, base, cols, n):
    for h in range(0, len(minis), n):
        g = minis[h:h + n] + [np.zeros_like(minis[0])] * (-len(minis[h:h + n]) % cols)
        ruta = f"previews/{base}_{h // n + 1:02d}.jpg"
        cv2.imwrite(ruta, np.vstack([np.hstack(g[i:i + cols]) for i in range(0, len(g), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
        print(ruta)


def main():
    ps = _proms()
    faltan = [d for d in capa.fx if d["tipo"] == "video" and not _legible(d["ruta"])]
    if faltan:
        print("sin render todavía:", ", ".join(os.path.basename(d["ruta"]) for d in faltan))
        capa.fx = [d for d in capa.fx if d not in faltan]
    if "--md" in sys.argv:
        md(ps)
        dj = "previews/_escenas_dif.json"
        md_escenas(json.load(open(dj, encoding="utf-8")) if os.path.exists(dj) else {})
        return
    md(ps)
    import glob
    for viejo in glob.glob("previews/promesas_*.jpg") + glob.glob("previews/escenas_*.jpg"):
        os.remove(viejo)
    minis = []
    for i, p in enumerate(ps):
        m, b = cuadro(p["tf"])
        rotulo(m, f"{i + 1} {mmss(p['tf'])} {b['id'][6:]} {p['debe'][:44]}")
        minis.append(m)
    hojas(minis, "promesas", 4, 12)
    # escenas: tres cuadros seguidos por suceso (una fila por suceso, cuatro filas por hoja)
    filas, dif = [], {}
    for i, (k, frag, suc, _) in enumerate(ESCENAS):
        t = t_de(k, frag)
        cs = []
        for j, dt in enumerate((0.3, 1.3, 2.3)):
            m, b = cuadro(t + dt, 426, 240)
            cs.append(m)
        dif[frag] = round(float(np.mean([np.abs(cs[j + 1].astype(int) - cs[j].astype(int)).mean() for j in range(2)])), 1)
        for j, m in enumerate(cs):
            rotulo(m, f"E{i + 1} {mmss(t + (.3, 1.3, 2.3)[j])} {b['id'][6:]} {suc[:34] if j == 0 else ''} dif {dif[frag]}")
        filas.append(np.hstack(cs))
    for h in range(0, len(filas), 4):
        ruta = f"previews/escenas_{h // 4 + 1:02d}.jpg"
        cv2.imwrite(ruta, np.vstack(filas[h:h + 4]), [cv2.IMWRITE_JPEG_QUALITY, 88])
        print(ruta)
    md_escenas(dif)
    json.dump(dif, open("previews/_escenas_dif.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
