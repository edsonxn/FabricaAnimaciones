# -*- coding: utf-8 -*-
"""Recorta la isla de Solstheim del LAND, corre terreno.py y cambia el polígono redondo por la COSTA real."""
import json, os, sys, subprocess
import numpy as np, cv2
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); os.chdir(RAIZ)
C = "videos/_kit_atlas3d/bethesda_crudo/tes/"; DIO = "videos/tes_nivel_mal/atlas/diorama/"
MAR = -200.0
if not os.path.exists(C + "solstheim_isla.json"):
    L = json.load(open(C + "solstheim_land.json"))["land"]
    S = {k: v for k, v in L.items() if -4 <= int(k.split(",")[0]) <= 28 and -3 <= int(k.split(",")[1]) <= 31}
    for v in S.values(): v["col"] = None
    json.dump(dict(land=S), open(C + "solstheim_isla.json", "w"))
S = json.load(open(C + "solstheim_isla.json"))["land"]
H = np.full((35 * 32 + 1, 33 * 32 + 1), -9999, np.float32)
for k, v in S.items():
    x, y = map(int, k.split(",")); H[(y + 3) * 32:(y + 3) * 32 + 33, (x + 4) * 32:(x + 4) * 32 + 33] = v["alt"]
print("histograma", np.percentile(H, [1, 10, 25, 40, 50, 60, 70, 80, 90, 99]))
m = cv2.morphologyEx((H > MAR).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(m); i = 1 + np.argmax(st[1:, 4]); print("isla", st[i], cen[i], n)
x0, y0, w, h = st[i][:4]; cx = (x0 + w / 2) * 128 - 4 * 4096; cy = (y0 + h / 2) * 128 - 3 * 4096; m_ = max(w, h) * 64 * 1.06
k = float(sys.argv[1]) if len(sys.argv) > 1 else 12.0 / (max(w, h) * 128)
uv = [.905, .135]
cfg = dict(land=[C + "solstheim_isla.json"], agua_z=MAR, centro=[cx, cy], uv=uv, k=k, D=75, radio=m_ * .95, caja_m=m_, exag=1.9, zocalo=.3,
           salida=DIO + "solstheim", px=1024, semilla=7, ruido=0,
           paleta={"pasto": "#8a8474", "tierra": "#5d564c", "roca": "#5a5856", "nieve": "#eef2f6", "nieve_z": 2600})
json.dump(cfg, open(DIO + "solstheim_cfg.json", "w"), indent=1)
print(subprocess.run([sys.executable, "-I", "-X", "utf8", "nucleo/atlas3d/bethesda/terreno.py", DIO + "solstheim_cfg.json"], capture_output=True, text=True).stdout[-900:])
isla = cv2.dilate((lab == i).astype(np.uint8), np.ones((5, 5), np.uint8)); cs, _ = cv2.findContours(isla, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
c = max(cs, key=cv2.contourArea); c = cv2.approxPolyDP(c, 5, True)[:, 0]
pol = [[round(uv[0] + ((px * 128 - 4 * 4096) - cx) * k / 100, 5), round(uv[1] - ((py * 128 - 3 * 4096) - cy) * k / 75, 5)] for px, py in c]
json.dump(pol, open(DIO + "solstheim_pol.json", "w")); print(len(pol), "puntos de costa", min(p[0] for p in pol), max(p[0] for p in pol), min(p[1] for p in pol), max(p[1] for p in pol))
cv2.imwrite("videos/tes_nivel_mal/atlas/rev/solst_h.png", cv2.flip(np.clip((H + 1500) / 40, 0, 255).astype(np.uint8), 0))
