# -*- coding: utf-8 -*-
"""28-dic: tapa los agujeros que dejó el recorte (pecho de Rogier, brillos de Lionel) y recorta a D MUERTO de la captura del juego (fotos/_crudo/d_muerte.png)."""
import cv2, os, numpy as np
from scipy import ndimage as nd
A = os.path.dirname(os.path.abspath(__file__)); F = A + "/fotos/"
def lee(p): return cv2.imread(p, cv2.IMREAD_UNCHANGED)
# Rogier: el color real sale de la captura
m = lee(F + "rogier_pie.png"); c = lee(F + "_crudo/rogier_velo.png")[..., :3]; h, w = m.shape[:2]; a = m[..., 3]
r = cv2.matchTemplate(c, m[..., :3], cv2.TM_SQDIFF, mask=cv2.merge([(a > 250).astype(np.uint8)] * 3)); _, _, (x, y), _ = cv2.minMaxLoc(r); s = c[y:y + h, x:x + w]; print("rogier en", x, y, "dif", np.abs(s[a > 250].astype(int) - m[a > 250][:, :3]).mean())
ll = nd.binary_fill_holes(a > 110); L, n = nd.label(ll & (a < 200)); t = nd.sum(np.ones_like(a), L, range(1, n + 1)); print("huecos", sorted(map(int, t))[-6:])
k = np.zeros_like(a, bool)
for i, q in enumerate(t, 1):
    if q > 20: k |= L == i
k = nd.binary_dilation(k, iterations=3) & ll; o = m.copy(); o[k, :3] = s[k]; o[k, 3] = 255; cv2.imwrite(F + "rogier_pie2.png", o)
# Lionel: láminas sobre blanco; los huecos chicos son brillos, no aire
m = lee(F + "lionel_pie.png"); a = m[..., 3]; ll = nd.binary_fill_holes(a > 110); L, n = nd.label(ll & (a < 235)); o = m.copy(); k = np.zeros_like(a, bool)
for i in range(1, n + 1):
    q = L == i; bl = (m[q][:, :3].min(1) > 235).mean()
    if q.sum() < 260 or bl < .5: k |= q
o[k, 3] = 255; bl = k & (m[..., :3].min(2) > 200); o[..., :3] = cv2.inpaint(o[..., :3], nd.binary_dilation(bl, iterations=1).astype(np.uint8), 3, cv2.INPAINT_TELEA); cv2.imwrite(F + "lionel_pie2.png", o); print("lionel", int(k.sum()))
# D en el suelo
c = lee(F + "_crudo/d_muerte.png")[..., :3]
P = np.array([(480,460),(490,455),(500,460),(520,461),(540,468),(560,475),(585,482),(600,482),(605,476),(600,452),(612,447),(625,448),(640,430),(655,432),(668,440),(690,434),(715,424),(735,415),(755,400),(770,401),(785,395),(800,392),(815,392),(828,400),(840,402),(860,408),(880,420),(884,398),(896,408),(910,422),(920,428),(930,445),(938,470),(940,490),(942,510),(948,535),(956,540),(958,570),(960,597),(950,600),(935,612),(925,620),(918,640),(905,650),(890,647),(875,641),(865,641),(850,637),(846,630),(855,614),(868,603),(885,600),(895,592),(897,575),(890,580),(880,590),(865,598),(840,598),(815,600),(795,605),(778,607),(785,595),(792,580),(785,580),(770,590),(755,592),(745,580),(735,577),(715,562),(690,555),(675,548),(668,558),(650,570),(630,582),(610,595),(590,605),(575,606),(562,600),(548,575),(530,560),(510,540),(492,510),(486,480)], np.int32)
p = np.zeros(c.shape[:2], np.uint8); cv2.fillPoly(p, [P], 1); g = np.full_like(p, cv2.GC_BGD); g[cv2.dilate(p, np.ones((7, 7))) > 0] = cv2.GC_PR_BGD; g[p > 0] = cv2.GC_PR_FGD; g[cv2.erode(p, np.ones((9, 9))) > 0] = cv2.GC_FGD
br = np.zeros_like(p); br[388:462, 652:724] = 1; br &= (c.min(2) > 105).astype(np.uint8); c = cv2.inpaint(c, cv2.dilate(br, np.ones((7, 7))), 9, cv2.INPAINT_TELEA)     # fuera el pilar de luz del botín
cv2.grabCut(c, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK); f = ((g == 1) | (g == 3)).astype(np.uint8); f = np.where((p > 0) | (f > 0), 1, 0).astype(np.uint8) & cv2.dilate(p, np.ones((3, 3))); L, n = nd.label(f); f = (L == 1 + np.argmax(nd.sum(f, L, range(1, n + 1)))).astype(np.uint8)
al = np.clip((cv2.GaussianBlur(f.astype(np.float32), (0, 0), 1.0) - .35) / .4, 0, 1) * 255; ys, xs = np.where(f); b = (slice(ys.min() - 3, ys.max() + 4), slice(xs.min() - 3, xs.max() + 4)); cv2.imwrite(F + "d_muerto.png", np.dstack([c, al.astype(np.uint8)])[b]); print("d_muerto", al[b].shape)
H = np.zeros((1000, 1920, 3), np.uint8); X = 0
for q, T in (("rogier_pie2", 940), ("lionel_pie2", 940), ("d_muerto", 430)):
    m = lee(F + q + ".png").astype(float); a = m[..., 3:] / 255; v = (m[..., :3] * a + np.array([255, 0, 255]) * (1 - a)).astype(np.uint8); v = cv2.resize(v, None, fx=T / v.shape[0], fy=T / v.shape[0]); W = min(v.shape[1], 1920 - X); H[:v.shape[0], X:X + W] = v[:, :W]; X += W + 8
cv2.imwrite(A + "/_medir/d9.jpg", H)
