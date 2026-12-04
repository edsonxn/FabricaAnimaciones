# -*- coding: utf-8 -*-
"""Escribe busquedas.json de cod_villanos_zombies (3-dic-2026). Cada beat va a la lista de SU escena (se busca su texto en guion.py);
«ID@s» = url + desde (si la escena usa el mismo ID varias veces, cada beat avanza 9 s). CITAS: el beat que CONTIENE el fin de la voz
de una escena con «post» lleva el clip de la cita alineado: desde = s_cita − (fin de la voz − t0 del beat). Las citas que son
AUDIO del juego (Brutus, Monty, Peck) no alinean clip: su beat lleva el clip de la lista.
VIOLENCIA (segundos de investigacion.md): Straub corta antes de 0:09 · Modi: el grito (0:16-0:20) no se oye (ambiente 0) y el
plano 0:21 no tiene sangre · Oz 0:34-0:47 sin audio · Maxis: nada después de 1:38 (Samantha con sangre) · Monty/TdT antes de 4:00 ·
Von List: nada antes de 0:13 (intro del canal) · Yuri: nada después de 8:40.
"""
import importlib.util
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))

E = {
    "intro": ["_CqeQsEOYK8@50", "rO5sRpf4zRM@638", "jXpaDHLfZK0@21", "Gln1xw97Nvg@206", "Black Ops 6 zombies Peck cutscene"],
    "intro_b": ["Black Ops 6 zombies cutscene no commentary", "Black Ops 3 zombies cutscene", "Cold War zombies cutscene Requiem"],
    "p20": ["rO5sRpf4zRM@10", "rO5sRpf4zRM@40", "rO5sRpf4zRM@632", "MW3 Zombies Operation Deadbolt cutscene"],
    "p19": ["Call of the Dead George Romero boss no commentary", "I3qHCKnYF8w@12", "I3qHCKnYF8w@24", "Tag der Toten lighthouse"],
    "gracias1": ["Call of the Dead lighthouse no commentary", "Tag der Toten no commentary"],
    "p18": ["Exo Zombies Burger Town Oz", "UsUwBBTsz6g@40", "UsUwBBTsz6g@63", "UsUwBBTsz6g@136"],
    "thunder": ["Kino der Toten Thundergun no commentary", "Thundergun Kino der Toten"],
    "p17": ["Zombies in Spaceland Willard Wyler", "_1Gqx5Nt1Xg@15", "_1Gqx5Nt1Xg@55", "_1Gqx5Nt1Xg@85", "The Beast From Beyond ending"],
    "p16": ["WWII zombies Straub cutscene", "K31WqBmTdcw@0", "The Tortured Path Straub", "WWII Zombies The Shadowed Throne no commentary", "WWII zombies Straub"],
    "p15": ["3uZSBsG-gmg@38", "3uZSBsG-gmg@68", "Kowakujo Black Ops 7 zombies gameplay no commentary", "3uZSBsG-gmg@98", "X4gXlZCoUlc@150"],   # 3uZSBsG-gmg = EE de Takeo (katana, bosque en llamas, oni); -hOXQfWyYIA (cinemática oficial) pide edad
    "p14": ["Vanguard zombies Von List", "yoxKN0o1KLY@18", "yoxKN0o1KLY@27", "Vanguard zombies Der Anfang no commentary"],
    "p14b": ["yoxKN0o1KLY@50", "Vanguard zombies The Archon no commentary", "Vanguard zombies Krafft"],
    "p13": ["Five zombies Black Ops Pentagon thief", "uYDm6uAuIkg@312", "Alpha Omega Black Ops 4 no commentary"],
    "p12": ["IWLs0-6pshU@30", "IWLs0-6pshU@45", "u9XRwdjK9HI@30", "u9XRwdjK9HI@40", "Black Ops 6 Reckoning SAM boss"],
    "crit1": ["Verruckt World at War zombies no commentary", "Verruckt zombies sprinting"],
    "p11": ["Mauer der Toten no commentary", "gYgvOnBzaF4@2", "gYgvOnBzaF4@12", "gYgvOnBzaF4@22"],
    "p10": ["Moon Black Ops zombies Griffin Station no commentary", "Q9-FIr48d7Y@29", "Q9-FIr48d7Y@38", "Q9-FIr48d7Y@56"],
    "p09": ["_CqeQsEOYK8@84", "jXpaDHLfZK0@3.34", "jXpaDHLfZK0@4"],   # 3-dic: scene-058 continuo hasta la cita (Modi en la escotilla 0:06-0:18)
    "p09b": ["jXpaDHLfZK0@21", "jXpaDHLfZK0@36", "jXpaDHLfZK0@44"],
    "p08": ["TranZit Avogadro no commentary", "NzGNqj1pVvc@86", "Shi No Numa no commentary", "Alpha Omega Avogadro"],
    "p07": ["Mob of the Dead Brutus no commentary", "Blood of the Dead no commentary", "vBl_MzWGzas@3", "vBl_MzWGzas@22"],
    "p06": ["Shadows of Evil Shadowman no commentary", "Revelations Black Ops 3 no commentary", "4zQwlcNgEjI@16", "4zQwlcNgEjI@56"],
    "p05": ["Black Ops 7 zombies Warden cutscene", "gdzbgdtUHIA@12", "Rex Infernus no commentary", "8zIWBxLQtDg@1"],
    "gracias2": ["Black Ops 7 zombies no commentary", "Rex Infernus gameplay no commentary"],
    "p04": ["Black Ops 2 Maxis TranZit no commentary", "Origins zombies no commentary", "OwHRVzN6i18@75", "OwHRVzN6i18@85"],
    "p03": ["Cold War zombies Forsaken no commentary", "FcS91Id3nro@8", "FcS91Id3nro@36"],
    "p03b": ["8fR_6NRHeVk@44", "8fR_6NRHeVk@68", "Black Ops 6 Reckoning Forsaken boss"],
    "gracias3": ["Black Ops 6 zombies no commentary", "Black Ops 3 zombies no commentary"],
    "p02": ["Cold War zombies Peck no commentary", "_CqeQsEOYK8@50", "Black Ops 6 Peck cutscene", "Black Ops 7 zombies Dark Aether"],
    "p02b": ["Black Ops 7 zombies Dark Aether no commentary", "_CqeQsEOYK8@60"],
    "p01": ["Shadows of Evil Doctor Monty", "Gln1xw97Nvg@206", "Gln1xw97Nvg@218", "OwHRVzN6i18@85", "Cold War zombies Samantha scarf"],
    "p01b": ["Gf4lSS1U6E0@334.5", "Gf4lSS1U6E0@343.2", "Gf4lSS1U6E0@177"],   # 3-dic: escritorio del Director + ficha S.A.M. «3. Scarf» (cuadro 343 mirado) · Samantha con la bufanda; la bola de nieve (1cJCIEVn5h0@161, artefacto «Knick Knack») entra como FX
    "cierre": ["Black Ops 3 zombies cutscene", "Black Ops 6 zombies no commentary", "Origins zombies no commentary"],
}
# CITAS (escena con post → (ID, segundo en que EMPIEZA lo que se oye)) — medidas con _citas.py (Whisper medium, 3-dic).
# Solo las que tienen IMAGEN de quien habla; Brutus, Monty y Peck son audio del juego (su beat lleva clip de la lista).
CITAS = {"p19": ("I3qHCKnYF8w", 45.7), "p14": ("yoxKN0o1KLY", 39.1), "p13": ("uYDm6uAuIkg", 330.0), "p09": ("jXpaDHLfZK0", 10.8),
         "p08": ("NzGNqj1pVvc", 99.4), "p04": ("OwHRVzN6i18", 67.7), "p03": ("FcS91Id3nro", 10.2)}


