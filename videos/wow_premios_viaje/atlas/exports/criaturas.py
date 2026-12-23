# -*- coding: utf-8 -*-
"""Criaturas con animaciones y su ropa, por el puente de wow.export: python criaturas.py [clave ...]
El displayID sale de classicdb.ch/?npc=<id> (Classic); que Forever use el mismo aspecto se mira en la hoja."""
import json, os, sys, time
sys.stdout.reconfigure(encoding="utf-8")
from saca import js, WX, AQUI
C = {  # clave: (npc de Classic, displayID)
  "pv_rabioso_vilrama": (2643, 6493), "pv_cazador_sombras_vilrama": (2645, 6538), "pv_bebesangre_vilrama": (2646, 6495),
  "pv_comealmas_vilrama": (2647, 6540), "pv_yeti_cardo_nevado": (7458, 10579), "pv_elemental_podrido": (3917, 525),
  "pv_sarilus": (3986, 3842), "pv_raptor_sangrecienaga": (4351, 2571), "pv_demonio_hederine": (7461, 10924),
  "pv_manaacechador_hederine": (7462, 6172), "pv_velene": (3885, 2867), "pv_primigenia_cuernorroto": (14736, 14768),
  "pv_arana_ponzona": (3820, 336), "pv_arana_musgo": (4005, 760)}
C.update(json.load(open(AQUI + "/criaturas_extra.json")) if os.path.exists(AQUI + "/criaturas_extra.json") else {})


def una(k, i, disp):
    sal = "%s/creatures/%s.glb" % (WX, k)
    if os.path.exists(sal): return "ya estaba"
    e = json.dumps("%s [%d]" % (k, i))
    js("""const c=require_core();const all=require_DBCreatureList().get_all_creatures();
all.set(%d,{id:%d,name:%s,displayID:%d,always_items:[]});if(!c.view.listfileCreatures.includes(%s))c.view.listfileCreatures.push(%s);
c.view.selectionCreatures=[%s];return 1""" % (i, i, json.dumps(k), disp, e, e, e), 60)
    time.sleep(8)
    js("""const c=require_core();const b=[...document.querySelectorAll('input[type=button]')].find(x=>x.offsetParent&&/^Export/.test(x.value))||[...document.querySelectorAll('.ui-menu-button input, .ui-menu-button .button')].find(x=>x.offsetParent);
if(!b)throw new Error('sin boton');b.click();return b.value||1""", 60)
    for _ in range(40):
        time.sleep(1.5)
        if os.path.exists(sal) and js("return require_core().view.isBusy", 60) == 0: return "ok %.1f MB" % (os.path.getsize(sal) / 1e6)
    return "NO SALIO"


js("require_modules().tab_creatures.setActive();await new Promise(r=>setTimeout(r,4000));return 1", 60)
for n, (k, (npc, d)) in enumerate(C.items()):
    if len(sys.argv) > 1 and k not in sys.argv[1:]: continue
    try: print(k, una(k, 900100 + n, d), flush=True)
    except Exception as x: print(k, "ERROR", (x.read().decode("utf-8", "ignore") if hasattr(x, "read") else repr(x))[:200], flush=True)
