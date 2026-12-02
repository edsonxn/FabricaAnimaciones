# -*- coding: utf-8 -*-
"""Plan de clips POR FRASE (1-dic-2026) de «Las atrocidades de MÁRIKA que el juego te ESCONDIÓ», hecho mirando hojas de
contacto a 240p de cada fuente (E:\\FabricaAnimaciones\\_tmp_hojas_marika\\h\\*.jpg: una hoja por fuente o por tramo del
longplay + hojas finas de los momentos exactos; v\\v_NN.jpg = comprobación final de TODAS las opciones, 4 cuadros por clip a
+0,5 / +3 / +6 / +8 s del segundo elegido). Escribe plan_frases.json (lo lee asignar_clips.py).
    python _plan.py
Fuentes limpias (sin comentarista, facecam ni mods): Stratek (HS Hewg, RK Roderika, CS Corhyn, DS el caballero D, RS Rogier,
FS Fia, DE Zampaheces: planos fijos con subtítulos del juego, máx. 1-2 seguidos); Terry Goodwin (HT Hewg y Roderika tras
arder el Árbol, imagen desaturada; DT Zampaheces); CodeQuest (HC Hewg); Alice of Wonderland (HA Hewg acaba el arma
matadioses); numberelee (HL Hewg); SourceSpy91 sin comentarios (P9 Mesa Redonda: Roderika, Hewg, Gideon; DR Raíz profunda,
Fia y Godwyn; P2F catacumbas; P30 Rykard; P35 Leyndell; P38 gigante de fuego; P50 Leyndell en ceniza y el Árbol ardiendo;
P51 Radagon; MA Malenia; BKC Catacumbas del Cuchillo Negro); Giant Enemy Crabtree (CG Corhyn); BonfireVN (GW cadáver de
Godwyn; GT Puerta de la Divinidad en 4K); Soul Cat (FG); intro del juego (BV, CH); tráiler de la historia (TRN) y del DLC (TR);
Lore Turtle (LT, montaje del juego: estatua, eco de Dectus, Márika crucificada); 30 Something Gaming (DL Gran Ascensor de
Dectus); Melina 4K (ME); CW/KB Melina; TS pantalla de título; SpookyFairy (SQ Queelign) y QS (Queelign); SC/SO/SO2 Marcas;
Kami Sensei (KS Puerta, subtítulos del autor 4-12 y 112-124); Brunoborne (BR cinemática Radahn/Miquella); AN Ansbach;
HO/LB el Cornamentado; SV Aldea del Chamán sin comentarios; 100% Guides (GB trenza); ONGBAL (EB Radagon y la Bestia, sin HUD);
RD Radagon; Veloketh (MV Maliketh sin HUD); MI/MO Midra; ST Mohg; RA Ranni; longplay del DLC -7P1VNhon6E (LH Tierras
recónditas: estatua + gesto + Centinelas; LE1/LE2 Enir-Ilim y Ansbach; LS Fortaleza sombría; mismo video → EQUIV «L»).
NeoJetty (HN) SOLO por url fija y como 3.ª opción en p1c_0/p1d_3 (Hewg al final, cielo rojo, 720-748 sin anotaciones).
Descartadas: HP (jugador desnudo), HG (jugador con armadura tipo Master Chief, ¿mod?), CH 336-770 (jugador desnudo), IR
(rótulos del autor arriba-izq. todo el video), IG y NN (logo del canal arriba-dcha.), NC (no sale la estatua), OM (oscuro y
menús), MB (HUD), GC (lavado), ZSSWSUGW-Cs (pgp), FA/LHN/LF (no hicieron falta).
Ojo (marcas, menús, mapas, rótulos; segundos de la fuente):
 - HS: capa dorada 0-186, roja 192+; oscuro 390-426.  HC: menús 12, 30.  HL: menús 10, 32, 78.  HA: menús 0, 42-44.
 - HT: menús 220, 250; logo ELDEN RING 265+.  HN: anotaciones de texto 32-536 y 792; tarjeta final 768 y 824+.
 - RK: TEXTO DEL AUTOR «If you didn't meet her at Stormhill Shack» ≈ 192 (evitar 184-200); pálida tras el Árbol 536+.
 - P9: MAPA 2036; menús 2084, 2228 (breve), 2252-2264, 2444-2456, 2612-2636.  DR: MAPA 60, 780, 2100, 2380; menús 700,
   1620, 1800, 2280, 2320, 2360; rótulo 2140.  CG: menús 180, 240; «SUBSCRIBE TO THE CRAB» 715+.  DS: HUD 384-504.
 - RS: menú 240.  FS: HUD 370, menú 480.  FG: MAPA 0-5; menús 95, 160; negros 220, 280.  LP: menú 82.
 - BV: negros 0-12, 20, 44, 56, 68, 124, 184-188.  TRN: negros 0-16, 28, 40, 72, 92, 120, 152, 184-188; logo 206+.
 - LT: rótulos del canal 60, 114, 150, 222, 312-318; tarjeta final 430+.  DL: LOST GRACE 378, rótulo 387, MAPA 300, 780.
 - ME: LOST GRACE 120; menús 590, 936-960, 1032.  KB: menús 0, 18-22, 32.  CW: logo 0-2, rótulo 12, menús 15, 50, 80-85.
 - SQ: rótulos del autor (amarillo) 36, 288, 360, 564-588; MAPAS 48-72, 180, 228, 300-312, 360-396.  QS: 48-120 plano fijo.
 - SO: MARCA DE AGUA «GAMING WITH ABYSS» abajo-dcha. TODO el video (recorte_por); rótulo 0-4, insignias «SUBSCRIBE»
   36-40, aviso de objeto 75-78, menús 84-88, «THANKS FOR WATCHING» 92+.  SO2: tarjeta 0-4, aviso 60.
 - SC: «SUBSCRIBE TO THE CRAB» 44+.  GT: rótulo «GATE OF DIVINITY» 20, subtítulos del autor 135-175 (comparación DS3).
 - KS: subtítulos del autor 4-12, 112-124.  BR: negro 0-10.  AN: SPOILERS 672.  HO: DEMIGOD FELLED 264.
 - TR: negros 0-17, 25, 48-53, 87-89, 108-115, 133, 140.  SV: aviso 136, menú 224.  GB: rótulo 0-9, aviso 66, menús 72-75.
 - EB: negros 0, 30; blanco 60.  P51: blanco 25; créditos 850+.  RD: blanco 20, 90.  MV: negro 0, 516.
 - P50: menús 475, 1250.  P38: menús 10, 50.  P30: menús 30, 60, 420, 450.  MA: LOST GRACE 15, menú 30.
 - L: rótulos «Scadu Altus» 58139, «Scaduview» 58223, «Enir-Ilim» 83875, «Shadow Keep» 62407; ENEMY FELLED 57827;
   menús 57632, 57662-57668, 58067; MAPAS 57731, 58211; LOST GRACE 58403, 62422; avisos 57650-57652, 57658, 58019.
MOMENTOS EXACTOS comprobados en hoja:
 - Hewg: martillea HS 0-50; «It needs to slay a bloody god» HS 189,8-201; «forget… terror of her» HS 64,4-71,2; plegaria
   HS 143,8-161,5; primer plano HS 240-258; moribundo HS 335,6-341,8; arma acabada HA 2-40.
 - Roderika: «forjar un arma capaz de matar a un dios» RK 513-527; «mátala… a Márika» RK 576,7-587 (pálida).
 - Eco de Dectus (Melina, gracia entre raíces, subtítulo «Become one with the Order…»): ME 566-586, LT 64-77.
 - Ascensor de Dectus DL 393-429.  D: frase RK… DS 269-285; ante la raíz DS 88-168.  Rogier RS 495-503.  Fia FS 508-513.
 - Puerta de la Divinidad: GT 25-50 y 90-120, KS 20-60, BR 15-20 y 100-105.  Enir-Ilim desde abajo L 81105-81155.
 - Ansbach: AN 176,8-192 (hierba azul) y L 84115-84190 (junto a la Puerta).  Cornamentado: HO 13,9-20,6 y 369,4-384,4.
 - Estatua de Márika + gesto «Oh, madre» L 57635-57682 (el muro se abre 57672-57682); Centinelas L 57767-57947.
 - Aldea del Chamán: SV 8-120, tronco SV 120-128 y GB 57-63; L 58043-58055 (tronco).  Márika crucificada: EB 10-20, LT 288-300,
   P51 50, RD 50.  Radagon: EB 70-190, P51 100-250, RD 100-200.  Leyndell en ceniza P50 375-500; el Árbol ardiendo P50 550-575.
"""
import json
import os

