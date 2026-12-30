# -*- coding: utf-8 -*-
"""Cuadros de revisión de las tomas con el kit de escenarios (§R78): cada 2 s de lo que se ve → previews/_camara_v2/<Tn>/ y <Tn>_hoja.jpg con sus rótulos. SIEMPRE dentro de un turno:
  python nucleo/atlas3d/turno.py --yo er_fia_atrocidades "python -X utf8 videos/er_fia_atrocidades/atlas/cuadros_v2.py T2_pasillo … [--cada 2] [--t 1 3.5 …] [--solo-hoja]" """
import json, math, os, subprocess, sys, time
import cv2, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(A); RAIZ = os.path.abspath(os.path.join(V, "..", "..")); sys.path[:0] = [A, os.path.join(RAIZ, "nucleo", "atlas3d", "runa")]
import hud as H; from lote import al_dia
a = sys.argv[1:]; ts = None; cada = 2.0; solo = "--solo-hoja" in a; a = [x for x in a if x != "--solo-hoja"]
if "--t" in a: i = a.index("--t"); ts = [float(x) for x in a[i + 1:]]; a = a[:i]
if "--cada" in a: i = a.index("--cada"); cada = float(a[i + 1]); del a[i:i + 2]
L = json.load(open(os.path.join(A, "tomas", "_lista.json"))); VE = json.load(open(os.path.join(A, "tomas", "_ventanas.json"), encoding="utf-8"))
for n in a:
    j = os.path.join(A, "tomas_v2", n + ".json"); g0, g1 = L[n]; dur = g1 - g0; v = [(x - g0, y - g0) for x, y, _ in VE.get(n, [])]
    T = ts or [t for t in [round(.4 + k * cada, 2) for k in range(int((dur - .4) / cada) + 1)] + [round(dur - .1, 2)] if not any(x + .1 < t < y - .1 for x, y in v)]; o = os.path.join(V, "previews", "_camara_v2", n); os.makedirs(o, exist_ok=True); t0 = time.time()
    if not solo: al_dia(j); subprocess.run([sys.executable, "-X", "utf8", "nucleo/atlas3d/render.py", j, o, "--cuadros"] + [str(t) for t in T], cwd=RAIZ, check=True)
    fa = os.path.join(o, "anclas.json"); AN = json.load(open(fa)) if os.path.exists(fa) else {}
    if not solo: AN.update(json.load(open(os.path.join(o, "cuadros.anclas.json")))); json.dump(AN, open(fa, "w"))
    if ts and not solo: T = sorted(float(k) for k in AN if os.path.exists(os.path.join(o, f"a3d_{n}_{float(k):05.2f}.jpg")))
    I = []
    for t in T:
        im = cv2.imread(os.path.join(o, f"a3d_{n}_{t:05.2f}.jpg")); an = AN.get(f"{t:05.2f}"); hs = [h for h in H.HUD.get(n, []) if h["tipo"] != "zona"]
        if an and hs:
            try: im = np.ascontiguousarray(H.cuadro(im, an, g0 + t, hs))
            except Exception as e: print("sin rótulo", n, t, repr(e)[:100])
        im = cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA); [cv2.putText(im, f"{t:g} s", (8, 26), 2, .7, c, k, cv2.LINE_AA) for c, k in (((0, 0, 0), 4), ((255, 255, 255), 1))]; I.append(im)
    while len(I) % 3: I.append(np.zeros_like(I[0]))
    cv2.imwrite(os.path.join(V, "previews", "_camara_v2", n + "_hoja.jpg"), np.vstack([np.hstack(I[i:i + 3]) for i in range(0, len(I), 3)]), [1, 90]); print("HOJA", n, len(T), "cuadros", f"{time.time() - t0:.0f} s", flush=True)
