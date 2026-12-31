# -*- coding: utf-8 -*-
"""Lote 1 de la parte 1 (dentro de turno.py): abre la copia de wow.export, saca la lista de PNJ, el reparto con nombre propio, edificios, muebles y dos casillas de los Páramos; cierra al final."""
import json, os, subprocess, sys, time
A = os.path.dirname(os.path.abspath(__file__)); W = A + "/../../../nucleo/atlas3d/wowexport"; sys.path[:0] = [W, A]; sys.stdout.reconfigure(encoding="utf-8")
import puente, criaturas, arenas_export as ae; from puente import js
P = lambda *a: print(time.strftime("%H:%M:%S"), *a, flush=True)
def bien(n, f):
    try: P(n, f())
    except Exception as x: P(n, "ERROR", repr(x)[:300])
def filas():
    r = js("""const db2=require_db2(), DL=require_DBCreatureList(); await DL.initialize_creature_list(); const D=await db2.CreatureDisplayInfo.getAllRows(), X=await db2.CreatureDisplayInfoExtra.getAllRows(), o=[];
for(const c of DL.get_all_creatures().values()){ const d=D.get(c.displayID), e=d&&X.get(d.ExtendedDisplayInfoID); o.push([c.name,c.displayID,c.always_items.length,e?e.DisplayRaceID:0,e?e.DisplaySexID:-1,d?d.ModelID:0,d?d.CreatureModelScale:0]); } return o""", 280)
    json.dump(r, open(A + "/pnj.json", "w", encoding="utf-8"), ensure_ascii=False); return r
NOM = {   # clave: (nombres en orden de preferencia, cuántos aspectos distintos)
 "mamporro": ("Mr. Smite", 2), "verdetez": ("Captain Greenskin", 1), "cocinitas": ("Captain Cookie|Cookie", 1), "traidor": ("The Defias Traitor|Defias Traitor", 1), "gryan": ("Gryan Stoutmantle|Marshal Gryan Stoutmantle", 2),
 "hope": ("Hope Saldean", 3), "vanessa": ("Vanessa VanCleef", 3), "salma": ("Salma Saldean", 1),
 "sombra": ("Osborne the Night Man|Jorgen|Defias Rogue|Wu Shen", 2), "olmo": ("Huntsman|Lamar Veisteel|Westfall Trapper|Huntsman Garrow|Hunter", 2), "ines": ("Priestess Josetta|High Priestess Laurena|Priestess Anetta|Brother Sarno", 3), "fendrel": ("Zaldimar Wefhellt|Khelden Bremen|Maginor Dumas|Archmage Malin", 3),
 "tomas": ("Defias Pillager|Defias Looter", 2), "relleno": ("Defias Pirate|Defias Miner|Defias Trapper|Defias Overseer|Defias Watchman|Defias Henchman|Defias Bandit|Defias Cutpurse|Defias Squallshaper", 6),
 "pobre": ("Transient|Homeless Stormwind Citizen|Homeless Child|West Plains Drifter|Westfall Transient|Impoverished Westfall Citizen", 6), "milicia": ("Defias Night Runner|Protector Gariel|Scout Galiaan|Captain Danuvin", 2)}
def reparto():
    R = {}
    for k, (n, c) in NOM.items():
        L = []; vis = set()
        for m in n.split("|"):
            q = sorted((x for x in filasR if x[0] == m), key=lambda x: -x[2])
            q = [x for i, x in enumerate(q) if x[1] not in vis and x[1] not in [y[1] for y in q[:i]]]
            for x in q[:c if k in ("hope", "vanessa", "gryan", "mamporro", "pobre") else 1]: L.append(x); vis.add(x[1])
        for i, x in enumerate(L[:c]): R[f"p_{k}" + ("_" + "abcdefg"[i] if i else "")] = [x[1], x[2]]; P(k, i, x)
    json.dump(R, open(A + "/l_p1.json", "w")); return R
M2 = "generic/human/passive doodads/" ; M2 = ["world/" + x for x in (M2 + "cannon/deadminescannon01.m2", M2 + "ramrod/deadminegiantramrod.m2", M2 + "cannonballstack/deadminecannonballstack.m2", M2 + "deadminecleat/deadminecleat.m2", M2 + "scaffold/stormwindscaffold_01.m2", M2 + "cauldrons/cauldron.m2", M2 + "cauldrons/cauldronempty.m2", "generic/dwarf/passive doodads/lanterns/dwarvenhanginglanternlarge01.m2")] + ["item/objectcomponents/weapon/misc_1h_bread_a_01.m2"]
if __name__ == "__main__":
    puente.abrir(); puente.cargar()
    try:
        filasR = filas(); P("pnj", len(filasR)); R = reparto(); P(R)
        criaturas.SAL = A + "/npc"
        js("const v=require_core().view;v.config.exportCreatureFormat='GLB';v.config.exportModelFormat='GLB';v.config.modelsExportAnimations=true;v.config.modelsExportSkins=false;require_modules().tab_creatures.setActive();await new Promise(r=>setTimeout(r,3000));return 1", 60)
        for k, (d, a) in R.items(): bien(k, lambda: criaturas.una(k, d, a))
        B = "world/wmo/azeroth/buildings/%s/%s.wmo"; W_ = [B % (n, n) for n in "westfall_guardtower moonbrook_human_farm moonbrook_humantwostory moonbrook_inn moonbrook_blacksmith moonbrook_townhall_nowall westfall_human_farm".split()] + ["world/wmo/transports/transport_ship/transportship.wmo"]
        for tipo, L in (("wmo", W_), ("m2", M2)):
            ids = js("const L=require_listfile(); return %s.map(x=>L.getByFilename(x))" % json.dumps(L)); P(tipo, ids); subprocess.run([sys.executable, A + "/wmo.py", tipo, *[str(i) for i in ids if i]])
        ae.ARENAS["paramos"] = (0, "azeroth", ["30_51", "29_52"]); ae.exporta("paramos", 1500)
    finally: puente.cerrar(); P("FIN")
