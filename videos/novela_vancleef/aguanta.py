# -*- coding: utf-8 -*-
"""¿Aguantan las tomas si cambian las voces? python aguanta.py [real] → rehace las 8 escenas en toma_prueba/ con duraciones movidas (o con las de ahora: real) y avisa:
rutas que van para atrás en el tiempo, gente a más de 4.6 yd/s (carrera), saltos entre tramos y planos de < .7 o > 4.2 s. No toca toma/."""
import os, sys, json, math, io, contextlib, random
os.environ["SAL"] = "toma_prueba"; import cine_v as C, comun1; from libreto import E
ESC = ["sopa", "asamblea", "cien", "obra", "carta", "despedida", "encargo", "escolta"]; V0 = {k: dict(v) for k, v in C.V.items()}
def mueve(f):
    t = 0.
    for k in ESC:
        ini = t; t += E[k]["entra"]
        for l in E[k]["lineas"]: q = f(l[1], l[0]); C.V[l[0]] = dict(V0[l[0]], dur=round(V0[l[0]]["dur"] * q, 3)); C.T[l[0]] = round(t, 2); t += C.V[l[0]]["dur"] + l[3]
        t = round((t + E[k]["sale"]) * 30) / 30; C.S[k] = [round(ini, 3), round(t, 3)]
def revisa(n):
    D = json.load(open(f"toma_prueba/{n}.json", encoding="utf8")); a0 = D["de"]; o = []; mundo = next(c for c in D["capas"] if c["tipo"] == "mundo")["marco"]; esc = mundo[1] - mundo[0]
    for c in D["capas"]:
        if c["tipo"] != "actor": continue
        K = []
        for q in c["tramos"]:
            k = q.get("camina") or [[q["de"], q["u"], q["v"]]]; w = max(q["de"], a0 - 1)
            if K and w < K[-1][3] - .02: o.append(f"{c['id']} tramo desordenado en +{w - a0:.1f}")
            for a, b in zip(k, k[1:]):
                if b[0] <= a[0]: o.append(f"{c['id']} ruta para atrás en +{a[0] - a0:.1f} ({b[0] - a[0]:.2f} s)"); continue
                v = math.hypot(b[1] - a[1], b[2] - a[2]) * ES[n] / (b[0] - a[0])
                if v > 4.6: o.append(f"{c['id']} a {v:.1f} yd/s en +{a[0] - a0:.1f}")
            if K and math.hypot(k[0][1] - K[-1][1], k[0][2] - K[-1][2]) * ES[n] > .25 and w > a0: o.append(f"{c['id']} salta {math.hypot(k[0][1] - K[-1][1], k[0][2] - K[-1][2]) * ES[n]:.1f} yd en +{w - a0:.1f}")
            if K and q.get("camina") and K[-1][0] > k[0][0] + .02: o.append(f"{c['id']} arranca antes de llegar en +{k[0][0] - a0:.1f}")
            K.append([k[-1][0], k[-1][1], k[-1][2], q["de"]])
    return o
ES = {}; e0 = comun1.escena
def escena(l, *a, **k): e = e0(l, *a, **k); (x0, y0), (x1, _) = e.uv(0, 0), e.uv(1, 0); ES[ACT[0]] = 1 / math.hypot(x1 - x0, _ - y0); return e
comun1.escena = escena; ACT = [None]; import actos_p1 as P
CASOS = dict(real=lambda q, l: 1.) if "real" in sys.argv else dict(igual=lambda q, l: 1., cortas=lambda q, l: .75, largas=lambda q, l: 1.35, **{f"azar{i}": (lambda r: lambda q, l: r.uniform(.72, 1.4))(random.Random(i)) for i in range(3)})
for caso, f in CASOS.items():
    mueve(f) if caso != "real" else None; print("==", caso)
    for n in ESC:
        ACT[0] = n; b = io.StringIO()
        try:
            with contextlib.redirect_stdout(b): getattr(P, n)()
            o = [x.strip() for x in b.getvalue().splitlines() if "dura" in x] + revisa(n)
        except Exception as x: o = ["REVIENTA " + repr(x)]
        [print("  ", n + ":", x.replace(n + ": ", "")) for x in o]
