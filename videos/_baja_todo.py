# -*- coding: utf-8 -*-
"""Baja los clips de varios videos UNO A LA VEZ: primero un video por puesto de cada uno, luego el segundo ángulo (_tramos2.txt).
Respeta a _bodega.py (75 s entre videos, 16 min tras un «not a bot»); si para tras tres rechazos, descansa 80 min. Reanudable.
    python videos/_baja_todo.py > videos/_baja_todo.log    (segundo plano)"""
import os, subprocess, sys, time
V = os.path.dirname(os.path.abspath(__file__)); sys.stdout.reconfigure(encoding="utf-8")
ORDEN = ["tes_nunca_vender", "fo_nunca_20", "wow_mazmorras_secretos"]
H = lambda: time.strftime("%H:%M")


def ultima(v):
    p = f"{V}/{v}/_bodega.log"
    return (open(p, encoding="utf-8", errors="replace").read().strip().splitlines() or [""])[-1] if os.path.exists(p) else "fin"


def segunda(v):
    a, b = f"{V}/{v}/_tramos.txt", f"{V}/{v}/_tramos2.txt"; t = open(a, encoding="utf-8").read()
    if os.path.exists(b) and "# 2.ª tanda (sumada)" not in t:
        open(a, "a", encoding="utf-8").write("# 2.ª tanda (sumada)\n" + open(b, encoding="utf-8").read())


def corre(v):
    for i in range(6):
        print(H(), "→", v, "intento", i + 1, flush=True)
        with open(f"{V}/{v}/_bodega.log", "a", encoding="utf-8") as f:
            subprocess.run([sys.executable, "-X", "utf8", "_bodega.py"], cwd=f"{V}/{v}", stdout=f, stderr=f)
        if "ALTO" not in "".join(open(f"{V}/{v}/_bodega.log", encoding="utf-8", errors="replace").readlines()[-2:]): return
        print(H(), "tres rechazos: descanso de 80 min", flush=True); time.sleep(4800)


if __name__ == "__main__":
    while "--ya" not in sys.argv and not ultima(ORDEN[0]).endswith("fin"): time.sleep(60)   # el que ya corre termina primero
    for v in ORDEN: corre(v)
    for v in ORDEN: segunda(v); corre(v)
    print(H(), "fin", flush=True)
