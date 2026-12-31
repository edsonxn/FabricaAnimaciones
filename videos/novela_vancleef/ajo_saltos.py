"""CPU: brincos de UN cuadro en un mp4 final (un cuerpo que se corre de golpe y sigue quieto antes y después).
python -X utf8 ajo_saltos.py render/<x>.mp4 toma/_ok/<x>.json [tope_px]   -> lista de cuadros y hoja previews/_ajo/saltos_<x>.jpg"""
import sys, os, json, cv2, numpy as np
f = sys.argv[1]; J = json.load(open(sys.argv[2], encoding="utf8")); tope = float(sys.argv[3]) if len(sys.argv) > 3 else 7.; n = os.path.basename(f)[:-4]; W, H, B = 640, 360, 40
v = cv2.VideoCapture(f); D = cv2.DISOpticalFlow_create(1); ant = None; F = []; dif = []; i = 0
while v.grab():
    g = cv2.cvtColor(cv2.resize(v.retrieve()[1], (W, H), interpolation=3), 6)
    if ant is None: F.append(np.zeros((H // B, W // B, 2), np.float32)); dif.append(0)
    else:
        q = D.calc(ant, g, None).reshape(H // B, B, W // B, B, 2).transpose(0, 2, 1, 3, 4).reshape(H // B, W // B, -1, 2)
        F.append(np.median(q, 2)); dif.append(float(cv2.absdiff(g, ant).mean()))
    ant = g; i += 1
F = np.array(F) * 1920 / W; dif = np.array(dif); corte = {int(np.ceil((p["de"] - J["de"]) * 30 - .01)) for c in J["capas"] if c.get("tipo") == "planos" for p in c["lista"]}
S = []
N = lambda k: np.linalg.norm(F[k], axis=2)
for k in range(1, i):      # 30-dic: también los cuadros pegados a un corte (tomas 572 estaba a 2 del corte y se saltaba)
    if k in corte: continue
    v = [j for j in ((k - 1, k + 1) if k - 1 not in corte and k + 1 not in corte and k + 1 < i and k > 1 else (k - 1, k - 2) if not corte & {k - 1, k - 2} and k > 2 else (k + 1, k + 2) if not corte & {k + 1, k + 2} and k + 2 < i else ())]
    if not v: continue
    e = np.linalg.norm(F[k] - (F[v[0]] + F[v[1]]) / 2, axis=2); m = N(k); q = np.maximum(N(v[0]), N(v[1])); z = (e > tope) & (m > 2.5 * q + 2)
    if z.sum() >= 4: S.append((k, int(z.sum()), round(float(e[z].mean()), 1), [int(x) for x in np.argwhere(z).mean(0) * B * 1920 / W]))
print(n, i, "cuadros · cortes", len(corte), "· SALTOS (cuadro, zonas, px, centro y-x):", S)
if S:
    S = sorted(S, key=lambda s: -s[1] * s[2])[:12]; q = {s[0] + d for s in S for d in (-1, 0, 1)}; G = {}; v = cv2.VideoCapture(f); k = 0
    while v.grab():
        if k in q: G[k] = v.retrieve()[1]
        k += 1
    R = np.zeros((360 * ((len(S) + 1) // 2), 480 * 6, 3), np.uint8)
    for j, (k, _, _, (y, x)) in enumerate(S):
        x0 = min(max(x - 480, 0), 960); y0 = min(max(y - 360, 0), 360)
        for d in range(3):
            m = cv2.resize(G[k - 1 + d][y0:y0 + 720, x0:x0 + 960], (478, 358), interpolation=3); cv2.putText(m, str(k - 1 + d), (6, 26), 0, .9, (0, 255, 255), 2); X = (j % 2 * 3 + d) * 480; R[j // 2 * 360:j // 2 * 360 + 358, X:X + 478] = m
    cv2.imwrite(f"previews/_ajo/saltos_{n}.jpg", R, [1, 92])
