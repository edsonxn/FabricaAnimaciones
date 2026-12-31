# -*- coding: utf-8 -*-
"""¿El arma de esa mano atraviesa el decorado? (27-dic): python mide_corte.py <escena> <actor> <hueso> t1 t2 … → mallas que cruza y dónde, en yardas del mapa"""
import json, os, sys, time, tope
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + "/../.."); sys.path.insert(0, R + "/nucleo/atlas3d"); import servidor as S
from playwright.sync_api import sync_playwright
f = f"{A}/toma/{sys.argv[1]}.json"; e = json.load(open(f, encoding="utf8")); e["ancho"], e["alto"], e["calidad"] = 160, 90, "baja"; e["capas"] = [c for c in e["capas"] if c["tipo"] not in ("pro", "motas", "fogata", "vapor", "luces_mundo", "lluvia")]; tmp = f"{A}/toma/_corte_{sys.argv[1]}.json"; json.dump(e, open(tmp, "w", encoding="utf8")); s = S.servidor()
try:
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge", args=["--disable-gpu", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--explicitly-allowed-ports=1-65535"]); pg = b.new_page(viewport=dict(width=160, height=90)); pg.goto(f"http://127.0.0.1:{s.server_address[1]}/nucleo/atlas3d/atlas.html?escena=/{os.path.relpath(tmp, R).replace(os.sep, '/')}"); t0 = time.time()
        while time.time() - t0 < 300 and not pg.evaluate("window.LISTO===true||!!window.ERROR"): pg.wait_for_timeout(500)
        print(pg.evaluate("window.ERROR||null"))
        cosa = next((q[5:] for q in sys.argv if q.startswith("cosa:")), None)      # cosa:<nombre de un movil> → esa cosa contra el actor
        for t in map(float, [q for q in sys.argv[4:] if not q.startswith("cosa:")]): print(f"+{t}", json.dumps(pg.evaluate("([t,a,h,c])=>medirCorte(t,a,h,c)", [e["de"] + t, sys.argv[2], sys.argv[3], cosa]), ensure_ascii=False))
        b.close()
finally: os.remove(tmp)
