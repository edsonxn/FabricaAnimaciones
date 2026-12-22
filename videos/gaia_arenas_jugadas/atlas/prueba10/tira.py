# tira.py video salida.jpg t0 t1 paso [ancho cols]: cuadros seguidos de un video en una hoja
import sys, cv2, numpy as np
v, o, a, b, p = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:6]); w = int(sys.argv[6]) if len(sys.argv) > 6 else 640; c = int(sys.argv[7]) if len(sys.argv) > 7 else 4
k = cv2.VideoCapture(v); L = []
for t in np.arange(a, b + 1e-6, p):
    k.set(cv2.CAP_PROP_POS_FRAMES, round(t * k.get(5))); ok, f = k.read()
    if ok: f = cv2.resize(f, (w, w * 9 // 16), interpolation=cv2.INTER_AREA); cv2.putText(f, f"{t:.2f}", (6, 22), 0, .6, (0, 255, 255), 2); L.append(f)
while len(L) % c: L.append(np.zeros_like(L[0]))
cv2.imwrite(o, np.vstack([np.hstack(L[i:i+c]) for i in range(0, len(L), c)]), [1, 88])
