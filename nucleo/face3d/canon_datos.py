# -*- coding: utf-8 -*-
"""Hornea el plató «Cañón» (nucleo/face3d/canon.js) una sola vez: relieve Copernicus GLO-30 + ruta OSRM Zacatecas–Juchipila + calles OSM.
Salida en nucleo/face3d/canon/: canon.bin (uint16, n×n, fila 0 = norte), canon_color.jpg, canon.json · juchi.bin, juchi_color.jpg, juchi.json
1 unidad del canon = 1 km; 1 unidad del pueblo = 50 m. La carretera va aplanada en el relieve para que la camioneta no se entierre."""
import json, os, sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates, zoom
from scipy.spatial import cKDTree
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
H = os.path.join(R, "videos", "jch_monreal_heli"); sys.path.insert(0, H)
import datos as D  # noqa: E402
S = os.path.join(R, "nucleo", "face3d", "canon"); os.makedirs(S, exist_ok=True)
rng = np.random.default_rng(7)
def ruido(n, celda, s):
    k = int(n / celda) + 3; a = np.random.default_rng(s).random((k, k)); return zoom(a, n / k * 1.0, order=3)[:n, :n] if int(k * (n / k)) >= n else np.resize(a, (n, n))
def curva(a, k): return np.clip((a - k[0]) / (k[1] - k[0]), 0, 1)[..., None]
C = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
def densa(p, paso):
    out = []
    for a, b in zip(p[:-1], p[1:]):
        m = max(1, int(np.hypot(*(b - a)) / paso)); out += [a + (b - a) * i / m for i in range(m)]
    return np.array(out + [p[-1]])
def hornea(nom, z, medio, uni, exag, lineas, radio, N=3072, pueblo=False):
    """z: fila 0 = sur (como datos.py). lineas = polilíneas en metros que se aplanan."""
    n = z.shape[0]; paso = 2 * medio / (n - 1); base = float(z.min())
    if lineas:
        P = np.vstack([densa(np.array(l, float), paso) for l in lineas]); xy = (P + medio) / paso
        zs = map_coordinates(gaussian_filter(z, 2.0), [xy[:, 1], xy[:, 0]], order=1)
        if len(lineas) == 1: zs = np.convolve(np.pad(zs, 12, mode="edge"), np.ones(25) / 25, "valid")
        yy, xx = np.mgrid[0:n, 0:n]; d, i = cKDTree(P).query(np.c_[xx.ravel() * paso - medio, yy.ravel() * paso - medio], distance_upper_bound=radio * 3)
        d = d.reshape(n, n); ok = np.isfinite(d); w = np.where(ok, np.clip(1 - (d - radio) / (2 * radio), 0, 1), 0); w = w * w * (3 - 2 * w)
        z = z.copy(); z[ok] = z[ok] * (1 - w[ok]) + zs[np.minimum(i.reshape(n, n)[ok], len(zs) - 1)] * w[ok]
    zf = z[::-1]; e = 65535 / (zf.max() - base); np.round((zf - base) * e).astype("<u2").tofile(os.path.join(S, nom + ".bin"))
    Z = zoom(zf, N / n, order=1)[:N, :N]; px = 2 * medio / N; gy, gx = np.gradient(gaussian_filter(Z, 1.2), px); pend = np.hypot(gx, gy)
    tpi = gaussian_filter(Z, 60) - gaussian_filter(Z, 3); alto = (Z - base) / (Z.max() - base)
    r1, r2 = ruido(N, 70, 1), ruido(N, 14, 2); grano = gaussian_filter(rng.random((N, N)), .8)
    c = np.ones((N, N, 3)) * C("#a99a58"); c += (C("#8f9a4c") - c) * curva(r1, (.3, .8)); c += (C("#c2a468") - c) * .6 * curva(r2, (.55, .95))
    c += (C("#5f7d3c") - c) * .8 * curva(tpi, (5, 70)); c += (C("#4c6a38") - c) * .85 * curva(alto + .12 * (r1 - .5), (.52, .74)); c += (C("#93704c") - c) * .75 * curva(pend, (.22, .55))
    # parcelas en lo plano del valle: tabla de riego verde / rastrojo dorado
    if not pueblo:
        t = 26; yy, xx = np.mgrid[0:N, 0:N]; u = xx * .94 + yy * .34; v = yy * .94 - xx * .34; a = np.floor(u / t).astype(int); b = np.floor(v / (t * .6) + (a % 2) * .5).astype(int)
        q = np.abs(np.sin(a * 127.1 + b * 311.7) * 43758.5) % 1; pal = np.array([C(x) for x in ("#7da43f", "#d0b765", "#94b352", "#bfa055", "#5f8d3a", "#d9c67c")]); f = pal[(q * 6).astype(int)]
        bo = np.minimum(np.abs(u / t % 1 - .5), np.abs((v / (t * .6) + (a % 2) * .5) % 1 - .5)); f = f * np.where(bo > .455, .78, 1)[..., None]
        m = curva(-pend, (-.05, -.018)) * curva(-alto, (-.62, -.42)) * curva(gaussian_filter(q, 9), (.44, .54)); c += (f - c) * .85 * m
    # luz de sol bajo + hueco sombreado, suave (la sombra fuerte la pone three)
    l = (-gx * -.55 + gy * .35) * exag * .30; ao = np.clip(-tpi / 260, -.10, .12)
    c = c * (1 + np.clip(l, -.22, .22) + ao + (grano - .5) * .30)[..., None]
    Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).save(os.path.join(S, nom + "_color.jpg"), quality=88)
    return dict(n=n, medio=medio / uni, uni=uni, alto=(float(zf.max()) - base) / uni * exag, base=base, exag=exag)
if __name__ == "__main__":
    J = json.load(open(os.path.join(H, "datos", "ruta.json"), encoding="utf-8")); medio, n = 84000.0, 841
    z = D.relieve(J["lat0"], J["lon0"], medio, n, .7); g = json.load(open(os.path.join(H, "fuente", "ruta.json")))["routes"][0]
    loc, _, _ = D.conv(J["lat0"], J["lon0"]); pts = D.simplificar([loc(c[1], c[0]) for c in g["geometry"]["coordinates"]], 250.)
    d = hornea("canon", z, medio, 1000., 5., [pts], 900.); d.update(km=J["km"], ruta=[[round(x / 1000, 3), round(-y / 1000, 3)] for x, y in pts], pueblos={k: [round(v[0] / 1000, 2), round(-v[1] / 1000, 2)] for k, v in J["pueblos"].items()}); json.dump(d, open(os.path.join(S, "canon.json"), "w"))
    K = json.load(open(os.path.join(H, "datos", "juchi.json"), encoding="utf-8")); z = D.relieve(K["lat0"], K["lon0"], 2500., 501, 1.2); L = lambda q: [[[round(x / 50, 2), round(-y / 50, 2)] for x, y in p] for p in q]
    e = hornea("juchi", z, 2500., 50., 1.6, None, 0, 2048, True); e.update({k: L(K[k]) for k in ("calles", "primarias", "rio")}, campo=L([K["campo"]])[0]); json.dump(e, open(os.path.join(S, "juchi.json"), "w"))
    print(d["alto"], e["alto"], len(pts))
