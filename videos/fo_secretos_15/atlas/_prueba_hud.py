# -*- coding: utf-8 -*-
"""las piezas 2D nuevas sobre un fondo cualquiera, a media vida → previews/_camara/hud_piezas.jpg (CPU)"""
import os, sys, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import hud as H
fs = []
for n, hs in H.HUD.items():
    for h in hs:
        if h["tipo"] not in H.NUEVAS and h["tipo"] not in ("aviso", "pegatina", "sello", "sin_icono", "brujula"): continue
        t0 = h.get("t0", (h.get("tiros") or [0])[0]); t1 = h["t1"]
        for k in ((.45, .9) if h["tipo"] in ("prohibiciones", "traduce", "pintada", "disco", "cartas", "contaminacion", "botin") else (.7,)):
            fr = np.full((1080, 1920, 3), 90, np.uint8); fr[:, ::60] = 140; g = t0 + (t1 - t0) * k; hh = dict(h, anc=h.get("anc", "cm"))
            an = {h.get("ancla") or "x": [960, 560, True]}
            im = H.cuadro(fr, an, g, [q for q in hs if q["tipo"] in ("zona", "anio")] + [h]); cv2.putText(im, f"{n} {h['tipo']} {g:.1f}", (30, 1060), 0, 1.4, (255, 255, 255), 3); fs.append(cv2.resize(im, (640, 360)))
while len(fs) % 4: fs.append(np.zeros_like(fs[0]))
d = os.path.join(H.V, "previews", "_camara"); os.makedirs(d, exist_ok=True)
cv2.imwrite(os.path.join(d, "hud_piezas.jpg"), np.vstack([np.hstack(fs[i:i + 4]) for i in range(0, len(fs), 4)]), [1, 82]); print(len(fs))
