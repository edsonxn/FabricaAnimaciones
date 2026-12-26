# Coordenadas de mapas/zonas.json -> píxel del mapa del juego (worldmap 512×1024; la toma usa los primeros 563 px). python calibra.py
# Anclas: Caerleon y las dos estrellas pintadas en la textura (portales de Bridgewatch y Lymhurst). Escala x e y por separado, sin giro.
import json, re, sys, cv2, numpy as np
ANC = {"Caerleon": (251, 697), "Bridgewatch Portal": (110, 240), "Lymhurst Portal": (366.5, 128)}
z = json.load(open("mapas/zonas.json", encoding="utf-8")); N = {q["n"]: q for q in z.values() if q["t"].startswith("PLAYERCITY")}
W = np.array([N[n]["p"] for n in ANC]); X = np.array(list(ANC.values()), float)
(sx, tx), (sy, ty) = np.polyfit(W[:, 0], X[:, 0], 1), np.polyfit(W[:, 1], X[:, 1], 1); px = lambda p: (tx + sx * p[0], ty + sy * p[1])
print("escala", round(sx, 3), round(sy, 3), "error px", np.abs(np.c_[tx + sx * W[:, 0], ty + sy * W[:, 1]] - X).max().round(1), "| y del mundo en el borde superior", round(-ty / sy, 1))
a = cv2.imread("C:/FabricaPesados/albion/tex/worldmap_upscaled_Texture2D.png")[..., :3]; lab = cv2.cvtColor(cv2.blur(a, (5, 5)), cv2.COLOR_BGR2LAB).astype(float)
ref = {"ST": (240, 830), "HL": (170, 800), "FR": (400, 690), "MN": (290, 500), "SW": (150, 560)}; C = {k: lab[y - 12:y + 12, x - 12:x + 12].mean((0, 1)) for k, (x, y) in ref.items()}; ok = {}; ag = {}
for q in z.values():
    m = re.match(r"\w{4}_\w+?_(ST|FR|HL|MN|SW)_", q["f"]); 
    if not m or not q["p"] or "TUTORIAL" in q["t"]: continue
    x, y = map(int, px(q["p"])); g = "outlands" if q["p"][1] > -100 else "reales"
    if 8 < x < 504 and 8 < y < 1016: c = lab[y - 8:y + 9:4, x - 8:x + 9:4].reshape(-1, 3); ok.setdefault(g, []).append(any(min(C, key=lambda k: np.abs(C[k] - p).sum()) == m[1] for p in c)); ok.setdefault(g + " azar", []).append(np.mean([any(min(C, key=lambda k: np.abs(C[k] - p).sum()) == b for p in c) for b in C]))
print({k: (len(v), round(float(np.mean(v)), 2)) for k, v in ok.items()})
for n, q in N.items():
    x, y = px(q["p"]); print(f"{n:22s} px {x:6.1f} {y:6.1f}  u {x/512:.4f} v {y/563:.4f}", "EN EL MAPA" if 0 < x < 512 and 0 < y < 563 else "fuera")
