# -*- coding: utf-8 -*-
"""Asigna a cada beat un clip REAL (url + desde) para fo_mojave_despues (3-dic-2026).
- Reparto base: los tramos de FUENTES[escena] (`_fuentes.py`, sacados de `_banco.md`) repartidos a lo largo de la escena.
- MOMENTOS[escena] = (id, segundo, qué se ve, «fragmento literal de la voz»): el clip exacto cae en el beat donde la voz
  dice ese fragmento (se busca en los tiempos por palabra de timeline.json), así lo nombrado se ve en ese momento (R04-2).
- FIJOS: correcciones a mano tras mirar las hojas `previews/medios_*.jpg`.
        python _clips.py   → busquedas.json  (+ lista de MOMENTOS que no encontraron su frase)
"""
import json
import re
import unicodedata

from _fuentes import FUENTES, MOMENTOS

beats = json.load(open("beats.json", encoding="utf-8"))
tl = json.load(open("timeline.json", encoding="utf-8"))["escenas"]


def _n(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9ñ ]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def escena_de(t):
    for e in tl:
        if e["t0"] - 1e-6 <= t < e["t1"]:
            return e["id"]
    return tl[-1]["id"]


def beat_en(t):
    for b in beats:
        if b["t0"] - 1e-6 <= t < b["t1"]:
            return b
    return None


def tiempo_de(esc, frag):
    """inicio GLOBAL de la primera palabra del fragmento `frag` dentro de la escena `esc`."""
    objetivo = _n(frag).split()
    for e in tl:
        if e["id"] != esc:
            continue
        for f in e["frases"]:
            ws = f["words"]
            pal = [_n(w["w"]).strip() for w in ws]
            for i in range(len(pal) - len(objetivo) + 1):
                if all(pal[i + j] == objetivo[j] for j in range(len(objetivo))):
                    return ws[i]["s"]
    return None


por = {}
for b in beats:
    por.setdefault(escena_de((b["t0"] + b["t1"]) / 2), []).append(b)
out = {}
for esc, bs in por.items():
    tramos = FUENTES[esc]
    total = sum(h - d for _, d, h in tramos)
    for k, b in enumerate(bs):
        pos = total * k / max(1, len(bs))
        for vid, d, h in tramos:
            if pos < h - d:
                out[b["id"]] = {"url": "https://youtu.be/" + vid, "desde": round(d + pos, 1)}
                break
            pos -= h - d

fijados, perdidos = {}, []
for esc, ms in MOMENTOS.items():
    for m in ms:
        vid, seg, que = m[0], m[1], m[2]
        frag = m[3] if len(m) > 3 else None
        t = tiempo_de(esc, frag) if frag else None
        if t is None:
            perdidos.append(f"{esc}: «{frag}» ({que})")
            continue
        b = beat_en(t + 0.05)
        # si ese beat ya tiene su momento, el siguiente beat de la misma escena
        while b is not None and b["id"] in fijados and escena_de(b["t0"] + 0.01) == esc:
            sig = [x for x in beats if x["t0"] >= b["t1"] - 1e-6]
            b = sig[0] if sig else None
        if b is None:
            perdidos.append(f"{esc}: «{frag}» sin beat libre ({que})")
            continue
        fijados[b["id"]] = (vid, seg, que)
        # arranca ~1 s antes del segundo exacto para que el momento caiga al principio del beat
        out[b["id"]] = {"url": "https://youtu.be/" + vid, "desde": max(0, seg - 1)}

