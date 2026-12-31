# -*- coding: utf-8 -*-
"""Lote 6 (27-dic, segunda mitad): losetas reales de Páramos, puerta de hierro, ropero, ropa, trigo, monedas y las casillas de la finca de Saldean. Dentro de turno.py."""
import json, os, subprocess, sys, time
A = os.path.dirname(os.path.abspath(__file__)); W = A + "/../../../nucleo/atlas3d/wowexport"; sys.path[:0] = [W, A]; sys.stdout.reconfigure(encoding="utf-8")
import puente, arenas_export as ae; from puente import js
TX = {188981: "cobble", 188983: "crop", 188985: "cropburned", 188989: "dirt", 188991: "grass", 188993: "grasshi", 188994: "leaf", 188999: "rock", 189001: "rubble", 189003: "sand", 189007: "sandgrass", 189009: "sandrock", 189013: "straw", 1601822: "peb8", 1601825: "rock8_1", 1601828: "rock8_2", 1601831: "rock8_3", 190582: "trigo_campo", 190583: "trigo"}
M2 = [int(q) for q in sys.argv[1:]] or [197803, 197804, 198633, 198634, 936454, 5408474, 7385424, 198151, 198152, 198155, 198156, 951891, 951894, 190579, 190580, 190581]
P = A + "/crudo/tile"; os.makedirs(P, exist_ok=True)
puente.abrir(); puente.cargar()
try:
    for i, n in TX.items():
        try: js("const B=require_blp();const d=await require_core().view.casc.getFile(%d);await new B(d).saveToPNG(%s,7);return 1" % (i, json.dumps((P + f"/{n}.png").replace("\\", "/"))), 60)
        except Exception as x: print(n, "ERROR", repr(x)[:160], flush=True)
    subprocess.run([sys.executable, A + "/wmo.py", "m2", *map(str, M2)])
    ae.ARENAS["paramos"] = (0, "azeroth", ["30_50", "29_50"]); ae.exporta("paramos", 1500)
finally: puente.cerrar(); print("FIN", time.strftime("%H:%M:%S"), flush=True)
