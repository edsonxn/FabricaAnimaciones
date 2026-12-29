# -*- coding: utf-8 -*-
"""§R87 fondo lleno: diorama/<n>_lejos.* = las casillas VECINAS del .esm alrededor de cada ESCENARIO (el terreno real hasta donde alcanza la vista).
Mismo centro y escala que <n>; por debajo del nivel más bajo del sitio queda raso (si no, el valle se hundiría bajo el mapa) y dentro del polígono del sitio se agacha para no asomar.
    python -X utf8 _lejos.py [n …]"""
import json, os, sys
import numpy as np, cv2
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQ, "../../../nucleo/atlas3d/bethesda"))
import terreno as T
C = os.path.join(AQ, "../../_kit_atlas3d/bethesda_crudo/fo/"); DI = os.path.join(AQ, "diorama/")
Q = dict(novac_noche=("dirtwastes01", 14000), griffin_sitio=("scrubwastes01", 14000), torre_noche=("dirtwastes01", 19000), gomorra_puerta=("asphaltwasteland01", 9000), legado_campo=("dirtwastes01", 14000), strip_noche=("scrubwastes01", 60000), outpost_sitio=("scrubwastes01", 14000))
sel = sys.argv[1:] or list(Q); px = 1024; LA = {}


class Celdas:      # 28-dic: solo se leen las casillas pedidas (el .json entero son 378 MB de texto y ~5 GB ya abierto)
    def __init__(o, f): o.t = open(f, encoding="utf-8").read(); o.i = o.t.index('"land"'); o.d = json.JSONDecoder()
    def get(o, k):
        i = o.t.find(f'"{k}":', o.i)
        if i < 0: return None
        i += len(k) + 3
        while o.t[i] == " ": i += 1
        return o.d.raw_decode(o.t, i)[0]


def land(mundo):
    if mundo not in LA: LA[mundo] = Celdas(C + ("mal_strip_wl.json" if mundo == "s" else "_wl_strip.json"))
    return LA[mundo]


for n in sel:
    tx, m = Q[n]; c = json.load(open(DI + n + "_cfg.json")); d = json.load(open(DI + n + ".json")); (cx, cy), k, (uc, vc) = c["centro"], c["k"], c["uv"]
    L = land("s" if n in ("gomorra_puerta", "strip_noche") else "w"); a0, a1, b0, b1 = [int(np.floor(v / 4096)) for v in (cx - m - 300, cx + m + 300, cy - m - 300, cy + m + 300)]
    H = np.full(((b1 - b0 + 1) * 32 + 1, (a1 - a0 + 1) * 32 + 1), np.nan, np.float32); K = np.full(H.shape + (3,), 255, np.float32)
    for a in range(a0, a1 + 1):
        for b in range(b0, b1 + 1):
            q = L.get(f"{a},{b}")
            if q:
                i, j = (b - b0) * 32, (a - a0) * 32; H[i:i + 33, j:j + 33] = np.array(q["alt"], np.float32)
                if q.get("col"): K[i:i + 33, j:j + 33] = np.array(q["col"], np.float32).reshape(33, 33, 3)
    falta = float(np.isnan(H).mean()); H = np.nan_to_num(H, nan=d["hmin"]); s = np.linspace(0, 1, px); S, R = np.meshgrid(s, s); gx, gy = cx + (S - .5) * 2 * m, cy - (R - .5) * 2 * m
    h = T.muestrea(H, gx, gy, a0 * 4096, b0 * 4096); col = T.muestrea(K, gx, gy, a0 * 4096, b0 * 4096) / 255
    h = np.maximum(h, d["hmin"] + 8); dg = 2 * m / px
    P = np.array(T.poligono(c["radio"], c.get("semilla", 7), c.get("ruido", .18))); pp = lambda f: np.stack([(P[:, 0] * f / (2 * m) + .5) * (px - 1), (.5 - P[:, 1] * f / (2 * m)) * (px - 1)], 1).round().astype(np.int32)
    D_ = np.zeros((px, px), np.uint8); cv2.fillPoly(D_, [pp(.93)], 255); ag = cv2.GaussianBlur((D_ > 0).astype(np.float32), (0, 0), 1.2); y = c["zocalo"] + k * (h - d["hmin"]) - .012
    y = np.where(ag > .02, np.minimum(y, y * (1 - ag) + .05 * ag), y); z0 = .04; alto = float(y.max() - z0); v = np.clip((y - z0) / alto, 0, 1)
    e = np.round(v * 65535).astype(np.uint32); o = np.zeros((px, px, 3), np.uint8); o[..., 2] = e >> 8; o[..., 1] = e & 255; B = DI + n + "_lejos"      # cv2 = BGR → R alto, G bajo
    cv2.imwrite(B + "_alt16.png", o); cv2.imwrite(B + "_alt.png", (v * 255).astype(np.uint8)); cv2.imwrite(B + "_agua.png", np.zeros((px, px), np.uint8))
    # pintura: el suelo del juego en mosaico, roca donde hay pendiente
    gyy, gxx = np.gradient(cv2.GaussianBlur(h.astype(np.float32), (0, 0), 1.2), dg); kr = np.clip((np.hypot(gxx, gyy) - .45) / .5, 0, 1); PX = 4096; r = lambda a_: cv2.resize(a_.astype(np.float32), (PX, PX), interpolation=cv2.INTER_CUBIC)
    base = cv2.imread(DI + n + "_pin2.jpg").astype(np.float32).mean((0, 1)); t = cv2.imread(os.path.join(AQ, "texturas", tx + ".png"))[..., :3].astype(np.float32); t /= t.mean((0, 1)); yy, xx = np.mgrid[0:PX, 0:PX].astype(np.float32)
    def mos(lado, g):
        q = 2 * m / PX / lado * t.shape[0]; g = np.radians(g); return cv2.remap(t, ((xx * np.cos(g) - yy * np.sin(g)) * q % t.shape[1]).astype(np.float32), ((xx * np.sin(g) + yy * np.cos(g)) * q % t.shape[0]).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
    g_ = mos(620, 0) * .55 + mos(1700, 31) * .45; big = cv2.GaussianBlur(mos(5200, 57), (0, 0), 18); lum = r(col.mean(2)); lum /= lum.mean(); kr = np.clip(r(kr), 0, 1)[..., None]
    o = base * (.25 + .75 * g_) * (.6 + .4 * big / big.mean()) * np.clip(lum, .6, 1.25)[..., None]; roca = np.float32([74, 90, 108]) * base.mean() / 90 * (.35 + .65 * g_); o = o * (1 - kr) + roca * kr
    cv2.imwrite(B + "_pin2.jpg", np.clip(o, 0, 255).astype(np.uint8), [1, 88]); du = m * k / 100
    json.dump([[round(uc + math_[0], 5), round(vc + math_[1], 5)] for math_ in [(np.cos(a) * du * .985, np.sin(a) * du * .985) for a in np.linspace(0, 2 * np.pi, 72, endpoint=False)]], open(B + "_pol.json", "w"))
    json.dump(dict(caja=[round(q, 5) for q in (uc - du, vc - du, uc + du, vc + du)], hmin=d["hmin"], alto=round(alto, 4), zocalo=z0, escala=k, estiraY=1., uv=[uc, vc], centro=c["centro"]), open(B + ".json", "w"))
    print(n, "faltan celdas", round(falta, 3), "cerro más alto", round(float(y.max()), 1), "u; radio", round(m * k, 1), flush=True)
