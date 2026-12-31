# -*- coding: utf-8 -*-
"""¿En qué segundos se ven esas cosas? (27-dic): python mide_vista.py <escena> <regex de nodos> [paso] [fin] [desde] [todo = también lo tapado] → por plano, qué nodos entran en cuadro sin nada delante y dónde (0-1)"""
import json, os, sys, time, tope
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + "/../.."); sys.path.insert(0, R + "/nucleo/atlas3d"); import servidor as S
from playwright.sync_api import sync_playwright
f = f"{A}/toma/{sys.argv[1]}.json"; e = json.load(open(f, encoding="utf8")); e["ancho"], e["alto"], e["calidad"] = 160, 90, "baja"; e["capas"] = [c for c in e["capas"] if c["tipo"] not in ("pro", "motas", "fogata", "vapor", "luces_mundo", "lluvia")]; tmp = f"{A}/toma/_vista_{sys.argv[1]}.json"; json.dump(e, open(tmp, "w", encoding="utf8")); s = S.servidor()
try:
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge", args=["--disable-gpu", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--explicitly-allowed-ports=1-65535"]); pg = b.new_page(viewport=dict(width=160, height=90)); pg.goto(f"http://127.0.0.1:{s.server_address[1]}/nucleo/atlas3d/atlas.html?escena=/{os.path.relpath(tmp, R).replace(os.sep, '/')}"); t0 = time.time()
        while time.time() - t0 < 300 and not pg.evaluate("window.LISTO===true||!!window.ERROR"): pg.wait_for_timeout(500)
        print(pg.evaluate("window.ERROR||null"))
        A_ = [x for x in sys.argv[3:] if x != "todo"]; paso = float(A_[0]) if A_ else .8; t = float(A_[2]) if len(A_) > 2 else .3; FIN = float(A_[1]) if len(A_) > 1 else 49
        while t < FIN:
            q = pg.evaluate("([t,r,o])=>medirVista(t,r,o)", [e["de"] + t, sys.argv[2], "todo" in sys.argv])
            if q: print(f"+{t:.1f}", q)
            t += paso
        b.close()
finally: os.remove(tmp)
