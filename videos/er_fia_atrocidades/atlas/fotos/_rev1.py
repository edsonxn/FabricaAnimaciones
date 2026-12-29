"""Revisión 1 (28-dic): D del juego con la espada entera, Fia sentada sin la tira de madera, pintura del Árbol del juego con su marco, daga sin fragmentos para el grueso."""
import os, cv2, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); R0 = os.path.join(os.path.dirname(A), 'fotos'); rd = lambda f: cv2.imread(os.path.join(A, f), cv2.IMREAD_UNCHANGED)
# --- D
cru = rd('_crudo/d_pie.png')[:, :, :3]; d = rd('d_juego.png'); H, W = d.shape[:2]
a = (d[:, :, 3] > 200).astype(np.uint8); ys, xs = np.where(a[300:700, 150:400] > 0); y0, y1, x0, x1 = 420, 620, 230, 330
r = cv2.matchTemplate(cru, d[y0:y1, x0:x1, :3], cv2.TM_CCOEFF_NORMED); _, v, _, p = cv2.minMaxLoc(r); ox, oy = p[0] - x0, p[1] - y0; print('desfase', ox, oy, round(v, 3))
al = np.zeros(cru.shape[:2], np.uint8); X0, Y0 = max(0, ox), max(0, oy); sx, sy = X0 - ox, Y0 - oy; h, w = min(H - sy, al.shape[0] - Y0), min(W - sx, al.shape[1] - X0); al[Y0:Y0 + h, X0:X0 + w] = d[sy:sy + h, sx:sx + w, 3]
S = 4; m = np.zeros((al.shape[0] * S, al.shape[1] * S), np.uint8)
HOJA = [(50, 300), (52, 370), (52, 410), (54, 460), (55, 560), (56, 650), (57, 750), (60, 805), (66, 850), (71, 805), (75, 750), (77, 650), (79, 560), (81, 500), (84, 460), (86, 440), (84, 405), (82, 370), (82, 318)]
GUARDA = [(28, 276), (38, 274), (48, 280), (56, 268), (70, 262), (82, 272), (98, 284), (107, 300), (104, 312), (82, 318), (66, 318), (50, 306), (32, 296)]
MANGO = [(57, 114), (60, 106), (69, 104), (78, 107), (80, 114), (80, 150), (84, 176), (78, 220), (62, 222), (52, 182), (59, 150)]
ESCAMAS = [(238, 368), (262, 362), (290, 390), (306, 462), (322, 494), (308, 508), (276, 502), (240, 492), (222, 550), (209, 542), (222, 460), (231, 410)]   # faldón de escamas doradas que el recorte se comió
for P in (HOJA, GUARDA, MANGO, ESCAMAS): cv2.fillPoly(m, [np.array(P, np.int32) * S], 255, cv2.LINE_AA)
m = cv2.resize(m, (al.shape[1], al.shape[0]), interpolation=cv2.INTER_AREA)
c = cru.astype(np.float32); verde = np.clip((c[:, :, 1] - np.maximum(c[:, :, 0], c[:, :, 2]) - 2) / 14, 0, 1) * (m > 0)   # la hierba que cruza la hoja
verde[:, 200:] = 0; rell = cv2.inpaint(cru, ((verde > .25).astype(np.uint8) * 255), 3, cv2.INPAINT_TELEA).astype(np.float32); c = np.where((verde > .25)[:, :, None], rell, c)
s = m[:, :, None] / 255. * (al < 128)[:, :, None]; s[:, 200:] = 0; g = c.mean(2, keepdims=True); c = c * (1 - s) + ((g * .45 + c * .55) * np.array([.92, 1.02, 1.12]) * 1.12) * s
o = np.dstack([np.clip(c, 0, 255).astype(np.uint8), np.maximum(al, m)]); n, lb, st, _ = cv2.connectedComponentsWithStats((o[:, :, 3] > 100).astype(np.uint8)); k = 1 + np.argmax(st[1:, 4]); q = cv2.dilate((lb == k).astype(np.uint8), np.ones((3, 3))); o[:, :, 3] *= q
ys, xs = np.where(o[:, :, 3] > 20); o = o[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; o = cv2.resize(o, None, fx=2, fy=2, interpolation=cv2.INTER_LANCZOS4); b = cv2.GaussianBlur(o[:, :, :3], (0, 0), 1.2); o[:, :, :3] = cv2.addWeighted(o[:, :, :3], 1.5, b, -.5, 0); cv2.imwrite(os.path.join(A, 'd_entero.png'), o); print('d_entero', o.shape)
# --- Fia sentada sin la tira
os.makedirs(os.path.join(A, '_antes_rev1'), exist_ok=True); f0 = os.path.join(A, '_antes_rev1/fia_sentada.png'); f = rd('_antes_rev1/fia_sentada.png') if os.path.exists(f0) else rd('fia_sentada.png'); cv2.imwrite(f0, f)
m = np.zeros(f.shape[:2], np.uint8); cv2.fillPoly(m, [np.array([(0, 500), (45, 505), (72, 531), (84, 528), (92, 536), (103, 545), (108, 560), (118, 574), (127, 586), (131, 590), (120, 606), (100, 604), (0, 560)], np.int32)], 255, cv2.LINE_AA)
f[:, :, 3] = np.minimum(f[:, :, 3], 255 - cv2.GaussianBlur(m, (0, 0), .8)); cv2.imwrite(os.path.join(A, 'fia_sentada.png'), f)
# --- daga: sólo la pieza grande (para las capas de dentro)
g = rd('daga.png'); n, lb, st, _ = cv2.connectedComponentsWithStats((g[:, :, 3] > 128).astype(np.uint8)); k = 1 + np.argmax(st[1:, 4]); g[:, :, 3] = np.where(lb == k, g[:, :, 3], 0); cv2.imwrite(os.path.join(A, 'daga_nucleo.png'), g)
# --- pintura del Árbol con su marco: sin la brújula del HUD, enderezada; el borde de arriba (fuera de cuadro en la captura) es el de abajo en espejo
I = cv2.imread(os.path.join(R0, '..', '_medir', 's15', '06.png')); C = I[0:480, 690:1470].copy(); mk = np.zeros(C.shape[:2], np.uint8)
mk[132:139, 50:480] = 255; mk[126:146, 262:278] = 255; mk[102:128, 280:300] = 255
for x in (138, 188, 240, 292, 343, 393): mk[129:143, x:x + 5] = 255
C = cv2.inpaint(C, mk, 4, cv2.INPAINT_NS); X, Y = 2048, 1320
M = cv2.getPerspectiveTransform(np.float32([[33, 0], [752, 0], [735, 462], [21, 464]]), np.float32([[0, 0], [X, 0], [X, Y], [0, Y]])); P = cv2.warpPerspective(C, M, (X, Y), flags=cv2.INTER_CUBIC)
b = 190; T = np.vstack([P[Y - b:][::-1], P]).astype(np.float32); T[b - 14:b + 14] = cv2.GaussianBlur(T, (0, 0), 5)[b - 14:b + 14]; T = cv2.addWeighted(T, 1.6, cv2.GaussianBlur(T, (0, 0), 3), -.6, 0); T = np.clip((np.clip(T, 0, 255) / 255.) ** .72 * 1.25 * 255, 0, 255).astype(np.uint8)
T = T[26:-26]; T = T * np.array([.74, .92, 1.0]); mm = np.full(T.shape[:2], 1, np.float32); mm[162:1322, 176:1946] = 0; mm = cv2.GaussianBlur(mm, (0, 0), 4)[:, :, None]; T = T * (1 - mm) + T * np.array([.34, .42, .52]) * mm; T = np.clip(np.where(mm > .5, T, (T - 46) * 1.22 + 40), 0, 255).astype(np.uint8); cv2.imwrite(os.path.join(A, 'pintura_arbol.jpg'), T, [1, 93]); print('pintura', T.shape)
v = np.zeros((1080, 1920, 3), np.uint8); v[:] = (255, 0, 255)
def pega(i, x, w):
    k = min(w / i.shape[1], 1080 / i.shape[0]); i = cv2.resize(i, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); h, w2 = i.shape[:2]; q = i[:, :, 3:4] / 255. if i.shape[2] == 4 else 1; v[:h, x:x + w2] = i[:, :, :3] * q + v[:h, x:x + w2] * (1 - q)
pega(o, 0, 600); pega(f, 610, 500); pega(T, 1120, 800); pega(cv2.resize(g, None, fx=.5, fy=.5), 1700, 200) if False else None; cv2.imwrite(os.path.join(A, '..', '_medir', 'e6.jpg'), v)
