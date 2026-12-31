# -*- coding: utf-8 -*-
"""Por dónde anda la cámara y a dónde mira, sin GPU: python mide_camara.py <escena> [paso] → previews/cielo/cam_<escena>.json [[t, {c, d, u, r, fov, act}], …] (yardas del escenario)"""
import json, os, sys, time, tope
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + "/../.."); sys.path.insert(0, R + "/nucleo/atlas3d"); import servidor as S
from playwright.sync_api import sync_playwright
n = sys.argv[1]; paso = float(sys.argv[2]) if len(sys.argv) > 2 else .5; e = json.load(open(f"{A}/toma/{n}.json", encoding="utf8")); e["ancho"], e["alto"], e["calidad"] = 160, 90, "baja"; e["capas"] = [c for c in e["capas"] if c["tipo"] not in ("pro", "motas", "fogata", "vapor", "luces_mundo", "lluvia")]; e["modulos"] = [m for m in e["modulos"] if "capas_pro" not in m] + ["/videos/novela_vancleef/mide_camara.js"]
tmp = f"{A}/toma/_cam_{n}.json"; json.dump(e, open(tmp, "w", encoding="utf8")); s = S.servidor(); O = []
try:
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge", args=["--disable-gpu", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--explicitly-allowed-ports=1-65535"]); pg = b.new_page(viewport=dict(width=160, height=90)); pg.goto(f"http://127.0.0.1:{s.server_address[1]}/nucleo/atlas3d/atlas.html?escena=/{os.path.relpath(tmp, R).replace(os.sep, '/')}"); t0 = time.time()
        while time.time() - t0 < 400 and not pg.evaluate("window.LISTO===true||!!window.ERROR"): pg.wait_for_timeout(500)
        er = pg.evaluate("window.ERROR||null"); print(n, er or "ok"); t = .1
        while t < e["a"] - e["de"] and not er: O.append([round(t, 2), pg.evaluate("t=>miraCam(t)", e["de"] + t)]); t += paso
        b.close()
finally: os.remove(tmp)
json.dump(O, open(f"{A}/previews/cielo/cam_{n}.json", "w")); print(len(O), "cuadros")
