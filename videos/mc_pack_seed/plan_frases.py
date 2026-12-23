# -*- coding: utf-8 -*-
"""Plan de clips POR FRASE (§R69/§R71: gameplay puro, revisar 3 cuadros por clip). `python plan_frases.py` escribe
busquedas.json por beat (cada beat toma el plan de la frase con la que empieza su texto). Copiado de mc_farlands."""
import json, sys
sys.path.insert(0, ".")

OLD = ["minecraft beta 1.7.3 survival gameplay no commentary", "minecraft alpha 1.2 gameplay no commentary"]
ALPHA = ["minecraft alpha 1.2.6 gameplay no commentary", "minecraft alpha survival no commentary"]
PACK = ["minecraft beta 1.7.3 waterfall hill no commentary", "minecraft beta grass hill waterfall"]
TITLE = ["minecraft beta 1.8 title screen panorama", "minecraft old title screen panorama", "minecraft main menu panorama"]
HERO = ["minecraft alpha 1.0.16 gameplay no commentary", "minecraft alpha 1.2 fog hill no commentary"]
SKULL = ["minecraft placing paintings no commentary", "minecraft alpha paintings gameplay"]
P118 = ["minecraft 1.18 title screen panorama", "minecraft 1.18 mountains no commentary"]
CLOUD = ["minecraft clouds moving no commentary", "minecraft sky clouds timelapse"]
GRASS = ["minecraft grass plains walking no commentary", "minecraft beta grass field no commentary"]
TREES = ["minecraft beta forest trees no commentary", "minecraft oak forest walking no commentary"]
BUILD = ["minecraft beta 1.7.3 building no commentary", "minecraft placing blocks on a hill no commentary"]
BEACH = ["minecraft beta beach sand water no commentary", "minecraft beach underwater sand dirt"]
DUNGEON = ["minecraft beta dungeon spawner no commentary", "minecraft dungeon mob spawner gameplay"]
NIGHT = ["minecraft beta night hill no commentary", "minecraft night sunrise timelapse"]
PIG = ["minecraft beta pigs grass no commentary", "minecraft pigs walking grass no commentary"]
SERVER = ["minecraft beta 1.7.3 main menu no commentary", "minecraft beta texture packs menu"]
CREATE = ["minecraft beta 1.7.3 create new world no commentary", "minecraft singleplayer create new world gameplay no commentary"]
MANG = ["minecraft mangrove swamp no commentary", "minecraft 1.19 mangrove swamp"]
TRIAL = ["minecraft 1.21 trial chamber survival no commentary", "minecraft trial chamber exploring no commentary"]
PALE = ["minecraft pale garden no commentary", "minecraft pale garden creaking"]
ICE = ["minecraft frozen ocean iceberg no commentary", "minecraft ice spikes iceberg exploring no commentary"]
SAV = ["minecraft bedrock savanna no commentary", "minecraft savanna biome no commentary"]
BEDROCK = ["minecraft bedrock edition plains survival no commentary", "minecraft bedrock oak forest no commentary"]
VILLAGE = ["minecraft village plains no commentary", "minecraft pillager outpost no commentary"]
STORY = ["minecraft story mode episode 1 walkthrough no commentary", "minecraft holding map item exploring no commentary"]
CHERRY = ["minecraft cherry grove no commentary"]
GEODE = ["minecraft amethyst geode mining survival no commentary"]

P = {
    "intro_0": PACK, "intro_1": SERVER, "intro_2": OLD, "intro_3": ALPHA, "intro_4": OLD, "intro_5": CREATE, "intro_6": PACK,
    "imagenes_0": OLD, "imagenes_1": HERO, "imagenes_2": SKULL, "imagenes_3": PACK, "imagenes_4": TITLE, "imagenes_5": OLD,
    "imagenes_6": ALPHA,
    "dificil_0": OLD, "dificil_1": OLD, "dificil_2": OLD, "dificil_3": PACK, "dificil_4": BUILD, "dificil_5": BUILD,
    "dificil_6": CLOUD, "dificil_7": GRASS, "dificil_8": TREES, "dificil_9": CREATE, "dificil_10": OLD,
    "panorama_0": PACK, "panorama_1": TITLE, "panorama_2": TITLE, "panorama_3": CLOUD, "panorama_4": OLD,
    "panorama_5": TITLE, "panorama_6": TITLE, "panorama_7": TITLE, "panorama_8": TITLE, "panorama_9": TITLE,
    "panorama_10": TITLE,
    "pack_0": PACK, "pack_1": PACK, "pack_2": BUILD, "pack_3": PACK, "pack_4": PACK, "pack_5": TREES, "pack_6": DUNGEON,
    "pack_7": BEACH, "pack_8": OLD, "pack_9": OLD, "pack_10": OLD, "pack_11": NIGHT, "pack_12": NIGHT, "pack_13": PACK,
    "pack_14": PIG,
    "cuadro_0": SKULL, "cuadro_1": SKULL, "cuadro_2": ALPHA, "cuadro_3": SKULL,
    "herobrine_0": HERO, "herobrine_1": HERO, "herobrine_2": HERO, "herobrine_3": TREES, "herobrine_4": TREES,
    "herobrine_5": HERO, "herobrine_6": HERO, "herobrine_7": HERO, "herobrine_8": HERO,
    "tradicion_0": TITLE, "tradicion_1": ["minecraft 1.13 update aquatic no commentary", "minecraft 1.14 village no commentary"],
    "tradicion_2": P118, "tradicion_3": P118, "tradicion_4": P118, "tradicion_5": MANG,
    "tradicion_6": ["minecraft 1.21.11 title screen panorama", "minecraft new title screen panorama"],
    "tradicion_7": GEODE, "tradicion_8": OLD, "tradicion_9": TRIAL, "tradicion_10": TRIAL, "tradicion_11": PALE,
    "tradicion_12": BEDROCK, "tradicion_13": VILLAGE, "tradicion_14": VILLAGE, "tradicion_15": STORY, "tradicion_16": OLD,
    "vacia_0": ICE, "vacia_1": ICE, "vacia_2": ICE, "vacia_3": CREATE, "vacia_4": CREATE, "vacia_5": ICE, "vacia_6": BEDROCK,
    "cierre_0": SAV, "cierre_1": PACK, "cierre_2": OLD, "cierre_3": OLD, "cierre_4": CREATE,
}

if __name__ == "__main__":
    tl = json.load(open("timeline.json", encoding="utf-8"))
    frs = [(f["t0"], f["t1"], f["key"]) for e in tl["escenas"] for f in e["frases"]]
    beats = json.load(open("beats.json", encoding="utf-8"))
    out = {}
    for b in beats:
        m = b["t0"] + .35 * (b["t1"] - b["t0"])
        key = min(frs, key=lambda f: 0 if f[0] <= m <= f[1] else min(abs(m - f[0]), abs(m - f[1])))[2]
        out[b["id"]] = P.get(key, OLD)
        print(b["id"], key, out[b["id"]][0])
    json.dump(out, open("busquedas.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
