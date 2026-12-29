"""_ver.py modelo [modelo …] → ../previews/_camara/_ver.jpg : cada .glb suelto por 4 lados (giro 0, 90, 180, 270 de la cámara; cámara al sur = +Z hacia ti)"""
import json, sys, os, subprocess, trimesh, cv2, numpy as np
AQ = os.path.dirname(os.path.abspath(__file__)); fs = []
sys.path.insert(0, AQ)
for n in sys.argv[1:]:
    b = trimesh.load(f"{AQ}/../../_kit_atlas3d/modelos_fo/{n}.glb", force="scene").bounds; d = b[1] - b[0]; e = 4 / max(d)
    cam = [dict(t=i, u=.5, v=.5, dist=9, incl=12, giro=90 * i, sobre=round(float(d[1] * e / 2), 2)) for i in range(4)]
    json.dump(dict(a=4, capas=[dict(tipo="mapa", textura="/videos/fo_malvados_15/atlas/mapas/mojave_pip.jpg"), dict(tipo="modelo", gltf=f"/videos/_kit_atlas3d/modelos_fo/{n}.glb", u=.5, v=.5, escala=e, t0=-1, t1=9)], camara=cam), open(f"{AQ}/tomas/_x.json", "w"))
    subprocess.run([sys.executable, "-X", "utf8", f"{AQ}/_cpu.py", "_x", "--t", "0", "1", "2", "3", "--sal", "_x"], stdout=subprocess.DEVNULL)
    fs.append(cv2.imread(f"{AQ}/../previews/_camara/_x.jpg")); print(n, fs[-1].shape if fs[-1] is not None else None)
os.remove(f"{AQ}/tomas/_x.json"); w = max(f.shape[1] for f in fs); cv2.imwrite(f"{AQ}/../previews/_camara/_ver.jpg", np.vstack([np.pad(f, ((0, 0), (0, w - f.shape[1]), (0, 0))) for f in fs]))
