# -*- coding: utf-8 -*-
"""Lo que faltaba para las tomas 13-6 (24-dic): tigre, goblin de Bahía del Botín, jaulas, pinos con nieve. python saca4.py"""
import json, os, re, urllib.request
from saca import js, una, destino, LF
N = dict(o1_tigre=682, o1_tigre_joven=681, o1_goblin_botin=4624, o1_goblin_subasta=9858)
def disp(n):
    h = urllib.request.urlopen(urllib.request.Request("https://classicdb.ch/?npc=%d" % n, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read().decode("utf-8", "ignore")
    return re.search(r"<title>(.*?) - ", h, re.S)[1], int((re.search(r"display(?:id|ID|Id)\D{0,6}(\d+)", h) or [0, 0])[1])
js("require_modules().tab_creatures.setActive();await new Promise(r=>setTimeout(r,6000));return 1", 200)
for n, (k, i) in enumerate(N.items()):
    t = ""
    try: t, d = disp(i); r = una(k, 901900 + n, d) if d else "sin display"
    except Exception as e: r = repr(e)[:150]
    if not r.startswith(("ok", "ya", "sin d")):
        try: r = una(k, 901950 + n, d)
        except Exception as e: r = repr(e)[:150]
    print(k, t, r, flush=True)
P = re.compile(r"world/khazmodan/ironforge/passivedoodads/(trees/(ironforgesnowtree01|ironforgepine0[12]|winter[a-z]*tree0\d)|rocks/snowytowerrock0\d)\.m2|world/azeroth/stranglethorn/activedoodads/cages/cage0[12]\.m2|item/objectcomponents/weapon/misc_2h_pitchfork_a_01\.m2|world/azeroth/westfall/passivedoodads/(haywagon/westfallhaywagon|westfall wagon/westfallwagon01|rakecart/rakecart|brokencart/brokencart)\.m2")
for l in open(LF, encoding="utf-8", errors="ignore"):
    i, _, r = l.strip().lower().partition(";")
    if not P.fullmatch(r): continue
    o = destino(r)
    if os.path.exists(o): print("ya", o); continue
    try:
        js("""const core=require_core(),H=require_export_helper();const h=new H(1,'model');h.succeeded=0;const d=await core.view.casc.getFile(%s);
await require_model_viewer_utils().export_model({core,data:d,file_data_id:%s,file_name:%s,format:'GLB',export_path:%s,helper:h,file_manifest:[]});return 1""" % (i, i, json.dumps(r), json.dumps(o)), 200)
        print(o, "ok" if os.path.exists(o) else "NO SALIO", flush=True)
    except Exception as e: print(r, repr(e)[:150], flush=True)
