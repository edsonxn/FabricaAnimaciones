# -*- coding: utf-8 -*-
"""Plan de clips POR FRASE (§R69: el clip es ESE mob; §R71: gameplay puro). `python plan_frases.py` → busquedas.json."""
import json
N = " no commentary"
PHA = ["minecraft phantom attack night survival" + N, "minecraft phantoms flying night gameplay"]
BED = ["minecraft sleeping in bed night survival" + N]
CRE = ["minecraft creeper explosion survival" + N, "minecraft creeper chasing player gameplay" + N]
TNT = ["minecraft tnt explosion survival" + N, "minecraft lighting tnt flint and steel" + N]
STR = ["minecraft strider riding lava nether" + N, "minecraft strider out of lava cold purple" + N]
ZOM = ["minecraft zombie night survival" + N, "minecraft zombies cave dark" + N]
ZVI = ["minecraft zombie attack village night" + N, "minecraft zombie breaking door villager"]
VIL = ["minecraft villager trading village" + N]
PAR = ["minecraft parrot jungle taming" + N, "minecraft parrot on shoulder gameplay" + N]
DRA = ["minecraft ender dragon fight" + N]
GOL = ["minecraft iron golem village poppy villager child", "minecraft iron golem village" + N]
GHA = ["minecraft ghast nether fireball" + N, "minecraft ghast nether survival gameplay" + N]
CAT = ["minecraft cat sleeping on bed" + N, "minecraft cats village" + N]
CRK = ["minecraft creaking pale garden night survival" + N, "minecraft creaking pale garden gameplay"]
RAB = ["minecraft toast rabbit name tag", "minecraft rabbits meadow" + N]
WAR = ["minecraft warden deep dark ancient city" + N, "minecraft warden emerging" + N]
COW = ["minecraft cow cave dark" + N, "minecraft cows plains" + N]
RAV = ["minecraft ravager raid village" + N, "minecraft raid ravager pillagers survival" + N]
PIL = ["minecraft pillager outpost survival" + N]
EVO = ["minecraft evoker woodland mansion" + N, "minecraft evoker raid vex" + N]
AXO = ["minecraft blue axolotl breeding", "minecraft axolotl lush cave" + N]
ENC = ["minecraft enchanting table glyphs" + N, "minecraft enchanting table room" + N]
END = ["minecraft enderman picking up grass block", "minecraft enderman carrying block" + N, "minecraft enderman plains night" + N]
EDI = ["minecraft the end endermen island" + N]
WLD = ["minecraft plains village sunset" + N, "minecraft exploring world survival" + N]
P = {}
def p(e, *l):
    for i, q in enumerate(l): P[f"{e}_{i}"] = q
p("p13", PHA, PHA, BED, PHA, PHA, WLD)
p("p12", CRE, CRE, CRE, TNT, CRE, TNT, CRE, CRE)
p("p11", STR, STR, STR, STR, STR, STR)
p("p10", ZOM, ZOM, ZOM, ZOM, ZOM, VIL, ZVI)
p("p9", PAR, PAR, PAR, PAR, DRA, PAR, PAR)
p("p8", GOL, GOL, GOL, GOL, GOL, GOL)
p("p7", GHA, GHA, CAT, CAT, GHA, GHA)
p("p6", CRK, CRK, CRK, CRK, CRK, CRK)
p("p5", RAB, RAB, RAB, RAB, RAB, RAB)
p("p4", WAR, COW, COW, WAR, WAR, WAR, WAR)
p("p3", RAV, RAV, RAV, PIL, RAV, VIL, RAV, EVO, RAV)
p("p2", AXO, AXO, AXO, AXO, AXO, AXO, ENC, AXO)
p("p1", END, END, END, END, EDI, END, END, END)
p("cierre", WLD, WLD, WLD, WLD, WLD)

if __name__ == "__main__":
    tl = json.load(open("timeline.json", encoding="utf-8"))
    frs = [(f["t0"], f["t1"], f["key"]) for e in tl["escenas"] for f in e["frases"]]
    out = {}
    for b in json.load(open("beats.json", encoding="utf-8")):
        m = b["t0"] + .35 * (b["t1"] - b["t0"])
        key = min(frs, key=lambda f: 0 if f[0] <= m <= f[1] else min(abs(m - f[0]), abs(m - f[1])))[2]
        out[b["id"]] = P[key]; print(b["id"], key, out[b["id"]][0])
    json.dump(out, open("busquedas.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
