# -*- coding: utf-8 -*-
"""Plan de clips POR FRASE -> plan_frases.json. Segundos mirados en hojas (previews/_h_<id>.jpg) o en dossier §5 (marcados «dossier»: mirar al bajar).
    python plan_clips.py        escribe el plan y dice qué frases no tienen clip y qué planos se repiten"""
import json, os, re, sys
sys.path.insert(0, ".")
V, D, F, O, E = "VUTabmk_AXY", "9L65TnnUPS4", "S4oRav4LUR0", "ocOp0QdSeos", "E9RDtNC3EIU"
X, R, N, Z = "XabbhPQqSu4", "rqF4MwhXCaA", "nReubH6aluA", "ZZSvortbJPY"
L, P, G, C = "SaDOaZn0OQ0", "puPuNj7pxeo", "WGfS93gnrpY", "egk6EyTlreg"      # dossier: mirar la hoja al bajar
Q, M, S, W = "xzYdG6KV-wQ", "QBqVoRMmYEI", "S4z0AjdWEh0", "2U7TaByMqkc"
PLAN = {
 "intro_0": [(V, 18, "abrazo de espaldas, chimenea")],
 "introb_0": [(O, 64, "abrazo, primer plano")],
 "introb_1": [(V, 27, "abrazo de lado"), (V, 10, "menu Let her hold you")],
 "introb_2": [(E, 6, "Fia sentada, cara"), (D, 18, "Fia de pie junto a D"), (Z, 48, "Fortissax rayos")],
 "introb_3": [(O, 431, "abrazo en la Raigambre"), (O, 477, "abrazo en la Raigambre")],
 "p5_0": [(O, 189, "abrazo en la cama")],
 "p5_1": [(V, 1, "Fia sentada hablando"), (E, 30, "cara de Fia")],
 "p5_2": [(O, 17, "Fia habla, jugador de pie"), (O, 75, "abrazo")],
 "p5_3": [(O, 224, "abrazo"), (O, 201, "abrazo")],
 "p5_4": [(X, 52, "golpe a la barra de vida")],
 "p5_5": [(X, 5, "jugador caminando con HUD"), (R, 3, "jugador con HUD")],
 "p5_6": [(R, 16, "golpes y vida"), (R, 153, "golpe y vida")],
 "p5b_0": [(O, 86, "«still aflame in your breast»")],
 "p5b_1": [(E, 78, "cara de Fia")],
 "p5b_2": [(O, 40, "Fia habla"), (O, 29, "Fia habla")],
 "p5b_3": [(O, 97, "«Deathbed Companion»"), (O, 114, "oficio"), (O, 178, "abrazo")],
 "p5b_4": [(O, 133, "«chased from my birthplace»"), (O, 144, "abrazo")],
 "p4_0": [(X, 72, "tres campeones")],
 "p4_1": [(X, 35, "aparece el primero"), (R, 95, "tres a la vez"), (X, 153, "ultimo campeon y botin")],
 "p4_2": [(R, 55, "Rogier, sombrero"), (R, 66, "Rogier, estoque")],
 "p4b_1": [(R, 297, "Lionel solo"), (X, 143, "Lionel cae")],
 "p4b_4": [(R, 101, "campeones sin nombre"), (R, 127, "campeones")],
 "p4b_5": [(X, 96, "campeones de frente")],
 "p3_1": [(O, 235, "«Might I ask something of you?»"), (O, 247, "recibe la daga")],
 "p3_5": [(D, 13, "Fia junto a D"), (D, 24, "Fia de pie, D muerto")],
 "p3_6": [(D, 34, "Fia habla"), (O, 270, "«returned to its rightful place»"), (O, 281, "Fia de pie")],
 "p3b_1": [(D, 66, "D muerto en el suelo")],
 "p3b_2": [(O, 293, "«Disturb not the Death of Godwyn»"), (O, 316, "«Lord of the many»")],
 "p3b_4": [(O, 327, "Fia en la Raigambre"), (O, 396, "«still wish to be held by me?»")],
 "p3b_5": [(O, 404, "abrazo en la Raigambre")],
 "p2_4": [(O, 465, "«You are my-our true champion»")],
 "p2_5": [(N, 2, "Fia dormida, entrar al sueño")],
 "p2b_0": [(N, 23, "Fortissax aparece"), (Z, 40, "rayos rojos"), (Z, 58, "rayos")],
 "p2b_1": [(N, 101, "cae, «Legend Felled», recuerdo")],
 "p2b_2": [(Z, 137, "rayos rojos")],
 "p2b_3": [(Z, 192, "rayos"), (Z, 149, "rayos de cerca")],
 "p2b_7": [(Z, 168, "fuego y pelea")],
 "p1_0": [(N, 126, "Fia dormida, rojo en el suelo")],
 "p1_1": [(N, 131, "toma la runa reparadora")],
 "p1_2": [(O, 488, "«it will surely stir within me»")],
 "p1_3": [(O, 500, "«do one thing for me»"), (O, 511, "«Brandish my rune»")],
 "p1_4": [(F, 9, "Marika rota"), (F, 49, "la runa entra")],
 "p1_5": [(F, 88, "el Arbol"), (F, 114, "el trono")],
 "p1b_5": [(D, 71, "D muerto, botin"), (D, 155, "gemelo sobre Fia")],
 "p1b_6": [(O, 366, "la atacan"), (O, 371, "«Will your kind never stop?»")],
 "p1b_7": [(O, 350, "Fia: madre de los que viven en la muerte"), (D, 50, "D en el suelo")],
 "p1c_0": [(O, 419, "abrazo en la Raigambre")],
 "p1c_1": [(O, 155, "abrazo"), (O, 212, "abrazo")],
 "p1c_2": [(O, 166, "abrazo"), (O, 454, "abrazo")],
 "p1c_3": [(O, 527, "despedida; aqui se oye 539,5-544,1")],
 "p1d_0": [(O, 546, "abrazo de despedida")],
 "p1d_1": [(F, 23, "la mano"), (F, 57, "la runa brilla")],
 "p1d_3": [(E, 300, "cara de Fia")],
 # --- segunda tanda (28-dic, hojas y tiras miradas) ---
 "p4_3": [(M, 6, "invocas a Rogier"), (M, 50, "Rogier contra Margit"), (Q, 156, "Rogier sentado en la Mesa Redonda")],
 "p4_4": [(Q, 184, "Rogier habla de los Puñales Negros"), (Q, 269, "Fia y su cama")],
 "p4_5": [(Q, 511, "Fia habla de Rogier y da la pista"), (Q, 610, "Rogier recibe el aojo"), (Q, 723, "Ranni, la pista llevada"), (Q, 326, "abrazo")],
 "p4_6": [(Q, 865, "Rogier habla de D"), (Q, 922, "«journeying together», Rogier y D")],
 "p4_7": [("e19QKv5njnY", 133, "la cara de Godwyn bajo Velo Tormentoso"), (Q, 638, "Rogier sin poder moverse"), (Q, 950, "Rogier")],
 "p4b_0": [(W, 386, "«Summoned Lionel»; insignia arriba a la derecha: RECORTE"), (R, 245, "Lionel redondo"), (X, 133, "Lionel")],
 "p4b_2": [(C, 48, "Leyndell, puerta de la iglesia"), (C, 52, "la cama y la armadura")],
 "p4b_3": [(C, 57, "el vestido en la misma cama")],
 "p4b_6": [(R, 193, "campeones"), (R, 173, "campeon")],
 "p3_0": [(S, 8, "D, oro y plata")],
 "p3_2": [(S, 110, "D de frente"), (S, 262, "D de frente")],
 "p3_3": [(L, 170, "D en la mesa, le das la daga"), (L, 177, "«Good work bringing this to me»")],
 "p3_4": [(L, 224, "la puerta abierta"), (L, 208, "la Mesa Redonda")],
 "p2_0": [(Z, 34, "Fortissax se alza en el sueño")],
 "p2_1": [(P, 1034, "el cuerpo de Godwyn"), (X, 22, "Trono del Principe de la Muerte"), (R, 8, "aletas de Godwyn")],
 "p2_2": [(Q, 1319, "Ranni"), (O, 442, "Fia y la media marca")],
 "p2_3": [(L, 1263, "lo alto de la torre"), (L, 1290, "el cadaver y el sello")],
 "p2b_4": [(P, 1606, "Fortissax y el jugador"), (P, 1638, "Fortissax encima"), (N, 85, "pelea con invocacion")],
 "p2b_5": [(P, 606, "la anciana, «Lord Godwyn»"), (P, 620, "la anciana, «the demigods do die»"), ("vxTNVdTWc6I", 55, "recoge el Epitafio dorado"), ("vxTNVdTWc6I", 74, "el Epitafio en alto")],
 "p2b_6": [("vxTNVdTWc6I", 84, "Epitafio encendido"), (P, 632, "la anciana")],
 "p1b_0": [(P, 1665, "Raigambre, toma la runa"), (P, 1733, "descansa y vuelve")],
 "p1b_1": [(G, 25, "el gemelo"), (S, 414, "D de frente")],
 "p1b_2": [(D, 87, "acueducto de Nokron"), (D, 103, "el gemelo encogido"), (Q, 1504, "carta de Rogier")],
 "p1b_3": [(G, 32, "gemelo sobre Fia, espada en alto"), (G, 46, "«mother is dead»"), (D, 129, "gemelo")],
 "p1b_4": [(G, 88, "«Honeyed rays of gold»"), (G, 109, "«Darian, now I have no regrets»")],
 "p3b_0": [(D, 3, "el cuarto de D"), (L, 194, "la mesa y las espadas"), ("LKmPRvwpVvE", 18, "te invade Alberich"), ("LKmPRvwpVvE", 34, "Alberich, sala de abajo")],
 "p3b_3": [("LkZAG7V26ao", 5, "la Niebla de Fia, humo negro y dorado")],
 "cierre_0": [("Jp0TOHlIOcA", 47, "Parches sale peleando"), ("WkvW9F93T9g", 65, "Rellana, espadas de luna y fuego"), ("Ctr0r9iuVJg", 26, "Gideon al fondo; marca OHM abajo a la derecha: RECORTE .1")],
 "cierre_1": [(Q, 440, "Fia abraza")],
 "p1d_2": [(P, 1701, "Raigambre (sin otro juego)")],
}
if __name__ == "__main__":
    import guion
    todas = [f"{e['id']}_{i}" for e in guion.ESCENAS for i in range(len(e["frases"]))]
    out = {k: [{"url": f"https://www.youtube.com/watch?v={v}", "desde": s, "nota": n} for v, s, n in ops] for k, ops in PLAN.items()}
    json.dump(out, open("plan_frases.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("con plan", len([k for k in todas if k in PLAN]), "de", len(todas))
    print("sin plan:", " ".join(k for k in todas if k not in PLAN), "| sobran:", [k for k in PLAN if k not in todas])
    usados = sorted((v, s, k) for k, ops in PLAN.items() for v, s, _ in ops)
    print("a menos de 5 s:", [(a, b) for a, b in zip(usados, usados[1:]) if a[0] == b[0] and b[1] - a[1] < 5 and a[2] != b[2]])