L = "-7P1VNhon6E"
F = {  # alias: (id, nota)
    "HS": ("XdYkyHQy4yI", "Stratek: Maestro herrero Hewg (todos sus diálogos; plano fijo)"),
    "HC": ("_CafqPRdFvY", "CodeQuest: Hewg en la Mesa Redonda"),
    "HT": ("yr70M7htIyI", "Terry Goodwin: Hewg y Roderika tras arder el Árbol (desaturado)"),
    "HA": ("78P3LeIpzUM", "Alice of Wonderland: Hewg acaba el arma matadioses"),
    "HL": ("QhvFUsB9CIM", "numberelee: Hewg forjando"),
    "HN": ("0exgahfq0iE", "NeoJetty (url fija, única toma limpia): Hewg al final, cielo rojo"),
    "RK": ("fBR5XJMPnXM", "Stratek: Roderika (Mesa Redonda, chimenea)"),
    "P9": ("Huip3TdEOdU", "SS91: Mesa Redonda (Roderika, Hewg, Gideon)"),
    "CG": ("vTb5IJhL-w0", "Giant Enemy Crabtree: Corhyn en la Mesa Redonda"),
    "CS": ("mkwsj5ypFcM", "Stratek: Corhyn en la Mesa Redonda"),
    "DS": ("q-YL48Rr7L0", "Stratek: D, cazador de quienes viven en la muerte"),
    "RS": ("EbTt4y1bEVc", "Stratek: Rogier en la Mesa Redonda"),
    "FS": ("ocOp0QdSeos", "Stratek: Fia, la Consorte de los Finados"),
    "FG": ("eN6004CgiCI", "Soul Cat: Raíz profunda, ante el Trono de Godwyn"),
    "GW": ("vhmkUYSyMfE", "BonfireVN: el cadáver de Godwyn"),
    "LP": ("_us9nyKAWOc", "Letanía de una muerte digna"),
    "DR": ("KNOGSI89eQo", "SS91 Part 32: Fia, Raíz profunda y Mesa Redonda"),
    "BV": ("7BnZhJg91RQ", "intro del juego"),
    "CH": ("QeJ6ANf5ejM", "intro del juego (cinemática)"),
    "TRN": ("K_03kFqWfqs", "tráiler de la historia (subtítulos de la narración)"),
    "TR": ("6uT8wGtB3yQ", "tráiler de La sombra del Árbol Áureo"),
    "LT": ("LDHuwbF40qA", "Lore Turtle (montaje del juego, sin voz)"),
    "DL": ("KDHLsqf1HPY", "30 Something Gaming: Gran Ascensor de Dectus"),
    "ME": ("d2FRpV9KrkY", "Melina 4K"),
    "CW": ("kEhB6LuFQMM", "Melina en el dormitorio de Márika"),
    "KB": ("Y2h_zzMnqdo", "Kevin B: Melina en un sitio de gracia"),
    "TS": ("tQ0waY_POrg", "pantalla de título de ELDEN RING"),
    "SQ": ("22KtginHZr4", "SpookyFairy: Queelign y el Iris"),
    "QS": ("3wQCfgdGfec", "Queelign"),
    "SC": ("r0d3NdsLw3c", "Giant Enemy Crabtree: Marca cicatrizada de Márika"),
    "SO": ("hBhUUbpOAxg", "Marca ulcerada de Márika (Leyndell)"),
    "SO2": ("aU0hofRWcNk", "Marca ulcerada de Márika (Leyndell)"),
    "GT": ("EzJCz_wEoDU", "BonfireVN: la Puerta de la Divinidad 4K"),
    "KS": ("8fnoPxleS9I", "Kami Sensei: la Puerta de la Divinidad"),
    "BR": ("el-j-bNGl1M", "Brunoborne: cinemática de Radahn y Miquella ante la Puerta"),
    "AN": ("6208qZmD8M4", "Ansbach (diálogos)"),
    "HO": ("INoq5UMCr-o", "el Cornamentado (diálogos)"),
    "LB": ("Sfo5u4vWJ-4", "el Cornamentado al final"),
    "SV": ("c_KJF5Z9B9w", "Aldea del Chamán sin comentarios"),
    "GB": ("iKCoZEBuqPI", "100% Guides: la Trenza dorada"),
    "EB": ("l9OgRfXFHBU", "ONGBAL: Radagon y la Bestia de Elden (sin HUD)"),
    "P51": ("jv-toQeW4lE", "SS91: Radagon y la Bestia"),
    "RD": ("znTaPxOF9tM", "Radagon (sin HUD)"),
    "MV": ("QSF8X-0GiuU", "Veloketh: Maliketh sin HUD"),
    "MI": ("jTMOQgJiwuc", "Midra, Señor de la Llama Frenética"),
    "MO": ("p5GjSndgjCg", "ONGBAL: Midra"),
    "DE": ("cEw6iMyL0pc", "Stratek: el Zampaheces"),
    "DT": ("DU1_1r3_Bqw", "Terry Goodwin: el Zampaheces"),
    "BKC": ("AeID0Nvn9Tc", "SS91: Catacumbas del Cuchillo Negro"),
    "MA": ("kS5bYCb3ZRg", "SS91: Malenia"),
    "P35": ("L4zVRGHc1yQ", "SS91: Leyndell, Capital Real"),
    "P30": ("bVWauAYPe60", "SS91: Rykard"),
    "P50": ("rTz4PyJYphw", "SS91: Leyndell en ceniza"),
    "P38": ("-q7O-BrN5Jg", "SS91: el gigante de fuego"),
    "ST": ("PoTk3y9244M", "Mohg, Señor de la Sangre"),
    "RA": ("W4K4iaLfcug", "final de Ranni"),
    "P2F": ("wBp1Br0773o", "SS91: catacumbas"),
    "LH": (L, "longplay DLC: Tierras recónditas"),
    "LE": (L, "longplay DLC: Enir-Ilim"),
    "LS": (L, "longplay DLC: Fortaleza sombría"),
}

