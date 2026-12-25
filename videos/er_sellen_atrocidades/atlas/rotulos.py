# -*- coding: utf-8 -*-
"""Hoja de TODOS los rótulos (al abrirse, al 45 % y casi al final) sobre el render ya hecho, sin repetir nada: previews/rotulos_NN.jpg"""
import json, os, sys, cv2, numpy as np
import hud as H
sel = sys.argv[1:] or list(H.LISTA); hoja = []
for n in sel:
    g0, g1 = H.LISTA[n]; base = os.path.join(H.AQUI, "render", n); an = json.load(open(base + ".anclas.json"))["anclas"]
    cap = cv2.VideoCapture(base + ".mp4"); tot = int(cap.get(7)); hs = H.HUD.get(n, []); H.lado_seguro(hs, an, g0)
    for h in hs:
        if h["tipo"] != "marcador": continue
        for t in (h["t0"] + .36, h["t0"] * .55 + h["t1"] * .45, h["t1"] - .32):
            k = int(np.clip((t - g0) * H.FPS, 0, tot - 1)); cap.set(1, k); ok, fr = cap.read()
            im = cv2.resize(H.cuadro(fr, an[min(k, len(an) - 1)], g0 + k / H.FPS, hs), (640, 360), interpolation=3)
            cv2.putText(im, f"{n[:4]} {k / H.FPS:.1f}", (8, 350), 0, .6, (0, 255, 255), 2); hoja.append(im)
for j in range(0, len(hoja), 18):
    q = hoja[j:j + 18]; q += [np.zeros_like(q[0])] * (-len(q) % 3)
    cv2.imwrite(os.path.join(H.V, "previews", f"rotulos_{j // 18}.jpg"), np.vstack([np.hstack(q[i:i + 3]) for i in range(0, len(q), 3)]), [1, 85])
print(len(hoja))
