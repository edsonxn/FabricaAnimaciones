"""Tercer pedido (correcciones de la hoja del 31-dic): python exp/exporta3.py  — Kaltunk vestido, Zog y el peón de otro color, cachiporra con textura, cueva"""
import sys, time; sys.argv = sys.argv[:1]
from exporta import *
Q3 = {"zog": [2, 0, [5, 6, 0, 2, 0], {"7": 139, "8": 140}], "peon2": [2, 0, [7, 3, 3, 5, 2], {"7": 139}],
      "kaltunk": [2, 0, [1, 7, 5, 6, 9], {"3": 15513, "5": 15514, "6": 15510, "7": 15511, "8": 15506, "9": 15507, "10": 15509}]}
if __name__ == "__main__":
    classic.carga()
    try:
        V.Q.update(Q3)
        for k in Q3:
            oye(V.viste, k); time.sleep(5); oye(V.viste, k); time.sleep(5); oye(foto, k); oye(orejas, k); time.sleep(1); oye(persona, k); V.subprocess.run([sys.executable, A + "/pelo.py", "arregla", f"{A}/../npc/{k}.glb"], env=dict(os.environ, PYTHONIOENCODING="utf-8"))
        oye(saca.m2, 145301, "cachiporra", (145302,))
        for i, n in ((537385, "cueva1.ogg"), (537386, "cueva2.ogg")): oye(saca.son, i, n)
    finally: puente.cerrar()
