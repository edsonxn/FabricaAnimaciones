# -*- coding: utf-8 -*-
"""Relieve de SELLIA (T1, gancho): meseta con acantilado al este (la mancha negra del mapa) y lomas junto al Escondrijo. Contorno a mano sobre el
recorte .55,.67–.66,.76 de ti_mundo_8k. Deja sellia_rec/_alt/_pin/_agua/_pol (mismo contrato que preparar_er.py)."""
import json, os, cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); N = lambda s: os.path.join(D, "sellia_" + s)
M = cv2.imread(os.path.join(D, "..", "..", "..", "_kit_atlas3d", "mapas", "er", "ti_mundo_8k.jpg")); H, W = M.shape[:2]
C = (.565, .678, .635, .758)
px0 = [(330, 560), (322, 700), (335, 830), (350, 960), (440, 1005), (545, 985), (590, 900), (640, 860), (760, 850), (860, 880), (960, 870), (1010, 780), (985, 690), (930, 600), (975, 520), (985, 420), (950, 330),
       (955, 245), (870, 185), (740, 170), (600, 185), (500, 225), (420, 250), (370, 330), (345, 440)]
uv = np.array([(.55 + x / 1442 * .11, .67 + y / 1115 * .09) for x, y in px0])
# suaviza el contorno (Chaikin) y le mete dientes de roca deterministas
for _ in range(3):
    n = np.roll(uv, -1, 0); uv = np.stack([uv * .75 + n * .25, uv * .25 + n * .75], 1).reshape(-1, 2)
r = np.random.default_rng(5); q = np.roll(uv, -1, 0) - np.roll(uv, 1, 0); q /= np.linalg.norm(q, axis=1, keepdims=True) + 1e-9
uv = uv + np.stack([q[:, 1], -q[:, 0]], 1) * (r.random(len(uv))[:, None] - .5) * .0011
json.dump([[round(float(a), 5), round(float(b), 5)] for a, b in uv], open(N("pol.json"), "w"))
rec = M[int(C[1] * H):int(C[3] * H), int(C[0] * W):int(C[2] * W)]; w = 2048; h = int(w * rec.shape[0] / rec.shape[1])
rec = cv2.resize(rec, (w, h), interpolation=cv2.INTER_LANCZOS4); b = cv2.GaussianBlur(rec, (0, 0), 3); rec = cv2.addWeighted(rec, 1.5, b, -.5, 0)
cv2.imwrite(N("rec.jpg"), rec, [1, 95]); P = lambda u, v: ((u - C[0]) / (C[2] - C[0]) * w, (v - C[1]) / (C[3] - C[1]) * h)
m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.array([P(*p) for p in uv], np.int32)], 1); d = cv2.distanceTransform(m, cv2.DIST_L2, 5)
yy, xx = np.mgrid[:h, :w].astype(np.float32); dom = lambda u, v, rr, k: k * np.exp(-((xx - P(u, v)[0]) ** 2 + (yy - P(u, v)[1]) ** 2) / (2 * (rr * w) ** 2))
L = cv2.cvtColor(rec, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32); luz = np.clip((cv2.GaussianBlur(L, (0, 0), 16) - cv2.GaussianBlur(L, (0, 0), 70)) / 40, -1, 1)
f = np.clip(d / 60, 0, 1) ** .6 * (.52 + .13 * luz + dom(.6205, .7005, .06, .42) + dom(.6165, .7205, .05, .30) + dom(.602, .690, .07, .20) - dom(.6064, .7095, .055, .16) - dom(.586, .722, .09, .12))
f = cv2.GaussianBlur(f.astype(np.float32), (0, 0), 10); f = np.clip(f / f.max(), 0, 1) * (cv2.GaussianBlur(m.astype(np.float32), (0, 0), 3) > .5)
cv2.imwrite(N("alt.png"), (f * 65535).astype(np.uint16)); cv2.imwrite(N("agua.png"), np.zeros((h // 2, w // 2), np.uint8))
hsv = cv2.cvtColor(rec, cv2.COLOR_BGR2HSV).astype(np.float32); hsv[..., 1] *= 1.12; hsv[..., 2] *= 1.05; cv2.imwrite(N("pin.png"), cv2.cvtColor(np.clip(hsv, 0, 255).astype(np.uint8), cv2.COLOR_HSV2BGR))
gy, gx = np.gradient(cv2.resize(f, (640, int(640 * h / w))) * 110); s = np.clip(.6 - gx * .35 - gy * .35, 0, 1)
o = cv2.resize(rec, (640, s.shape[0])); cv2.polylines(o, [np.array([[P(*p)[0] / w * 640, P(*p)[1] / w * 640] for p in uv], np.int32)], True, (0, 255, 255), 2); cv2.imwrite(os.path.join(D, "..", "_pruebas", "dio_sellia.jpg"), np.hstack([o, cv2.cvtColor((s * 255).astype(np.uint8), 8)]))