P = {
    "intro_0": "HS 6, HT 30",
    "intro_1": "HS 190, HT 20",
    "introb_0": "HS 200, HS 214",
    "introb_1": "EB 16, LT 288",
    "introb_2": "P50 1025, P38 244, ST 70, TRN 84",
    "introb_3": "RA 136, MA 480",
    "introb_4": "GT 35, DS 160",
    "introb_5": "LT 36, SO2 20",
    "introc_0": "TR 69, LS 62395",
    "introc_1": "TS 20, TRN 206, TS 60",
    "introc_2": "KB 36",
    "p5_0": "BV 204, KB 46",
    "p5_1": "CH 224, KB 6",
    "p5_2": "BV 216, KB 58",
    "p5_3": "LE 81112, SQ 108",
    "p5_4": "LE 81145, SQ 240, LS 62362",
    "p5_5": "SQ 264, LE 81232",
    "p5b_0": "SQ 252, LS 62413",
    "p5b_1": "QS 8, SQ 196",
    "p5b_2": "LE 81085, QS 24",
    "p5b_3": "QS 60, QS 96, SQ 12",
    "p5b_4": "TRN 104, SO 8",
    "p5b_5": "SO2 8, SO 28",
    "p5c_0": "SC 16, TRN 62, SC 4",
    "p5c_1": "SO 64, SO 48, SO2 44",
    "p5c_2": "SO2 30, SC 28",
    "p5c_3": "BKC 465, P2F 3565",
    "p4_0": "DS 90, P2F 3475",
    "p4_1": "DL 393, DL 411, DL 420",
    "p4_2": "ME 566, LT 66, ME 156",
    "p4b_0": "ME 578, LT 76",
    "p4b_1": "CG 24, CG 72, CS 40, CG 96",
    "p4b_2": "DS 180, P9 2108, DS 240",
    "p4b_3": "DS 270, DS 150, FS 340",
    "p4b_4": "LP 56, LP 72, LP 46",
    "p4b_5": "DS 320, LP 30",
    "p4c_0": "GW 22, DR 1350, FG 30",
    "p4c_1": "TRN 52, GW 160, FG 10",
    "p4c_2": "GW 140, DR 1430",
    "p4c_3": "BKC 45, BKC 105, BKC 195",
    "p4c_4": "P50 650, P50 700, BKC 150",
    "p4d_0": "RS 486, RS 300, RS 420",
    "p4d_1": "RS 160, FS 400",
    "p4d_2": "FS 20, FS 508, FS 150, DR 1000",
    "p4d_3": "P51 50, CH 120",
    "p4d_4": "GT 90, GT 118",
    "p3_0": "GT 25, BR 100",
    "p3_1": "LE 81135, KS 40",
    "p3_2": "GT 45, GT 105, KS 30",
    "p3_3": "AN 176, LE 84130, AN 132",
    "p3b_0": "KS 52, AN 186, LE 84160",
    "p3b_1": "BR 110, AN 200",
    "p3b_2": "SV 40, SV 296",
    "p3b_3": "HO 16, HO 120, LB 18, HO 290",
    "p3c_0": "HO 104, LE 81065, LB 30",
    "p3c_1": "HO 370, LB 50, HO 344",
    "p3c_2": "KS 20, BR 20, LE 81095",
    "p3c_3": "MA 135, MA 150",
    "p3c_4": "P9 2480, P9 2500",
    "p3c_5": "LE 83680, LE 83740",
    "p2_0": "LH 57695, LH 57710",
    "p2_1": "SV 24, SV 80",
    "p2_2": "LH 57640, LH 57670",
    "p2_3": "LH 57767, LH 57803",
    "p2_4": "LS 62374, LH 57875",
    "p2_5": "LH 57791, LH 57899",
    "p2b_0": "LH 58038, SV 116, GB 54",
    "p2b_1": "GB 78, SV 92",
    "p2b_2": "SV 104, SV 150",
    "p2b_3": "GB 24, GB 33",
    "p2b_4": "ME 1072, ME 1056",
    "p2b_5": "LH 58283, LH 58331",
    "p2c_0": "SV 320, CH 264",
    "p2c_1": "LE 81075, P50 550",
    "p2c_2": "SV 140, LH 57680",
    "p2c_3": "GB 12, HS 226",
    "p1_0": "P9 2216, HC 44",
    "p1_1": "MV 112, MV 168, MV 536",
    "p1_2": "MV 140, HL 23",
    "p1_3": "HS 20, HT 40, HL 36, HS 240",
    "p1_4": "HS 62, HT 60",
    "p1_5": "HS 144, HS 153, HC 16",
    "p1b_0": "HS 162, HT 150, HL 56",
    "p1b_1": "HL 14, HC 34",
    "p1b_2": "HS 172, HT 70",
    "p1b_3": "HA 4, HA 13, HS 260",
    "p1c_0": "HA 22, HA 31, HS 280",
    "p1c_1": "HS 30, HL 46",
    "p1c_2": "RK 516, HT 100, P9 2156",
    "p1c_3": "RK 568, HT 180, RK 548",
    "p1d_0": "RK 577, HT 195",
    "p1d_1": "HS 250, EB 6",
    "p1d_2": "HL 66, P9 2228",
    "p1d_3": "HS 334, HN 740",
    "p1d_4": "HS 344, LT 298",
    "cierre_0": "P50 572, DS 340",
    "cierre_1": "P50 400, CW 20, ME 1016, CW 55",
    "cierre_2": "EB 70, P51 100, EB 140, RD 100",
    "cierre_3": "RD 46, EB 80, CW 30",
    "cierreb_0": "P35 162, P35 186",
    "cierreb_1": "MI 96, DE 20, MO 25, DT 24",
    "cierreb_2": "BV 112, P30 270, TRN 134, MA 405",
    "cierreb_3": "DL 600, DL 660",
    "cierreb_4": "HS 40, P9 2240",
}

