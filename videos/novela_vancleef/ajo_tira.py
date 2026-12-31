# -*- coding: utf-8 -*-
"""Ajolote: tiras de movimiento de escenas enteras, chicas y con tarjeta gráfica (dentro de turno.py). NO es render: son hojas para revisar cuerpos.
python -X utf8 ajo_tira.py [--fps 5] cena canon:0-15 …  → previews/_ajo/tiras/<escena>_<nn>.jpg (30 cuadros por hoja, tiempo relativo a la escena)"""
import base64, io, json, os, sys, time
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + "/../.."); sys.path[:0] = [R + "/nucleo/atlas3d", R]; sys.stdout.reconfigure(encoding="utf8", errors="replace")
from PIL import Image, ImageDraw
import render, servidor as S
from playwright.sync_api import sync_playwright
a = sys.argv[1:]; fps = 5.
if "--fps" in a: i = a.index("--fps"); fps = float(a[i + 1]); del a[i:i + 2]
W, H, C, F = 640, 360, 5, 6; w, h = 400, 225; SAL = A + "/previews/_ajo/tiras"; os.makedirs(SAL, exist_ok=True); s = S.servidor(); pu = s.server_address[1]
for q in a:
    n, _, tr = q.partition(":"); e = json.load(open(f"{A}/toma/{n}.json", encoding="utf8")); de, a1 = e["de"], e["a"]; e.update(ancho=W, alto=H, calidad="baja"); e.pop("obturador", 0); lo, hi = map(float, tr.split("-")) if tr else (0., a1 - de); hi = min(hi, a1 - de); tmp = f"{A}/toma/_ajotira_{n}.json"; json.dump(e, open(tmp, "w", encoding="utf8")); t0 = time.time()
    try:
        with sync_playwright() as p:
            b, pg = render.abrir(p, render.url_de(tmp, pu), W, H); T = [lo + i / fps for i in range(int((hi - lo) * fps))]; cor = [c.get("t", 0) - de for x in e["capas"] if x["tipo"] == "planos" for c in x["lista"]]
            for k in range(0, len(T), C * F):
                g = Image.new("RGB", (C * w, F * h)); d = ImageDraw.Draw(g)
                for i, t in enumerate(T[k:k + C * F]):
                    im = Image.open(io.BytesIO(base64.b64decode(pg.evaluate("t => window.cuadro(t)", de + t).split(",")[-1]))).convert("RGB").resize((w, h), Image.LANCZOS); x, y = i % C * w, i // C * h; g.paste(im, (x, y)); d.rectangle((x, y, x + 46, y + 13), fill=(0, 0, 0)); d.text((x + 3, y + 1), f"+{t:.1f}", (255, 230, 150))
                g.save(f"{SAL}/{n}_{int(lo):02d}_{k // (C * F):02d}.jpg", quality=86)
            b.close(); print(n, len(T), "cuadros", round(time.time() - t0), "s", flush=True)
    except (Exception, SystemExit) as x: print(n, "FALLÓ", str(x)[:300], flush=True)
    finally: os.remove(tmp)
s.shutdown()
