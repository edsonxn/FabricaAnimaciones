# -*- coding: utf-8 -*-
"""Tomas con el kit de escenarios de Runa → final_v2/ (no toca render/ ni final/). SIEMPRE dentro de un turno:
  python nucleo/atlas3d/turno.py --yo er_fia_atrocidades "python -X utf8 videos/er_fia_atrocidades/atlas/entrega_v2.py T8_porton [T6_padre …]"
3D de tomas_v2/<n>.json → _v2/render/<n>.mp4 → rótulos de hud.py → final_v2/<n>.mp4 + <n>_sfx.json (el mismo sonido). Compara duración y anclas con la toma vieja. `--solo-hud` no repite el 3D."""
import json, os, shutil, subprocess, sys, time
import cv2, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(A, "..", "..", "..")); B = os.path.join(A, "_v2"); F = os.path.join(A, "final_v2")
for d in (os.path.join(B, "render"), os.path.join(B, "final"), F): os.makedirs(d, exist_ok=True)
sys.path.insert(0, A); import hud
sys.path.append(os.path.join(RAIZ, "nucleo", "atlas3d", "runa")); from lote import al_dia
for n in [a for a in sys.argv[1:] if a[0] != "-"]:
    t0 = time.time(); r = os.path.join(B, "render", n + ".mp4"); j = os.path.join(A, "tomas_v2", n + ".json"); d = json.load(open(j, encoding="utf-8")); m = [c.get("muestras") for c in d["capas"] if c.get("tipo") == "pro"]
    if m != [32]: raise SystemExit(f"{n}: muestras {m}, el definitivo lleva 32")
    if "--solo-hud" not in sys.argv: al_dia(j); subprocess.run([sys.executable, "-X", "utf8", "nucleo/atlas3d/render.py", j, r], cwd=RAIZ, check=True)
    t1 = time.time(); hud.AQUI = B; hud.hacer(n) if hud.hacer.__code__.co_argcount == 1 else hud.hacer(n, False); q = os.path.join(B, "final", n + ".mp4"); os.replace(q, os.path.join(F, n + ".mp4")); shutil.copy2(os.path.join(A, "render", n + "_sfx.json"), F)
    v, w = cv2.VideoCapture(os.path.join(F, n + ".mp4")), cv2.VideoCapture(os.path.join(A, "final", n + ".mp4")); N = [int(c.get(7)) for c in (v, w)]; T = [tuple(int(c.get(k)) for k in (3, 4, 5)) for c in (v, w)]
    a, b = (json.load(open(os.path.join(p, n + ".anclas.json"), encoding="utf-8"))["anclas"] for p in (os.path.join(B, "render"), os.path.join(A, "render"))); dif = 0
    for x, y in zip(a, b):
        for k in set(x) & set(y):
            try: dif = max(dif, float(np.abs(np.array(x[k][:2], float) - np.array(y[k][:2], float)).max()))
            except (TypeError, ValueError, KeyError): pass
    print(f"HECHA {n}: 3D {t1 - t0:.0f} s, rótulos {time.time() - t1:.0f} s · cuadros {N[0]} (vieja {N[1]}) {'IGUAL' if N[0] == N[1] and T[0] == T[1] else 'DISTINTA ' + str(T)} · anclas: se mueven {dif:.1f} px como máximo", flush=True)
