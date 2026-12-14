# -*- coding: utf-8 -*-
"""Diorama con el RELIEVE REAL del juego (13-dic-2026, Kit Atlas §8.17): de las celdas LAND que sacó esm.py hace el contrato
de archivos de `diorama` (`<base>_alt.png`, `<base>_pin.png`, `<base>_pol.json`) para que la zona brote del mapa de papel con
sus cerros de verdad, y escribe en `<base>.json` lo que necesita la ciudad 3D para quedar APOYADA en ese terreno.

Escala: uniforme y SIN giro, la misma de la ciudad (`escala` = k unidades del motor por unidad del juego): el terreno y los
edificios coinciden al centímetro aunque el mapa de papel sea artístico. Altura exagerada ×`exag` (= `estiraY` de la ciudad).

  python -I -X utf8 nucleo/atlas3d/bethesda/terreno.py <config.json>
config = {"land": [json de esm.py, …] (el ÚLTIMO manda), "centro": [x, y] juego, "uv": [u, v] del centro en el mapa,
          "k": unidades del motor por unidad del juego, "D": fondo del mapa (100·alto/ancho), "radio": juego,
          "caja_m": medio lado de la caja en juego, "exag": 2.5, "zocalo": .35, "salida": base, "px": 768,
          "paleta": {"pasto": "#hex", "tierra": "#hex", "roca": "#hex", "nieve": "#hex", "nieve_z": juego | null},
          "semilla": 7, "ruido": .18}
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageFilter


def _hex(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32)


def rejilla(lands):
    """celdas → (alturas, colores) en una rejilla de 32 u/celda (vértice compartido), con su origen."""
    celdas = {}
    for f in lands:
        celdas.update(json.load(open(f, encoding="utf-8"))["land"])
    xs = [int(k.split(",")[0]) for k in celdas]
    ys = [int(k.split(",")[1]) for k in celdas]
    x0, y0, nx, ny = min(xs), min(ys), max(xs) - min(xs) + 1, max(ys) - min(ys) + 1
    H = np.full((ny * 32 + 1, nx * 32 + 1), np.nan, np.float32)
    C = np.full((ny * 32 + 1, nx * 32 + 1, 3), 255, np.float32)
    for k, c in celdas.items():
        cx, cy = (int(v) for v in k.split(","))
        i, j = (cy - y0) * 32, (cx - x0) * 32
        H[i:i + 33, j:j + 33] = np.array(c["alt"], np.float32)
        if c.get("col"):
            C[i:i + 33, j:j + 33] = np.array(c["col"], np.float32).reshape(33, 33, 3)
    return H, C, x0 * 4096, y0 * 4096          # fila i = y creciente (sur → norte), columna j = x


def muestrea(A, gx, gy, ox, oy):
    fx, fy = (gx - ox) / 128.0, (gy - oy) / 128.0
    fx = np.clip(fx, 0, A.shape[1] - 1.001)
    fy = np.clip(fy, 0, A.shape[0] - 1.001)
    j0, i0 = np.floor(fx).astype(int), np.floor(fy).astype(int)
    tx, ty = fx - j0, fy - i0
    if A.ndim == 3:
        tx, ty = tx[..., None], ty[..., None]
    return ((A[i0, j0] * (1 - tx) + A[i0, j0 + 1] * tx) * (1 - ty) + (A[i0 + 1, j0] * (1 - tx) + A[i0 + 1, j0 + 1] * tx) * ty)


def poligono(radio, semilla, ruido, n=56):
    r = np.random.default_rng(semilla)
    fases, amps = r.uniform(0, 6.28, 4), [ruido, ruido * .6, ruido * .35, ruido * .2]
    out = []
    for i in range(n):
        a = i / n * 2 * math.pi
        k = 1 + sum(am * math.sin((m + 2) * a + f) for m, (am, f) in enumerate(zip(amps, fases)))
        out.append((radio * k * math.cos(a), radio * k * math.sin(a)))
    return out                                   # en juego, relativo al centro (x este, y norte)


def main(cfg_ruta):
    c = json.load(open(cfg_ruta, encoding="utf-8"))
    H, C, ox, oy = rejilla(c["land"])
    cx, cy = c["centro"]
    k, D, uc, vc = c["k"], c["D"], c["uv"][0], c["uv"][1]
    m = c["caja_m"]
    du, dv = m * k / 100.0, m * k / D          # medio lado de la caja en u y en v
    caja = [uc - du, vc - dv, uc + du, vc + dv]
    px = c.get("px", 768)
    s = np.linspace(0, 1, px)
    S, Q = np.meshgrid(s, s)                    # Q = fila (v hacia el SUR)
    gx = cx + (S - .5) * 2 * m
    gy = cy - (Q - .5) * 2 * m
    h = muestrea(np.nan_to_num(H, nan=float(np.nanmin(H))), gx, gy, ox, oy)
    col = muestrea(C, gx, gy, ox, oy) / 255.0
    pol_g = poligono(c["radio"], c.get("semilla", 7), c.get("ruido", .18))
    pol_uv = [[round(uc + px_ * k / 100.0, 5), round(vc - py_ * k / D, 5)] for px_, py_ in pol_g]
    # máscara en la rejilla de la caja para medir hmin/hmax DENTRO de la zona
    from PIL import ImageDraw
    mimg = Image.new("L", (px, px), 0)
    ImageDraw.Draw(mimg).polygon([((u - caja[0]) / (caja[2] - caja[0]) * (px - 1), (v - caja[1]) / (caja[3] - caja[1]) * (px - 1))
                                  for u, v in pol_uv], fill=255)
    dentro = np.asarray(mimg) > 0
    hmin, hmax = float(h[dentro].min()), float(h[dentro].max())
    alt = np.clip((h - hmin) / (hmax - hmin), 0, 1)
    # pintura: paleta del juego mezclada por pendiente y altura, por el color de vértice del juego (VCLR)
    P = c["paleta"]
    gy_, gx_ = np.gradient(h, 2 * m / px)
    pend = np.clip(np.hypot(gx_, gy_) * c.get("exag", 2.5), 0, 3)
    rng = np.random.default_rng(3)
    mancha = np.asarray(Image.fromarray((rng.random((px // 8, px // 8)) * 255).astype(np.uint8)).resize((px, px), Image.BICUBIC)) / 255.0
    pin = _hex(P["pasto"])[None, None] * (1 - mancha[..., None] * .35) + _hex(P["tierra"])[None, None] * (mancha[..., None] * .35)
    kR = np.clip((pend - .9) / .6, 0, 1)[..., None]
    pin = pin * (1 - kR) + _hex(P["roca"])[None, None] * kR
    if P.get("nieve_z") is not None:
        kN = np.clip((h - P["nieve_z"]) / 600.0, 0, 1)[..., None] * (1 - kR * .6)
        pin = pin * (1 - kN) + _hex(P["nieve"])[None, None] * kN
    pin = np.clip(pin * (.8 + .2 * col), 0, 255).astype(np.uint8)
    base = c["salida"]
    os.makedirs(os.path.dirname(base), exist_ok=True)
    Image.fromarray((alt * 255).astype(np.uint8)).save(base + "_alt.png")
    Image.fromarray(pin).filter(ImageFilter.GaussianBlur(.6)).save(base + "_pin.png")
    Image.fromarray(np.zeros((px, px), np.uint8)).save(base + "_agua.png")
    json.dump(pol_uv, open(base + "_pol.json", "w"))
    ex = c.get("exag", 2.5)
    hc = float(muestrea(np.nan_to_num(H, nan=hmin), np.array([cx]), np.array([cy]), ox, oy)[0])
    info = dict(caja=[round(v, 5) for v in caja], hmin=hmin, hmax=hmax, alto=round((hmax - hmin) * k * ex, 4),
                zocalo=c.get("zocalo", .35), escala=k, estiraY=ex, nivel_centro=hc, uv=[uc, vc], centro=c["centro"],
                nota="diorama: exagera 1, alto/zocalo de aquí · ciudad: u,v = uv, escala, estiraY, nivel = nivel_centro")
    json.dump(info, open(base + ".json", "w"), indent=1)
    # vista rápida para revisar a mano
    ver = np.concatenate([np.stack([alt * 255] * 3, -1).astype(np.uint8), pin], 1)
    Image.fromarray(ver).resize((1024, 512)).save(base + "_ver.jpg", quality=85)
    print(json.dumps(info, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
