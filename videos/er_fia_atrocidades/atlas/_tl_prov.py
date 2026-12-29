# -*- coding: utf-8 -*-
"""timeline PROVISIONAL desde guion.py (15,2 caracteres/s): _pruebas/timeline_prov.json. Solo para diseñar; manda ../timeline.json."""
import importlib.util, json, os, re
A = os.path.dirname(os.path.abspath(__file__)); s = importlib.util.spec_from_file_location("g", os.path.join(A, "..", "guion.py")); g = importlib.util.module_from_spec(s); s.loader.exec_module(g)
t = 0; out = []
for e in g.ESCENAS:
    t += e.get("pre", 0); fs = []; e0 = t
    for i, f in enumerate(e["frases"]):
        t0 = t; ws = []
        for w in re.findall(r"\[[^\]]*\]|\S+", f):
            if w[0] == "[": t += 1.2 if "long" in w else .55; continue
            d = (len(w) + 1) / 15.2; ws.append(dict(w=w, s=round(t, 3), e=round(t + d - .03, 3))); t += d + (.28 if w[-1] in ".?:" else .12 if w[-1] == "," else 0)
        fs.append(dict(key=f"{e['id']}_{i}", texto=f, t0=round(t0, 3), t1=round(t, 3), words=ws)); t += .35
    t += e.get("post", .3); out.append(dict(id=e["id"], t0=round(e0, 3), t1=round(t, 3), frases=fs))
json.dump(dict(escenas=out, total=round(t, 2)), open(os.path.join(A, "_pruebas", "timeline_prov.json"), "w", encoding="utf-8"), ensure_ascii=False); print(round(t, 1), "s")
for k in ("introb_1", "introb_3", "p5_1", "p5b_3", "p4_1", "p4b_3", "p3_1", "p3_6"):
    f = next(f for e in out for f in e["frases"] if f["key"] == k); print(k, f["t0"], f["t1"], f"{f['t0'] / t:.0%}")
