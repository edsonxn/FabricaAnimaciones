# -*- coding: utf-8 -*-
"""Plan de clips POR FRASE -> plan_frases.json (31-dic-2026; NADA descargado: YouTube pedía verificación de robot).
Origen de cada segundo, al final de la nota:
  [er_*]     = segundo ya usado/mirado en otro video de Runa (plan_frases o hojas): fiable
  [cap]      = capítulo o descripción del video citado en dossier.md: MIRAR la hoja al bajar y ajustar
  [LOCAL]    = el video ya está en X:/FabricaPesados/videos/er_fia_atrocidades/_cache/<id>.mp4: no hay que bajarlo
OJO: los segundos avanzan 14 s cuando una frase repite opción (asignar_clips.py).
    python plan_clips.py     escribe el plan, dice qué frases no tienen clip y qué planos se repiten"""
import json, sys
sys.path.insert(0, ".")
GD, GA = "QiBbpaIssO0", "0yndyIE4jdA"          # todos los diálogos de Gideon (Stratek) · Gideon con la Mesa en llamas (Terry Goodwin)
HR, NP, NG, NV = "yr70M7htIyI", "Z5gyQoYMAPE", "kEbyJcUMPGk", "wGXvqHpxaJM"
P1, P2, PN = "GUjCDZHlCaw", "n8nE4bihxeI", "eBgwPG84YFA"
AL, AF, MR = "U-IMQVYeI8s", "Ogs11ER9u34", "Huip3TdEOdU"
SV, SB, DO = "j2pqoZYSy7E", "NegxKs8hpVg", "dJdqBGe3-QU"
MO, MV, CE, PG, PL = "L4zVRGHc1yQ", "0NXs2RvWdxA", "rTz4PyJYphw", "qMPd4uoSsV0", "Ctr0r9iuVJg"
MH, PA, LG = "3h5IIdRbqGc", "0TgCfhikJic", "HJ6EIysyst8"
M1, M2, S9 = "OKtLcC76vDo", "_RnAiV_mGZ4", "IOlTRGAKUH8"
PLAN = {
 # --- gancho
 "intro_0": [(GD, 816, "VOZ DEL JUEGO: Gideon se alegra por Miquella; el clip y ambiente_por salen del MISMO segundo [cap]")],
 "introb_0": [(M1, 5, "Gideon recibe la noticia, otra toma [cap: segundo sin mirar]"), ("-5WmVZg9iEA", 2, "entra al estudio [er_]"), (M2, 5, "Gideon habla de Miquella [cap: segundo sin mirar]")],
 "introb_1": [("kZ4pC3lkIKU", 2, "Gideon tras el escritorio, 720p [er_]"), ("fYz6wYgdZfw", 2, "Gideon de cerca [er_]"), (MR, 2100, "la Mesa Redonda [er_]"), (MR, 2480, "Gideon en su despacho [er_]")],
 "introb_2": [("lQE8TsVov68", 180, "el despacho [er_]"), ("kZ4pC3lkIKU", 20, "Gideon, plano cerrado [er_]")],
 # --- 5 · la Mesa Redonda arde
 "p5_0": [(GA, 2, "la Mesa Redonda en llamas [cap: segundo sin mirar]")],
 "p5_1": [("SaDOaZn0OQ0", 168, "salón de la Mesa Redonda [LOCAL]"), (MR, 2216, "Hewg en el yunque [er_]"), (MR, 2156, "Roderika sentada [er_]"), ("SaDOaZn0OQ0", 230, "pasillos [LOCAL]")],
 "p5_2": [("-q7O-BrN5Jg", 88, "nieve, camino de la Forja [er_]"), ("L-7qooc9Lm0", 18, "la Forja [er_]"), ("L-7qooc9Lm0", 84, "el Árbol se incendia [er_]"), (HR, 20, "vuelta a la Mesa en llamas [er_]")],
 "p5_3": [(HR, 30, "fuego en los pasillos [er_]"), (HR, 60, "Hewg golpea el metal con fuego [er_]"), (HR, 100, "Roderika pide ayuda [er_]"), (HR, 150, "Hewg rezando / no se va [er_]")],
 "p5_4": [(GA, 12, "se entra al despacho con humo [cap: sin mirar]"), (GD, 847, "Gideon, Mesa en llamas [cap]")],
 "p5_5": [(GA, 30, "«no te preocupes» [cap: sin mirar]"), (GD, 861, "se queda a aprender [cap]")],
 "p5_6": [(GA, 60, "Gideon y sus libros, fuego [cap: sin mirar]")],
 "p5b_0": [("d2FRpV9KrkY", 1586, "la nieve y la Forja [er_]"), (HR, 40, "Mesa ardiendo [er_]")],
 "p5b_1": [(HR, 70, "Hewg [er_]"), (HR, 180, "Roderika y Hewg [er_]"), (HR, 195, "Roderika [er_]"), (GA, 45, "Gideon habla de sí mismo [cap: sin mirar]")],
 "p5b_2": [(AL, 30, "la aldea, de lejos [er_]"), (AF, 2120, "la aldea en llamas [er_]"), (AL, 91, "cadáveres de albináuricos [er_]"), (AF, 2280, "la aldea [er_]")],
 "p5b_3": [("rTz4PyJYphw", 224, "PROVISIONAL: hace falta el despacho VACÍO (grabarlo o buscarlo); si no hay clip lo hace T2 del Atlas, sin la figura [falta]")],
 # --- 4 · Nepheli
 "p4_0": [(NG, 3, "Nepheli, cara [er_]")],
 "p4_1": [(NG, 13, "Nepheli habla [er_]"), ("gNNFokXwZrY", 48, "pelea con Godrick [er_]"), (MR, 300, "Godrick [er_]"), ("gNNFokXwZrY", 144, "Godrick, brazo de dragón [er_]")],
 "p4_2": [(GD, 402, "Gideon habla de Nepheli [cap]"), (NG, 31, "Nepheli [er_]"), (GD, 416, "Gideon [cap]")],
 "p4_3": [(GD, 427, "por qué la adoptó [cap]"), (NG, 58, "Nepheli [er_]")],
 "p4_4": [(NG, 67, "Nepheli habla de la promesa [er_]"), (NG, 77, "Nepheli [er_]")],
 "p4_5": [(AL, 10, "llega a la aldea [er_]"), ("10dpBUHsIyM", 36, "Nepheli en la aldea [er_]"), (AL, 121, "los muertos [er_]")],
 "p4_6": [(AF, 1640, "la aldea [er_]"), (AF, 1680, "la aldea, otra casa [er_]"), (AL, 151, "cadáveres [er_]"), (AL, 181, "la aldea [er_]"), ("P", 0, "FALTA clip de la Lectora de Dedos leyendo la mano: mientras, pegatina lectora.png GRANDE [falta]")],
 "p4_7": [("az2SBS2fFNU", 120, "Nepheli contra el Asesino de augurios [er_]"), ("10dpBUHsIyM", 64, "pelea [er_]"), (GD, 454, "Gideon: ya no le sirve [cap]")],
 "p4b_0": [(NP, 5, "Nepheli hundida junto a la forja [cap: sin mirar]"), (NP, 40, "Nepheli hundida [cap: sin mirar]"), (NP, 80, "le das las cenizas [cap: sin mirar]")],
 "p4b_1": [(NV, 18, "Nepheli en el trono de Velo [er_]"), (NV, 36, "Nepheli y Kenneth [er_]")],
 "p4b_2": [(GD, 440, "Gideon: ya no es su padre [cap: mirar]"), ("fYz6wYgdZfw", 18, "Gideon [er_]")],
 "p4b_3": [("U-hb0vL5sgg", 945, "el jugador ante Gideon [er_]")],
 "p4b_4": [(NG, 45, "Nepheli de cerca; nadie la mata en pantalla [mirar]"), ("10dpBUHsIyM", 90, "Nepheli cansada [er_]")],
 "p4b_5": [(PN, 45, "Nepheli [er_]")],
 # --- 3 · la poción
 "p3_0": [(SV, 906, "Seluvis en su torre [er_]")],
 "p3_1": [("j1JNTud0RFw", 60, "la torre de Seluvis [er_]"), (SV, 940, "Seluvis, máscara [er_]"), (SV, 988, "da la poción [er_]")],
 "p3_2": [(P1, 3, "le enseñas la poción a Gideon [cap: sin mirar]"), (GD, 478, "Gideon ante la poción [cap: mirar]")],
 "p3_3": [(GD, 494, "no piensa meterse [cap]"), (P1, 20, "Gideon [cap: sin mirar]")],
 "p3_4": [(P2, 5, "entregas el frasco [cap: sin mirar]"), (GD, 508, "pide el frasco [cap: mirar]"), (P2, 25, "Gideon con el frasco [cap: sin mirar]")],
 "p3_5": [(P2, 45, "se ríe de Seluvis [cap: sin mirar]")],
 "p3_6": [("vpBRYiQ5bio", 38, "Rennala, 2.ª fase [er_rennala]"), ("vpBRYiQ5bio", 66, "luna de Rennala [er_rennala]"), ("xzYdG6KV-wQ", 723, "Ranni [LOCAL]")],
 "p3b_0": [(GD, 522, "variante «no» [cap]"), (P1, 45, "Gideon se queja [cap: sin mirar]"), (NP, 60, "Nepheli hundida [cap: sin mirar]")],
 "p3b_1": [(P1, 60, "Gideon [cap: sin mirar]")],
 "p3b_2": [(DO, 6, "marioneta de Nepheli [er_]"), (DO, 24, "marioneta de Nepheli [er_]"), (SB, 45, "marionetas del sótano [er_]"), (PN, 21, "se le ofrece la poción [er_]")],
 "p3b_3": [(SB, 21, "sótano de Seluvis [er_]"), (SB, 61, "marionetas [er_]"), (SB, 93, "marioneta [er_]"), (SV, 1028, "Seluvis [er_]")],
 "p3b_4": [(P2, 15, "le das el frasco [cap: sin mirar]"), (NG, 24, "Nepheli a salvo [mirar]")],
 "p3b_5": [("SaDOaZn0OQ0", 280, "la Mesa Redonda desde la galería [LOCAL]"), (MR, 2500, "Gideon en el despacho [er_]")],
 "p3c_0": [("3W_Is9Lz2G8", 16, "Ensha junto a la puerta [er_]"), ("3W_Is9Lz2G8", 26, "Ensha, armadura [er_]")],
 "p3c_1": [("gcxjsITgfBA", 56, "medio medallón [er_]"), ("aq7joLP1u8w", 58, "Ensha ataca en la Mesa [er_]"), ("DyGhuI1Qu4E", 5, "Gideon se disculpa [cap: sin mirar]"), (GD, 545, "Gideon tras Ensha [cap]")],
 "p3c_2": [(LG, 245106, "el medallón completo; longplay de horas: bajar SOLO el tramo [er_]"), (GD, 571, "Gideon recuerda a Ensha [cap]"), (GD, 597, "«has llegado más lejos» [cap]")],
 "p3c_3": [("DyGhuI1Qu4E", 50, "donde cayó Ensha [cap: sin mirar]")],
 # --- 2 · estaba todo roto
 "p2_0": [(MR, 2315, "Enia y los Dos Dedos [er_]")],
 "p2_1": [("U-hb0vL5sgg", 965, "Gideon explica [er_]"), (GD, 100, "Gideon [er_]"), (GD, 140, "Gideon [er_]")],
 "p2_2": [("gNNFokXwZrY", 276, "cae Godrick [er_]"), (MR, 2465, "los Dos Dedos [er_]"), ("Pu8C0kStHvk", 300, "Enia traduce [er_]")],
 "p2_3": [(LG, 260150, "Árbol Hierático, raíces; bajar SOLO el tramo [er_]"), ("CN9X0Yk6BqE", 15, "Árbol Hierático [er_]"), ("P", 0, "ficha real: pegatina fortaleza_divina.png GRANDE")],
 "p2_4": [("kS5bYCb3ZRg", 135, "Malenia [er_]"), ("kS5bYCb3ZRg", 405, "Malenia, flor [er_]"), ("Cc6o9P9Vj-Y", 60, "Malenia, parry [er_]")],
 "p2_5": [("Pu8C0kStHvk", 330, "los Dedos tiemblan [mirar]"), (MR, 2340, "los Dos Dedos [er_]"), ("L-7qooc9Lm0", 98, "el Árbol [mirar]"), (GD, 120, "Gideon habla de los Dedos [cap]")],
 "p2_6": [("Pu8C0kStHvk", 315, "los Dedos quietos [mirar]")],
 "p2_7": [(GD, 240, "Gideon [er_]"), (GD, 340, "Gideon [er_]")],
 "p2b_0": [(MO, 196, "cinemática de Morgott [er_]"), (MO, 636, "muere Morgott [er_]"), (MO, 666, "muro de espinas [er_]")],
 "p2b_1": [(GD, 381, "tras Morgott, lo admite [cap]"), (GD, 392, "Gideon [cap]"), ("d2FRpV9KrkY", 1458, "cruzando la nieve [er_]"), ("d2FRpV9KrkY", 1540, "nieve, gigantes [er_]")],
 "p2b_2": [(CE, 572, "Leyndell en ceniza, Árbol ardiendo [er_]"), (PL, 12, "Gideon de pie en la ceniza; marca OHM: RECORTE .1 [LOCAL]"), (PG, 8, "Gideon, sin HUD [er_]")],
 "p2b_3": [(GD, 902, "Gideon antes del combate [cap]"), (S9, 10, "Gideon, versión en español [cap: sin mirar]")],
 "p2b_4": [("bVWauAYPe60", 110, "Rykard [er_]"), ("kS5bYCb3ZRg", 480, "Malenia, flor escarlata [er_]"), (MH, 150, "Mohg, sangre [er_]"), (PL, 54, "Gideon lanza hechizos; RECORTE .1 [LOCAL]"), (PG, 52, "Gideon ataca [er_]")],
 "p2c_0": [(PL, 128, "cae Gideon; RECORTE .1 [LOCAL]"), ("P", 0, "ficha real: pegatina armadura_gideon.png GRANDE")],
 "p2c_1": [(CE, 650, "ceniza y Árbol ardiendo [er_]"), (CE, 700, "ceniza [er_]")],
 "p2c_2": [("rPHlsuPqZRM", 10, "PROVISIONAL Mesa Redonda [mirar]"), (S9, 80, "fin del combate con Gideon [cap: sin mirar]")],
 # --- cierre a mitad
 "cierre_0": [("Jp0TOHlIOcA", 47, "Parches [LOCAL]"), ("WkvW9F93T9g", 65, "Rellana [LOCAL]"), ("pecrcqqbrNE", 147, "la llama frenética [er_]")],
 "cierre_1": [(PG, 22, "Gideon sin HUD [mirar]")],
 # --- 1 · Miquella
 "p1_0": [(MH, 18, "el capullo [er_]")],
 "p1_1": [(CE, 400, "la ceniza [er_]"), (MH, 120, "pelea con Mohg [er_]"), ("Pqy93_M67Jg", 216, "Maliketh [er_]"), ("SaDOaZn0OQ0", 200, "la Mesa Redonda [LOCAL]")],
 "p1_2": [("8D_h_1cNz28", 96, "Radahn [er_]"), ("PjsA-1jRC98", 128, "Rykard [er_]"), (MV, 84, "Morgott [er_]"), ("dPTs7bb3keE", 710, "Árbol Hierático, el hueco vacío [er_]")],
 "p1_3": [(GD, 410, "Gideon [er_]")],
 "p1_4": [(PA, 336, "baja al Palacio de Mohgwyn [er_]"), (PA, 528, "lago de sangre [er_]"), (MH, 24, "Mohg y el capullo, el brazo [er_]"), (MH, 48, "el capullo de cerca [er_]")],
 "p1_5": [("qrHVvsFSNJo", 149, "Lusat [er_sellen]"), ("MlJ1ZRr-8hI", 12, "Lusat [er_sellen]"), ("cBjnddYuLwA", 18, "Sellen, bola de cabezas [er_sellen]"), ("cBjnddYuLwA", 28, "la bola [er_sellen]")],
 "p1b_0": [(M1, 20, "se alegra y paga [cap: sin mirar]"), (M1, 45, "Gideon [cap: sin mirar]")],
 "p1b_1": [(M1, 80, "le hablas otra vez [cap: sin mirar]"), (M2, 20, "Gideon [cap: sin mirar]")],
 "p1b_2": [(GD, 830, "VOZ DEL JUEGO: la duda; clip y ambiente_por del MISMO segundo; localizar la línea exacta al bajar [cap]")],
 "p1c_0": [(M1, 110, "Gideon [cap: sin mirar]")],
 "p1c_1": [(M1, 130, "Gideon [cap: sin mirar]"), (M2, 38, "Gideon [cap: sin mirar]")],
 "p1c_2": [(MH, 72, "el capullo [er_]"), (MH, 100, "Mohg ante el capullo [er_]")],
 "p1c_3": [(HR, 10, "Mesa ardiendo [mirar]")],
 "p1c_4": [(PA, 648, "el palacio desde el lago [er_]"), (PA, 672, "el palacio [er_]")],
 "p1c_5": [("P", 0, "tarjeta del canal hermano: pegatina cronicas_tamriel.png; sin clip de otro juego (§R04)")],
 "p1c_6": [("kZ4pC3lkIKU", 10, "Gideon tras el escritorio [er_]"), (GD, 780, "Gideon [er_]"), (GD, 680, "Gideon [er_]")],
}
VETADOS = {"nVLhjB2o-ps": "Jason's Video Games Source", "UlCFIxbBR6g": "Stelazios", "2EFRSPIDjTQ": "Shirrako", "2OeHibcPujg": "Shirrako", "hwIlTyTVBP0": "Shirrako", "D_iqjI2p7F4": "Shirrako", "1S-b0dNWr8o": "Gamerpillar", "eljrH9jvANE": "pgp"}
if __name__ == "__main__":
    import guion
    todas = [f"{e['id']}_{i}" for e in guion.ESCENAS for i in range(len(e["frases"]))]
    out = {k: [{"url": f"https://www.youtube.com/watch?v={v}", "desde": s, "nota": n} for v, s, n in ops if v != "P"] for k, ops in PLAN.items()}
    json.dump({k: o for k, o in out.items() if o}, open("plan_frases.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("con clip", len([k for k in todas if out.get(k)]), "de", len(todas), "| sin clip:", [k for k in todas if not out.get(k)], "| sobran:", [k for k in PLAN if k not in todas])
    print("vetados dentro:", [(k, v) for k, ops in PLAN.items() for v, _, _ in ops if v in VETADOS])
    print("videos distintos:", len({v for ops in PLAN.values() for v, _, _ in ops if v != "P"}))
    n = [t for ops in PLAN.values() for v, _, t in ops if v != "P"]
    print("planos", len(n), "| er_", sum("[er_" in t for t in n), "| LOCAL", sum("[LOCAL" in t for t in n), "| por mirar", sum("[cap" in t or "[mirar" in t for t in n), "| falta", sum("[falta" in t for t in n))
    u = sorted((v, s, k) for k, ops in PLAN.items() for v, s, _ in ops if v != "P")
    print("a menos de 6 s:", [(a, b) for a, b in zip(u, u[1:]) if a[0] == b[0] and b[1] - a[1] < 6])
