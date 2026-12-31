# -*- coding: utf-8 -*-
"""Ajolote, 27-dic: el terreno REAL de la cala de las Minas de la Muerte (mapa 36, deadminesinstance) con sus piedras. Dentro de turno.py."""
import json, os, sys, time
A = os.path.dirname(os.path.abspath(__file__)); W = A + "/../../../nucleo/atlas3d/wowexport"; sys.path[:0] = [W, A]; sys.stdout.reconfigure(encoding="utf-8")
import puente, arenas_export as ae; from puente import js
puente.abrir(); puente.cargar()
try:
    L = js("const L=require_listfile(); const o=[]; for(let x=20;x<44;x++)for(let y=20;y<44;y++){ const i=L.getByFilename('world/maps/deadminesinstance/deadminesinstance_'+x+'_'+y+'.adt'); if(i) o.push(x+'_'+y); } return o", 60); print("casillas", L, flush=True)
    ae.ARENAS["minas"] = (36, "deadminesinstance", [c for c in ("33_32", "33_31", "34_32", "34_31") if c in L]); print(ae.ARENAS["minas"], flush=True); ae.exporta("minas", 900)
finally: puente.cerrar(); print("FIN", time.strftime("%H:%M:%S"), flush=True)
