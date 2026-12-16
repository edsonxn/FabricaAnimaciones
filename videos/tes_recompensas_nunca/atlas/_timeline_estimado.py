# -*- coding: utf-8 -*-
"""Línea de tiempo ESTIMADA (sin voz todavía): cada palabra del guion a ~2,6 palabras/s, pausa .45 s entre frases y
.9 s entre escenas. Solo para la PRUEBA del gancho (§R54); con la voz real manda ../timeline.json.
    python atlas/_timeline_estimado.py  → atlas/_timeline_estimado.json (mismo formato que timeline.json)"""
import importlib.util, json, os, re
AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("g", os.path.join(os.path.dirname(AQUI), "guion.py"))
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
t, out = .3, {"escenas": [], "_estimado": True}
for e in g.ESCENAS:
    fr = []
    for i, txt in enumerate(e["frases"]):
        txt = re.sub(r"\[[^\]]*\]", "", txt)
        ws, t0 = [], t
        for w in txt.split():
            ws.append({"w": w, "s": round(t, 3)}); t += max(.22, .385 * len(re.sub(r"\W", "", w)) / 5.5)
        fr.append({"key": f"{e['id']}_{i}", "t0": round(t0, 3), "t1": round(t, 3), "words": ws}); t += .45
    out["escenas"].append({"id": e["id"], "frases": fr}); t += .45
json.dump(out, open(os.path.join(AQUI, "_timeline_estimado.json"), "w", encoding="utf-8"), ensure_ascii=False)
print(f"total estimado {t:.0f} s = {t/60:.1f} min")
for e in out["escenas"]:
    print(f"  {e['id']:8} {e['frases'][0]['t0']:7.1f}")
