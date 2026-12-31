# -*- coding: utf-8 -*-
"""Escena posada con el procesador (30-dic): python posa.py <carpeta de salida> <toma.json|escena>:t1,t2 [@x,z,radio] …  (en carril_cpu.py) → <carpeta>/<toma>_<t>.npz con los triángulos ya posados (yd de la escena) y su color.
Para probar cámaras y brazos sin tarjeta: `posa.ve(npz, [(ojo, mira, fov), …], jpg)` los dibuja con numba (sin luces ni revelado: es para leer la pose, no para aprobar)."""
import base64, json, math, os, sys
import numpy as np, numba as nb
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + "/../..")
@nb.njit(cache=True, fastmath=True)
def _pinta(V, K, F, W, H, Z, I):
    for n in range(len(V)):
        a, b, c = V[n, 0], V[n, 1], V[n, 2]
        if a[2] < .06 or b[2] < .06 or c[2] < .06: continue
        x0, y0 = W / 2 + F * a[0] / a[2], H / 2 - F * a[1] / a[2]; x1, y1 = W / 2 + F * b[0] / b[2], H / 2 - F * b[1] / b[2]; x2, y2 = W / 2 + F * c[0] / c[2], H / 2 - F * c[1] / c[2]
        D = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(D) < 1e-9: continue
        for y in range(max(0, int(min(y0, y1, y2))), min(H, int(max(y0, y1, y2)) + 2)):
            for x in range(max(0, int(min(x0, x1, x2))), min(W, int(max(x0, x1, x2)) + 2)):
                u = ((x + .5 - x0) * (y2 - y0) - (x2 - x0) * (y + .5 - y0)) / D; v = ((x1 - x0) * (y + .5 - y0) - (x + .5 - x0) * (y1 - y0)) / D
                if u < 0 or v < 0 or u + v > 1: continue
                z = 1 / ((1 - u - v) / a[2] + u / b[2] + v / c[2])
                if z < Z[y, x]: Z[y, x] = z; I[y, x] = K[n]
def dibuja(P, K, ojo, mira, fov, W=960, H=540):
    C = np.array(ojo, float); d = np.array(mira, float) - C; d /= np.linalg.norm(d); r = np.cross(d, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, d); M = np.stack([r, u, d], 1)
    N = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9; s = np.array([.35, .8, -.45]) / 1.0; L = .55 + .45 * np.abs(N @ (s / np.linalg.norm(s))) + .25 * np.abs(N @ d)
    Z = np.full((H, W), 1e9); I = np.zeros((H, W, 3), np.float32) + 25; _pinta((P - C) @ M, (np.clip(K * L[:, None] * 1.15, 0, 255)).astype(np.float32), H / 2 / math.tan(math.radians(fov) / 2), W, H, Z, I); return I.astype(np.uint8)
def ve(npz, cams, jpg=None, cols=2, W=960, H=540, quita=None):
    import cv2; L = []
    for n, f in enumerate(npz if isinstance(npz, list) else [npz]):
        q = np.load(f); P, K = q["P"].astype(float), q["K"].astype(float)
        for k, c in enumerate(cams or [(q["cam"], q["cam"] + q["dir"], float(q["fov"]))]): im = dibuja(P, K, *c, W=W, H=H)[..., ::-1].copy(); cv2.putText(im, f"{os.path.basename(f)[:-4]} c{k}", (8, 24), 0, .7, (0, 255, 255), 2); L.append(im)
    while len(L) % cols: L.append(np.zeros_like(L[0]))
    o = np.vstack([np.hstack(L[i:i + cols]) for i in range(0, len(L), cols)]); jpg and cv2.imwrite(jpg, o); return o
if __name__ == "__main__":
    import tope; sys.path.insert(0, R + "/nucleo/atlas3d"); import servidor as SV; from playwright.sync_api import sync_playwright
    s = SV.servidor(); sal = sys.argv[1]; os.makedirs(sal, exist_ok=True); cen = (0, 0, 60)
    with sync_playwright() as p:
        for x in sys.argv[2:]:
            if x[0] == "@": cen = tuple(map(float, x[1:].split(","))); continue
            f, ts = x.rsplit(":", 1); f = f if f.endswith(".json") else f"{A}/toma/{f}.json"; n = os.path.basename(f)[:-5]; e = json.load(open(f, encoding="utf8")); de = e["de"]
            e["modulos"] = [*(e.get("modulos") or []), "/nucleo/atlas3d/mide_cuerpo.js", "/videos/novela_vancleef/posa_v.js"]; e["ancho"], e["alto"], e["calidad"] = 160, 90, "baja"; e["capas"] = [c for c in e["capas"] if c["tipo"] not in ("pro", "motas", "fogata", "vapor", "luces_mundo", "lluvia", "lampara")]
            tmp = f"{A}/toma/_posa_{os.getpid()}_{n}.json"; json.dump(e, open(tmp, "w", encoding="utf8")); b = None
            try:
                b, pg = tope.abre(p, f"http://127.0.0.1:{s.server_address[1]}/nucleo/atlas3d/atlas.html?escena=/{os.path.relpath(tmp, R).replace(os.sep, '/')}")
                for t in map(float, ts.split(",")):
                    o = pg.evaluate("([t,c,r])=>{medirCuerpos(t);return posaV(t,c,r)}", [round(de + t, 5), [cen[0], 0, cen[1]], cen[2]]); P = np.frombuffer(base64.b64decode(o["P"]), np.float32).reshape(-1, 3, 3) - np.array([0, o["y0"], 0], np.float32); K = np.frombuffer(base64.b64decode(o["K"]), np.uint8).reshape(-1, 3)
                    np.savez_compressed(f"{sal}/{n}_{t:g}.npz", P=P.astype(np.float32), K=K, cam=np.array(o["cam"]) - [0, o["y0"], 0], dir=np.array(o["dir"]), fov=o["fov"]); print(n, t, len(P), "triángulos", [round(v, 2) for v in o["cam"]], round(o["y0"], 2), {k: [round(w, 2) for w in v] for k, v in o["A"].items()}, flush=True)
            except Exception as x_: print(n, "ERROR", str(x_)[:400], flush=True)
            finally: b and b.close(); os.remove(tmp)
