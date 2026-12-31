# -*- coding: utf-8 -*-
"""¿El arma atraviesa a quien la lleva? (29-dic): python mide_filo.py <escena> <actor> <arma> <de> <a> [paso] [otros,…] [x0 x1] → por instante, los tramos de la hoja que quedan dentro del cuerpo de quien la lleva o de `otros`"""
import json, os, sys, time, tope
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + "/../.."); sys.path.insert(0, R + "/nucleo/atlas3d"); import servidor as S
from playwright.sync_api import sync_playwright
f = f"{A}/toma/{sys.argv[1]}.json"; e = json.load(open(f, encoding="utf8")); e["ancho"], e["alto"], e["calidad"] = 160, 90, "baja"; e["capas"] = [c for c in e["capas"] if c["tipo"] not in ("pro", "motas", "fogata", "vapor", "luces_mundo", "lluvia")]; tmp = f"{A}/toma/_filo_{sys.argv[1]}.json"; json.dump(e, open(tmp, "w", encoding="utf8")); s = S.servidor()
try:
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge", args=["--disable-gpu", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--explicitly-allowed-ports=1-65535"]); pg = b.new_page(viewport=dict(width=160, height=90)); pg.goto(f"http://127.0.0.1:{s.server_address[1]}/nucleo/atlas3d/atlas.html?escena=/{os.path.relpath(tmp, R).replace(os.sep, '/')}"); t0 = time.time()
        while time.time() - t0 < 300 and not pg.evaluate("window.LISTO===true||!!window.ERROR"): pg.wait_for_timeout(500)
        print(pg.evaluate("window.ERROR||null"))
        t, FIN, paso = float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]) if len(sys.argv) > 6 else 1 / 15
        while t <= FIN:
            x = [float(q) for q in sys.argv[8:10]] or [.1, 1.03]
            for o in (sys.argv[7].split(",") if len(sys.argv) > 7 else [sys.argv[2]]): r = pg.evaluate("([t,a,g,x,o])=>medirFilo(t,a,g,...x,o)", [e["de"] + t, sys.argv[2], sys.argv[3], x, o]); print(f"+{t:.2f}", o, "ATRAVIESA" if any(abs(w) > .5 for _, w in r) else "libre", [q for q in r if abs(q[1]) > .25])
            t += paso
        b.close()
finally: os.remove(tmp)
