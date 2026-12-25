# -*- coding: utf-8 -*-
"""Personajes, criaturas y objetos de los puestos 15-6 (criaturas2.json). python saca2.py"""
import json, os, re
import saca
from saca import js, una, destino, LF, A
js("require_modules().tab_creatures.setActive();await new Promise(r=>setTimeout(r,6000));return 1", 200)
C = json.load(open(A + "/criaturas2.json")); C.pop("o1_gorila_no", None); mal = []
for v in (0, 1):
    for n, (k, (_, d)) in enumerate(C.items()):
        if v and k not in mal: continue
        try: r = una(k, 901500 + 100 * v + n, d)
        except Exception as e: r = repr(e)[:150]
        print(k, r, flush=True)
        if not r.startswith(("ok", "ya")): mal.append(k)
        elif v: mal.remove(k)
M = re.compile(r"world/kalimdor/wailingcaverns/passivedoodads/.*\.m2|world/generic/orc/passive doodads/[^;]*wailing[^/]*\.m2|world/wmo/dungeon/kl_wailing/wailingcaverns_teeth\.wmo|item/objectcomponents/weapon/[^/]*(fishingpole|fishing_pole|pick_?axe|miningpick|mining_pick)[^/]*\.m2|"
  r"item/objectcomponents/weapon/(misc_1h_(fish|flower|herb|blueprint|scroll|sack|coin|meat|leg)[^/]*|axe_1h_pick[^/]*|axe_2h_pick[^/]*)\.m2|world/generic/[^;]*(petcage|pet_cage|catcage|crate_?pet|birdcage|scale0|weighingscale|fishrack|fishingnet|coinpile|abacus|auction)[^/]*\.m2|"
  r"world/khazmodan/(dunmorogh|coldridge|ironforge)/passivedoodads/(trees|rocks|bushes|snow[a-z]*|fences?|lamppost|sign[a-z]*)/[^/]*\.m2|world/wmo/khazmodan/buildings/(dwarven_?(barn|house|farm|hut)[a-z_]*|dunmorogh[a-z_]*)/[^/]*\.wmo")
S = re.compile(r"tileset/(dunmorogh[^/]*|dun morogh[^/]*|wailing[^/]*|khaz modan[^/]*|alpine[^/]*|snow[^/]*)/[^/]*\.blp"); ok = 0; f = []
for l in open(LF, encoding="utf-8", errors="ignore"):
    i, _, r = l.strip().lower().partition(";")
    try:
        if M.fullmatch(r) and not re.search(r"_nocol|_\d{3}(_lod\d)?\.wmo|_lod\d|11|10|9xp|8xp", os.path.basename(r)):
            o = destino(r)
            if os.path.exists(o): continue
            js("""const core=require_core(),H=require_export_helper();const h=new H(1,'model');h.succeeded=0;const d=await core.view.casc.getFile(%s);
await require_model_viewer_utils().export_model({core,data:d,file_data_id:%s,file_name:%s,format:'GLB',export_path:%s,helper:h,file_manifest:[]});return 1""" % (i, i, json.dumps(r), json.dumps(o)), 200)
        elif S.fullmatch(r) and not re.search(r"_[sh]\.blp$", r):
            o = destino(r)[:-4] + ".png"
            if os.path.exists(o): continue
            os.makedirs(os.path.dirname(o), exist_ok=True); js("const B=require_blp();const d=await require_core().view.casc.getFile(%s);await new B(d).saveToPNG(%s,7);return 1" % (i, json.dumps(o)), 60)
        else: continue
        ok += os.path.exists(o); print(" ", r, flush=True)
    except Exception as e: f.append((r, repr(e)[:100]))
print("objetos ok", ok, "fallos", f[:10], "| criaturas sin salir:", mal)
