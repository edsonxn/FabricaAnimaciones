# -*- coding: utf-8 -*-
"""Lote 3: Don Mamporro (en el lote 2 era el primero y la app aún no pintaba el botón) y Cocinitas con su piel suelta."""
import json, os, sys, time
A = os.path.dirname(os.path.abspath(__file__)); W = A + "/../../../nucleo/atlas3d/wowexport"; sys.path[:0] = [W, A]; sys.stdout.reconfigure(encoding="utf-8")
import puente, criaturas; from puente import js
R = dict(cocinitas=1305, mamporro=2026); P = A + "/crudo/piel_murloc"; os.makedirs(P, exist_ok=True)
puente.abrir(); puente.cargar()
try:
    js("const D=require_DBCreatureList(); await D.initialize_creature_list(); const L=D.get_all_creatures(); for(const [id,n,d,a] of %s) L.set(id,{id,name:n,displayID:d,always_items:a}); return L.size" % json.dumps([[9920000 + i, "q_" + k, d, []] for i, (k, d) in enumerate(R.items())]), 280)
    criaturas.SAL = A + "/npc"
    js("const v=require_core().view;v.config.exportCreatureFormat='GLB';v.config.exportModelFormat='GLB';v.config.modelsExportAnimations=true;v.config.modelsExportSkins=false;require_modules().tab_creatures.setActive();await new Promise(r=>setTimeout(r,8000));return 1", 60)
    for v in range(2):
        for k, d in R.items():
            if not os.path.exists(f"{A}/npc/q_{k}.glb"):
                try: print(time.strftime("%H:%M:%S"), k, criaturas.una("q_" + k, d, 0), flush=True)
                except Exception as x: print(k, "ERROR", repr(x)[:200], flush=True)
    try:
        L = js("const l=require_listfile();const e=l.getFilteredEntries(/creature\\/murloc2?\\/.*\\.blp$/i);return e.map(x=>[x.fileDataID,x.fileName])", 60); print("pieles", len(L), [x[1] for x in L][:40], flush=True)
        for i, n in L[:40]: js("const B=require_blp();const d=await require_core().view.casc.getFile(%d);await new B(d).saveToPNG(%s,7);return 1" % (i, json.dumps((P + "/" + os.path.basename(n)[:-4] + ".png").replace("\\", "/"))), 60)
    except Exception as x: print("pieles ERROR", repr(x)[:400], flush=True)
finally: puente.cerrar(); print("FIN", time.strftime("%H:%M:%S"), flush=True)
