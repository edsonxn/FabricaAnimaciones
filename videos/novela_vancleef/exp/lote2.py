# -*- coding: utf-8 -*-
"""Lote 2: reparto por número de aspecto (los nombres ya no vienen en el cliente). Dentro de turno.py."""
import json, os, sys, time
A = os.path.dirname(os.path.abspath(__file__)); W = A + "/../../../nucleo/atlas3d/wowexport"; sys.path[:0] = [W, A]; sys.stdout.reconfigure(encoding="utf-8")
import puente, criaturas, arenas_export as ae; from puente import js
R = dict(mamporro=(2026, []), verdetez=(7113, []), traidor=(2311, []), gryan=(1690, [1899]), hope=(32959, []), salma=(1691, []), saldean=(1943, []), sombra=(1507, [2092, 2092]), sombra_b=(2314, [2092, 2092]),
         ines=(1295, [1907]), ines_b=(3344, [1907]), ines_c=(1495, [1907]), fendrel=(1294, [1907]), fendrel_b=(5001, [1907]), fendrel_c=(1484, [1907]), tomas=(2338, []), looter=(2340, [5192]), trapper=(2331, [5192]), capataz=(2316, [5192]), henchman=(2323, [5192]),
         pirata=(2347, [5192]), squall=(2349, []), highwayman=(2342, [5192, 5192]), knuckle=(2344, []), pobre_a=(32816, []), pobre_b=(32817, []), pobre_c=(32824, []), pobre_d=(32837, []), pobre_e=(32818, []), pobre_f=(32825, []), pobre_g=(32838, []), nina_hope=(3270, []))
if __name__ == "__main__":
    puente.abrir(); puente.cargar()
    try:
        js("const D=require_DBCreatureList(); await D.initialize_creature_list(); const L=D.get_all_creatures(); for(const [id,n,d,a] of %s) L.set(id,{id,name:n,displayID:d,always_items:a}); return L.size" % json.dumps([[9910000 + i, "q_" + k, d, a] for i, (k, (d, a)) in enumerate(R.items())]), 280)
        criaturas.SAL = A + "/npc"
        js("const v=require_core().view;v.config.exportCreatureFormat='GLB';v.config.exportModelFormat='GLB';v.config.modelsExportAnimations=true;v.config.modelsExportSkins=false;require_modules().tab_creatures.setActive();await new Promise(r=>setTimeout(r,3000));return 1", 60)
        for k, (d, a) in R.items():
            try: print(time.strftime("%H:%M:%S"), k, criaturas.una("q_" + k, d, len(a)), flush=True)
            except Exception as x: print(k, "ERROR", repr(x)[:200], flush=True)
        ae.ARENAS["paramos"] = (0, "azeroth", ["29_51", "28_52"]); ae.exporta("paramos", 1500)
    finally: puente.cerrar(); print("FIN", time.strftime("%H:%M:%S"), flush=True)