NOTAS = {  # nota específica del momento (se añade a la de la fuente)
    "intro_0": "Hewg encadenado al yunque, martilleando",
    "intro_1": "Hewg hablando solo mientras golpea el metal",
    "introb_0": "Hewg: «It needs to slay a bloody god»",
    "introb_1": "la Reina Márika, rota y clavada en el Árbol",
    "introb_2": "Godfrey · gigante de fuego · Mohg (presagio) · el Círculo de Elden roto",
    "introb_3": "sus hijos: Ranni, Malenia, Mohg",
    "introb_4": "la Puerta de cadáveres · D ante la raíz · la aldea",
    "introb_5": "la estatua de Márika",
    "introc_0": "Messmer y su fuego · la Fortaleza sombría",
    "introc_1": "el título ELDEN RING",
    "introc_2": "Melina en la luz de la gracia",
    "p5_0": "la gracia",
    "p5_1": "la Capilla de la Espera · la gracia en la mano del Sinluz",
    "p5_2": "los Sinluz se levantan",
    "p5_3": "el Reino de las Sombras · Queelign",
    "p5_4": "el Reino de las Sombras y la Fortaleza sombría",
    "p5_5": "Queelign · Enir-Ilim",
    "p5b_0": "Queelign · Fortaleza sombría",
    "p5b_1": "Queelign (invasor fanático)",
    "p5b_2": "el Árbol corrupto del Reino de las Sombras · Queelign",
    "p5b_3": "Queelign recibe el iris",
    "p5b_4": "la guerra de Márika · el santuario del Árbol",
    "p5b_5": "el santuario del Árbol en Leyndell",
    "p5c_0": "Marca cicatrizada · el ojo",
    "p5c_1": "Marca ulcerada: se recoge en Leyndell",
    "p5c_3": "esqueletos que vuelven a la vida",
    "p4_0": "D ante la raíz · catacumbas",
    "p4_1": "el Gran Ascensor de Dectus y sus estatuas",
    "p4_2": "MELINA en la gracia del ascensor (eco de Márika)",
    "p4b_0": "Melina: «Become one with the Order…» · el Árbol",
    "p4b_1": "Corhyn",
    "p4b_2": "D en la Mesa Redonda",
    "p4b_3": "D: exterminar a quienes viven en la muerte",
    "p4b_4": "la Letanía de una muerte digna",
    "p4c_0": "la raíz mortuoria y el cadáver de Godwyn",
    "p4c_1": "Godwyn muerto",
    "p4c_2": "Godwyn en la Raíz profunda",
    "p4c_3": "la Noche de los Cuchillos Negros · sus catacumbas",
    "p4d_0": "Rogier",
    "p4d_2": "Fia",
    "p4d_3": "Márika",
    "p4d_4": "cuerpos fundidos de la Puerta",
    "p3_0": "la Puerta de la Divinidad",
    "p3_1": "la torre y Enir-Ilim · la Puerta arriba",
    "p3_2": "columnas de cadáveres fundidos",
    "p3_3": "ANSBACH habla",
    "p3b_0": "la Puerta · Ansbach",
    "p3b_1": "la luz de la Puerta · Ansbach",
    "p3b_2": "la Aldea del Chamán",
    "p3b_3": "el CORNAMENTADO habla",
    "p3c_0": "el Cornamentado",
    "p3c_1": "el Cornamentado al final",
    "p3c_2": "la Puerta de cadáveres",
    "p3c_3": "Malenia",
    "p3c_4": "diálogos del juego (Gideon)",
    "p3c_5": "subir hacia la Puerta",
    "p2_2": "la estatua de Márika; gesto «Oh, madre» y el muro se abre",
    "p2_3": "los dos Centinelas agrestes",
    "p2_4": "la Fortaleza sombría de Messmer · un Centinela",
    "p2_5": "los dos guardianes",
    "p2b_0": "el tronco enorme entre flores",
    "p2b_4": "Melina · oro",
    "p2c_1": "el Árbol Áureo",
    "p2c_3": "la aldea → Hewg encadenado",
    "p1_0": "Hewg",
    "p1_1": "Maliketh · la Hoja Negra",
    "p1_3": "Hewg encadenado",
    "p1_4": "Hewg: «forget… the terror of her»",
    "p1_5": "HEWG reza",
    "p1b_0": "Hewg rezando",
    "p1b_3": "HEWG sube el arma al máximo",
    "p1c_0": "Hewg y el arma matadioses",
    "p1c_2": "Roderika: el encargo de Hewg",
    "p1c_3": "RODERIKA habla (pálida, tras arder el Árbol)",
    "p1d_0": "Roderika: «mátala… a Márika»",
    "p1d_3": "Hewg moribundo",
    "p1d_4": "Márika rota en el Árbol",
    "cierre_0": "el Árbol ardiendo",
    "cierre_1": "Leyndell en ceniza · el dormitorio de la reina",
    "cierre_2": "Radagon",
    "cierre_3": "Márika rota · Radagon",
    "cierreb_1": "Midra y el Zampaheces",
    "cierreb_2": "Godrick, Rykard, Radahn, Ranni",
    "cierreb_3": "la meseta de Altus y el Árbol",
    "cierreb_4": "Hewg forjando",
}