FIJOS = {
    "scene-003": "Gf4lSS1U6E0@380.0",
    "scene-009": "42dIAt2-VpM@73.5",
    "scene-011": "zy2t-6T5qs4@12.6",
    "scene-018": "1hDpLpdWGbw@318.3",
    "scene-019": "1hDpLpdWGbw@631.0",
    "scene-021": "1Hosgc1JxXI@0.2",
    "scene-022": "nA0l9jU0_fk@22.5",
    "scene-023": "nA0l9jU0_fk@103.5",
    "scene-026": "_1Gqx5Nt1Xg@76.4",
    "scene-027": "coqO8557FkA@38.0",
    "scene-034": "hXq2f5dCziA@99.5",
    "scene-037": "yoxKN0o1KLY@63.6",
    "scene-007": "rO5sRpf4zRM@52.3",     # 3-dic rev2 A: sótano y cara momificada de Weaver
    "scene-012": "I3qHCKnYF8w@22.9",     # 3-dic rev2 A: gafas junto al farol (último 1,4 s congelado a mano: escalera con sangre)
    "scene-016": "1hDpLpdWGbw@152.0",    # 3-dic rev2 A: Exo Zombies, Oz de cerca
    "scene-039": "0HUfdZduM30@40.5",
    "scene-043": "arFp2Avr8Jc@69.9",
    "scene-045": "u9XRwdjK9HI@38.9",     # 3-dic rev2 B: S.A.M. se mira la mano y sonríe
    "scene-046": "u9XRwdjK9HI@47.95",    # 3-dic rev2 B: la sonrisa y el fundido, sin repetir 045
    "scene-048": "gqt7sur6pPE@1927.5",
    "scene-049": "gqt7sur6pPE@1938.6",
    "scene-061": "JT9PlAQdgXY@1.8",
    "scene-064": "juvYXN3q9Ak@3716.0",
    "scene-070": "fST5sypmsQo@116.0",
    "scene-074": "rjT_OpFQgWs@1640.0",
    "scene-075": "4vmI5kzDmj8@41.8",
    "scene-076": "rO5sRpf4zRM@678.3",
    "scene-079": "OwHRVzN6i18@45.0",
    "scene-087": "IWLs0-6pshU@54.2",
    "scene-090": "fYKgtvQ38Ig@256.0",
    "scene-093": "fYKgtvQ38Ig@236.5",
    "scene-096": "fYKgtvQ38Ig@164.5",
    "scene-098": "Gln1xw97Nvg@112.0",
    "scene-001": "jmYSVOhx3QY@123.0",   # 4-dic (revisar-master): Peck (parche en el ojo) en la intro de Terminus; antes Maya (_CqeQsEOYK8@50)
    "scene-028": "coqO8557FkA@55.5",    # 4-dic: la cara de Straub (Vanguard intro 0:56); antes K31WqBmTdcw@0, el mismo laboratorio que el rev2
    "scene-084": "FcS91Id3nro@20.0",    # 4-dic: máscara de Zykov → estalla el Forsaken («Era el Forsaken»); la 085 (@7,46) es la de la cita
    "scene-091": "jmYSVOhx3QY@88.0",    # 4-dic: Peck de cerca; antes el mismo plano de Maya que el gancho
    "scene-083": "FcS91Id3nro@36.0",   # 3-dic: Forsaken de cristal (gOTdTfgFv3Y tenía sangre en paredes y suelo)
    "scene-099": "Gln1xw97Nvg@192.0",
    "scene-100": "Gf4lSS1U6E0@175",
    "scene-103": "lSSPr2FzNB8@11.5",
}   # 3-dic (2.ª ronda): 003 artefacto, 090 Peck de verdad, 098 la Llave se rompe, 099 Monty con la bufanda, 103 la casa de Monty
# 3-dic: reemplazos de _revision_clips.md, cada uno bajado a 360p y mirado (blackdetect, sin esvásticas ni gore)


