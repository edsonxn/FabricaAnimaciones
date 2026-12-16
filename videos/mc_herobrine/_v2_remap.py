# -*- coding: utf-8 -*-
"""mc_herobrine v2 (15-dic noche): tras `fab.py mc_herobrine beats` con la voz v2, reasigna los clips y búsquedas de v1
a los beats nuevos (mismo texto = mismo clip) y escribe las búsquedas de las frases nuevas. Los clips de v1 se quedan
en medios/_v1/. Imprime old→new y parcha los ids de _streams/montar.py (streams reales de Copeland/Patimuss).
    python videos/mc_herobrine/_v2_remap.py [--seco]"""
import json
import os
import re
import shutil
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
sys.path.insert(0, AQUI)
import guion as G  # noqa: E402

SECO = "--seco" in sys.argv
V1 = json.load(open("voz/_v1/beats_v1_full.json", encoding="utf-8"))
B2 = json.load(open("beats.json", encoding="utf-8"))
Q1 = json.load(open("voz/_v1/busquedas_v1.json", encoding="utf-8"))


def n(s):
    return re.sub(r"[^a-z0-9]", "", re.sub(r"\[[^\]]*\]", "", s.lower()))


FR = {}
for e in G.ESCENAS:
    k = e["id"] if isinstance(e, dict) else e[0]
    for i, t in enumerate(e["frases"] if isinstance(e, dict) else e[1]):
        FR[f"{k}_{i}"] = n(t)

# búsquedas de las frases NUEVAS de v2 (solo gameplay, §R71; el ítem que se nombra, §R69)
NUEVAS = {
    "ojos_2": ["minecraft music disc 13 jukebox cave gameplay no commentary", "minecraft jukebox disc 13 no commentary"],
    "relato_1": ["minecraft herobrine mod shooting arrows gameplay", "minecraft skeleton shooting arrows night no commentary"],
    "stream_6": ["minecraft paintings placing all paintings gameplay no commentary", "minecraft iron door wooden door gameplay"],
    "him_0": ["minecraft steve face close up gameplay no commentary", "minecraft alpha gameplay no commentary 2010"],
    "him_1": ["minecraft steve face close up gameplay no commentary", "minecraft default skin close up"],
    "him_2": ["minecraft book and quill writing gameplay no commentary", "minecraft written book reading gameplay"],
    "him_3": ["minecraft herobrine head close up white eyes gameplay", "minecraft herobrine skin gameplay no commentary"],
    "notch_5": ["minecraft dinnerbone name tag upside down mob gameplay", "minecraft name tag dinnerbone no commentary"],
    "notch_6": ["minecraft 1.2.5 gameplay no commentary", "minecraft 2012 gameplay no commentary"],
    "notch_7": ["minecraft 1.7.10 gameplay no commentary", "minecraft 2014 survival gameplay no commentary"],
    "notch_8": ["minecraft old login screen 2012", "minecraft multiplayer server join gameplay no commentary"],
    "mods_0": ["minecraft herobrine mod gameplay no commentary", "minecraft herobrine altar summon gameplay"],
    "mods_1": ["minecraft herobrine mod gameplay no commentary", "minecraft beta herobrine mod gameplay"],
    "mods_2": ["minecraft herobrine altar summon gameplay", "minecraft summon herobrine altar gold netherrack"],
    "mods_3": ["minecraft herobrine mod teleport behind gameplay", "minecraft herobrine mod gameplay no commentary"],
    "mods_4": ["minecraft stairs tunnel down to diamonds gameplay no commentary", "minecraft gravel suffocation trap gameplay"],
    "mods_5": ["minecraft herobrine mod possessed animals white eyes", "minecraft from the fog mod herobrine gameplay"],
    "removido_2": ["minecraft beta 1.7 gameplay no commentary", "minecraft cave sounds gameplay no commentary"],
    "removido_3": ["minecraft beta 1.8 gameplay no commentary", "minecraft 2013 gameplay no commentary"],
    "removido_6": ["minecraft 1.RV trendy update april fools gameplay", "minecraft april fools 2016 gameplay"],
    "oficial_3": ["minecraft xbox 360 edition loading screen", "minecraft legacy console edition loading tips"],
    "oficial_4": ["minecraft xbox 360 skin pack 1 herobrine skin", "minecraft xbox 360 edition gameplay no commentary"],
    "oficial_5": ["minecraft earth gameplay no commentary", "minecraft earth ar gameplay"],
    "oficial_6": ["minecraft player head herobrine command gameplay", "minecraft player heads gameplay no commentary"],
    "oficial_7": ["minecraft 1.20.4 gameplay no commentary", "minecraft 2024 survival gameplay no commentary"],
    "oficial_8": ["a minecraft movie official trailer enderman", "a minecraft movie trailer"],
    "oficial_9": ["a minecraft movie official trailer jack black steve", "a minecraft movie trailer"],
    "oficial_10": ["minecraft monster room dungeon spawner gameplay no commentary", "minecraft dungeon spawner chest no commentary"],
    "oficial_11": ["minecraft all paintings gameplay no commentary", "minecraft paintings showcase no commentary"],
    "hallado_4": ["minecraft launcher old versions alpha 1.0.16", "minecraft alpha 1.0.16 gameplay no commentary"],
    "hallado_5": ["minecraft alpha house wood gameplay no commentary", "minecraft alpha 1.1.2 gameplay no commentary"],
}

