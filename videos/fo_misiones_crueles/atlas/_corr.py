# -*- coding: utf-8 -*-
"""31-dic: cuadros SOLO de los segundos corregidos, sin borrar los demás: python _corr.py T4:33.9,36,42 T6:7,8 … → _camara/<T>/a3d_*.jpg (sustituye) + cuadros.anclas.json (junta) + <T>_corr.jpg (640x360, con la capa 2D)"""
import json, os, subprocess, sys, shutil, cv2, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(A, "..", "..", "..")); D = os.path.join(A, "..", "previews", "_camara")
sys.path.insert(0, A)
for x in sys.argv[1:]:
    T, ts = x.split(":"); ts = [f"{float(t):05.2f}" for t in ts.split(",")]; tmp = os.path.join(D, "_tmp_" + T); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    subprocess.run([sys.executable, "-X", "utf8", os.path.join(R, "nucleo", "atlas3d", "render.py"), os.path.join(A, "tomas", T + ".json"), tmp, "--cuadros", *ts], check=True, cwd=R)
    import hud as H, _anclas_cpu as AC
    d = os.path.join(D, T); os.makedirs(d, exist_ok=True); pa = os.path.join(d, "cuadros.anclas.json"); an = json.load(open(pa)) if os.path.exists(pa) else {}
    an.update(json.load(open(os.path.join(tmp, "cuadros.anclas.json")))); json.dump(an, open(pa, "w")); g0 = H.LISTA[T][0]; H.lado_seguro(H.HUD.get(T, []), AC.anclas(T), g0); fs = []
    for f in sorted(g for g in os.listdir(tmp) if g.endswith(".jpg")):
        shutil.move(os.path.join(tmp, f), os.path.join(d, f)); k = f.rsplit("_", 1)[1][:-4]; im = H.cuadro(cv2.imread(os.path.join(d, f)), an[k], g0 + float(k), H.HUD.get(T, []))
        cv2.putText(im, k, (12, 70), 0, 1.6, (0, 0, 0), 10); cv2.putText(im, k, (12, 70), 0, 1.6, (0, 255, 255), 3); fs.append(cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA))
    fs += [np.zeros_like(fs[0])] * (-len(fs) % 3); cv2.imwrite(os.path.join(D, T + "_corr.jpg"), np.vstack([np.hstack(fs[i:i + 3]) for i in range(0, len(fs), 3)]), [1, 84]); shutil.rmtree(tmp, ignore_errors=True); print("HOJA", T, len(ts), flush=True)
