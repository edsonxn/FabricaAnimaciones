# -*- coding: utf-8 -*-
"""busquedas.json desde _clips_a.json + _clips_b.json (24-dic; copia de wow_premios_viaje). Cada beat toma el tramo REVISADO de la frase que se ve
en él y lo corre para que lo revisado caiga en la parte visible (lo que no tapa una toma Atlas). Los beats tapados enteros
no necesitan clip propio: van a _tapados.json. Uso: python _busquedas.py [--escribe]"""
import json
import sys

sys.path[:0] = [".", "../../nucleo"]
import efectos as E

import os
J = {"_por_frase": [x for a in ("_clips_a.json", "_clips_b.json") if os.path.exists(a) for x in (lambda d: d.get("_por_frase", d) if isinstance(d, dict) else d)(json.load(open(a, encoding="utf-8")))]}
B = json.load(open("beats.json", encoding="utf-8"))
FR = [(f["key"], f["t0"], f["t1"]) for e in E._TL["escenas"] for f in e["frases"]]
CL = {}
for x in J["_por_frase"]:
    CL.setdefault(x["frase"], []).append(x)
# reservas también revisadas por el buscador (6 cuadros + detección de cortes): entran cuando el tramo principal se acaba
RES = {}
for _a in ("_clips_a.json", "_clips_b.json"):          # reservas por escena: se cuelgan de TODAS las frases de su puesto
    if os.path.exists(_a):
        for _x in json.load(open(_a, encoding="utf-8")).get("_reserva", []):
            _e = str(_x.get("escena") or _x.get("puesto") or _x.get("frase", "")).split("_")[0]
            RES.setdefault("R" + _e, []).append([_x["id"], _x["desde"], _x["hasta"]])
PRIMERO = set()
POOL = {}
for k in list(CL) + [k for k in RES if k not in CL]:
    pr = [[x["id"], x["desde"], x["hasta"]] for x in CL.get(k, [])]
    rs = [list(x) for x in RES.get(k, [])]
    POOL[k] = rs + pr if k in PRIMERO else pr + rs
T0 = {f[0]: f[1] for f in FR}
out, tapados, avisos, retazos = {}, [], [], []
for i, b in enumerate(B):
    vis = [(b["t0"], b["t1"])]
    for a, z in E._HUECOS:
        vis = [y for p, q in vis for y in ([(p, q)] if q <= a or p >= z else [(p, min(q, a)), (max(p, z), q)]) if y[1] - y[0] > .02]
    v0, v1 = max(vis, key=lambda x: x[1] - x[0], default=(0, 0))
    if v1 - v0 <= .02:
        tapados.append(b["id"]); continue
    if v1 - v0 < .7:                                  # retazo: sigue el clip vecino, para que no parpadee otra imagen
        retazos.append((i, v0, v1)); continue
    L = v1 - v0
    fr = [f[0] for f in sorted(FR, key=lambda f: -(min(f[2], v1) - max(f[1], v0))) if min(f[2], v1) - max(f[1], v0) > .3] or [min(FR, key=lambda f: abs(f[1] - v0))[0]]
    orden = fr + sorted((c for c in POOL if c in T0 and c.split("_")[0] == fr[0].split("_")[0] and c not in fr), key=lambda c: abs(T0[c] - v0))
    orden += ["R" + fr[0].split("_")[0]]
    cand = [(k, x) for k in orden for x in POOL.get(k, [])]
    k, x = next(((k, x) for k, x in cand if x[2] - x[1] >= L - .3), None) or max(cand, key=lambda c: c[1][2] - c[1][1])
    if x[2] - x[1] < L - .3:
        avisos.append((b["id"], round(v0, 1), round(v1, 1), fr[0], f"CORTO: quedan {x[2] - x[1]:.1f} de {L:.1f} s ({x[0]})"))
    if k not in fr:
        avisos.append((b["id"], round(v0, 1), round(v1, 1), fr[0], f"prestado de {k} ({x[0]} {x[1]:.0f})"))
    out[b["id"]] = {"url": f"https://youtu.be/{x[0]}", "desde": round(max(0, x[1] - .4 - (v0 - b["t0"])), 1), "_ver": [round(v0, 2), round(v1, 2)], "_frase": fr[0]}
    x[1] = round(x[1] + L, 1)
for i, v0, v1 in retazos:
    b = B[i]
    v = B[i - 1] if v0 - b["t0"] < .05 and i else (B[i + 1] if i + 1 < len(B) else None)
    if v and v["id"] in out:
        o = out[v["id"]]
        out[b["id"]] = {"url": o["url"], "desde": round(max(0, o["desde"] + (b["t0"] - v["t0"])), 1), "_ver": [round(v0, 2), round(v1, 2)], "_frase": "retazo"}
    else:
        avisos.append((b["id"], round(v0, 1), round(v1, 1), "retazo", "sin vecino con clip")); tapados.append(b["id"])
out = dict(sorted(out.items()))
for a in avisos:
    print(*a)
print(len(B), "beats ·", len(out), "con clip ·", len(retazos), "retazos ·", len(tapados), "tapados ·", len(avisos), "avisos")
# fijados a mano con la timeline definitiva (24-dic 19:47): el barco va cuando la voz dice «en barco», no antes
for _k, (_v, _d) in {"scene-067": ("K40zffNF4Bw", 317.0), "scene-040": ("DlUji1WiXKI", 189.0), "scene-070": ("K40zffNF4Bw", 449.4), "scene-072": ("nZdaqiI5X-A", 5.6), "scene-068": ("CqG9L8_bY9g", 205.0)}.items():
    out[_k].update(url=f"https://youtu.be/{_v}", desde=_d)
# lo que tapa el Atlas no hace falta bajarlo: si lo ya bajado cubre la parte VISIBLE (corriendo ≤ 1.5 s), se usa eso (cortar rellena lo tapado)
_I = json.load(open("medios_crudos/indice.json", encoding="utf-8")) if os.path.exists("medios_crudos/indice.json") else []
for b in B:
    o = out.get(b["id"])
    if not o or o["_frase"] == "retazo":
        continue
    p, q = o["_ver"][0] - b["t0"], o["_ver"][1] - b["t0"]          # ventana visible dentro del plano
    c = [x for x in _I if x["video"] == o["url"][-11:] and x["b"] - x["a"] >= q - p + .3]
    n = min((min(max(o["desde"] + p, x["a"]), x["b"] - (q - p) - .3) - p for x in c), key=lambda d: abs(d - o["desde"]), default=None)
    if n is not None and .05 < abs(n - o["desde"]) <= 1.5 and n >= 0:
        print("corrido a lo bajado:", b["id"], o["desde"], "→", round(n, 1)); o["desde"] = round(n, 1)
if "--escribe" in sys.argv:
    t = {b["id"]: b["t0"] for b in B}
    for q in tapados:                                 # tapado entero por Atlas: relleno local (copia del vecino), no se baja
        o = out[min((k for k in out if "_copia" not in out[k]), key=lambda k: abs(t[k] - t[q]))]
        out[q] = {"url": o["url"], "desde": o["desde"], "_copia": next(k for k, v in out.items() if v is o)}
    json.dump(dict(sorted(out.items())), open("busquedas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("bajar:", *[k for k, v in sorted(out.items()) if "_copia" not in v])
