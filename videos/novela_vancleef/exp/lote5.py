# -*- coding: utf-8 -*-
"""Lote 5: solo las pieles sueltas del múrloc (Cocinitas)."""
import json, os, sys, time
A = os.path.dirname(os.path.abspath(__file__)); W = A + "/../../../nucleo/atlas3d/wowexport"; sys.path[:0] = [W, A]; sys.stdout.reconfigure(encoding="utf-8")
import puente, criaturas; from puente import js
R = dict(cocinitas=1305, mamporro=2026); P = A + "/crudo/piel_murloc"; os.makedirs(P, exist_ok=True)
puente.abrir(); puente.cargar()
try:
    try:
        d = js("const D=require_DBCreatures();await D.initializeCreatureData();const x=D.getDisplayInfo(1305);return {...x,archivo:D.getFileDataIDByDisplayID(1305)}", 280); print("aspecto", d, flush=True)
        for i in d["textures"]: js("const B=require_blp();const d=await require_core().view.casc.getFile(%d);await new B(d).saveToPNG(%s,7);return 1" % (i, json.dumps((P + "/%d.png" % i).replace("\\", "/"))), 60)
    except Exception as x: print("pieles ERROR", repr(x)[:400], flush=True)
finally: puente.cerrar(); print("FIN", time.strftime("%H:%M:%S"), flush=True)