def main():
    spec = importlib.util.spec_from_file_location("g", os.path.join(AQUI, "guion.py"))
    g = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(g)
    beats = json.load(open(os.path.join(AQUI, "beats.json"), encoding="utf-8"))
    tl = json.load(open(os.path.join(AQUI, "timeline.json"), encoding="utf-8"))
    fin_voz = {e["id"]: float(e["frases"][-1]["t1"]) for e in tl["escenas"]}   # fin real de la última frase
    textos = {e["id"]: " ".join(f.split("] ")[-1] for f in e["frases"]) for e in g.ESCENAS}

    def escena(t):
        cab = t.strip()[:40]
        for k, v in textos.items():
            if cab in v:
                return k
        return None

    out, usos, ult = {}, {}, {}
    actual = "intro"
    for b in beats:
        actual = escena(b["texto"]) or actual
        b["_esc"] = actual
        ult[actual] = b["id"]
    # el beat de la cita es el que CONTIENE el fin de la voz (el hueco «post»), no el último que empieza con su texto
    cbeat = {next(b["id"] for b in beats if float(b["t0"]) <= fin_voz[k] < float(b["t1"])): k for k in CITAS}
    for b in beats:
        k = b["_esc"]
        lista = E[k]
        n = usos.get(k, 0)
        usos[k] = n + 1
        v = lista[n % len(lista)]
        if b["id"] in cbeat:
            k = cbeat[b["id"]]
            vid, s = CITAS[k]
            desde = max(0.0, s - (fin_voz[k] - float(b["t0"])))
            out[b["id"]] = {"url": "https://youtu.be/" + vid, "desde": round(desde, 2)}
            print(f"cita {k}: {b['id']} t0={b['t0']:.2f} fin_voz={fin_voz[k]:.2f} -> {vid}@{desde:.2f}")
        elif "@" in v:
            vid, s = v.split("@")
            out[b["id"]] = {"url": "https://youtu.be/" + vid, "desde": float(s) + 9 * (n // len(lista))}
        else:
            out[b["id"]] = [v] + [x for x in lista if "@" not in x and x != v][:2]
    for b_id, v in FIJOS.items():   # reemplazos tras la revisión de clips (_revision_clips.md): ID@s comprobado con cuadros
        vid, s = v.split("@")
        out[b_id] = {"url": "https://youtu.be/" + vid, "desde": float(s)}
    json.dump(out, open(os.path.join(AQUI, "busquedas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(out), "beats")


if __name__ == "__main__":
    main()
