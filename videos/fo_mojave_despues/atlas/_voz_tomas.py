# -*- coding: utf-8 -*-
"""Lo que dice la voz en cada toma del Kit Atlas (para el flujo disenar-tomas-3d), con segundos GLOBALES de timeline.json.
        python atlas/_voz_tomas.py   → atlas/_voz_tomas.txt
"""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(AQUI)
TOMAS = [   # id, frases, idea · VENTANA (3-dic, ajustada para no chocar con las MG de efectos.py)
    ("T1_mojave_cuatro", ["intro_2"], "4 bandos que se reparten el Mojave (RNC, Legión, House, nadie); ★ los 4 se estampan «GANAMOS». VENTANA: toda intro_2"),
    ("T2_shady_oeste", ["c1_1", "c1_2"], "Shady Sands, capital de la RNC FUERA del mapa al oeste (casi 35 000 hab.), la línea de suministro al Mojave; en «ya no existe», nova. VENTANA: F(c1_1) → W(c1_2,'existe')+1.2 (lo demás de c1_2 son clips)"),
    ("T3_rnc_tres", ["c2_2", "c2_3"], "qué le queda a la RNC: un puesto cerca de Primm con 3 soldados (Rodríguez, ranger, Biff 25 años); el Necrófago vende su posición a la Legión por Lucy. VENTANA: W(c2_2,'cerca')-.2 → E(c2_3)"),
    ("T4_garras_quarry", ["c3_3"], "4 garras mortales suben de Quarry Junction (cantera del sur) al Strip; Atomic Wrangler / Shotgun Jeff; ★ «cambio de gerencia» RNC → Legión → robots → garras. VENTANA: toda c3_3"),
    ("T5_khan_novac", ["c4_4"], "los Grandes Khan: territorio hasta Los Ángeles (fuera del mapa, oeste), en guerra con la Legión; «como las cucarachas». VENTANA: toda c4_4"),
    ("T6_mensajero", ["c6_1"], "de la tumba del cementerio de Goodsprings a la casa del doctor Mitchell: 11 → 19 de octubre, 8 días en coma. VENTANA: W(c6_1,'despiertas')-.3 → E(c6_1) (antes va el clip de Benny)"),
    ("T7_presa_bola", ["c7_2", "c7_3"], "la presa Hoover: en la serie solo en un cartel borroso y en una BOLA DE NIEVE (★); nadie dice quién la controla; Campamento McCarran RNC vs Legión. VENTANA: c7_2 → c7_3"),
    ("T8_hermandad_area51", ["c8_3", "c8_4"], "la Hermandad desentierra el Área 51 (fuera del mapa, norte) y se reúnen 4 capítulos del oeste; guerra civil, un dirigible derribado; Maxson allá en el este. VENTANA: c8_3 → c8_4"),
    ("T9_dlc_quintus", ["c10_2"], "el mapa de Quintus: Gran Vacío al oeste de Jacobstown, Divisoria más al noroeste, sello SIN CONFIRMAR (copiado de un fan). VENTANA: toda c10_2"),
    ("T10_legion_marcha", ["c13_2", "c13_3"], "la Legión en guerra civil: dos Césares frente a frente, cada uno llama falso al otro; entre los dos campamentos, el esqueleto de Edward Sallow con la nota. VENTANA: W(c13_2,'Legión')-.2 → E(c13_3)"),
    ("T11_house_77", ["c14_1"], "77 cabezas nucleares hacia Las Vegas; House desactiva 59 y los láseres del Lucky 38 derriban 9. VENTANA: toda c14_1"),
]

tl = json.load(open(os.path.join(V, "timeline.json"), encoding="utf-8"))
FR = {f["key"]: f for e in tl["escenas"] for f in e["frases"]}
out = ["Voz por toma (segundos GLOBALES; F(k)/E(k)/W(k, palabra) en atlas/tomas.py leen estos mismos tiempos).", ""]
for tid, ks, idea in TOMAS:
    out.append(f"## {tid}  [{FR[ks[0]]['t0']:.2f} – {FR[ks[-1]]['t1']:.2f} s]  idea: {idea}")
    for k in ks:
        f = FR[k]
        out.append(f"- {k} {f['t0']:.2f}-{f['t1']:.2f}: {f['texto']}")
        out.append("    palabras: " + " ".join(f"{w['w']}@{w['s']:.2f}" for w in f["words"]))
    out.append("")
open(os.path.join(AQUI, "_voz_tomas.txt"), "w", encoding="utf-8").write("\n".join(out))
print("\n".join(l for l in out if not l.startswith("    palabras")))
