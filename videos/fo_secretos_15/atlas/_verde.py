# -*- coding: utf-8 -*-
"""cuadros sueltos de una toma en carpeta y hoja APARTE (no toca <T>_hud_*.jpg): python _verde.py T5 T5_verde 36.4 36.7 …"""
import glob, json, os, subprocess, sys, cv2, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A); import hud as H
T, N, ts = sys.argv[1], sys.argv[2], sys.argv[3:]; m_ = os.path.join(A, "_mas_" + N + ".txt"); ts = ts + (open(m_).read().split() if os.path.exists(m_) else []); B_ = os.path.join(A, "_antes_" + N + ".py")
if os.path.exists(B_): sys.exit(subprocess.run([sys.executable, "-X", "utf8", B_]).returncode)      # el turno se aprovecha para otra cosa
D = os.path.join(H.V, "previews", "_camara"); d = os.path.join(D, N); os.makedirs(d, exist_ok=True)
for f in glob.glob(os.path.join(d, "*.jpg")): os.remove(f)
subprocess.run([sys.executable, "-X", "utf8", os.path.join(A, "..", "..", "..", "nucleo", "atlas3d", "render.py"), os.path.join(A, "tomas", T + ".json"), d, "--cuadros", *ts], check=True, cwd=os.path.join(A, "..", "..", ".."))
g0 = H.LISTA[T][0]; an = json.load(open(os.path.join(d, "cuadros.anclas.json"))); fs = []
for f in sorted(glob.glob(os.path.join(d, "a3d_*.jpg")), key=lambda f: float(f.rsplit("_", 1)[1][:-4])):
    k = f.rsplit("_", 1)[1][:-4]; im = H.cuadro(cv2.imread(f), an[k], g0 + float(k), H.HUD.get(T, [])); cv2.putText(im, k, (12, 1064), 0, 1.6, (0, 0, 0), 10); cv2.putText(im, k, (12, 1064), 0, 1.6, (0, 255, 255), 3); fs.append(cv2.resize(im, (960, 540), interpolation=cv2.INTER_AREA))
fs += [np.zeros_like(fs[0])] * (-len(fs) % 2); cv2.imwrite(os.path.join(D, N + ".jpg"), np.vstack([np.hstack(fs[i:i + 2]) for i in range(0, len(fs), 2)]), [1, 85]); print("LISTO", N, flush=True)
