"""_retratos.py [nombre …] → ../previews/_camara/_retratos_N.jpg : modelo (frente, 3/4, cuerpo) junto a la foto del juego. CPU."""
import sys, os, cv2, numpy as np
from _pose import M, vista
A = os.path.dirname(os.path.abspath(__file__)); P = A + "/../pegatinas/"
F = dict(jeannie="p15_jeannie", boone="p15_boone", alice="p14_alice", cass="p14_cass", curtis="p13_curtis", hsu="p13_hsu", crenshaw="p13_crenshaw", nero="p12_nero", sal="p12_sal", clanden="p12_clanden", lanius="p11_lanius2", cesar="p12_cesar")
R = []
for n in sys.argv[1:] or F:
    m = M("vivo_" + n); ms = m.malla("quieto", .5); y = max(v[:, 1].max() for k, v, *_ in ms if "Head" in k or "helm" in k.lower() or "Object" in k)
    H = m.mundo("quieto", .5)[next(k for k, x in enumerate(m.J["nodes"]) if x.get("name") == "Bip01 Head")][:3, 3]
    L = [vista(ms, 180, 4, H[1] + 2, 44, -0, 480, 480), vista(ms, 145, 4, H[1] + 2, 44, 0, 480, 480), vista(ms, 170, 26, H[1] + 2, 44, 0, 480, 480), vista(ms, 160, 8, 66, 150, 0, 480, 480)]
    f = P + F[n] + ".png" if n in F else ""; g = np.full((480, 480, 3), 60, np.uint8)
    if os.path.exists(f):
        i = cv2.imread(f); k = min(480 / i.shape[1], 480 / i.shape[0]); i = cv2.resize(i, None, fx=k, fy=k); g[:i.shape[0], :i.shape[1]] = i
    r = np.hstack([g] + L); cv2.putText(r, n, (6, 470), 0, 1, (0, 255, 255), 2); R.append(r)
for j in range(0, len(R), 4): cv2.imwrite(f"{A}/../previews/_camara/_retratos_{j // 4 + 1}.jpg", np.vstack(R[j:j + 4])[::1, ::1], [1, 85])
