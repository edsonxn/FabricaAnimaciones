# -*- coding: utf-8 -*-
"""Saca de wow.export (puente en 127.0.0.1:9444) los modelos y suelos de las paradas de wow_premios_viaje, sin pisar nada.
  python saca.py lista            escribe lista.json con lo que falta
  python saca.py modelos [n]      exporta GLB (M2 y WMO), uno por petición
  python saca.py suelos           tileset BLP -> PNG
"""
import json, os, re, sys, time, urllib.request
sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
WX = "E:/FabricaAnimaciones/wowexport"
LF = os.path.expandvars(r"%LOCALAPPDATA%\wow.export\User Data\Default\casc\listfile\listfile.txt")
W = "world/wmo/"
ZONAS = r"world/(azeroth/(stranglethorn|swamposorrow)|kalimdor/(dustwallow|winterspring|ashenvale|barrens|mulgore|hyjal/passivedoodads)|lordaeron/aeriepeaks)/.*\.m2"
MODELOS = [ZONAS, W + r"transports/(transport_zeppelin/transport_zeppelin|crashed_zeppelin/(crashedtransport_horde_zeppelin|crashedzeppelinpiece_0[12]))\.wmo", r"world/(khazmodan/badlands|azeroth/burningsteppes|kalimdor/tanaris)/passivedoodads/.*\.m2",
  W + r"azeroth/buildings/(oil_platform/oil_platform|oilplatform/oilplatform(small)?)\.wmo", W + r"kalimdor/buildings/tanarisshipyard/tanarisshipyard\.wmo", W + r"dungeon/md_shipwreck/shipwreck_[abcd]\.wmo",
  r"world/azeroth/westfall/passivedoodads/wreckedrowboat/wreckedrowboat\.m2", r"world/generic/orc/passive doodads/roasts/.*\.m2",
  r"world/generic/human/passive doodads/(bottles/bottle01|food/roastboarplatter|food&utensils/.*|goblets/goblet02|mugs/goldgobletfilled01|plates/.*)\.m2",
  W + r"azeroth/buildings/stranglethorn_bootybay/bootybay(_house[12]|_warehouse|_fortress[12]|_railing|plank)?\.wmo",
  W + r"transports/transport_ship_pirate/transport_pirate_ship\.wmo", W + r"dungeon/md_pirateship/pirateship_nocannons\.wmo",
  W + r"azeroth/collidable doodads/(swampofsorrows/.*|stranglethorn/ropebridge/ropebridge(short|small)?)\.wmo",
  W + r"kalimdor/collidabledoodads/(dustwallowmarsh|mulgore|hyjal)/.*\.wmo",
  W + r"dungeon/md_mountaincave/(md_junglecave_medium|md_icecave_medium)\.wmo",
  W + r"lorderon/collidabledoodads/hinterlands/.*\.wmo", W + r"kalimdor/buildings/troll(hut|hotel|bridge|shop)/troll(hut01|hutsmall01|tent|_hotel01|bridge|shop01)\.wmo",
  W + r"kalimdor/buildings/goblinhut/goblinhut\.wmo", W + r"azeroth/buildings/ziggurat/trollziggurat\.wmo",
  W + r"kalimdor/buildings/nightelf(2story/nightelf2story|inn/nightelfinn|smallhouse/nightelfsmallhouse|guardtower/nightelfguardtower|moonwell/(giantmoonwell|nightelfmoonwell(ornate)?))\.wmo",
  W + r"kalimdor/buildings/tauren(huts/tauren(huta|hutb|tallhut|tepee)|huntertent/taurenhuntertent)\.wmo",
  W + r"dungeon/(md_pirateship/pirateship(_plank)?|md_shipwreck/(shipwreck_dfront|transport_shipwreck)|md_mountaincave/(md_junglecave|md_icecave|md_warmcave|md_underwatercave_medium)|md_caveden/(md_jungleden|md_trollden|md_iceden))\.wmo",
  W + r"azeroth/buildings/worldtree/(worldtree|theworldtreehyjal)\.wmo",
  r"world/generic/troll/passive doodads/.*\.m2", r"world/generic/tauren/passive doodads/(totems|taurenwindmills|drums)/.*\.m2",
  r"world/generic/nightelf/passive doodads/(lamps|moonwelllight|ruins/newelfruin0[1-5]|signposts).*\.m2",
  r"world/generic/activedoodads/(chest0[1-4]/chest0[1-4]|trollchest/trollchest)\.m2",
  r"world/generic/passivedoodads/(waterfall/(newwaterfall|waterfall-long)|barrel/barrel01|crate01/crate01|treasurepiles/goldpile(small|medium)01)\.m2",
  r"world/azeroth/(elwynn/passivedoodads/waterfall/.*|redridge/passivedoodads/rowboat/rowboat01|duskwood/passivedoodads/webs/.*)\.m2",
  r"world/generic/human/passive doodads/spideregg.*\.m2", r"world/kalimdor/stonetalon/passivedoodads/webbedtrees/.*\.m2"]
