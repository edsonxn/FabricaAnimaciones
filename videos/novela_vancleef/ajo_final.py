# Ajolote · revisa un render cuadro por cuadro (solo CPU, sin navegador): python ajo_final.py render/<x>.mp4 toma/_ok/<x>.json (la toma da los cortes exactos)
# LUZ = el primer cuadro tras un corte no tiene la luz de los siguientes · FANTASMA = una zona cambia de golpe en 1-2 cuadros y luego se queda quieta
import cv2, sys, os, json, numpy as np
v = sys.argv[1]; n = os.path.splitext(os.path.basename(v))[0]; c = cv2.VideoCapture(v); fps = c.get(5); P = Q = None; D = []; B = []; M = []; F = {}; i = 0
while True:
    ok, f = c.read()
    if not ok: break
    g = cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (480, 270), interpolation=cv2.INTER_AREA).astype(np.float32); h = cv2.calcHist([g], [0], None, [32], [0, 256]).ravel() / g.size
    D.append(0 if P is None else float(np.abs(h - Q).sum())); B.append(np.zeros((9, 16)) if P is None else np.abs(g - P).reshape(9, 30, 16, 30).mean((1, 3))); M.append(float(g.mean())); P, Q = g, h
    if i % 30 == 0: F[i] = cv2.resize(f, (480, 270), interpolation=cv2.INTER_AREA)
    i += 1
B = np.array(B); tot = B.mean((1, 2))
cor = [k for k in range(1, i) if tot[k] > 6 and tot[k] > 3 * np.median(tot[max(1, k - 5):k + 6])]
if len(sys.argv) > 2:
    t = json.load(open(sys.argv[2], encoding='utf8')); cor = sorted({int(np.ceil((p['de'] - t['de']) * fps - .01)) for q in t['capas'] if q['tipo'] == 'planos' for p in q['lista'] if p['de'] - t['de'] > .02})
print(n, i, "cuadros", round(i / fps, 2), "s · cortes", cor); print("repetidos", [k for k in range(1, i) if tot[k] < .02])
print("LUZ", [(k, round(M[k], 1), round(M[k + 1], 1)) for k in cor if k + 3 < i and abs(M[k + 1] - M[k]) > .9 and abs(M[k + 1] - M[k]) > 4 * abs(M[k + 3] - M[k + 2]) + .2])
S = []
for k in range(2, i - 3):
    if any(abs(k - q) < 2 for q in cor) or (k + 1) in cor: continue
    for w in (1, 2):
        z = B[k:k + w].min(0); r = z / np.maximum(np.maximum(B[k - 1], B[k + w]), .6); m = (z > 5) & (r > 2.5)
        if m.sum() >= 2: S.append((k, w, int(m.sum()), round(float(r[m].max()), 1))); break
print("FANTASMA (cuadro, dura, zonas, veces)", S)
K = sorted(F); H = np.zeros((270 * ((len(K) + 4) // 5), 2400, 3), np.uint8)
for j, k in enumerate(K): cv2.putText(F[k], f"{k} {k / fps:.1f}", (6, 20), 0, .6, (0, 255, 255), 1); H[j // 5 * 270:j // 5 * 270 + 270, j % 5 * 480:j % 5 * 480 + 480] = F[k]
cv2.imwrite(f"previews/final_{n}.jpg", H)
