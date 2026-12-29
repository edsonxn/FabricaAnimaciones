"""Revisión 2 (28-dic): D tendido sin el borrón ni el pedacito dorado; Trono con el borde izquierdo y el de abajo desvanecidos; campeones teñidos parejo y sin ramas; sombra pareja en la capucha de Fia de pie."""
import os, cv2, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(A, '_antes_rev2'); os.makedirs(B, exist_ok=True)
def rd(f):
    b = os.path.join(B, f)
    if not os.path.exists(b): cv2.imwrite(b, cv2.imread(os.path.join(A, f), cv2.IMREAD_UNCHANGED))
    return cv2.imread(b, cv2.IMREAD_UNCHANGED)
wr = lambda f, i: cv2.imwrite(os.path.join(A, f), i); pol = lambda s, P, bl=0: (lambda m: cv2.GaussianBlur(cv2.fillPoly(m, [np.array(P, np.int32)], 255), (0, 0), bl) if bl else cv2.fillPoly(m, [np.array(P, np.int32)], 255))(np.zeros(s[:2], np.uint8))
# --- D tendido: la tela del faldón se clona sobre el borrón
d = rd('d_muerto_x3.png'); c = d[:, :, :3].copy(); H, W = d.shape[:2]
src = c[262:472, 640:900].copy(); src = cv2.resize(src, (290, 200)); m = pol(src.shape, [(18, 60), (70, 14), (270, 10), (282, 60), (230, 150), (150, 128), (100, 116), (22, 96)]); lleno = c.copy(); lleno[d[:, :, 3] < 40] = (52, 42, 92)
c2 = cv2.seamlessClone(src, lleno, m, (655, 178), cv2.NORMAL_CLONE)
dst = np.zeros((H, W), np.uint8); mm = pol((H, W), [(528, 176), (560, 122), (640, 110), (770, 92), (790, 130), (742, 222), (690, 236), (640, 238), (556, 230), (530, 205)], 7)[:, :, None] / 255.
obj = np.array([58, 46, 104], np.float32); f = c2.astype(np.float32); l = f.mean(2, keepdims=True); f = l / max(1., float(l[mm[:, :, 0] > .5].mean())) * c[250:420, 640:860].reshape(-1, 3).mean(0) * .85 + f * .12; c = (c * (1 - mm) + np.clip(f, 0, 165) * mm).astype(np.uint8)
a = d[:, :, 3].copy(); a[pol((H, W), [(796, 566), (822, 566), (900, 588), (944, 566), (944, 612), (820, 622)]) > 0] = 0
hu = pol((H, W), [(1180, 200), (1190, 176), (1212, 170), (1240, 186), (1246, 206), (1210, 200)], 2)[:, :, None] / 255.; c = (c * (1 - hu) + np.array([16, 20, 26]) * hu).astype(np.uint8)
wr('d_yace.png', np.dstack([c, a]))
# --- Trono
g = rd('godwyn_principe.png'); h, w = g.shape[:2]; X = np.arange(w)[None] / w; Y = np.arange(h)[:, None] / h; s = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1)); n = cv2.GaussianBlur(np.random.default_rng(3).random((h, w)).astype(np.float32), (0, 0), 26); n = (n - n.mean()) / n.std() * .018
k = s((X + n - .03) / .24) * s((.985 - Y + n * .35) / .11) * s((1.0 - X + n) / .10); g[:, :, 3] = (g[:, :, 3] * k).astype(np.uint8); wr('godwyn_principe.png', g)
# --- campeones: piso azul (nada más oscuro que el azul del cuerpo: ramas y trozos negros se funden) y lo rojizo al mismo tinte
for n_ in ('campeon1', 'campeon2', 'campeon3', 'campeon_lionel', 'campeon_rogier'):
    i = rd(n_ + '.png'); f = i[:, :, :3].astype(np.float32); al = i[:, :, 3]; L = f.mean(2); v = f[(al > 200) & (f[:, :, 0] - f[:, :, 2] > 50) & (L < 90)]; piso = np.median(v, 0) if len(v) > 500 else np.float32([110, 72, 38]); lp = piso.mean(); print(n_, piso, len(v))
    k = np.clip((L - lp) / (235 - lp), 0, 1)[:, :, None]; tint = piso * (1 - k) + np.float32([255, 246, 232]) * k; no = s((34 - (f[:, :, 0] - f[:, :, 2])) / 20.)[:, :, None] * (L < 170)[:, :, None]; f = f * (1 - no) + tint * no; f = np.maximum(f, piso * .90); i[:, :, :3] = np.clip(f, 0, 255).astype(np.uint8); wr(n_ + '.png', i)
# --- Fia de pie: sombra de la capucha
p = rd('fia_pie.png'); h, w = p.shape[:2]; e = w / 440.; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); q = p[:, :, :3].astype(np.float32); piel = np.exp(-(((xx - 182 * e) / (27 * e)) ** 4)); t = piel * s((yy - 58 * e) / (22 * e)) * (1 - s((yy - 84 * e) / (44 * e))); bl = cv2.GaussianBlur(q, (0, 0), 3 * e); t = t[:, :, None]; q = q * (1 - .55 * t) * (1 - t) + (bl * .22 + 7) * t; p[:, :, :3] = np.clip(q, 0, 255).astype(np.uint8); wr('fia_pie.png', p)
v = np.zeros((1080, 1920, 3), np.uint8); v[:] = (255, 0, 255)
def pega(i, x, y, w, hm):
    k = min(w / i.shape[1], hm / i.shape[0]); i = cv2.resize(i, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); h, w2 = i.shape[:2]; q = i[:, :, 3:4] / 255.; v[y:y + h, x:x + w2] = i[:, :, :3] * q + v[y:y + h, x:x + w2] * (1 - q)
g8 = lambda f: cv2.imread(os.path.join(A, f), -1); pega(g8('d_yace.png'), 0, 0, 960, 530); pega(g8('godwyn_principe.png'), 970, 0, 940, 530); pega(g8('campeon_lionel.png'), 0, 540, 480, 540); pega(g8('campeon_rogier.png'), 490, 540, 560, 540); pega(g8('campeon1.png'), 1060, 540, 250, 540); pega(g8('campeon3.png'), 1290, 540, 230, 540); pega(g8('fia_pie.png')[:int(240 * e), int(80 * e):int(280 * e)], 1530, 540, 390, 500)
cv2.imwrite(os.path.join(A, '..', '_medir', 'r4.jpg'), v)
