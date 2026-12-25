# -*- coding: utf-8 -*-
"""Criaturas que salieron SIN textura (sanos.py): se repiten con pieles de respaldo hasta que una venga completa. python cura.py [24-dic]
Montura del nivel 40 = caballo de montar real (display de la montura), no el warhorse.m2 suelto, que no trae piel."""
import os, re, shutil, sys, time, urllib.request
import saca; sys.path.insert(0, os.path.join(saca.A, "..")); sys.argv = sys.argv[:1]
from saca import js, una, WX, SALIDA
from sanos import fallas
def disp(n):
    h = urllib.request.urlopen(urllib.request.Request("https://classicdb.ch/?npc=%d" % n, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read().decode("utf-8", "ignore")
    return re.search(r"<title>(.*?) - ", h, re.S)[1], int((re.search(r"display(?:id|ID|Id)\D{0,6}(\d+)", h) or [0, 0])[1])
js("require_modules().tab_creatures.setActive();await new Promise(r=>setTimeout(r,6000));return 1", 200); n = 901900
for k, npcs in dict(o1_caballo=[308, 306, 307, 305], o1_coyote=[834, 833, 1922], o1_acechalunas=[2069, 2070, 2071, 2237]).items():
    d = "%s/creatures/%s.glb" % (WX, k); s = "%s/creatures/%s.glb" % (SALIDA, k)
    for i in npcs:
        n += 1
        if os.path.exists(d) and not fallas(d): break
        for f in (d, s):
            if os.path.exists(f): shutil.move(f, f + ".sin_textura")
        try: t, q = disp(i); r = una(k, n, q) if q else "sin display"
        except Exception as e: t, q, r = "", 0, repr(e)[:150]
        print(k, i, t, q, r, fallas(d)[:1] if os.path.exists(d) else "—", flush=True)
    print(k, "SANO" if os.path.exists(d) and not fallas(d) else "SIGUE MAL", flush=True)
