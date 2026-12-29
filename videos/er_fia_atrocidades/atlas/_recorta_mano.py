# -*- coding: utf-8 -*-
"""Recortes que rembg no resuelve: contorno a mano + GrabCut (abrazo) y viñeta con forma (Godwyn, que se funde con el tronco). CPU, segundos."""
import os, cv2, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); C = f"{A}/fotos/_crudo/"
def lee(n): return cv2.imdecode(np.fromfile(C + n, np.uint8), 1)
def guarda(n, im, a):
    ys, xs = np.where(a > 12); s = np.s_[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    cv2.imwrite(f"{A}/fotos/{n}.png", np.dstack([im, a])[s]); print(n, im[s].shape)
# --- el abrazo
im = lee("fia_abrazo.png"); h, w = im.shape[:2]
P = np.array([(345,196),(372,200),(392,228),(408,262),(440,296),(478,318),(478,350),(440,366),(486,396),(500,440),(508,520),(516,600),(528,672),(222,672),(236,610),(222,592),(160,588),(165,552),(222,500),(262,462),(276,428),(240,424),(238,398),(262,350),(284,306),(306,262),(308,228),(324,206)])
m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [P], 255)
g = np.full((h, w), cv2.GC_BGD, np.uint8); g[cv2.dilate(m, np.ones((9, 9))) > 0] = cv2.GC_PR_BGD; g[m > 0] = cv2.GC_PR_FGD; g[cv2.erode(m, np.ones((17, 17))) > 0] = cv2.GC_FGD
cv2.grabCut(cv2.convertScaleAbs(im, alpha=2.2), g, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK)
a = np.where((g == 1) | (g == 3), 255, 0).astype(np.uint8); a = cv2.morphologyEx(cv2.medianBlur(a, 7), cv2.MORPH_OPEN, np.ones((5, 5)))
_, l, st, _ = cv2.connectedComponentsWithStats(a); a = np.where(l == 1 + st[1:, 4].argmax(), 255, 0).astype(np.uint8)
guarda("fia_abrazo", im, cv2.GaussianBlur(a, (0, 0), 1.1))
# --- Godwyn: cuerpo, brazos colgados y cola nítidos; el resto se apaga hacia el tronco
im = lee("godwyn_arte.png"); h, w = im.shape[:2]; k = w / 794
Q = (np.array([(228,118),(250,60),(330,150),(400,150),(470,60),(560,38),(625,110),(600,250),(590,300),(560,345),(545,380),(600,415),(500,440),(330,445),(200,462),(90,462),(6,442),(6,408),(110,418),(215,398),(232,300),(205,235)]) * k).astype(int)
m = np.zeros((h, w), np.float32); cv2.fillPoly(m, [Q], 1.)
d = cv2.GaussianBlur(cv2.dilate(m, np.ones((41, 41))), (0, 0), 34)
guarda("godwyn_principe", np.clip(im * 1.35, 0, 255).astype(np.uint8), (np.clip(d * 1.1, 0, 1) * 255).astype(np.uint8))
# --- limpieza de velos semitransparentes que deja rembg (nieblas, hilos): se endurece el alfa y se queda lo conectado
import glob
for f in glob.glob(f"{A}/fotos/*.png"):
    n = os.path.basename(f)[:-4]
    if n in ("fia_abrazo", "godwyn_principe", "marca", "runa_reparadora", "daga", "mesa_disco", "fia_lecho"): continue
    r = cv2.imdecode(np.fromfile(f, np.uint8), -1); a = np.clip((r[..., 3].astype(np.float32) - 120) * 255 / 100, 0, 255).astype(np.uint8)
    q, l, st, _ = cv2.connectedComponentsWithStats((a > 60).astype(np.uint8)); mx = st[1:, 4].max(); ok = np.isin(l, [i for i in range(1, q) if st[i, 4] > .04 * mx])
    a[~cv2.dilate(ok.astype(np.uint8), np.ones((3, 3))).astype(bool)] = 0; guarda(n, r[..., :3], a)
# --- Lionel (arte oficial, fondo blanco) y el Vestido de la Consorte (ícono del juego, ya trae alfa)
im = lee("lionel_arte.png")[:, :660].copy(); h, w = im.shape[:2]; im[:385, 575:] = 255; im[385:640, 645:] = 255; im[:300, 460:] = 255
z = np.zeros((h + 2, w + 2), np.uint8); q = im.copy()
for p in ((2, 2), (w - 3, h - 3), (2, h - 3), (w - 3, 640), (300, h - 3)): cv2.floodFill(q, z, p, (0, 0, 0), (14,) * 3, (14,) * 3, 4 | cv2.FLOODFILL_MASK_ONLY | (255 << 8) | cv2.FLOODFILL_FIXED_RANGE)
a = 255 - z[1:-1, 1:-1]; a[cv2.dilate((im.min(2) > 225).astype(np.uint8), np.ones((3, 3))) > 0] = 0; c, l, st, _ = cv2.connectedComponentsWithStats(a); a = np.where(l == 1 + st[1:, 4].argmax(), 255, 0).astype(np.uint8); a = cv2.erode(a, np.ones((3, 3)))
guarda("lionel_pie", im, cv2.GaussianBlur(a, (0, 0), .8))
v = cv2.imdecode(np.fromfile(C + "vestido.png", np.uint8), -1); guarda("vestido", v[..., :3], v[..., 3])
