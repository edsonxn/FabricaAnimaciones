# -*- coding: utf-8 -*-
"""Lote 4: solo las pieles sueltas del múrloc (Cocinitas)."""
import json, os, sys, time
A = os.path.dirname(os.path.abspath(__file__)); W = A + "/../../../nucleo/atlas3d/wowexport"; sys.path[:0] = [W, A]; sys.stdout.reconfigure(encoding="utf-8")
import puente, criaturas; from puente import js
R = dict(cocinitas=1305, mamporro=2026); P = A + "/crudo/piel_murloc"; os.makedirs(P, exist_ok=True)
puente.abrir(); puente.cargar()
try:
    try:
        L = js("const l=require_listfile();const e=l.getFilteredEntries(/creature\\/murloc2?\\/.*\\.blp$/i);return e.map(x=>[x.fileDataID,x.fileName])", 280); print("pieles", len(L), [x[1] for x in L][:40], flush=True)
        for i, n in L[:40]: js("const B=require_blp();const d=await require_core().view.casc.getFile(%d);await new B(d).saveToPNG(%s,7);return 1" % (i, json.dumps((P + "/" + os.path.basename(n)[:-4] + ".png").replace("\\", "/"))), 60)
    except Exception as x: print("pieles ERROR", repr(x)[:400], flush=True)
finally: puente.cerrar(); print("FIN", time.strftime("%H:%M:%S"), flush=True)
