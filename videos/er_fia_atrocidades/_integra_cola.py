# -*- coding: utf-8 -*-
"""Integra las tomas del kit nuevo en cuanto le toque turno (detras de T8 y T3 repetidas). SIEMPRE dentro de turno.py.
Candado: la T8 de las 21:27 del 29-dic trae parches blancos (4,8-5,5 s); solo entra si se volvio a escribir despues de las 22:31. Si no, se queda la vieja."""
import datetime as dt, os, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__)); T = "T1_recibo T2_pasillo T3_velas T5b_hilo T6_padre T7_daga T8_porton".split()
cuando = lambda n: dt.datetime.fromtimestamp(os.path.getmtime(os.path.join(A, "atlas", "final_v2", n + ".mp4")))
nueva = lambda n: cuando(n) > dt.datetime(2026, 12, 29, 22, 31)
if not nueva("T8_porton"): T.remove("T8_porton"); print("OJO: T8 no se repitio; se queda la toma VIEJA", flush=True)
print("T3:", "cera nueva" if nueva("T3_velas") else "la de las 21:54 (valida)", "· entran", *T, flush=True)
for extra in (["--seco"], []):
    r = subprocess.run([sys.executable, os.path.join(A, "_integra_v2.py"), *T, *extra]).returncode
    if r: raise SystemExit(f"FALLO _integra_v2 {extra}: {r}")
