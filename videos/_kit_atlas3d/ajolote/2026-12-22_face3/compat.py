"""Reel viejo con el kit de HEAD y con el nuevo: mismo cuadro, diferencia de pixeles (debe ser 0)."""
import base64, io, sys, numpy as np
sys.path.insert(0, "C:/FabricaAnimaciones/nucleo/tactica3d"); import render3d
from PIL import Image; from playwright.sync_api import sync_playwright
srv = render3d.servidor(); P = srv.server_address[1]; R = {}
with sync_playwright() as p:
    for v, ts in (("jch_dos_helicopteros", (4, 22, 47)), ("jch_feria_2027", (6, 30))):
        for k, e in (("viejo", "videos/_kit_atlas3d/ajolote/2026-12-22_face3/viejo"), ("nuevo", "nucleo/face3d")):
            b, pg = render3d.abrir(p, f"http://127.0.0.1:{P}/{e}/escena.html?v={v}&m=reel", 1080, 1920)
            for t in ts: R[v, t, k] = np.asarray(Image.open(io.BytesIO(base64.b64decode(pg.evaluate("t=>window.cuadro(t)", t)[0].split(",")[1]))).convert("RGB")).astype(int)
            b.close()
        for t in ts: d = np.abs(R[v, t, "viejo"] - R[v, t, "nuevo"]); print("compat", v, t, "max", d.max(), "media", round(d.mean(), 4), flush=True)
