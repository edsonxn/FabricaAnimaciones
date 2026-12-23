# -*- coding: utf-8 -*-
"""Exporta las arenas de Retail (Map.db2, InstanceType = 4) con sus objetos, por el puente propio: python arenas_export.py [clave ...]
Quedan en <copia>/export/maps/<dir>/ (OBJ + CSV por casilla); de ahí `arenas_glb.sh` arma un GLB por arena con mundo_glb.py.
Tabla: clave → (id de Map.db2, carpeta del mapa, centro en casillas «x_y» = 32 − Y/533,33 · 32 − X/533,33, casillas que exporta)."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from puente import js, BASE
sys.stdout.reconfigure(encoding="utf-8")
ARENAS = {   # comprobado el 22-dic-2026 con 12.1.7: 18 filas, 2 retiradas (559 y 562: las viejas Nagrand y Filospada); lordaeron (572) y maldraxxus (2509) ya estaban
    "dalaran": (617, "dalaranarena", ["30_29"]), "nagrand": (1505, "nagrandarena2", ["19_35", "19_36"]), "filospada": (1672, "bladesedgearena2b", ["20_26"]),
    "tolviron": (980, "tolvirarena", ["31_52", "31_51"]), "pico_tigre": (1134, "shadopanarena", ["30_30", "30_31", "31_30", "31_31"]), "torre_grajo": (1504, "blackrookholdarena", ["29_29"]),
    "ashamane": (1552, "valsharaharena", ["21_25"]), "punta_gancho": (1825, "kultirasarena", ["32_30", "32_29"]), "mugambala": (1911, "zandalariarena", ["29_35"]), "robodromo": (2167, "2167", ["32_32"]),
    "empireo": (2373, "2373", ["30_34"]), "enigma": (2547, "2547", ["31_31"]), "nokhudon": (2563, "2563", ["24_33", "24_32"]), "carniceria": (2759, "2759", ["31_31"]),
}


def exporta(k, limite=4500):
    mid, d, cas = ARENAS[k]
    for c in cas:
        x, y = map(int, c.split("_"))
        if os.path.exists(f"{BASE}/export/maps/{d}/adt_{c}_ModelPlacementInformation.csv") and os.path.exists(f"{BASE}/export/maps/{d}/_{c}.ok"):
            print(k, c, "ya estaba", flush=True); continue
        js("""window.__est={ok:0}; (async()=>{ try{ const c=require_core(),A=require_ADTExporter(),H=require_export_helper(),v=c.view.config;
Object.assign(v,{exportMapFormat:'OBJ',exportModelFormat:'OBJ',mapsIncludeWMO:true,mapsIncludeM2:true,mapsIncludeWMOSets:true,mapsIncludeFoliage:false,mapsIncludeLiquid:true,mapsIncludeGameObjects:false,mapsIncludeHoles:true,mapsExportRaw:false,overwriteFiles:false,modelsExportAnimations:false,modelsExportCollision:false});
const h=new H(1,'tile'); h.start(); const a=new A(%d,%s,%d); const r=await a.export(H.getExportPath('maps/%s'),2048,undefined,h); h.mark('t',true); h.finish(); window.__est={ok:1,r}; }catch(e){ window.__est={ok:-1,e:String(e.stack||e).slice(0,400)}; } })(); return 1""" % (mid, json.dumps(d), x * 64 + y, d))
        t0 = time.time()
        while time.time() - t0 < limite:
            time.sleep(4); e = js("return window.__est", 60)
            if e["ok"]:
                break
        else:
            js("require_core().view.exportCancelled=true; return 1"); print(k, c, "SE PASÓ DE TIEMPO", flush=True); continue
        if e["ok"] == 1:
            open(f"{BASE}/export/maps/{d}/_{c}.ok", "w").close()
        print(k, c, "ok" if e["ok"] == 1 else e["e"], f"{time.time() - t0:.0f} s", flush=True)


if __name__ == "__main__":
    for k in sys.argv[1:] or ARENAS:
        exporta(k)