TL2 = json.load(open("timeline.json", encoding="utf-8"))
TL1 = json.load(open("voz/_v1/timeline_v1.json", encoding="utf-8"))
FR1 = {fr["key"]: fr for e in TL1["escenas"] for fr in e["frases"]}
MAPA_K = {f"ojos_{a}": f"ojos_{b}" for a, b in ((2, 3), (3, 4), (4, 5))}
MAPA_K.update({f"relato_{k}": f"relato_{k + 1}" for k in range(1, 9)})
MAPA_K.update({"stream_6": "stream_7", "stream_7": "stream_8", "oficial_3": "mods_2"})
MAPA_K.update({f"removido_{a}": f"removido_{b}" for a, b in ((2, 4), (3, 5), (4, 7), (5, 8), (6, 9))})
INV = {v: k for k, v in MAPA_K.items()}
v1_por_texto = {n(b["texto"]): b["id"] for b in V1}
mapa, nuevas, faltan = {}, {}, []
for b in B2:
    t = n(b["texto"])
    if t in v1_por_texto:
        mapa[b["id"]] = v1_por_texto[t]
        continue
    clave = next((k for k, v in FR.items() if t and (t in v or v in t)), None)
    q = NUEVAS.get(clave)
    if q is None:                                   # frase reescrita a medias: la de v1 que más se parece
        import difflib
        mejor = max(V1, key=lambda x: difflib.SequenceMatcher(None, n(x["texto"]), t).ratio())
        r = difflib.SequenceMatcher(None, n(mejor["texto"]), t).ratio()
        if r > .6:
            mapa[b["id"]] = mejor["id"]
            print(f"~ {b['id']} ≈ {mejor['id']} ({r:.2f}) {b['texto'][:60]}")
            continue
        # beat que mezcla frases: la frase que suena a la MITAD del beat manda (v2 nueva → NUEVAS; si no, su beat de v1)
        mid = (b["t0"] + b["t1"]) / 2
        kmid = next((fr["key"] for e in TL2["escenas"] for fr in e["frases"] if fr["t0"] <= mid < fr["t1"] + .4), None)
        if kmid in NUEVAS:
            nuevas[b["id"]] = NUEVAS[kmid]
            print(f"· {b['id']} mitad = {kmid} (nueva)")
            continue
        k1 = INV.get(kmid, kmid)
        fr1 = FR1.get(k1)
        if fr1:
            m1 = (fr1["t0"] + fr1["t1"]) / 2
            b1 = next((x for x in V1 if x["t0"] <= m1 < x["t1"]), None)
            if b1 and Q1.get(b1["id"]):
                nuevas[b["id"]] = Q1[b1["id"]]
                print(f"· {b['id']} mitad = {kmid} ← búsquedas de {b1['id']} (v1)")
                continue
        faltan.append((b["id"], clave, b["texto"][:80]))
        continue
    nuevas[b["id"]] = q

print(f"{len(B2)} beats v2 · {len(mapa)} heredan clip de v1 · {len(nuevas)} nuevos con búsqueda · {len(faltan)} sin búsqueda")
for x in faltan:
    print("  FALTA búsqueda:", x)
for k, v in mapa.items():
    if k != v:
        print(f"  {v} → {k}")
if SECO or faltan:
    sys.exit(1 if faltan else 0)

os.makedirs("medios/_v1", exist_ok=True)
for f in os.listdir("medios"):
    if f.startswith("scene-") and f.endswith(".mp4"):
        shutil.move(os.path.join("medios", f), os.path.join("medios/_v1", f))
for nuevo, viejo in mapa.items():
    src = os.path.join("medios/_v1", viejo + ".mp4")
    if os.path.exists(src):
        shutil.copy2(src, os.path.join("medios", nuevo + ".mp4"))
Q = {k: Q1.get(v, []) for k, v in mapa.items()}
Q.update(nuevas)
json.dump(dict(sorted(Q.items())), open("busquedas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# streams reales: los ids de montar.py
inv = {v: k for k, v in mapa.items()}
m = open("_streams/montar.py", encoding="utf-8").read()
for viejo, nuevo in {"scene-019": "scene-021", "scene-020": "scene-022", "scene-025": "scene-028",
                     "scene-026": "scene-029", "scene-043": "scene-069"}.items():
    m = m.replace(viejo, "@@" + nuevo)
m = m.replace("@@", "")
m = re.sub(r"\{T\}/(\d{3})\.mp4", lambda x: "{T}/" + x.group(1) + ".mp4", m)
open("_streams/montar.py", "w", encoding="utf-8").write(m)
print("listo: medios/ con los clips heredados, busquedas.json, _streams/montar.py con ids v2 (correrlo de nuevo)")