FIJOS = {   # tras mirar previews/medios_*.jpg: "scene-NNN": ("id", segundo)
    # 3-dic: Sy58YlIngAI, GtGriHCFsGQ, iiDDH2CFGAg y zb6sW63F7JA solo llegan a 480p (bajar pide ≥ 720p) → tramos del banco
    "scene-015": ("KonFSx9KD3A", 181),   # Maximus niño junto al refrigerador (lo dice la voz)
    "scene-016": ("KonFSx9KD3A", 112),   # 3-dic hoja FINAL 2: Maximus y Lucy DE ESPALDAS hacia Shady Sands (c3iZ0w5YdhU@264 eran caras bajo el tragaperras)
    "scene-018": ("KonFSx9KD3A", 120.2),   # el cráter de Shady Sands (3-dic hoja FINAL 2: 118 → 120,2, no repite con scene-016)
    "scene-025": ("jEX-d0yuxGk", 364),   # diapositiva del Campamento Golf
    "scene-032": ("etxxsCftJ1A", 77),    # securitrón con su pantalla-cara (serie)
    "scene-033": ("DS8I8_hHu9E", 210),   # calles de Freeside
    "scene-086": ("mMgQzqiPHoM", 1980),  # ED-E ante el sol en la División
    "scene-093": ("_VR0AV2uypQ", 48),    # el Mensajero por el Strip al atardecer
    "scene-094": ("FJH1sT2kMvo", 541),   # vestíbulo de un casino con fuente de fuego
    "scene-098": ("mKCo33w_BVs", 1020),  # el Mensajero por el llano del Mojave
    "scene-099": ("mKCo33w_BVs", 1400),
    "scene-126": ("_VR0AV2uypQ", 621),   # las puertas del Lucky 38 con el «38»
    "scene-127": ("mpaNGzC0wqY", 1445),  # securitrón con la cara de House en su pantalla
    "scene-140": ("0hKMusMQ7AE", 133),   # el Strip desde el Lucky 38
    # 3-dic, revisión de las hojas medios_01-07 (subagente): desfases de un beat, negros, menús, carga, rótulos y repetidos
    "scene-004": ("JpZmnRa-9J8", 30),
    "scene-137": ("JpZmnRa-9J8", 233.5),   # 4-dic revisar-master #3: en 219 salía el aviso «THE HOUSE ALWAYS WINS» y «Platinum Chip»; 234-244 solo la cara
    "scene-007": ("28ZqP0KtABs", 258),
    "scene-008": ("BxOiVxTB0KY", 245),
    "scene-009": ("6H4oq9NJDz8", 42),
    "scene-017": ("KonFSx9KD3A", 129.6),   # 3-dic hoja FINAL 2: cráter, biblioteca y coches SIN caras (el tragaperras va encima; en 140 eran Maximus y Lucy)
    "scene-019": ("KonFSx9KD3A", 40),
    "scene-020": ("bphNgY5kFvs", 1600),
    "scene-024": ("jEX-d0yuxGk", 364),
    "scene-025": ("Yysk_GSSfQM", 208),
    "scene-026": ("FVn1ZWOPcio", 40),
    "scene-027": ("40TAlRfMAQ8", 78),
    "scene-028": ("5WXId8R-cMo", 70),
    "scene-029": ("40TAlRfMAQ8", 156),
    "scene-031": ("E67xVGE-W10", 92),
    "scene-033": ("HUJv-wNdpss", 135),
    "scene-035": ("QgdvUs_OWFE", 188),
    "scene-037": ("VuYKsom2og8", 102),
    "scene-039": ("VuYKsom2og8", 40),
    "scene-040": ("AsszpwZXnaQ", 255),
    "scene-043": ("pB9q7KC0d7Q", 163),
    "scene-044": ("zXOdMbH58Do", 897),
    "scene-045": ("aYi5-KD1OW0", 694),
    "scene-046": ("E67xVGE-W10", 185),
    "scene-047": ("E67xVGE-W10", 193),
    "scene-050": ("39A0BBji4-4", 53),
    "scene-051": ("Rl4mLof2kLo", 38),
    "scene-053": ("BxOiVxTB0KY", 236),
    "scene-056": ("mj3zJYPyoIQ", 411),
    "scene-059": ("VuYKsom2og8", 2),
    "scene-061": ("niw5xOOYdRw", 584),
    "scene-066": ("niw5xOOYdRw", 420),
    "scene-067": ("-PPN1acZ8k8", 120),
    "scene-068": ("3Z2OECpwzSU", 29),
    "scene-069": ("jEX-d0yuxGk", 92),
    "scene-071": ("c3iZ0w5YdhU", 280),
    "scene-072": ("etxxsCftJ1A", 52),
    "scene-073": ("3Z2OECpwzSU", 797),
    "scene-075": ("mKCo33w_BVs", 1200),
    "scene-076": ("Xhv8obbxmkw", 1189),
    "scene-077": ("Ha4BHxPDvjc", 297),
    "scene-079": ("JRrPUQszE1w", 16),
    "scene-080": ("mj3zJYPyoIQ", 190),
    "scene-081": ("rpEY_kz-z30", 247),
    "scene-083": ("mj3zJYPyoIQ", 292),
    "scene-087": ("-iteGR83an8", 64),
    "scene-088": ("mMgQzqiPHoM", 1092),
    "scene-092": ("7Aoy8JYz2uU", 140),
    "scene-095": ("Rl4mLof2kLo", 66),
    "scene-096": ("40TAlRfMAQ8", 52),
    "scene-100": ("RkHXBVVIP4Q", 763),  # 3-dic: Refugio 22 del JUEGO, Spore Carrier Brute entre plantas (Culveyhouse 1080p)
    "scene-102": ("E67xVGE-W10", 159),
    "scene-103": ("V2desorHsY8", 88),
    "scene-105": ("mpaNGzC0wqY", 185),
    "scene-117": ("FVn1ZWOPcio", 104),
    "scene-118": ("FVn1ZWOPcio", 130),
    "scene-119": ("FVn1ZWOPcio", 12),
    "scene-120": ("FVn1ZWOPcio", 60),
    "scene-123": ("39A0BBji4-4", 26),
    "scene-125": ("mj3zJYPyoIQ", 268),
    "scene-126": ("BxOiVxTB0KY", 194),
    "scene-128": ("E67xVGE-W10", 690),
    "scene-133": ("FVn1ZWOPcio", 121),
    "scene-134": ("Rl4mLof2kLo", 82),
    "scene-136": ("VuYKsom2og8", 116),
    "scene-140": ("BxOiVxTB0KY", 4),
    # 3-dic 11:50: texto en medio del cuadro (diapositivas con su texto) → otra toma
    "scene-045": ("AsszpwZXnaQ", 360),   # tiendas y casas de los Khans
    "scene-082": ("JRrPUQszE1w", 32),    # el Fuerte Mormón
    # 3-dic 13:50: la toma T6 ya enseña la tumba → lo que asoma tras ella = Goodsprings de día, no otra vez la mano
    "scene-055": ("bRKGXqiYf7k", 1056),  # la torre de agua de Goodsprings de día (sin HUD)
    # 3-dic 14:40 (promesas.md / escenas.md): lo que la voz cuenta no salía en el clip → toma de la serie o del juego que lo enseña
    "scene-014": ("WcAzGat2Ak4", 89),    # el caravanero y la bomba en la carreta (serie T2 E2; T2 tapa hasta 116,6)
    "scene-027": ("9nqq_d0zNpE", 13),    # el ranger veterano dispara desde el techo (serie T2 E8)
    "scene-033": ("B6yhUdWa5U0", 162),   # el Strip vacío de noche y la garra sale de Gomorra en 172 (serie T2 E4)
    "scene-042": ("mqLhrQQ3l6s", 10),    # los Khan cuelgan al Necrófago en el motel de Novac (serie T2 E1)
    "scene-043": ("mqLhrQQ3l6s", 58),    # Lucy en la boca de Dinky (serie T2 E1)
    "scene-048": ("9KGEYWHEnGQ", 49),    # Víctor en el Campamento Golf (serie T2 E3): su pantalla-cara en 51,5-54 = «aparece en el Campamento Golf»
    "scene-059": ("VuYKsom2og8", 4.7),   # sin la placa azul de Prime de los primeros segundos
    "scene-061": ("BxOiVxTB0KY", 151),   # la presa soltando agua («luz y agua para el Mojave»)
    "scene-062": ("-PPN1acZ8k8", 62),    # la Segunda Batalla: combate y explosiones con legionarios sobre la presa
    "scene-108": ("o4QjIfpIMgo", 21),    # la iglesia de adobe con las letras de la RNC tachadas (serie T2 E6)
    "scene-109": ("o4QjIfpIMgo", 86),    # el supermutante encapuchado (serie T2 E6)
    "scene-118": ("PraiQbJeevo", 44),    # el Legado lee la nota, se la come y apuñala al legionario (serie T2 E8)
    "scene-119": ("PraiQbJeevo", 103),   # el Legado con el laurel ante la Legión (serie T2 E8)
    "scene-126": ("38PFwd8du1w", 24),    # el Necrófago en la escalera del Lucky 38 (serie T2 E7)
    "scene-127": ("38PFwd8du1w", 232),   # aparece House en la pantalla (serie T2 E7)
    "scene-132": ("2nQ8GO8V8bc", 111),   # monitores «SIGNAL LOST» y el Necrófago rumbo a Colorado (serie T2 E8)
    "scene-133": ("W3TreTrgc0I", 130),   # la Legión entra a New Vegas (serie T2 E8)
    "scene-066": ("niw5xOOYdRw", 407.6), # la presa por dentro sin el menú de diálogo (Accept/Return) que tapaba el cuadro
    "scene-032": ("MosZTqWsFs4", 191.8), # un Securitrón hecho pedazos sobre la chatarra de Freeside (serie T2 E4, 196-199 = «hechos pedazos»)
    # 3-dic 14:20: pausa de 5 s (_pausa.py 949.587) para que se OIGA a Ron Perlman (R17): su «War, war never changes» va en
    # PISTAS (sfx/s_perlman.mp3, Whisper ✔) y el beat nuevo enseña ese mismo momento; scene-110 retrocede para no repetirlo
    "scene-141": ("jEX-d0yuxGk", 533),   # final de New Vegas: «Because war… war never changes» (533,2-536,7)
    "scene-089": ("mMgQzqiPHoM", 1038),   # 3-dic (hojas FINAL): 086/089/090 eran el MISMO plano de ED-E al sol (28 s) → ED-E en las ruinas sepia
    "scene-110": ("jEX-d0yuxGk", 518),   # diapositivas del final narradas por Perlman, antes de la frase
    # 3-dic noche (revisión ANTES del render, hallazgos 5/15, 6/43, 19, 24/34, 44, 46): lo nombrado, con su plano REAL
    "scene-024": ("9KGEYWHEnGQ", 13),    # el Campamento Golf ABANDONADO por dentro (serie T2 E3), visible 198,6-202,8 antes de T3
    "scene-029": ("03a7laDUMHs", 19.0),  # créditos T2 E8: Freeside con el cartel «FREE VIALS» (≈245) y el puesto «JOIN THE NCR» (≈248)
    "scene-056": ("I6ySiRuHBjE", 41.0),  # créditos T2 E1: letreros «MOJAVE EXPRESS» y «BISON STEVE» de Primm (el Protectrón con sombrero no sale)
    "scene-091": ("n-Mw7qN11TA", 8),     # Joshua Graham vendado (Honest Hearts, juego) en «grafiti que lo menciona»
    "scene-092": ("n-Mw7qN11TA", 60),    # Joshua Graham, el Hombre Quemado (juego) en «lo quemaron vivo… sobrevivió»
    "scene-096": ("5mHKWaR4MZI", 59.2),  # la bóveda de gestión: Hank y el CHIP de control mental con pinzas (≈825,9) (serie T2)
    "scene-097": ("Ge8SEzMYHJE", 68.3),  # las cápsulas VACÍAS de Barb y Janey (≈832-836) (serie T2 E8)
    "scene-098": ("Ge8SEzMYHJE", 105.3), # la postal «Colorado was a good idea» (≈838-842) (serie T2 E8)
}
for k, (v, d) in FIJOS.items():
    out[k] = {"url": "https://youtu.be/" + v, "desde": d}
json.dump(out, open("busquedas.json", "w", encoding="utf-8"), indent=1)
json.dump({k: list(v) for k, v in fijados.items()}, open("_momentos_beats.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(len(out), "beats con url+desde;", len(fijados), "con su momento exacto;", {e: len(v) for e, v in por.items()})
for p in perdidos:
    print("  SIN FRASE:", p)