SUELOS = r"tileset/(stranglethorn|swamp of sorrows|duskwallow marsh|aerie peaks|winterspring grove|hyjal|ashenvale|barrens|mulgore|arathi[^/]*|desolace|badlands|tanaris[^/]*|the badlands|burningstepps)/[^/]*\.blp"


def js(t, espera=300):
    with urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:9444", t.encode("utf-8")), timeout=espera) as r:
        return json.loads(r.read())


def destino(ruta, ext):
    return WX + "/" + os.path.splitext(ruta.replace(" ", ""))[0] + ext


def lista():
    rm = re.compile("|".join("(?:%s)" % m for m in MODELOS)); rs = re.compile(SUELOS); m, s = [], []
    for l in open(LF, encoding="utf-8", errors="ignore"):
        i, _, r = l.strip().lower().partition(";")
        if rm.fullmatch(r) and not re.search(r"_nocol|_\d{3}(_lod\d)?\.wmo|_lod\d", r) and not os.path.exists(destino(r, ".glb")): m.append([int(i), r])
        elif rs.fullmatch(r) and not re.search(r"_[sh]\.blp$", r) and not os.path.exists(destino(r, ".png")): s.append([int(i), r])
    json.dump(dict(modelos=m, suelos=s), open(AQUI + "/lista.json", "w"), indent=0); print(len(m), "modelos,", len(s), "suelos")


def modelos(n=None):
    L = json.load(open(AQUI + "/lista.json"))["modelos"][:n]; ok, mal, t0 = 0, [], time.time()
    for i, r in L:
        out = destino(r, ".glb")
        if os.path.exists(out): continue
        try:
            js("""const core=require_core(),H=require_export_helper();const h=new H(1,'model');h.succeeded=0;
const d=await core.view.casc.getFile(%d);
await require_model_viewer_utils().export_model({core,data:d,file_data_id:%d,file_name:%s,format:'GLB',export_path:%s,helper:h,file_manifest:[]});return 1""" % (i, i, json.dumps(r), json.dumps(out)))
            if os.path.exists(out): ok += 1
            else: mal.append([r, "sin archivo"])
        except urllib.error.HTTPError as e: mal.append([r, e.read().decode("utf-8", "ignore")[:160]])
        except Exception as e: mal.append([r, repr(e)[:160]]); break
    json.dump(mal, open(AQUI + "/fallos_modelos.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("ok", ok, "| fallos", len(mal), "| %.0f s" % (time.time() - t0)); [print("  ", *m) for m in mal[:40]]


def suelos():
    ok, mal = 0, []
    for i, r in json.load(open(AQUI + "/lista.json"))["suelos"]:
        out = destino(r, ".png"); os.makedirs(os.path.dirname(out), exist_ok=True)
        try:
            js("const B=require_blp();const d=await require_core().view.casc.getFile(%d);const b=new B(d);await b.saveToPNG(%s,7);return 1" % (i, json.dumps(out))); ok += 1
        except urllib.error.HTTPError as e: mal.append([r, e.read().decode("utf-8", "ignore")[:160]])
    json.dump(mal, open(AQUI + "/fallos_suelos.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False); print("ok", ok, "| fallos", len(mal)); [print("  ", *m) for m in mal[:12]]


if __name__ == "__main__":
    a = sys.argv[1]; {"lista": lista, "suelos": suelos}.get(a, lambda: modelos(int(sys.argv[2]) if len(sys.argv) > 2 else None))()
