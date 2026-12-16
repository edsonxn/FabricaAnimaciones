# -*- coding: utf-8 -*-
"""timeline PROVISIONAL (2,5 palabras/s) a partir de guion.py, SOLO para probar tomas antes de que exista timeline.json.
tomas.py lo usa si falta timeline.json y lo avisa; nunca se entrega nada medido con esto."""
import importlib.util, os, re
V = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def hacer(wps=2.5, hueco=.45, entre=1.2):
    sp = importlib.util.spec_from_file_location("g", os.path.join(V, "guion.py")); g = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(g)
    t, esc = .55, []
    for e in g.ESCENAS:
        fr = []
        e0 = t
        for i, txt in enumerate(e["frases"]):
            txt = re.sub(r"\[[^\]]*\]\s*", "", txt).strip()
            ws, t0 = [], t
            for w in txt.split():
                d = max(.16, len(w) / 6.5 / wps * 1.0 + .12)
                ws.append({"w": w, "s": round(t, 3), "e": round(t + d * .9, 3)}); t += d
                if w[-1] in ".,;:": t += .18
            fr.append({"key": f"{e['id']}_{i}", "texto": txt, "t0": round(t0, 3), "t1": round(t, 3), "words": ws}); t += hueco
        esc.append({"id": e["id"], "t0": round(e0, 3), "t1": round(t, 3), "frases": fr}); t += entre
    return {"escenas": esc, "total": round(t, 3), "provisional": True}

if __name__ == "__main__":
    tl = hacer(); print(tl["total"], [(e["id"], e["t0"]) for e in tl["escenas"]][:8])
