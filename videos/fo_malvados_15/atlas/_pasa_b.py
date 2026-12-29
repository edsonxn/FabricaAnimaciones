# -*- coding: utf-8 -*-
"""pasa las tomas dadas de tomas_b/ a tomas/ (json + su parte de _hud/_eventos2d); no toca las demás. python _pasa_b.py T3 T4"""
import json, os, shutil, sys
A = os.path.dirname(os.path.abspath(__file__)); a, b = os.path.join(A, "tomas"), os.path.join(A, "tomas_b"); J = lambda p: json.load(open(p, encoding="utf-8"))
if J(f"{a}/_lista.json") != J(f"{b}/_lista.json") or J(f"{a}/_ventanas.json") != J(f"{b}/_ventanas.json"): sys.exit("la lista o las ventanas cambiaron: revisar a mano")
for f in ("_hud.json", "_eventos2d.json"):
    x, y = J(f"{a}/{f}"), J(f"{b}/{f}")
    for t in sys.argv[1:]: x[t] = y[t]
    json.dump(x, open(f"{a}/{f}.tmp", "w", encoding="utf-8"), ensure_ascii=False, indent=1); os.replace(f"{a}/{f}.tmp", f"{a}/{f}")
for t in sys.argv[1:]: shutil.copy2(f"{b}/{t}.json", f"{a}/{t}.json"); print(t, "→ tomas/")
