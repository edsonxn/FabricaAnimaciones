# -*- coding: utf-8 -*-
"""Piel de una mano ya posada (28-dic): python mide_mano.py <escena> <actor> <t> <hueso,hueso,…> → toma/_mano.json, en yd (frente, arriba, derecha) desde el primer hueso"""
import json, os, sys, time, tope
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + "/../.."); sys.path.insert(0, R + "/nucleo/atlas3d"); import servidor as S
from playwright.sync_api import sync_playwright
f = f"{A}/toma/{sys.argv[1]}.json"; e = json.load(open(f, encoding="utf8")); e["ancho"], e["alto"], e["calidad"] = 160, 90, "baja"; e["capas"] = [c for c in e["capas"] if c["tipo"] not in ("pro", "motas", "fogata", "vapor", "luces_mundo", "lluvia")]; tmp = f"{A}/toma/_mano_{sys.argv[1]}.json"; json.dump(e, open(tmp, "w", encoding="utf8")); s = S.servidor()
try:
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge", args=["--disable-gpu", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--explicitly-allowed-ports=1-65535"]); pg = b.new_page(viewport=dict(width=160, height=90)); pg.goto(f"http://127.0.0.1:{s.server_address[1]}/nucleo/atlas3d/atlas.html?escena=/{os.path.relpath(tmp, R).replace(os.sep, '/')}"); t0 = time.time()
        while time.time() - t0 < 300 and not pg.evaluate("window.LISTO===true||!!window.ERROR"): pg.wait_for_timeout(500)
        print(pg.evaluate("window.ERROR||null"))
        r = pg.evaluate("([t,a,L])=>medirMano(t,a,L)", [e["de"] + float(sys.argv[3]), sys.argv[2], sys.argv[4].split(",")]); json.dump(r, open(f"{A}/toma/_mano.json", "w"))
        for k, v in r.items(): print(k, len(v), [[round(min(q[i] for q in v), 3), round(max(q[i] for q in v), 3)] for i in range(3)])
        b.close()
finally: os.remove(tmp)