MIN_SEP = 9
EQUIV = {"LH": ("L", 0), "LE": ("L", 0), "LS": ("L", 0)}
CINE = {  # la misma cinemática en varias fuentes → tiempo común
    "BV": [(0, 243, 0)],
    "CH": [(92, 340, -92)],  # CH ≈ BV + 92 s (misma intro)
}
DUR = {"HS": 431, "HC": 59, "HT": 271, "HA": 44, "HL": 77, "HN": 839, "RK": 587, "CG": 736, "CS": 614, "DS": 508,
       "RS": 612, "FS": 551, "FG": 320, "GW": 183, "LP": 86, "DR": 2392, "BV": 243, "TRN": 229, "LT": 449, "DL": 1094,
       "ME": 1668, "CW": 85, "KB": 67, "TS": 105, "CH": 777, "SQ": 658, "QS": 122, "SC": 61, "SO": 108, "SO2": 62,
       "GT": 221, "KS": 124, "BR": 210, "AN": 705, "HO": 389, "LB": 71, "TR": 194, "SV": 340, "GB": 88, "EB": 506,
       "P51": 1320, "RD": 496, "MV": 558, "MI": 394, "MO": 211, "DE": 417, "DT": 80, "BKC": 797, "MA": 818, "P35": 885,
       "P30": 718, "P50": 1278, "ST": 494, "P38": 512, "RA": 165}


