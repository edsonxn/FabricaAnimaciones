# -*- coding: utf-8 -*-
"""FASE 1 del subagente A (2-dic-2026, wow_bandas_9dic): fuentes de YouTube MIRADAS y VETADAS por escena del guion →
_candidatos.json ({escena: [{url, desde, hasta, que_se_ve, recorte?}]}) y _fuentes_meta.json ({id: {canal, titulo, dur, idioma,
veredicto, motivo}}). Copiado de wow_ajustes_macros/_candidatos_fase1.py.
Cómo: `_buscar_fuentes.py` (67 búsquedas + 10 extra → _busqueda_yt.txt) → `_muestras.py` (12 cuadros sin bajar →
previews/_cand/<id>.jpg; `_pila.py` las junta de 3 en 3) → `_hoja_trailer.py` (un cuadro cada 2-20 s de un tramo, sin bajar:
tráiler oficial, Launch Overview, escolta de Windsor, Onyxia, cadena de Bue…) → subtítulos automáticos (`_subs/`,
`_subs_txt.py`) → `_cuadros.py` (cuadros sueltos a 320 px). Todo `desde` de abajo cae en un cuadro visto.
`recorte` = (izq, arriba, der, abajo) sugerido para SECUENCIA["recorte_por"] (medirlo a tamaño real en la fase 2).
Reciclaje: `_usados.py` → `_usados_otros.json` (fuentes.json y busquedas.json de los demás videos/*); ningún `desde` de aquí cae a
< 15 s de un tramo ya usado en otro video (los vecinos se anotan en `reciclar_evitar`).
FASE 2 (tras timeline_beats.json): elegir 1 por beat, sin repetir tramos, → busquedas.json con _busquedas.py."""
import json
import os
import re
import sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def Y(i):
    return "https://www.youtube.com/watch?v=" + i


def c(i, desde, hasta, que, recorte=None):
    d = {"url": Y(i), "desde": float(desde), "hasta": float(hasta), "que_se_ve": que}
    if recorte:
        d["recorte"] = list(recorte)
    return d


TR = "SiSLScfbQmQ"      # tráiler oficial «Forever's First Raids» (1-dic, 170 s). NO usar 142+ (logo/pantalla final)
LO = "n2Wg46fwmb0"      # Launch Overview oficial (1839 s): bloque de BANDAS 1617-1773 narrado (subtítulos en _subs)
GT = "uQuKE0KDgiM"      # Gameplay Trailer oficial (180 s): 78-85 «NEW RAIDS / 10 & 20 PLAYER RAIDS» (rótulo oficial chico)
WI = "dvueCoFTkCk"      # What is WoW Forever? oficial (286 s)
CAM_IZQ = (0.25, 0, 0, 0.25)     # cámara abajo-izq (Xaryu, Drygos, Traviseen)
DIAL_WC3 = (0, 0, 0, 0.17)       # cuadro de diálogo / consola de Warcraft III abajo
CHAT_IZQ = (0.22, 0, 0, 0.3)     # chat/ventana de misión abajo-izq

