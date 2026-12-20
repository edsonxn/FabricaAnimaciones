# -*- coding: utf-8 -*-
"""Plan de clips POR FRASE (§R69/§R71: gameplay puro). `python plan_frases.py` escribe busquedas.json por beat
(cada beat toma el plan de la frase con la que empieza su texto). URLs = investigacion.md §7 (revisar 3 cuadros por clip)."""
import json, sys
sys.path.insert(0, ".")
import guion

TJB = "https://youtu.be/AKlDiHh95gY"        # tjb0607 2011, Beta: ±32 M sin luz 15-70 s, Far Lands 70-132 s (música de fondo: imagen sola)
CORNER = "https://youtu.be/eAZnDQKMWGw"     # Allam A. Corner Far Lands: llegada 0, superficie 27, capas por dentro 143-324
B17 = "https://youtu.be/FTMzUhIW3oc"        # Dultrax límites Beta 1.7
D263 = "https://youtu.be/T9Lag10pARI"       # Dultrax 26.3: 23-101 Far Lands 26.3, 294-422 Beta 1.7.3
ISAAK = "https://youtu.be/eL00q8DDHzM"      # caminata en la Edge
UNDER = "https://youtu.be/TrdnDLribgw"      # exploración larga Beta 1.7.3
BULLET = "https://youtu.be/mgEJzht0af8"     # exploración larga
MARCO = "https://youtu.be/-kKi1gyErGM"      # Edge corto
EDGE = ["minecraft far lands beta 1.7.3 no commentary", "minecraft farlands gameplay", "minecraft far lands exploring"]
OLD = ["minecraft beta 1.7.3 gameplay no commentary", "minecraft beta survival walking no commentary"]

P = {
    "intro_0": [dict(url=ISAAK, desde=20)], "intro_1": [dict(url=UNDER, desde=60)], "intro_2": [dict(url=TJB, desde=80)],
    "intro_3": OLD, "intro_4": [dict(url=D263, desde=30)], "intro_5": [dict(url=UNDER, desde=120)],
    "ruido_0": OLD, "ruido_1": ["minecraft infdev gameplay no commentary", "minecraft infdev 2010"],
    "ruido_2": ["minecraft cave generation gameplay no commentary"] + OLD, "ruido_3": OLD,
    "ruido_4": [dict(url=B17, desde=40)], "ruido_5": [dict(url=UNDER, desde=200)], "ruido_6": [dict(url=UNDER, desde=320)],
    "ruido_7": [dict(url=CORNER, desde=30)], "ruido_8": [dict(url=CORNER, desde=160)],
    "ruido_9": ["minecraft infdev gameplay no commentary", "minecraft infdev 2010"],
    "raro_0": EDGE, "raro_1": [dict(url=BULLET, desde=200)], "raro_2": [dict(url=CORNER, desde=220)],
    "raro_3": [dict(url=BULLET, desde=400)], "raro_4": [dict(url=B17, desde=90)], "raro_5": [dict(url=B17, desde=150)],
    "raro_6": ["minecraft farther lands no commentary", "minecraft farther lands"],
    "raro_7": ["minecraft nether portal travel no commentary", "minecraft nether beta gameplay"],
    "notch_0": OLD, "notch_1": EDGE, "notch_2": [dict(url=BULLET, desde=600)], "notch_3": OLD, "notch_4": [dict(url=ISAAK, desde=90)],
    "kurt_0": OLD, "kurt_1": ["minecraft beta walking long journey no commentary"] + OLD,
    "kurt_2": ["minecraft tamed wolf following player no commentary", "minecraft wolf beta gameplay"],
    "kurt_3": ["minecraft beta walking long journey no commentary"] + OLD, "kurt_4": OLD,
    "kurt_5": ["minecraft wolf walking no commentary"] + OLD, "kurt_6": EDGE,
    "quitadas_0": ["minecraft beta 1.8 adventure update gameplay no commentary", "minecraft beta 1.8 gameplay"],
    "quitadas_1": ["minecraft beta 1.8 adventure update gameplay no commentary"],
    "quitadas_2": ["minecraft beta 1.8 title screen splash", "minecraft title screen splash text"],
    "quitadas_3": ["minecraft beta 1.8 gameplay no commentary"],
    "quitadas_4": ["minecraft the end dimension gameplay no commentary", "minecraft end dimension"],
    "quitadas_5": OLD, "quitadas_6": ["minecraft world border gameplay no commentary", "minecraft world border"],
    "quitadas_7": ["minecraft pocket edition far lands", "minecraft bedrock far lands"],
    "quitadas_8": ["minecraft bedrock skygrid far lands", "minecraft bedrock far lands"],
    "llegada_0": OLD, "llegada_1": ["minecraft beta jitter far distance", "minecraft far lands jitter"],
    "llegada_2": ["minecraft far lands jitter"] + OLD, "llegada_3": OLD, "llegada_4": EDGE, "llegada_5": EDGE,
    "llegada_6": [dict(url=ISAAK, desde=60)], "llegada_7": [dict(url=MARCO, desde=40)], "llegada_8": [dict(url=UNDER, desde=420)],
    "llegada_9": ["minecraft title screen splash text java", "minecraft title screen"],
    "llegada_10": [dict(url=UNDER, desde=520)],
    "regreso_0": ["minecraft story mode gameplay", "minecraft story mode episode 4"],
    "regreso_1": [dict(url=D263, desde=40)], "regreso_2": [dict(url=D263, desde=60)], "regreso_3": [dict(url=D263, desde=80)],
    "regreso_4": [dict(url=D263, desde=95)], "regreso_5": [dict(url=D263, desde=310)],
    "cierre_0": [dict(url=D263, desde=340)], "cierre_1": [dict(url=BULLET, desde=750)], "cierre_2": OLD,
    "cierre_3": [dict(url=UNDER, desde=560)], "cierre_4": ["minecraft alpha fog forest gameplay no commentary"],
    "cierre_5": [dict(url=ISAAK, desde=150)],
}

if __name__ == "__main__":
    tl = json.load(open("timeline.json", encoding="utf-8"))
    frs = [(f["t0"], f["t1"], f["key"]) for e in tl["escenas"] for f in e["frases"]]
    beats = json.load(open("beats.json", encoding="utf-8"))
    out, usados = {}, {}
    for b in beats:
        m = b["t0"] + .35 * (b["t1"] - b["t0"])          # la frase que ocupa el primer tercio del beat
        key = min(frs, key=lambda f: 0 if f[0] <= m <= f[1] else min(abs(m - f[0]), abs(m - f[1])))[2]
        plan = P.get(key, OLD)
        n = usados.get(key, 0); usados[key] = n + 1
        if isinstance(plan[0], dict):      # varios beats de la misma frase: otro segundo del mismo video
            d = dict(plan[0]); d["desde"] = d["desde"] + 9 * n
            out[b["id"]] = d
        else:
            out[b["id"]] = plan
        print(b["id"], key, out[b["id"]] if isinstance(out[b["id"]], dict) else plan[0])
    json.dump(out, open("busquedas.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
