# -*- coding: utf-8 -*-
# SOLO dentro de turno.py (Tlacuache, 29-dic): abre navegador y llena el procesador
"""Borrador de hueco_cielo.py SIN GPU (320x180, para ajustar los árboles): python cielo_cpu.py <escena> [paso] [t1,t2…] → previews/cielo/cpu_<escena>.jpg. CRUDO=1 = sin tocar el cielo, para ver un gesto (v_<escena>.jpg). La medida que vale es la de nucleo/atlas3d/hueco_cielo.py."""
import base64, io, json, os, sys, time, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import label, binary_opening
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + "/../.."); sys.path.insert(0, R + "/nucleo/atlas3d"); import servidor as S
from playwright.sync_api import sync_playwright
CR = os.environ.get("CRUDO"); W, H = (1280, 720) if CR else (320, 180); n = sys.argv[1]; paso = float(sys.argv[2]) if len(sys.argv) > 2 else 1.5; e = json.load(open(f"{A}/toma/{n}.json", encoding="utf8")); e["ancho"], e["alto"], e["calidad"] = W, H, "baja"; e["fondo"] = "#ff00ff"; e["capas"] = [c for c in e["capas"] if c["tipo"] not in ("pro", "motas", "fogata", "vapor", "luces_mundo", "lluvia", "" if os.environ.get("SUELO") else "suelo_fino")]; e["modulos"] = [m for m in e["modulos"] if "capas_pro" not in m]
for c in e["capas"]:
    if not CR and c["tipo"] == "ambiente" and "cielo" in c: c["cielo"] = dict(arriba="#ff00ff", horizonte="#ff00ff", abajo="#ff00ff", nubes=0, nubeColor="#ff00ff")
T = [float(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else list(np.arange(.4, e["a"] - e["de"], paso)); tmp = f"{A}/toma/_ajccpu_{n}.json"; json.dump(e, open(tmp, "w", encoding="utf8")); s = S.servidor(); I = []; mal = 0
try:
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge", args=["--disable-gpu", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--explicitly-allowed-ports=1-65535"]); pg = b.new_page(viewport=dict(width=W, height=H)); pg.goto(f"http://127.0.0.1:{s.server_address[1]}/nucleo/atlas3d/atlas.html?png=1&escena=/{os.path.relpath(tmp, R).replace(os.sep, '/')}"); t0 = time.time()
        while time.time() - t0 < 400 and not pg.evaluate("window.LISTO===true||!!window.ERROR"): pg.wait_for_timeout(200)
        er = pg.evaluate("window.ERROR||null"); print(n, er or "ok", round(time.time() - t0), "s")
        for t in T if not er else []:
            im = Image.open(io.BytesIO(base64.b64decode(pg.evaluate("t=>cuadro(t)", e["de"] + float(t)).split(",")[1]))).convert("RGB"); q = np.asarray(im, int); m = (q[..., 0] > 80) & (q[..., 2] > 80) & (q[..., 1] < .66 * np.minimum(q[..., 0], q[..., 2])); k = m.mean() * 100; mal += k > 3; ImageDraw.Draw(im).text((4, 166), f"+{t:.1f}  {k:.1f} %", fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0)); I.append(im); print(f"+{t:.1f} {k:.1f}{' ✗' if k > 3 else ''}", end=" · ")
        b.close()
finally: os.remove(tmp)
N, P_ = (2, "v") if CR else (6, "cpu"); c = Image.new("RGB", (W * N, H * -(-len(I) // N))); [c.paste(i, (W * (k % N), H * (k // N))) for k, i in enumerate(I)]; c.save(f"{A}/previews/cielo/{P_}_{n}.jpg", quality=88); print("\n", mal, "de", len(I), "pasan de 3 %", round(time.time() - t0), "s")