C = {
    "intro": [
        c(TR, 0, 3, "héroe en armadura dorada sobre una loma nevada del Hyjal, atardecer rosa (limpio)"),
        c(TR, 4, 6, "estatua élfica con cuernos a la entrada nevada de las Cavernas (limpio)"),
        c(TR, 6, 9, "torre élfica en la cumbre (6) y boca de la guarida con colmillos (8) (limpio)"),
        c(LO, 1623, 1628, "banda de Forever peleando contra un gigante de corteza en la nieve del Hyjal (oficial, limpio)"),
        c(LO, 1635, 1640, "Onyxia de pie en su guarida de lava (oficial, limpio)"),
        c(TR, 102, 106, "Onyxia despliega las alas en el centro de la guarida (limpio)"),
    ],
    "t_donde": [
        c(TR, 32, 36, "fachada élfica de la entrada a las Cavernas del Túmulo en la nieve (Cuna del Invierno), sin rótulo (28-31 trae "
                      "«BARROW DEEPS LEVEL 60»)"),
        c(TR, 64, 66, "otra vez la entrada nevada, plano general (limpio)"),
        c(LO, 1641, 1646, "rótulo «BARROW DEEPS» + portal verde en un tronco: una de las entradas (oficial)"),
        c(WI, 240, 244, "entrada nevada de las Cavernas (240-242) y portal verde en la cueva helada (244) (oficial)"),
        c("qzl0dQ_tRR4", 16, 20, "beta: entrada élfica en la nieve vista desde lejos (exploración, limpio)"),
        c("Q4iLOomvXcM", 1597, 1606, "Cuna del Invierno en Forever: nieve rosada y pinos (cazador, sin comentario, interfaz completa)"),
        c("Q4iLOomvXcM", 2788, 2797, "Cuna del Invierno: poblado nevado (Vista Eterna) (sin comentario)"),
        c("8KI_IolT15k", 50, 60, "camino nevado de Cuna del Invierno hacia el Hyjal (limpio)"),
        c("8KI_IolT15k", 202, 212, "túnel/cueva entre Cuna del Invierno y el Hyjal (limpio)"),
        c("84Nyu57rqCc", 25, 34, "Monte Hyjal en Forever: raíces gigantes y agua con luciérnagas (limpio; 40 usado en otro video)"),
        c("RztAP5jtsSs", 235, 244, "Bastión Faucenegra por dentro: grupo contra furbolgs (DankeyKong, sin comentario, oscuro)"),
        c("RztAP5jtsSs", 1288, 1297, "Faucenegra: túneles y furbolgs (sin comentario)"),
        c("RztAP5jtsSs", 2166, 2175, "Faucenegra: «Blackmaw Behemoth», tramo final de la mazmorra (sin comentario)"),
        c("WWUxcpmAexg", 1790, 1799, "Profundidades de Roca Negra en Forever, pasillos enanos (para «más terreno que Roca Negra»; "
                                    "600/1500/3000 usados en otros videos)"),
        c("WWUxcpmAexg", 3934, 3943, "Profundidades de Roca Negra, otra sala (sin comentario)"),
    ],
    "t_lore": [
        c("dd5-z7d9X0M", 1692, 1700, "Warcraft III Reforged, Hermanos de sangre: la celda de Illidan, rejas con luz verde, antorchas",
          DIAL_WC3),
        c("dd5-z7d9X0M", 1720, 1730, "WC3 Reforged: primer plano de la jaula de Illidan tras las rejas", DIAL_WC3),
        c("dd5-z7d9X0M", 1756, 1766, "WC3 Reforged: Illidan fuera de la celda; diálogo con retrato de Malfurion abajo", DIAL_WC3),
        c("dd5-z7d9X0M", 1588, 1600, "WC3 Reforged: el túmulo, salas de piedra bajo tierra (gameplay con consola)", DIAL_WC3),
        c("Pc9FRSHnrFE", 2176, 2186, "Warcraft III clásico: la jaula de Illidan de cerca, barrotes verdes", DIAL_WC3),
        c("Pc9FRSHnrFE", 2158, 2170, "WC3 clásico: Tyrande ante la celda (escena con diálogo abajo)", DIAL_WC3),
        c("Pc9FRSHnrFE", 731, 740, "WC3 clásico: salas del Túmulo con columnas y braseros", DIAL_WC3),
        c(LO, 1647, 1656, "las Cavernas en Forever: sala de la prisión y figura encapuchada; 1650 puerta ornamentada (oficial)"),
        c(LO, 1686, 1689, "suelo de piedra con runas azules en forma de constelación (oficial)"),
        c(TR, 35.5, 37.5, "interior oscuro de la prisión, pasarela y columnas (limpio)"),
    ],
    "t_jefes": [
        c(TR, 21, 23.5, "dos bestias de hielo en la cueva helada (limpio)"),
        c(TR, 12, 17, "cueva con telarañas y hongos verdes (limpio)"),
        c(TR, 37, 39.5, "gigante de piedra y hielo en la cueva (limpio)"),
        c(TR, 54, 57, "elemental de cristal morado entre cristales (limpio)"),
        c(TR, 58, 60, "furbolgs junto a un hipogrifo blanco caído (limpio)"),
        c(TR, 60, 63, "criatura en un pasillo de raíces con antorchas (limpio)"),
        c(LO, 1662, 1666, "cueva de estalactitas de hielo sobre una bestia cornuda (la narración lo dice en 1661-1665)"),
        c(LO, 1674, 1677, "camino en espiral de hongos (narración: «large fungal path»)"),
        c(LO, 1677, 1680, "araña gigante en su red (narración: «eight-legged legend»)"),
        c(LO, 1680, 1683, "cristales morados (oficial)"),
    ],
    "t_puerta": [
        c(TR, 40, 47, "la PUERTA enorme: arco élfico con gárgolas en la oscuridad (narración «massive door» 40-44; limpio)"),
        c(TR, 66, 70, "la misma puerta, plano frontal (limpio; 70 entra el rótulo HYJAL)"),
        c(TR, 48, 53, "túnel oscuro con un orbe de luz al fondo y portal verde en la cueva (narración: «five bosses» 47-50)"),
        c(TR, 53, 57, "cristal morado: «cada uno de los cinco primeros jefes suelta un fragmento» (narración 53-56)"),
        c(LO, 1650, 1653, "puerta ornamentada rosa y piedra (oficial)"),
        c(WI, 246, 249, "túnel de piedra que acaba en una puerta (oficial)"),
        c("qzl0dQ_tRR4", 66, 75, "beta: cuevas heladas profundas (exploración de los archivos)"),
        c("qzl0dQ_tRR4", 91, 100, "beta: rincón de la cueva con cristales azules (exploración)"),
    ],
    "h_donde": [
        c(TR, 74, 79, "la cumbre del Hyjal: tronco luminoso de Nordrassil, árboles secos y un templete (limpio; 72 trae el rótulo)"),
        c(TR, 80, 85, "ruinas élficas con un árbol en la torre y ancestros (limpio)"),
        c(LO, 1693, 1697, "la cumbre nevada con una criatura de roca; el rótulo «HYJAL SUMMIT» va en 1689-1692 (oficial)"),
        c(LO, 1746, 1757, "panorámicas del Hyjal en Forever: puente élfico, torre, cascada nevada (oficial)"),
        c("IG-ZNE0Z01Y", 24, 32, "Bue: maestro de vuelo del Monte Hyjal (Forever) y el mapa de la zona 33-43 (62 s)"),
        c("VKj1kUe_xXA", 8, 22, "maestros de vuelo del Monte Hyjal en Forever (87 s)"),
        c("84Nyu57rqCc", 99, 108, "Hyjal en Forever: árbol colosal y luz rosada (limpio)"),
        c("84Nyu57rqCc", 136, 145, "Hyjal: ruinas élficas en el bosque (limpio)"),
        c("84Nyu57rqCc", 211, 220, "Hyjal: senderos y pinos (limpio)"),
        c("slCPddt5YsQ", 56, 70, "SOLO para «la versión de Cataclysm»: el Hyjal ardiendo visto desde un dragón (Cataclysm)"),
        c("slCPddt5YsQ", 147, 156, "Cataclysm: poblado élfico verde del Hyjal (para la comparación)"),
        c(LO, 1704, 1712, "bosque con niebla del Hyjal (narración: «thick mist») (oficial)"),
    ],
    "h_lore": [
        c("T5-KeKoYGPs", 4, 16, "WC3 Reforged, final elfo: Archimonde trepa Nordrassil al atardecer (cinemática)"),
        c("T5-KeKoYGPs", 40, 52, "WC3 Reforged: los fuegos fatuos rodean el Árbol del Mundo (cinemática)"),
        c("T5-KeKoYGPs", 56, 72, "WC3 Reforged: Archimonde destruido por la explosión (cinemática)"),
        c("T5-KeKoYGPs", 76, 82, "WC3 Reforged: Nordrassil quemado tras el sacrificio (cinemática)"),
        c("T5-KeKoYGPs", 104, 116, "WC3 Reforged: el bosque del Hyjal en calma (cinemática)"),
        c("8Kghg1jvPa8", 16, 28, "WC3 clásico: la misma cinemática «Eternity's End»"),
        c("G-fgM_Mc5Hw", 2740, 2750, "WC3 Reforged, Batalla del Monte Hyjal: Archimonde (gigante morado) en la partida (gameplay con consola)", DIAL_WC3),
        c("G-fgM_Mc5Hw", 808, 817, "WC3 Reforged: elfos, humanos y orcos defienden la montaña (gameplay)", DIAL_WC3),
        c("WzLcIMcgPSE", 1315, 1324, "WC3 Reforged: Nordrassil iluminado en el motor del juego (cinemática con diálogo)", DIAL_WC3),
        c("wYUa7c5Yi0A", 3514, 3523, "SOLO para «no es la banda de Burning Crusade»: la banda del Hyjal de TBC (raid con interfaz)"),
    ],
    "h_jefes": [
        c(LO, 1713, 1719, "banda contra ancestros con rayos verdes (oficial)"),
        c(LO, 1719, 1722, "ancianos/árboles vivientes atacando (oficial)"),
        c(LO, 1725, 1731, "banda entre árboles junto a un ancestro gigante (oficial)"),
        c(LO, 1695, 1701, "druida junto a una criatura de caparazón gigante en la nieve (oficial)"),
        c(LO, 1740, 1745, "elfa con armadura de garras y figura vil verde (oficial)"),
        c(LO, 1758, 1766, "banda avanzando entre ancestros (oficial)"),
        c(TR, 86, 90, "ancestros y gigante de piedra al contraluz (limpio)"),
    ],
    "overgear": [],   # SIN clip: fondo de marca de Overgear (como wow_ajustes_macros)
    "burla1": [
        c("84Nyu57rqCc", 155, 164, "Hyjal: claro del bosque (limpio)"),
        c(LO, 1722, 1725, "nieve y ruinas del Hyjal (oficial)"),
    ],
    "h_rey": [
        c(TR, 76, 80, "cumbre del Hyjal: «aquí tu grupo se enfrenta al Rey Salvaje» (narración 76; limpio)"),
        c(TR, 81, 89, "ancestros y gigante de corteza (narración: inmortalidad, costo devastador; limpio)"),
        c(LO, 1623, 1628, "banda contra el gigante de corteza en la nieve (oficial; la narración habla de «sacred beasts»)"),
    ],
    "o_guarida": [
        c(TR, 96, 98, "boca de la guarida con colmillos sobre la lava (96-99; 98-101 trae «ONYXIA'S LAIR LEVEL 60»)"),
        c(TR, 102, 106, "Onyxia despliega las alas (limpio)"),
        c(TR, 112, 114, "Onyxia de cerca, cabeza y escamas (limpio)"),
        c(LO, 1766, 1771, "Onyxia en su guarida (oficial)"),
        c(LO, 1635, 1640, "Onyxia de pie en el centro (oficial; también en intro)"),
        c(WI, 230, 238, "la guarida: boca con colmillos y nidos (oficial)"),
        c("sqoLes2qgA4", 140, 149, "Marjal Revolcafango de noche camino a la cueva de Onyxia (Classic Era, interfaz)"),
        c("sqoLes2qgA4", 174, 183, "la boca de la cueva de Onyxia en el marjal (Classic Era, interfaz)"),
        c("cULw3cMPvPs", 0, 12, "túnel de entrada de la guarida, techo de lava (Classic; 30+ usado en otros videos)"),
    ],
    "o_prestor": [
        c(TR, 90, 94, "LADY PRESTOR en el salón del trono de Ventormenta junto a Bolvar y Anduin (tráiler oficial, limpio)"),
        c(TR, 20, 22, "el salón del trono de Ventormenta con Prestor y la corte (limpio)"),
        c("CoFATv1dcrM", 312, 330, "salón del trono: Lady Prestor (de rojo) ante Bolvar, guardias alrededor (Classic, sin interfaz)"),
        c("CoFATv1dcrM", 344, 368, "salón del trono, la corte esperando (Classic)"),
    ],
    "o_alianza1": [
        c("syt9waYjhCc", 132, 141, "Estepas Ardientes: cielo rojo, tierra quemada (Classic, limpio)"),
        c("syt9waYjhCc", 330, 339, "Estepas Ardientes: camino de piedra (limpio)"),
        c("sUNvP3p3-NY", 4, 17, "Bue: la Vigilia de Morgan, empalizada en las Estepas (45 s)"),
        c("syt9waYjhCc", 172, 181, "Estepas Ardientes: campamento con fogatas (limpio)"),
        c("BZOX4gIsiEs", 10, 23, "Bue: Villa del Lago, el ayuntamiento del Magistrado Solomon (26 s)"),
        c("9Y-iBlc6d7I", 547, 556, "Villa del Lago: muelle y casas (interfaz y nombres)"),
        c("CoFATv1dcrM", 0, 16, "Ventormenta: puerta de la ciudad, jinetes (Classic)"),
        c("fP8ukuxpTQw", 4, 9, "Bue: senda a la cueva de John Andrajoso en las Estepas (44 s)"),
        c("fP8ukuxpTQw", 17, 30, "Bue: cueva de John Andrajoso (44 s)"),
    ],
    "o_alianza2": [
        c("WWUxcpmAexg", 2326, 2335, "Profundidades de Roca Negra en Forever (sin comentario)"),
        c("x0AHEGKkgps", 1341, 1350, "Profundidades de Roca Negra: combate en el bloque de celdas (Classic Era, interfaz)"),
        c("CbRnU8TeQBM", 408, 417, "fuga de la prisión de Roca Negra: el grupo escolta en la mazmorra (Classic, oscuro)"),
        c("CoFATv1dcrM", 24, 40, "camino de entrada a Ventormenta con el grupo de la escolta (Classic)"),
        c("CoFATv1dcrM", 48, 64, "La gran farsa: escolta por el puente de Ventormenta (Classic)"),
        c("CoFATv1dcrM", 176, 200, "escolta por las calles de Ventormenta (Classic)"),
        c("CoFATv1dcrM", 208, 216, "Windsor de cerca en la ciudad (Classic)"),
        c("CoFATv1dcrM", 240, 260, "entrada al castillo de Ventormenta (Classic)"),
        c("CoFATv1dcrM", 372, 395, "LADY PRESTOR SE REVELA COMO ONYXIA: aparece la dragona con las alas abiertas en el salón (Classic)"),
        c("CoFATv1dcrM", 400, 424, "guardias dragonantes contra la guardia de la ciudad en el salón del trono (Classic)"),
        c("01bA-I7tnEo", 4, 21, "Onyxia revelada en el salón del trono, plano limpio (45 s)"),
        c("01bA-I7tnEo", 27, 41, "dragonantes caídos en el salón (45 s)"),
        c("5DZFhW7IDLM", 438, 447, "salón del trono: la pelea con los dragonantes (interfaz)"),
        c("OhoaxtO_ayg", 83, 92, "Haleh, la dragona azul, en la cumbre de Mazthoril (Cuna del Invierno; interfaz)"),
        c("yxJOquelkFE", 61, 73, "cueva helada de Mazthoril con dragón azul (Classic, interfaz)"),
        c("6DesVGRMsKQ", 12, 31, "el General Drakkisath (dragonante rojo) al fondo de la Cumbre de Roca Negra Superior (Classic)"),
        c("fyACirXi3gg", 86, 99, "Drakkisath en su sala, tanque de frente (Classic; 60 usado en otro video)"),
    ],
    "gracias1": [
        c("CoFATv1dcrM", 96, 112, "grupo esperando en el puente de Ventormenta (Classic)"),
    ],
    "o_horda": [
        c("792twKxGAEc", 8, 30, "Kargath, en las Tierras Inhóspitas: orcos de la Horda en el campamento (Classic)"),
        c("792twKxGAEc", 52, 60, "Kargath: el señor de la guerra en su tienda (Classic)"),
        c("_7dPcK7jHug", 3, 14, "Bue: Kargath entre las rocas rojas (36 s)"),
        c("GQvHAX7rd_Q", 24, 32, "Señor Supremo Vermiothalak en la Cumbre de Roca Negra Inferior (45 s, título 0-4)"),
        c("K-1n7XdafEE", 1063, 1072, "Cumbre de Roca Negra Inferior en Forever (sanador, interfaz)"),
        c("gd-Faatwvl0", 27, 41, "Orgrimmar: el Fuerte Grommash con Thrall (59 s)"),
        c("gd-Faatwvl0", 45, 54, "Thrall de cerca en su trono (59 s)"),
        c("6IrngEdmb2s", 17, 28, "REXXAR con su oso en Desolace (ventana de misión a la izq: recortar)", CHAT_IZQ),
        c("JEgZNLpsJtc", 7, 14, "Myranda la Fada en la Peste del Oeste (oscuro, 75 s)"),
        c("KBdXii4Ai4U", 26, 45, "disfraz del Amuleto de Subversión Dracónica en la cueva de Brasaliza (Classic)"),
        c("KBdXii4Ai4U", 70, 78, "Brasaliza (Emberstrife), el dragón negro, de frente (Classic)"),
        c("yxJOquelkFE", 84, 96, "Arúspice (Scryer), dragón azul, en Mazthoril (Classic)"),
        c("VQsnCCUFuWQ", 17, 32, "Somnus, dragón verde, en el Pantano de las Penas (Classic)"),
        c("TQwfdylULYg", 22, 30, "Somnus en Forever: aliento verde (68 s)"),
        c("04PklxfJ5Cw", 37, 52, "Chronalis, dragón bronce, en Tanaris junto a las Cavernas del Tiempo (Classic)"),
        c("BiZhwICOcOc", 33, 46, "Chronalis en Forever (84 s)"),
        c("yjMLw5qfmzA", 109, 132, "Axtroz, dragón rojo, en Grim Batol (Classic, baja resolución)"),
        c("6DesVGRMsKQ", 60, 78, "Drakkisath, el campeón negro, al fondo de la Cumbre (Classic)"),
    ],
    "burla2": [
        c("TQwfdylULYg", 37, 47, "Somnus en Forever, banda en el pantano (68 s)"),
    ],
    "o_fases": [
        c(TR, 107, 111, "túnel de lava con HUEVOS de Onyxia (limpio)"),
        c("cULw3cMPvPs", 48, 64, "túnel de entrada con techo de lava (Classic, interfaz)"),
        c("cULw3cMPvPs", 116, 136, "los guardas onyxianos (rótulo de nombre «Onyxian Warder» sobre ellos) (Classic)"),
        c("cULw3cMPvPs", 168, 176, "otro guarda onyxiano en el túnel (Classic)"),
        c(TR, 116, 118, "ALIENTO DE LLAMAS de Onyxia (limpio)"),
        c(TR, 112, 114, "Onyxia de cerca, de pie (limpio)"),
        c(TR, 120, 122, "Onyxia en el AIRE escupiendo una BOLA DE FUEGO (limpio)"),
        c(TR, 114, 116, "lava que brota del suelo de la cueva (ERUPCIONES) (limpio)"),
        c("cULw3cMPvPs", 352, 360, "Onyxia en la sala con la banda alrededor (Classic)"),
        c("cULw3cMPvPs", 416, 432, "banda repartida por la sala y fuego en el suelo (Classic)"),
        c("Ig_x48bSRAM", 146, 152, "vanilla 2006: Onyxia volando sobre la banda (metraje de archivo, baja resolución)"),
        c("Ig_x48bSRAM", 46, 66, "vanilla 2006: la banda contra Onyxia en tierra (archivo)"),
        c("1Eb3E24FQ3c", 1754, 1763, "Onyxia en el aire sobre la sala (Classic, interfaz)"),
        c("1Eb3E24FQ3c", 1501, 1510, "audio real: «whelps incoming» del líder; banda en la sala (Classic, interfaz)"),
        c("IMRKnrIj8b8", 103, 118, "Onyxia volando sobre la banda (Classic, marcos de banda a la izq; 60 usado en otro video)"),
        c("cULw3cMPvPs", 618, 640, "banda bajo el ala de Onyxia, fase final (Classic)"),
    ],
    "prep": [
        c("cULw3cMPvPs", 192, 210, "banda de 40 entrando a la sala de Onyxia (Classic)"),
        c("WWUxcpmAexg", 4470, 4479, "mazmorra de nivel alto en Forever: Profundidades de Roca Negra (sin comentario)"),
        c("RztAP5jtsSs", 586, 595, "mazmorra de nivel 55-60 en Forever: Faucenegra (sin comentario)"),
        c("K-1n7XdafEE", 2335, 2344, "sanador curando en la Cumbre Inferior en Forever (interfaz)"),
    ],
    "gracias2": [
        c("84Nyu57rqCc", 56, 64, "Hyjal en Forever (limpio; 40 ya usado en otro video → no antes de 56)"),
    ],
    "prep2": [
        c(LO, 1758, 1764, "banda reunida en el Hyjal (oficial)"),
        c(LO, 1764, 1767, "banda peleando en la nieve (oficial)"),
        c(TR, 128, 132, "grupo en una loma del Hyjal al atardecer (limpio)"),
    ],
    "cierre": [
        c(TR, 122, 126, "pasillo de raíces con antorchas y araña (limpio)"),
        c(TR, 129, 131, "grupo de aventureros en una loma (limpio)"),
        c(TR, 134, 136, "pasillo de piedra con portal (limpio; 142+ es la pantalla final)"),
    ],
}