def opciones():
    out = {}
    for k, v in P.items():
        ops = []
        for t in v.split(","):
            a, s = t.split()
            vid, nota = F[a]
            n = nota + (" · " + NOTAS[k] if k in NOTAS else "")
            ops.append({"url": f"https://youtu.be/{vid}", "desde": int(s), "nota": n})
        out[k] = ops
    return out


def usados_antes():
    """url+segundo que ya usaron los demás videos del canal (videos/er_*/plan_frases.json y busquedas.json)."""
    import glob
    u = []
    for f in sorted(glob.glob("../er_*/plan_frases.json") + glob.glob("../er_*/busquedas.json")):
        if "er_marika" in f:
            continue
        try:
            d = json.load(open(f, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        pila = [d]
        while pila:
            x = pila.pop()
            if isinstance(x, dict):
                if x.get("url") and x.get("desde") is not None:
                    u.append((x["url"][-11:], float(x["desde"]), os.path.basename(os.path.dirname(f))))
                pila.extend(x.values())
            elif isinstance(x, list):
                pila.extend(x)
    return u


def lista():
    """[(alias, segundo, clave)] de todo el plan."""
    return [(a, int(s), k) for k, v in P.items() for a, s in (t.split() for t in v.split(","))]


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    out = opciones()
    json.dump(out, open("plan_frases.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    usos = [(EQUIV[a][0] if a in EQUIV else a, s + (EQUIV[a][1] if a in EQUIV else 0), k) for a, s, k in lista()]
    for i, a in enumerate(usos):
        for b in usos[i + 1:]:
            if a[0] == b[0] and a[2] != b[2] and abs(a[1] - b[1]) < MIN_SEP:
                print("  MISMO PLANO:", a, b)
    eq = sorted((s + off, k, a) for a, s, k in lista() for a0, b0, off in CINE.get(a, []) if a0 <= s < b0)
    for i, x in enumerate(eq):
        for y in eq[i + 1:]:
            if y[0] - x[0] >= MIN_SEP:
                break
            if x[1] != y[1] and x[2] != y[2]:
                print("  MISMA CINEMÁTICA:", x, y)
    antes = usados_antes()
    for a, s, k in lista():
        for vid2, s2, f in antes:
            if F[a][0] == vid2 and abs(s - s2) <= 3:
                print("  YA USADO EN", f, ":", k, a, s, "~", s2)
    for a, s, k in lista():
        d = DUR.get(a)
        if d and s + 9 > d:
            print("  PASA DEL FINAL:", k, a, s, "dur", d)
    import guion
    claves = [f"{e['id']}_{i}" for e in guion.ESCENAS for i in range(len(e["frases"]))]
    print(sum(len(v) for v in out.values()), "opciones;", len({F[a][0] for a, _, _ in lista()}), "fuentes")
    print(len(out), "frases con plan; faltan:", [c for c in claves if c not in out], "sobran:", [c for c in out if c not in claves])
