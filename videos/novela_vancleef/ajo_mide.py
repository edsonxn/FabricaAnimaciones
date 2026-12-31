# -*- coding: utf-8 -*-
"""Dónde queda una cosa respecto a la mano de un actor, sin dibujar (27-dic): python mide_sitio.py <escena> <actor> <hueso> t1 t2 … → posición de la mano y de lo que tenga cerca, en yardas [frente, arriba, derecha] desde su cabeza. Con eso se copia el número a `toca` en vez de tantear."""
import json, os, sys, time
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + "/../.."); sys.path.insert(0, R + "/nucleo/atlas3d"); import servidor as S
from playwright.sync_api import sync_playwright
f = f"{A}/toma/{sys.argv[1]}.json"; e = json.load(open(f, encoding="utf8")); e["ancho"], e["alto"], e["calidad"] = 160, 90, "baja"; e["capas"] = [c for c in e["capas"] if c["tipo"] not in ("pro", "motas", "fogata", "vapor", "luces_mundo", "lluvia")]; [l.update(nombre="cuch_"+c["id"]) for c in e["capas"] for l in c.get("lleva") or [] if ("cucharon" in str(l.get("gltf")) or "mazo" in str(l.get("gltf"))) and not l.get("nombre") and (c["id"]!="salma")]; tmp = f"{A}/toma/_ajositio_{sys.argv[1]}.json"; json.dump(e, open(tmp, "w", encoding="utf8")); s = S.servidor()
try:
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge", args=["--disable-gpu", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--explicitly-allowed-ports=1-65535"]); pg = b.new_page(viewport=dict(width=160, height=90)); pg.goto(f"http://127.0.0.1:{s.server_address[1]}/nucleo/atlas3d/atlas.html?escena=/{os.path.relpath(tmp, R).replace(os.sep, '/')}"); t0 = time.time()
        while time.time() - t0 < 300 and not pg.evaluate("window.LISTO===true||!!window.ERROR"): pg.wait_for_timeout(500)
        print(pg.evaluate("window.ERROR||null"))
        if sys.argv[3].startswith("piel:"):      # piel:<nombre de la cosa> → guarda en toma/_piel_<escena>.json los vértices de la piel cerca de esa cosa
            json.dump({t: pg.evaluate("([t,a,n])=>medirPiel(t,a,n)", [e["de"] + float(t), sys.argv[2], sys.argv[3][5:]]) for t in sys.argv[4:]}, open(f"{A}/previews/_ajo/piel_{sys.argv[1]}.json", "w")); b.close(); sys.exit()
        for t in map(float, sys.argv[4:]): q = pg.evaluate("([t,a,h])=>medirSitio(t,a,h)", [e["de"] + t, sys.argv[2], sys.argv[3]]); print(f"+{t}", "mano", q["mano"], *q["L"], sep="\n   ")
        b.close()
finally: os.remove(tmp)