NOTAS = {
    "trailer_SiSLScfbQmQ": {
        "nota": "Hoja cada 2 s (previews/_cand/_h_SiSLScfbQmQ_*.jpg) + subtítulos (_subs/SiSLScfbQmQ.en.txt). Los tiempos del brief "
                "(0:28-1:11 / 1:11-1:30 / 1:30-2:02) eran de la narración; la IMAGEN va así:",
        "0-27": "montaje: Hyjal, entrada nevada, telarañas, cueva helada, salón del trono de Ventormenta (20), gnomo con tigre (24-25)",
        "28-31": "rótulo «BARROW DEEPS / LEVEL 60» sobre la entrada nevada (no usar el rótulo)",
        "32-69": "CAVERNAS: entrada 32-35/64, prisión 36, gigante 38, PUERTA 40-47 y 66-68, túnel y portal 48-52, cristal morado 54-56, "
                 "furbolgs y hipogrifo 58, pasillo de raíces 60-62",
        "70-73": "rótulo «HYJAL SUMMIT / LEVEL 60»",
        "74-89": "CIMA HYJAL: Nordrassil luminoso 74, templete 76-78, ruinas y ancestros 80-89 (narración del Rey Salvaje 76-89)",
        "90-95": "LADY PRESTOR, Bolvar y Anduin en el salón del trono (90-93), salón vacío 94",
        "96-101": "boca de la guarida; 98-101 rótulo «ONYXIA'S LAIR / LEVEL 60»",
        "102-121": "ONYXIA: alas 102-105, nidos 106-107, huevos en el túnel 108-110, cabeza 112, lava 114-115, aliento 116-117, "
                   "en el aire 119-121",
        "122-140": "montaje final (pasillo de raíces, araña, Hyjal, grupo, pasillo con portal); 136-140 «get raid ready»",
        "142-170": "logo WoW Forever / PLAY NOW: NO USAR",
    },
    "sin_buen_candidato": {
        "t_puerta_estatuilla": "estatuilla de búho con ojos de zafiro: no hay video → pegatina con el ícono/modelo de Wowhead o Flow "
                               "«RECREACIÓN».",
        "t_puerta_anillos": "los 4 anillos de los Vigías: sin video → tarjetas de Wowhead (tooltips).",
        "t_puerta_umbrinoth": "Umbrinoth (demonio con dos colmillos de Sombrallama): sin video ni modelo visto → Flow «RECREACIÓN» "
                              "o pegatina con el ícono de los colmillos.",
        "t_puerta_broche": "Broche de los Celadores: el tráiler solo lo nombra (56-61) mientras se ve el cristal morado; el objeto en "
                           "sí → tooltip/ícono de Wowhead.",
        "t_lore_maiev": "Maiev NO sale en «Hermanos de sangre» (la misión la vigilan carceleras sin nombre). Para nombrar a Maiev: "
                        "cinemática oficial (p. ej. «Harbingers - Illidan» mUfOIvlC6Eo, sin mirar) o pegatina. No hay clip mirado.",
        "t_lore_vigias": "los Vigías (Watchers) de Forever no se distinguen en ningún clip; en WC3 hay carceleras en la misión pero "
                         "no las identifiqué cuadro a cuadro → usar LO 1647-1656 (prisión) + pegatina.",
        "h_rey_amuleto": "Amuleto del Rey Salvaje / «cieraguiloso» y el legendario Taldramir: solo texto de los archivos → tooltip "
                         "de Wowhead o Flow «RECREACIÓN».",
        "h_donde_guardian": "el guardián antiguo de la puerta de la Cima: nadie lo ha visto → LO 1623-1629 (gigante) como «lo que "
                            "enseñó Blizzard» o Flow.",
        "h_donde_vuelo": "Bluebell y Fayran Elthas por nombre: los videos de maestros de vuelo (Bue, Thanu) no rotulan cuál es cuál; "
                         "mirar a tamaño real en la fase 2.",
        "o_alianza1_helendis": "Helendis Rivacuerno y su misión: sin clip; la Vigilia de Morgan sí (Bue 45 s). Dragauros/vermintes "
                               "negros de las Estepas: sin clip limpio.",
        "o_alianza1_solomon_bolvar": "Solomon en persona y Bolvar diciendo que no: sin clip propio (Bue 10-23 = ayuntamiento). "
                                     "Para Bolvar: TR 90-93.",
        "o_alianza1_maxwell": "Mariscal Maxwell: sin clip.",
        "o_alianza2_windsor_celda": "Windsor preso en su celda de Roca Negra: no lo encontré limpio (Bue TIuUjzYIdOM 267-1464 recorre "
                                    "Roca Negra; Nul78umtW2g «Marshal Windsor Location» sin mirar).",
        "o_alianza2_argelmach": "Argelmach/Forjainquina: solo F6US--kP-Nk (VETADO, retail). Usar Roca Negra genérica de DankeyKong.",
        "o_alianza2_sello": "Sello de ascensión: sin clip (HRL5jk-8aag vetado: servidor 1.12 + rótulos).",
        "o_horda_goretooth": "Señor de la guerra Dientegore por nombre: 792twKxGAEc 52-60 enseña un orco en la tienda de Kargath (no "
                             "lo rotula); Sangre y truenos es misión nueva de Forever → sin clip.",
        "o_horda_omokk_voone": "Omokk y Voone: solo Coh9FemsNv0 (rótulos amarillos del creador) → pegatina o LBRS genérico.",
        "o_horda_eitrigg": "Eitrigg: sin clip (búsquedas = Retail/BfA).",
        "o_horda_rend": "Rend Puño Negro: O9Gkb73SCuE (UI cargada, marca de web) y Yt7g6oVYDYM/VLER2TftKn8 sin mirar; DankeyKong UBRS "
                        "Forever HSpOGLNdPkQ pendiente de ubicar el tramo.",
        "o_horda_myranda": "Myranda: JEgZNLpsJtc 7-14 es oscuro y con ventana de misión → pegatina de su modelo si no basta.",
        "o_fases_audio_crias": "«muchas crías, encárguense» = Onyxia Wipe Animation RlLl6bBq584 (169-172 «many whelps… handle it»): "
                               "VETADO como imagen (dibujos y fotos de personas) y su 166,5 ya se usó en wow_jugadores_rompieron → "
                               "no reciclar. Alternativa real: 1Eb3E24FQ3c 1501 («whelps incoming», otro líder).",
        "o_fases_fases_exactas": "Fase 3 (rugido/miedo con temblor) y aliento profundo cruzando la sala: no lo pude aislar cuadro a "
                                 "cuadro en Classic (cULw3cMPvPs 416-432 = fuego en el suelo, 456 = bola de fuego en el aire). "
                                 "3Fv45TpyIBI (aliento profundo) trae un DIAGRAMA encima → solo 8-27 sin diagrama. Flow o mapa 3D "
                                 "de la sala para el aliento en línea recta.",
        "prep_consumibles": "pociones/comida/vendas en Forever: todo lo encontrado son LÁMINAS (Recoil Mojo, Bellocke) → pegatinas "
                            "de íconos (Wowhead) sobre gameplay.",
    },
    "reciclar_evitar": {
        "uQuKE0KDgiM": [20, 22.3, 60, 67.3, 95, 100, 106.3, 140, 149.1, 160],
        "xXaXYxcbA6A": "40, 104.3, 105, 134.7, 150, 170.6, 182.9 usados → el Árbol del Mundo en tormenta (≈162) cae a < 15 s: NO",
        "dvueCoFTkCk": "60, 60.7, 85, 90.4, 99.5, 125.7, 128, 145, 188, 212.8 usados → 135 (Hyjal) y 156 (elfa) NO; 230-250 libre",
        "n2Wg46fwmb0": "usado hasta 1300 (otros videos); el bloque de bandas 1617-1773 está libre",
        "cULw3cMPvPs": "30,100,150,250,300,334,400,453.4,480,500,550,600,601.1,700,750 usados → ventanas libres: 0-14, 45-85, 115-135, "
                       "165-235, 265-285, 349-385, 415-438, 515-535, 565-585, 616-685, 715-735, 765-819",
        "84Nyu57rqCc": [40], "_r_TqtE2XlI": [40], "xFGcTAOoAcM": [5, 30], "pwWw_0IL-l8": [20, 40, 60, 90, 120, 150],
        "TIuUjzYIdOM": [400, 600, 1200, 1300, 1800, 2000, 2300], "WWUxcpmAexg": [600, 1500, 3000],
        "5bSGHYQTbQQ": [1500, 2000, 2500, 3000], "1Eb3E24FQ3c": [639, 1377, 1464.4, 1974.6], "IMRKnrIj8b8": [60.3],
        "fyACirXi3gg": [60], "jMDtrmb6hf4": [345.3, 474.5], "u2cfEH4Tjm0": [30], "RlLl6bBq584": [20, 166.5],
        "MyRgF07MnU0": [99.3, 145.4, 160.3],
    },
    "idioma": "Todo en inglés (cliente/narración) o sin texto. Español: kjOYFDHIAdc (Mr. Acheee, sintonización de Onyxia) sin mirar. "
              "Warcraft III: Reforged (dd5-z7d9X0M, T5-KeKoYGPs, G-fgM_Mc5Hw, WzLcIMcgPSE) y clásico (Pc9FRSHnrFE, 8Kghg1jvPa8).",
}

