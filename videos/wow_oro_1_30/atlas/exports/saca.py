# -*- coding: utf-8 -*-
"""Exports de wow_oro_1_30 por el puente propio (nucleo/atlas3d/wowexport/puente.py abrir → python saca.py todo → puente.py cerrar).
  python saca.py lista | modelos | criaturas | todo        nunca pisa un archivo que ya exista en la biblioteca"""
import json, os, re, sys, time
sys.stdout.reconfigure(encoding="utf-8")
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(A, "../../../../nucleo/atlas3d/wowexport"))
from puente import js, SALIDA
WX = "C:/FabricaPesados/wowexport"
LF = os.path.expandvars(r"%LOCALAPPDATA%\wow.export\User Data\Default\casc\listfile\listfile.txt")
W = "world/wmo/"
M = [r"world/skillactivated/tradeskillnodes/(copper|tin|silver|iron|gold|incendicite|bush_(peacebloom|silverleaf|earthroot|snakeroot|magebloom|mageroyal|thornroot|briarthorn|steelbloom|wildsteelbloom|bruiseweed|kingsblood|liferoot|musquash.*|stranglekelp|strangleweed|swiftthistle|fadeleaf|goldthorn))[a-z0-9_]*\.m2",
  r"world/skillactivated/tradeskillenablers/(tradeskill_(anvil|forge|cauldron|alchemy)[a-z0-9_]*|tradeskill_fishschool[a-z0-9_]*)\.m2",
  r"world/(generic|goober|skillactivated)/[^;]*(fishschool|fishingpool|mailbox|debris_?floating|wreckagefloat)[^/]*\.m2",
  r"world/generic/activedoodads/(chest0[1-4]/chest0[1-4]|wickerbasket/[^/]*)\.m2",
  r"world/generic/human/passive doodads/(sacks|crates|barrels|carts?|wagons?|haystacks?|scarecrows?|mailbox|market[a-z]*|signs?|signposts?|tents?|bags?)/[^/]*\.m2",
  r"world/generic/passivedoodads/(barrel/[^/]*|crate0?1/[^/]*|treasurepiles/[^/]*|ships?/[^/]*)\.m2",
  r"world/azeroth/(westfall|elwynn|redridge|duskwood)/passivedoodads/[^;]*\.m2", r"world/lordaeron/(silverpine|tirisfalglade|hilsbrad|hillsbrad|alteracmountains)/passivedoodads/[^;]*\.m2",
  r"world/khazmodan/(wetlands|lochmodan|dunmorogh)/passivedoodads/[^;]*\.m2", r"world/kalimdor/(durotar|barrens|mulgore|darkshore|teldrassil|stonetalon|ashenvale|thousandneedles)/passivedoodads/[^;]*\.m2",
  W + r"azeroth/buildings/(human_?farm|westfall[a-z_]*|goldmine|goldshireinn|barn|windmill|humantower|guardtower|lighthouse|duskwood_[a-z]*|murlochut[a-z0-9_]*|gnollhut[a-z0-9_]*|gnolltent[a-z0-9_]*|human_auction[a-z_]*|redridge_[a-z]*|stable|farmhouse|sentinelhill[a-z]*)/[a-z0-9_]*\.wmo",
  W + r"kalimdor/buildings/(orc(auctionhouse|barracks|hut|guardtower|tower)[a-z0-9_]*|centaur[a-z0-9_]*|quil?lb?oar[a-z0-9_]*|venturecomp[a-z0-9_]*)/[a-z0-9_]*\.wmo", W + r"[a-z]*/(collidable ?doodads|buildings)/[^;]*(murloc|gnoll|quill?boar|centaur|kobold)[^/]*\.wmo",
  W + r"dungeon/md_(goldmine|koboldmine|mountaincave/md_goldmine)[a-z0-9_]*/[a-z0-9_]*\.wmo", W + r"[a-z]*/buildings/[^;]*mine[a-z0-9_]*\.wmo"]
C = json.load(open(A + "/criaturas.json"))


def destino(r): return WX + "/" + os.path.splitext(r.replace(" ", ""))[0] + ".glb"


def lista():
    rm = re.compile("|".join("(?:%s)" % m for m in M)); m = []
    for l in open(LF, encoding="utf-8", errors="ignore"):
        i, _, r = l.strip().lower().partition(";")
        if rm.fullmatch(r) and not re.search(r"_nocol|_\d{3}(_lod\d)?\.wmo|_lod\d", r) and not os.path.exists(destino(r)): m.append([int(i), r])
    json.dump(m, open(A + "/lista.json", "w"), indent=0); print(len(m), "modelos"); return m


def modelos():
    ok, mal, t0 = 0, [], time.time()
    for i, r in json.load(open(A + "/lista.json")):
        out = destino(r)
        if os.path.exists(out): continue
        try:
            js("""const core=require_core(),H=require_export_helper();const h=new H(1,'model');h.succeeded=0;const d=await core.view.casc.getFile(%d);
await require_model_viewer_utils().export_model({core,data:d,file_data_id:%d,file_name:%s,format:'GLB',export_path:%s,helper:h,file_manifest:[]});return 1""" % (i, i, json.dumps(r), json.dumps(out)), 120)
            if os.path.exists(out): ok += 1
            else: mal.append([r, "sin archivo"])
        except Exception as e:
            mal.append([r, repr(e)[:160]])
            if len(mal) > 60 and ok < 5: break
        if ok % 50 == 0: print(ok, "%.0f s" % (time.time() - t0), flush=True)
    json.dump(mal, open(A + "/fallos_modelos.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False); print("modelos ok", ok, "| fallos", len(mal), "| %.0f s" % (time.time() - t0), flush=True)


def una(k, i, disp):
    if os.path.exists("%s/creatures/%s.glb" % (WX, k)): return "ya estaba"
    sal = "%s/creatures/%s.glb" % (SALIDA, k); e = json.dumps("%s [%d]" % (k, i))
    js("""const c=require_core();const all=require_DBCreatureList().get_all_creatures();
all.set(%d,{id:%d,name:%s,displayID:%d,always_items:[]});if(!c.view.listfileCreatures.includes(%s))c.view.listfileCreatures.push(%s);c.view.selectionCreatures=[%s];return 1""" % (i, i, json.dumps(k), disp, e, e, e), 60)
    time.sleep(6)
    js("""const b=[...document.querySelectorAll('input[type=button]')].find(x=>x.offsetParent&&/^Export/.test(x.value))||[...document.querySelectorAll('.ui-menu-button input, .ui-menu-button .button')].find(x=>x.offsetParent);
if(!b)throw new Error('sin boton');b.click();return b.value||1""", 60)
    for _ in range(40):
        time.sleep(1.5)
        if os.path.exists(sal) and js("return require_core().view.isBusy", 60) == 0:
            d = "%s/creatures/%s.glb" % (WX, k); import shutil; shutil.copy2(sal, d); return "ok %.1f MB" % (os.path.getsize(d) / 1e6)
    return "NO SALIO"


def criaturas():
    js("require_modules().tab_creatures.setActive();await new Promise(r=>setTimeout(r,6000));return 1", 200)
    for n, (k, (npc, d)) in enumerate(C.items()):
        try: print(k, una(k, 901300 + n, d), flush=True)
        except Exception as x: print(k, "ERROR", repr(x)[:200], flush=True)


if __name__ == "__main__":
    a = sys.argv[1]
    if a == "todo": criaturas(); lista(); modelos()
    else: dict(lista=lista, modelos=modelos, criaturas=criaturas)[a]()
