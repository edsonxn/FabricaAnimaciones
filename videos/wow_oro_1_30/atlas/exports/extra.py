# -*- coding: utf-8 -*-
"""Suelos (tileset) de las zonas 1-30 y minas, por el puente ya abierto. python extra.py"""
import json, os, re, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A)
from saca import js, destino, LF, WX
S = r"tileset/(elwynn|durotar|darkshore|duskwood|tirisfall|loch modan|silverpine|redridge|thousandneedles|stonetalon mts|wetlands|westfall)/[^/]*\.blp"
W = r"world/wmo/dungeon/(md_goldmine/md_goldmine(_1room|_varianta)?|md_hordemine/md_hordemine1room|md_spidermine/md_spidermine)\.wmo|world/wmo/azeroth/buildings/human_barn_silo/(barn|silo)\.wmo"
ok, mal = 0, []
for l in open(LF, encoding="utf-8", errors="ignore"):
    i, _, r = l.strip().lower().partition(";")
    try:
        if re.fullmatch(S, r) and not re.search(r"_[sh]\.blp$", r):
            o = destino(r)[:-4] + ".png"
            if os.path.exists(o): continue
            os.makedirs(os.path.dirname(o), exist_ok=True)
            js("const B=require_blp();const d=await require_core().view.casc.getFile(%s);await new B(d).saveToPNG(%s,7);return 1" % (i, json.dumps(o)), 60)
        elif re.fullmatch(W, r):
            o = destino(r)
            if os.path.exists(o): continue
            js("""const core=require_core(),H=require_export_helper();const h=new H(1,'model');h.succeeded=0;const d=await core.view.casc.getFile(%s);
await require_model_viewer_utils().export_model({core,data:d,file_data_id:%s,file_name:%s,format:'GLB',export_path:%s,helper:h,file_manifest:[]});return 1""" % (i, i, json.dumps(r), json.dumps(o)), 200)
        else: continue
        ok += os.path.exists(o)
    except Exception as e: mal.append((r, repr(e)[:120]))
print("extra ok", ok, "fallos", len(mal)); print(*mal[:20], sep="\n")