# Veredicto de cada fuente MIRADA. ok = limpio · recorte = cámara/ventana en una esquina · parcial = solo algunos tramos ·
# vetada = no usar. (idioma, veredicto, motivo)
V = {
    # ---- oficiales
    TR: ("en", "ok", "tráiler oficial de las bandas; rótulos 28-31, 70-73, 98-101; 142+ logo/PLAY NOW (no usar)"),
    LO: ("en", "ok", "Launch Overview oficial; bloque de bandas 1617-1773 (rótulos chicos «BARROW DEEPS» 1641-1644, «HYJAL SUMMIT» "
                     "1689-1692; tarjeta «RAIDS» 1617-1620); 1809+ logo"),
    GT: ("en", "parcial", "Gameplay Trailer oficial: rótulos en casi todo (NEW RAIDS 78, 10 & 20 PLAYER RAIDS 80-85); muy usado"),
    WI: ("en", "parcial", "What is WoW Forever? oficial; 230-250 libre (guarida, entrada nevada, túnel); el resto muy usado"),
    "xXaXYxcbA6A": ("en", "parcial", "cinemática New Horizons: Árbol del Mundo en tormenta ≈162 a < 15 s de tramos usados (150, 170.6)"),
    "OEX-i55We5c": ("en", "vetada", "panel What's Next: escenario y presentadora (1636-1766 habla de las bandas, pero se ve el escenario)"),
    "nQPS_QSOYCU": ("en", "vetada", "Deep Dive: escenario y láminas"),
    "bsg2HmvLT-A": ("en", "vetada", "Evolving a Timeless World: escenario"),
    "NPbTAXZL_2A": ("en", "vetada", "AMV animado 2D (no es el juego)"),
    # ---- Cavernas / Cuna del Invierno / Hyjal / Faucenegra
    "VXDllv9mS0E": ("en", "parcial", "ZWCOL: exploración de la entrada en beta con SUBTÍTULOS quemados abajo y minimapa; vuelo "
                                     "fuera del mapa (no usar salvo 9-17 recortando abajo)"),
    "qzl0dQ_tRR4": ("en", "ok", "Big: exploración en beta (archivos) de la entrada y cuevas de las Cavernas, sin interfaz; 116+ fuera del mapa"),
    "mg0MhIbc8xU": ("en", "vetada", "Recoil Mojo: láminas"),
    "cuFZxBk-BPk": ("en", "vetada", "reusa el tráiler oficial con rótulos"),
    "CP17vgMIPm0": ("en", "vetada", "Fights & Fables: mapas y fichas propias"),
    "RztAP5jtsSs": ("en", "ok", "DankeyKong Faucenegra completa sin comentario (oscuro)"),
    "T2CHQFws4EQ": ("en", "parcial", "Honeythief tanque: interfaz enorme y retrato abajo-izq"),
    "1DMUqFK4Bag": ("en", "vetada", "Guzu: cámara + diario de misiones encima"),
    "nE1D_Q0y_is": ("en", "recorte", "Xaryu Hyjal: cámara abajo-izq (521-966 nieve)"),
    "Q4iLOomvXcM": ("en", "ok", "MatodanDLC Cuna del Invierno sin comentario (4 h; interfaz)"),
    "8KI_IolT15k": ("en", "ok", "Aevrix: de Cuna del Invierno al Hyjal (nieve 50-164, túnel 202-467)"),
    "IG-ZNE0Z01Y": ("en", "ok", "Bue: maestros de vuelo del Hyjal + mapa (62 s)"),
    "VKj1kUe_xXA": ("en", "ok", "Thanu: maestros de vuelo del Hyjal (87 s)"),
    "YAF0ACoC0z4": ("en", "parcial", "Honeythief: mapa abierto y retrato abajo-izq casi todo el video"),
    "vUPCogMQxJc": ("en", "vetada", "33 s, Hyjal viejo sin terminar de Classic (no es la zona de Forever)"),
    "_r_TqtE2XlI": ("en", "vetada", "mapas y página web"),
    "84Nyu57rqCc": ("en", "ok", "Athelarius: Hyjal de Forever, paisaje limpio (40 usado)"),
    "cOYpERsgOzA": ("en", "vetada", "Haajix: subtítulos quemados + modelos de WC3 montados"),
    "bXQoO9mu_Hk": ("en", "parcial", "Cataclysm Hyjal sin comentario: oscuro y de cuevas"),
    "slCPddt5YsQ": ("en", "ok", "Cataclysm: intro del Hyjal ardiendo (solo para la frase de Cataclysm)"),
    "WVWXIx7ORiI": ("en", "parcial", "Cataclysm intro, más interfaz que slCPddt5YsQ"),
    "wYUa7c5Yi0A": ("en", "parcial", "Hindenburg Hyjal de TBC (no es Forever): solo para «no es la banda de Burning Crusade»"),
    "VB_GfsSOkm4": ("en", "vetada", "TBC Hyjal en solitario con cliente moderno (retail)"),
    # ---- Warcraft III
    "dd5-z7d9X0M": ("en", "recorte", "WC3 Reforged Hermanos de sangre; consola/diálogo abajo; celda 1692-1748, liberación 1756-1796"),
    "NvKvy-mJTZk": ("en", "recorte", "WC3 Reforged Hermanos de sangre (Blizzplanet), consola abajo"),
    "Pc9FRSHnrFE": ("en", "recorte", "WC3 clásico Hermanos de sangre; diálogo abajo; jaula 2158-2206"),
    "yK9XhPf8GP0": ("en", "recorte", "WC3 Reforged escenas de Eternity's End con diálogo (Nordrassil 1331)"),
    "T5-KeKoYGPs": ("en", "ok", "WC3 Reforged cinemática final elfa: Archimonde y Nordrassil, limpia"),
    "8Kghg1jvPa8": ("en", "ok", "WC3 clásico cinemática final elfa"),
    "QFbeROsgjfY": ("en", "parcial", "escenas en motor con diálogo; Illidan y Arthas (no hace falta)"),
    "G-fgM_Mc5Hw": ("en", "recorte", "WC3 Reforged Batalla del Monte Hyjal, consola abajo"),
    "WzLcIMcgPSE": ("en", "recorte", "WC3 Reforged todas las escenas de Eternity's End, diálogo abajo"),
    "x0z4kGmneDU": ("en", "vetada", "WC3 TFT Kael/Vashj contra Maiev (otra historia) + imagen ajena 167"),
    # ---- Onyxia
    "nzJlJRFEGlI": ("en", "vetada", "Recoil Mojo: láminas"),
    "xFGcTAOoAcM": ("en", "parcial", "entrada en Forever 16-42, pero 5 y 30 ya usados en otros videos → casi todo reciclado"),
    "DPHokH4RKOk": ("en", "vetada", "28 s, rayos de colores, Wrath"),
    "sqoLes2qgA4": ("en", "parcial", "Classic Era: camino de noche a la cueva, interfaz cargada"),
    "cULw3cMPvPs": ("en", "parcial", "Hindenburg Onyxia sin comentario (Classic, interfaz); MUY usado: solo ventanas libres (ver reciclar_evitar)"),
    "bYU-3Dv2nm4": ("en", "ok", "Nalowale 40 en Classic, interfaz; nombres de jugadores grandes 219-288"),
    "bJRRGOAxaLA": ("en", "recorte", "Traviseen: cámara abajo-izq; Onyxia 698-1116"),
    "5bSGHYQTbQQ": ("en", "parcial", "Akadin: interfaz enorme; muy usado"),
    "1Eb3E24FQ3c": ("en", "parcial", "Power Hour primer raid: interfaz enorme; audio «whelps incoming» 1501; Onyxia en el aire 1754-2093"),
    "3Fv45TpyIBI": ("en", "parcial", "diagrama de la sala encima desde 34; 8-27 sin diagrama"),
    "Pwu2f8XxpFw": ("en", "parcial", "mago POV, marcos de banda grandes a la izq"),
    "MyRgF07MnU0": ("en", "parcial", "interfaz enorme; ya usado 3 veces"),
    "faMCkBxUK3c": ("en", "vetada", "Onyxia de Wrath (3.2) con interfaz moderna"),
    "IMRKnrIj8b8": ("en", "ok", "Onyxia Classic, marcos de banda a la izq (60 usado)"),
    "gRU48x7zjgw": ("en", "parcial", "vanilla 2005-6 Discordia, archivo de baja resolución"),
    "RlLl6bBq584": ("en", "vetada", "Onyxia Wipe Animation: dibujos y FOTOS de personas; audio con tacos; 166,5 ya usado"),
    "pwWw_0IL-l8": ("en", "vetada", "187 s y ya usado en 20/40/60/90/120/150 (todo reciclado)"),
    "Ig_x48bSRAM": ("en", "parcial", "vanilla 2006 Terenas (archivo): rótulo «Deep Breath Count» 225, créditos 245"),
    # ---- cadena Alianza
    "BwyCVBJXtLU": ("en", "recorte", "Honeythief cadena Alianza: retrato rojo abajo-izq e interfaz grande"),
    "V8UF2oirMkM": ("en", "vetada", "Bulwark: rótulos grandes en cada paso"),
    "TIuUjzYIdOM": ("en", "ok", "Bue cadena Alianza (Classic/SoD) sin voz: Roca Negra 267-1464, Estepas 1663, Ventormenta 1863-2461"),
    "fdOZDwNiRRg": ("en", "vetada", "cámara grande + carteles «BE RIGHT BACK»"),
    "CoFATv1dcrM": ("en", "ok", "Echoes of Warcraft: escolta de Windsor y LADY PRESTOR → ONYXIA (372-395), casi sin interfaz"),
    "jMDtrmb6hf4": ("en", "ok", "Thready704: escolta y revelación 584 (345/474 usados)"),
    "01bA-I7tnEo": ("en", "ok", "Rogdor7 45 s: Onyxia revelada en el salón, limpio"),
    "wY9kfXYhnd8": ("en", "vetada", "subtítulos/rótulos quemados de la hermandad"),
    "u2cfEH4Tjm0": ("en", "parcial", "escolta con interfaz cargada (30 usado)"),
    "5DZFhW7IDLM": ("en", "parcial", "escolta con interfaz; salón 438-477"),
    "x0AHEGKkgps": ("en", "parcial", "Roca Negra Classic Era, oscuro e interfaz"),
    "CbRnU8TeQBM": ("en", "parcial", "fuga de la prisión, oscuro e interfaz"),
    "sUNvP3p3-NY": ("en", "ok", "Bue Vigilia de Morgan (45 s; mapa 21-34)"),
    "syt9waYjhCc": ("en", "ok", "Kelarirn: Estepas Ardientes, exploración limpia"),
    "BZOX4gIsiEs": ("en", "ok", "Bue Solomon (26 s; mapa 2-8)"),
    "9Y-iBlc6d7I": ("en", "parcial", "Villa del Lago con interfaz y nombres"),
    "fP8ukuxpTQw": ("en", "ok", "Bue John Andrajoso (44 s; mapa 10, 37-44)"),
    "bFhI_NkrT0E": ("en", "parcial", "rótulos de instrucciones encima"),
    "OhoaxtO_ayg": ("en", "parcial", "Zelgraz Haleh: cuadros grises tapando el chat; Haleh 83-92"),
    "uidnaJjIzH0": ("en", "parcial", "carteles de título 30/50/57"),
    "WWUxcpmAexg": ("en", "ok", "DankeyKong Roca Negra Forever sin comentario (600/1500/3000 usados)"),
    "F6US--kP-Nk": ("en", "vetada", "Roca Negra de RETAIL (paseo del tiempo)"),
    "HSpOGLNdPkQ": ("en", "ok", "DankeyKong Cumbre Superior Forever sin comentario"),
    "fyACirXi3gg": ("en", "parcial", "Drakkisath con interfaz grande (60 usado)"),
    "3HLaTJLY2zk": ("en", "parcial", "cazador, interfaz y oscuro"),
    "i8cQMNuZLVU": ("en", "vetada", "interfaz de sanador con cajas de color en el centro"),
    "6DesVGRMsKQ": ("en", "ok", "BloodyFox: Drakkisath (Classic, interfaz)"),
    "iUpF8Y9ABLw": ("en", "vetada", "servidor privado Mond-WoW + carteles"),
    # ---- cadena Horda
    "JoQdop4vg9Q": ("en", "recorte", "Xaryu: cámara abajo-izq y rótulos «DUSTWALLOW MARSH*» 545-598"),
    "vwuMM7hZswM": ("en", "vetada", "ilustraciones IA (gnoma) y mapas"),
    "Cxpj_8bf6O4": ("en", "vetada", "láminas"),
    "3ve6XZ_71b0": ("en", "vetada", "láminas"),
    "RRvgRBA0zRg": ("en", "recorte", "Drygos brujo Forever, cámara abajo-izq, 2 h 45"),
    "dZ11nyF6fAI": ("en", "vetada", "cámara grande"),
    "9riLgSyOayk": ("en", "parcial", "ruta a Rexxar: mapas e interfaz, Rexxar no aparece en los cuadros"),
    "blNeMKJbSXs": ("en", "parcial", "Peste del Oeste con interfaz y ventanas de misión"),
    "JEgZNLpsJtc": ("en", "parcial", "Myranda, oscuro y con ventana de misión 18-63"),
    "6IrngEdmb2s": ("en", "recorte", "Rexxar con su oso, ventana de misión a la izq"),
    "KBdXii4Ai4U": ("en", "ok", "Brasaliza y el disfraz (Classic, interfaz)"),
    "VQsnCCUFuWQ": ("en", "ok", "Zelgraz Somnus (Classic, interfaz)"),
    "TQwfdylULYg": ("en", "ok", "Thanu Somnus Forever (68 s)"),
    "BiZhwICOcOc": ("en", "ok", "Thanu Chronalis Forever (84 s)"),
    "04PklxfJ5Cw": ("en", "ok", "Zelgraz Chronalis (mapa 9)"),
    "JxiBhtlEwCA": ("en", "vetada", "no se pudo leer (0/12 cuadros)"),
    "yjMLw5qfmzA": ("en", "parcial", "Axtroz, metraje viejo de baja resolución"),
    "yxJOquelkFE": ("en", "ok", "BloodyFox Arúspice en Mazthoril (Classic, interfaz; mapa 50)"),
    "YejFvQAZpbs": ("en", "parcial", "guía con interfaz cargada y mapas"),
    "L89IAImdJ88": ("en", "vetada", "cámara + rótulo «Hardcore Wow»"),
    "HRL5jk-8aag": ("en", "vetada", "servidor 1.12 (Q-Gaming) + rótulos de instrucciones"),
    "SAV-IFZc9DE": ("en", "vetada", "reusa el tráiler oficial"),
    "O9Gkb73SCuE": ("en", "parcial", "Rend en Classic, interfaz enorme y marca de web"),
    "Coh9FemsNv0": ("en", "parcial", "rótulos amarillos del creador"),
    "K-1n7XdafEE": ("en", "ok", "Cumbre Inferior Forever (sanador, interfaz)"),
    "gd-Faatwvl0": ("en", "ok", "Thrall en Orgrimmar (59 s; mapas 5-23)"),
    "_7dPcK7jHug": ("en", "ok", "Bue Kargath (36 s; mapa 17-30)"),
    "792twKxGAEc": ("en", "ok", "Kargath, Classic (mapa 71)"),
    "GQvHAX7rd_Q": ("en", "parcial", "Vermiothalak 45 s con cartel de título y «Thanks for watching»"),
    "qx8zoO-xIlw": ("en", "parcial", "ruta a Vermiothalak, oscuro; rótulo 141"),
    "CJSplnCzIXU": ("en", "vetada", "rótulos de instrucciones + meme de cara"),
    # ---- preparación
    "ktyMy6STAd0": ("en", "vetada", "láminas"), "qMoQXGzcBQA": ("en", "vetada", "láminas"),
    "JMB6EaBRxP4": ("en", "parcial", "DalaGG: rótulos de capítulo arriba-izq y logo de Forever arriba-der"),
    "AvYpOvrEDqA": ("en", "vetada", "cámara abajo-izq todo el video"),
    "KYduJrqzN6U": ("en", "vetada", "reusa el tráiler oficial + láminas"),
    "9GdqWaavLuo": ("en", "parcial", "chamán con interfaz enorme, 3 h"),
}

