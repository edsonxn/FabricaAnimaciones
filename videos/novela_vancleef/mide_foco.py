# -*- coding: utf-8 -*-
"""Distancia de la cámara a cada cara, sin GPU: python mide_foco.py <escena> [paso .3] [toma.json] (dentro de turno.py: carga el procesador) → previews/foco/<escena>.json (lo lee revelado.py)"""
import json, os, sys, time
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + "/../.."); sys.path.insert(0, R + "/nucleo/atlas3d"); import servidor as S
from playwright.sync_api import sync_playwright
n = sys.argv[1]; paso = float(sys.argv[2]) if len(sys.argv) > 2 else .3; e = json.load(open(sys.argv[3] if len(sys.argv) > 3 else f"{A}/toma/{n}.json", encoding="utf8")); L = next(c for c in e["capas"] if c["tipo"] == "planos")["lista"]
import foco_pre      # 30-dic: si foco_pre.py ya lo midió en el carril de procesador para esta misma toma, no se detiene la tarjeta
TOMA = sys.argv[3] if len(sys.argv) > 3 else f"{A}/toma/{n}.json"; HU = foco_pre.huella(TOMA)
if not n.startswith("_p_") and foco_pre.vale(n, TOMA): print(n, "ok foco ya medido"); sys.exit(0)
e["ancho"], e["alto"], e["calidad"] = 160, 90, "baja"; e["capas"] = [c for c in e["capas"] if c["tipo"] in ("mundo", "actor", "planos", "movil", "ambiente")]; e["modulos"] = [m for m in e["modulos"] if "capas_pro" not in m and "materiales" not in m and "suelo" not in m] + ["/videos/novela_vancleef/mide_foco.js"]
os.makedirs(A + "/previews/foco", exist_ok=True); tmp = f"{A}/toma/_foco_{n}.json"; json.dump(e, open(tmp, "w", encoding="utf8")); s = S.servidor(); O = []; t0 = time.time()
for c in e["capas"]:
    if c["tipo"] == "mundo": c["anexos"] = [x for x in c.get("anexos", []) if not any(k in x for k in ("/fondo_", "/bosque_", "cala_"))]      # los fondos no cambian dónde está la gente y tardan minutos en cargar
T = []
for i, p in enumerate(L):
    a = max(p["de"], e["de"]); b = min(L[i + 1]["de"] if i + 1 < len(L) else e["a"], e["a"])
    if b > a: k = max(2, round((b - a) / paso) + 1); T += [round(a + .01 + (b - a - .02) * j / (k - 1), 4) for j in range(k)]
try:
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge", args=["--disable-gpu", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--explicitly-allowed-ports=1-65535"]); pg = b.new_page(viewport=dict(width=160, height=90)); pg.goto(f"http://127.0.0.1:{s.server_address[1]}/nucleo/atlas3d/atlas.html?escena=/{os.path.relpath(tmp, R).replace(os.sep, '/')}")
        while time.time() - t0 < 300 and not pg.evaluate("window.LISTO===true||!!window.ERROR"): pg.wait_for_timeout(300)
        er = pg.evaluate("window.ERROR||null"); t1 = time.time()
        if not er: O = [[t, pg.evaluate("t=>miraFoco(t)", t)] for t in T]
        b.close()
finally: os.remove(tmp)
json.dump(O, open(f"{A}/previews/foco/{n}.json", "w")); (open(f"{A}/previews/foco/{n}.hecho", "w").write(HU if O and not er else "") if not n.startswith("_p_") else None); print(n, er or "ok", len(O), "muestras", f"carga {t1-t0:.0f} s, mide {time.time()-t1:.0f} s")
