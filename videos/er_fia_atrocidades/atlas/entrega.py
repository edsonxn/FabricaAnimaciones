# -*- coding: utf-8 -*-
"""Comprueba cada final: python -X utf8 atlas/entrega.py [Tn…]  → duración exacta, 1920x1080 a 30, sin negro al inicio/final ni cuadros vacíos sueltos, _sfx.json dentro de la toma. Hoja en _medir/fin_<Tn>.jpg"""
import json, os, subprocess, sys
import cv2, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(os.path.join(A, "tomas_def", "_lista.json"), encoding="utf-8")) if os.path.exists(os.path.join(A, "tomas_def", "_lista.json")) else json.load(open(os.path.join(A, "tomas", "_lista.json"), encoding="utf-8"))
for n in sys.argv[1:] or [k for k in L if os.path.exists(os.path.join(A, "final", k + ".mp4"))]:
    f = os.path.join(A, "final", n + ".mp4"); c = cv2.VideoCapture(f); W, H, F, N = int(c.get(3)), int(c.get(4)), c.get(5), int(c.get(7)); dur = L[n][1] - L[n][0]; lum, dif, hoja, ant = [], [], [], None; q = [round(i * (N - 1) / 11) for i in range(12)]; i = 0
    while True:
        ok, im = c.read()
        if not ok: break
        p = cv2.resize(im, (160, 90), interpolation=cv2.INTER_AREA).astype(np.float32); lum.append(p.mean()); dif.append(0 if ant is None else np.abs(p - ant).mean()); ant = p
        if i in q: hoja.append(cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA))
        i += 1
    lum, dif = np.array(lum), np.array(dif); neg = np.where(lum < 6)[0]; sal = [round(k / F, 2) for k in np.where((dif[1:-1] > 6) & (dif[1:-1] > 4 * (np.minimum(dif[:-2], dif[2:]) + .3)))[0] + 1]; cong = int((dif[1:] < .02).sum())
    s = os.path.join(A, "render", n + "_sfx.json"); sj = json.load(open(s, encoding="utf-8")) if os.path.exists(s) else None
    print(f"{n}: {W}x{H} a {F:g} · {i} cuadros = {i / F:.3f} s (toma {dur:.3f}, dif {i / F - dur:+.3f}) · luz primero {lum[0]:.0f} último {lum[-1]:.0f} · negros {[round(k / F, 2) for k in neg][:8]} · saltos {sal[:8]} · iguales {cong} · sfx {'FALTA' if sj is None else str(len(sj if isinstance(sj, list) else sj.get('sfx', sj))) + ' piezas'}")
    while len(hoja) < 12: hoja.append(np.zeros((360, 640, 3), np.uint8))
    cv2.imwrite(os.path.join(A, "_medir", "fin_" + n + ".jpg"), np.vstack([np.hstack(hoja[k:k + 3]) for k in range(0, 12, 3)]), [1, 85])
