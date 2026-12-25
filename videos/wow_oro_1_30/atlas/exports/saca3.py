# -*- coding: utf-8 -*-
"""Lo que pide el guion v1: vendedores de mascotas, barco, monturas, perrito y cucaracha. python saca3.py (después de saca2)"""
import json, os, re, urllib.request
import saca
from saca import js, una, destino, A
N = dict(o1_halpa=8401, o1_payson=8403, o1_perrito=14421, o1_cucaracha=7395, o1_breanna=344, o1_dokimi_no=0)
def disp(n):
    h = urllib.request.urlopen(urllib.request.Request("https://classicdb.ch/?npc=%d" % n, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read().decode("utf-8", "ignore")
    return re.search(r"<title>(.*?) - ", h, re.S)[1], int((re.search(r"display(?:id|ID|Id)\D{0,6}(\d+)", h) or [0, 0])[1])
js("require_modules().tab_creatures.setActive();await new Promise(r=>setTimeout(r,6000));return 1", 200)
for n, (k, i) in enumerate(N.items()):
    if not i: continue
    try: t, d = disp(i); r = una(k, 901800 + n, d) if d else "sin display"
    except Exception as e: t, r = "", repr(e)[:150]
    if not r.startswith(("ok", "ya")):
        try: r = una(k, 901850 + n, d)
        except Exception as e: r = repr(e)[:150]
    print(k, t, r, flush=True)
for i, r in ((116317, "world/wmo/transports/transport_ship/transportship.wmo"), (200049, "world/generic/passivedoodads/ships/shipanimation/transportship_sails.m2"), (126407, "creature/warhorse/warhorse.m2"), (123418, "creature/direwolf/ridingdirewolf.m2"), (1579176, "creature/prairiedog/prairiedog.m2"), (123284, "creature/cockroach/cockroach.m2")):
    o = destino(r)
    try:
        if not os.path.exists(o): js("""const core=require_core(),H=require_export_helper();const h=new H(1,'model');h.succeeded=0;const d=await core.view.casc.getFile(%s);
await require_model_viewer_utils().export_model({core,data:d,file_data_id:%s,file_name:%s,format:'GLB',export_path:%s,helper:h,file_manifest:[]});return 1""" % (i, i, json.dumps(r), json.dumps(o)), 200)
        print(r, "ok" if os.path.exists(o) else "NO SALIO", flush=True)
    except Exception as e: print(r, repr(e)[:150], flush=True)
