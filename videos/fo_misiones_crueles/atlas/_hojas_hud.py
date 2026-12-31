# -*- coding: utf-8 -*-
"""hoja §R78 CON la capa 2D encima (usa cuadros.anclas.json): python _hojas_hud.py T1 … → previews/_camara/<T>_hoja_hud.jpg (3 col, 640x360) y partes si es larga"""
import glob, json, os, sys, cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import hud as H, _anclas_cpu as AC
D = os.path.join(H.V, "previews", "_camara")
for T in sys.argv[1:]:
    g0 = H.LISTA[T][0]; an = json.load(open(os.path.join(D, T, "cuadros.anclas.json"))); fs = []
    H.lado_seguro(H.HUD.get(T, []), AC.anclas(T), g0)                                    # 28-dic: el MISMO lado que el render final (mira el tramo entero; anclas de 30 fps por CPU)
    for f in sorted(glob.glob(os.path.join(D, T, "a3d_*.jpg")), key=lambda f: float(f.rsplit("_", 1)[1][:-4])):
        k = f.rsplit("_", 1)[1][:-4]; im = H.cuadro(cv2.imread(f), an[k], g0 + float(k), H.HUD.get(T, []))
        cv2.putText(im, k, (12, 70), 0, 1.6, (0, 0, 0), 10); cv2.putText(im, k, (12, 70), 0, 1.6, (0, 255, 255), 3); fs.append(cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA))
    for g in glob.glob(os.path.join(D, f"{T}_hud_*.jpg")): os.remove(g)
    for p in range(0, len(fs), 12):
        q = fs[p:p + 12]; q += [np.zeros_like(q[0])] * (-len(q) % 3)
        cv2.imwrite(os.path.join(D, f"{T}_hud_{p // 12 + 1}.jpg"), np.vstack([np.hstack(q[i:i + 3]) for i in range(0, len(q), 3)]), [1, 82])
    print(T, len(fs))