if __name__ == "__main__":
    meta = {}
    if os.path.exists("_busqueda_yt.json"):
        for g, qs in json.load(open("_busqueda_yt.json", encoding="utf-8")).items():
            for q, lst in qs.items():
                for i, d, ch, t in lst:
                    meta.setdefault(i, {"canal": ch, "titulo": t, "dur": int(float(d or 0))})
    for f in os.listdir("."):
        if f.startswith("_muestras") and f.endswith(".log"):
            for ln in open(f, encoding="utf-8", errors="replace"):
                m = re.match(r"([\w-]{11}): (\d+)s \d+/\d+ · (.*)", ln.strip())
                if m:
                    d = meta.setdefault(m.group(1), {"canal": "", "titulo": "", "dur": 0})
                    d["titulo"] = d["titulo"] or m.group(3)
                    d["dur"] = d["dur"] or int(m.group(2))
    usados = json.load(open("_usados_otros.json", encoding="utf-8")) if os.path.exists("_usados_otros.json") else {}
    out = {}
    for i, (lang, ver, mot) in sorted(V.items()):
        m = meta.get(i, {})
        out[i] = {"url": Y(i), "canal": m.get("canal", ""), "titulo": m.get("titulo", ""), "dur": m.get("dur", 0),
                  "idioma": lang, "veredicto": ver, "motivo": mot}
    problemas = 0
    for k, lst in C.items():
        for x in lst:
            vid = x["url"][-11:]
            if vid not in V:
                print("SIN VEREDICTO:", k, vid); problemas += 1
            elif V[vid][1] == "vetada":
                print("¡VETADA USADA!:", k, vid); problemas += 1
            for f, d in usados.get(vid, []):
                if abs(d - x["desde"]) < 15:
                    print(f"RECICLA ({k}): {vid}@{x['desde']:g} a {abs(d - x['desde']):.1f} s de {f}@{d:g}"); problemas += 1
            dur = out.get(vid, {}).get("dur", 0)
            if dur and x["hasta"] > dur:
                print(f"FUERA ({k}): {vid} hasta {x['hasta']} > dur {dur}"); problemas += 1
    cand = {"_nota": __doc__.strip().splitlines()[0], **NOTAS, **C}
    json.dump(cand, open("_candidatos.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(out, open("_fuentes_meta.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    n = sum(len(v) for v in C.values())
    fu = {x["url"][-11:] for v in C.values() for x in v}
    cnt = {v: sum(1 for x in V.values() if x[1] == v) for v in ("ok", "recorte", "parcial", "vetada")}
    print(f"{len(C)} escenas · {n} candidatos · {len(fu)} fuentes en candidatos · {len(out)} fuentes con veredicto {cnt} · "
          f"{problemas} problemas")
