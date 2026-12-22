# Tiempos ESTIMADOS (sin voz) para diseñar las escenas; los pisa codigo/tiempos.py con la voz real.
import json, os, sys, re
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(A)); import guion
t, F, E = 0.0, {}, {}
for ie, e in enumerate(guion.ESCENAS):
    t += e.get("pre", .5 if ie else 0); a = t
    for i, f in enumerate(e["frases"]):
        t0, P = t, []
        for p in f.split():
            q = re.sub(r"[.,:;¿?¡!«»…]", "", p); d = .1 + .055 * len(q); P.append([q, round(t, 3), round(t + d, 3)]); t += d + (.28 if p[-1] in ".:?" else .12 if p[-1] == "," else 0)
        F[f"{e['id']}_{i}"] = dict(t0=round(t0, 3), t1=round(t, 3), palabras=P); t += .3
    t -= .3; E[e["id"]] = [round(a, 3), round(t, 3)]
json.dump(dict(frases=F, escenas=E, dur=round(t, 2)), open(os.path.join(A, "tiempos.json"), "w", encoding="utf-8"), ensure_ascii=False); print({k: v[0] for k, v in E.items()}, round(t, 1))
