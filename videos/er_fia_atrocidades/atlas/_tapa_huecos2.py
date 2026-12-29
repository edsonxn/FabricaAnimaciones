# -*- coding: utf-8 -*-
"""28-dic: segunda tanda, tapa huecos cerrados de todas las láminas en uso con el color de su captura original. Reescribe fotos/<n>.png (el crudo sigue en _crudo)."""
import cv2, os, numpy as np
from scipy import ndimage as nd
F = os.path.dirname(os.path.abspath(__file__)) + "/fotos/"; vis = []
for n, cr, caja, aire in (("d_pie", "d_arte", (0, 0, .62, 1), 900), ("fia_sentada", "fia_mesa", None, 1e9), ("fia_pie", "fia_arte", None, 1e9), ("campeon1", "campeon1", None, 1500), ("campeon2", "campeon2", None, 1500), ("campeon3", "campeon3", None, 1500), ("campeon_lionel", "campeon_lionel", None, 1500), ("campeon_rogier", "campeon_rogier", None, 1500), ("vestido_claro", None, None, 1e9), ("vestido", None, None, 1e9), ("bendicion", None, None, 1e9)):
    m = cv2.imread(F + n + ".png", -1); a = m[..., 3]; h, w = a.shape; s = None
    if cr:
        c = cv2.imread(F + "_crudo/" + cr + ".png", -1); c = c[..., :3]
        if caja: H, W = c.shape[:2]; c = c[int(caja[1] * H):int(caja[3] * H), int(caja[0] * W):int(caja[2] * W)]
        e = min(1, 1600 / max(c.shape[:2])); c = cv2.resize(c, None, fx=e, fy=e, interpolation=cv2.INTER_AREA) if e < 1 else c
        if c.shape[0] >= h and c.shape[1] >= w:
            r = cv2.matchTemplate(c, m[..., :3], cv2.TM_SQDIFF, mask=cv2.merge([(a > 250).astype(np.uint8)] * 3)); _, _, (x, y), _ = cv2.minMaxLoc(r); q = c[y:y + h, x:x + w]; d = np.abs(q[a > 250].astype(int) - m[a > 250][:, :3]).mean()
            if d < 6: s = q
            print(n, "captura en", x, y, "dif", round(float(d), 2), end=" ")
    ll = nd.binary_fill_holes(a > 128); L, k = nd.label(ll & (a <= 128)); t = nd.sum(np.ones_like(a), L, range(1, k + 1)) if k else []; g = np.isin(L, [i + 1 for i, v in enumerate(t) if v < aire]); g2 = nd.binary_dilation(g, iterations=2) & ll
    o = m.copy(); o[..., :3] = np.where(g2[..., None], s, o[..., :3]) if s is not None else cv2.inpaint(m[..., :3], g2.astype(np.uint8), 4, cv2.INPAINT_TELEA); o[g2, 3] = 255
    print(n, "tapados", int((np.array(t) < aire).sum()) if k else 0, "aire", [int(v) for v in t if v >= aire]); cv2.imwrite(F + n + ".png", o); v = (o[..., :3] * (o[..., 3:] / 255.) + np.array([255, 0, 255]) * (1 - o[..., 3:] / 255.)).astype(np.uint8); vis.append(v)
S = np.zeros((1080, 1920, 3), np.uint8)
for i, v in enumerate(vis): e = min(475 / v.shape[1], 355 / v.shape[0]); v = cv2.resize(v, None, fx=e, fy=e, interpolation=cv2.INTER_AREA); S[i // 4 * 360:i // 4 * 360 + v.shape[0], i % 4 * 480:i % 4 * 480 + v.shape[1]] = v
cv2.imwrite(F + "../_medir/d11.jpg", S)
