# Relieve del diorama de la isla de Raya Lucaria (19-dic, Gavilán): alt suavizado (lección Lugares: sin agujas) + meseta
# plana donde se asienta la academia (los edificios no se derriten) + la Gran Biblioteca un escalón más alta en el extremo norte.
import os
import cv2
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
if not os.path.exists('academia_alt.orig.png'):
    os.replace('academia_alt.png', 'academia_alt.orig.png')
a = cv2.imread('academia_alt.orig.png', cv2.IMREAD_UNCHANGED).astype(np.float32); H, W = a.shape
m = a > 0; p = np.percentile(a[m], 99.7)
g = cv2.GaussianBlur(cv2.morphologyEx(a, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (37, 37))), (0, 0), 20)
g = np.where(m, g, 0); g = g / np.percentile(g[m], 99.7) * p
u0, v0, u1, v1 = .158, .502, .238, .572
px = lambda u, v: ((u - u0) / (u1 - u0) * W, (v - v0) / (v1 - v0) * H)
yy, xx = np.mgrid[0:H, 0:W]
# meseta de la academia: disco ancho (centro .195,.540) aplanado a .72 p con borde suave → acantilado hacia el lago
cx, cy = px(.195, .540); r = .022 / (u1 - u0) * W
d = np.hypot(xx - cx, yy - cy) / r
k = np.clip(1.25 - d, 0, 1) ** .7
b = g * (1 - k) + p * .72 * k
# Gran Biblioteca (sala radial del norte, .193,.528): escalón suave
bx, by = px(.193, .528); rb = .0055 / (u1 - u0) * W
b += p * .16 * np.exp(-(np.hypot(xx - bx, yy - by) / rb) ** 4)
b = np.where(m, np.clip(b, 0, None), 0); b = b / b.max() * 65535
cv2.imwrite('academia_alt.png', b.astype(np.uint16))
cv2.imwrite('_alt_academia.jpg', cv2.resize((b / 257).astype(np.uint8), (480, int(480 * H / W))))
