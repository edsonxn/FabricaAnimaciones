"""Ingredientes sueltos de las miniaturas: modelos reales de cuerpo entero sobre gris (CPU) y el valle vacío. python mini/ing.py"""
import os, sys
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(A); sys.path[:0] = [A, os.path.abspath("../novela_vancleef")]; import traza; os.chdir(A)
for n in sys.argv[1:] or ["jabali", "thral", "orcon", "orca", "trolon", "roko"]:
    try: traza.cara(f"{A}/npc/{n}.glb", 900, 1100, cuerpo=True, giro=20).convert("RGB").save(f"mini/ing/{n}.jpg", quality=95); print(n, "ok")
    except Exception as e: print(n, repr(e)[:200])
