# _mq.sh T1 t t t… : visor CPU con maniquíes donde el personaje aún no existe → previews/_camara/_m.jpg
python _arma.py; python -X utf8 tomas.py >/dev/null || exit; T=$1; shift
python - $T <<'P'
import json,os,sys
d=json.load(open(os.environ.get("FAB_TOMAS","tomas")+f"/{sys.argv[1]}.json",encoding="utf-8"))
for c in d["capas"]:
    g=str(c.get("gltf"))
    if "vivo_" in g and not os.path.exists("../../_kit_atlas3d/modelos_fo/"+g.split("/")[-1]): c["gltf"]=g.rsplit("/",1)[0]+"/vivo_mensajero.glb"; c["anims"]=[[c["t0"],"quieto"]]
json.dump(d,open(os.environ.get("FAB_TOMAS","tomas")+"/_m1.json","w"))
P
python -X utf8 _cpu.py _m1 --sal _m $G ${HU:+--hud $T} --t "$@" 2>&1 | grep -v "^falta" | tail -3; rm ${FAB_TOMAS:-tomas}/_m1.json
