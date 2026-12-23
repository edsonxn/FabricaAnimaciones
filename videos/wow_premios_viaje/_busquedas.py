# -*- coding: utf-8 -*-
"""busquedas.json desde _clips_por_escena.json → _por_frase (21-dic). Cada beat toma el tramo REVISADO de la frase que se ve
en él y lo corre para que lo revisado caiga en la parte visible (lo que no tapa una toma Atlas). Los beats tapados enteros
no necesitan clip propio: van a _tapados.json. Uso: python _busquedas.py [--escribe]"""
import json
import sys

sys.path[:0] = [".", "../../nucleo"]
import efectos as E

J = json.load(open("_clips_por_escena.json", encoding="utf-8"))
B = json.load(open("beats.json", encoding="utf-8"))
FR = [(f["key"], f["t0"], f["t1"]) for e in E._TL["escenas"] for f in e["frases"]]
CL = {}
for x in J["_por_frase"]:
    CL.setdefault(x["frase"], []).append(x)
# reservas también revisadas por el buscador (6 cuadros + detección de cortes): entran cuando el tramo principal se acaba
RES = {"p8_4": [("OgwM2uLpi7o", 120.6, 128.8)], "p8_0": [("QDFGXnFug4U", 46, 58)], "p8_5": [("9gufOEeYUZ4", 52, 65)],
       "p4_7": [("yIRW7QOjlJU", 404, 416)], "p5_1": [("vCHKzQob3aQ", 17, 26)], "p9_3": [("PW8sR753hqc", 28, 40)]}
PRIMERO = {"p8_4"}                                    # aquí la reserva es MEJOR (enseña la Luz de Elune usada)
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
    orden = fr + sorted((c for c in POOL if c.split("_")[0] == fr[0].split("_")[0] and c not in fr), key=lambda c: abs(T0[c] - v0))
    cand = [(k, x) for k in orden for x in POOL.get(k, [])]
    if L < 5:                                         # el tramo bueno se guarda para el hueco largo
        cand = [c for c in cand if c[1][0] != "OgwM2uLpi7o"] or cand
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
if "--escribe" in sys.argv:
    t = {b["id"]: b["t0"] for b in B}
    for q in tapados:                                 # tapado entero por Atlas: relleno local (copia del vecino), no se baja
        o = out[min((k for k in out if "_copia" not in out[k]), key=lambda k: abs(t[k] - t[q]))]
        out[q] = {"url": o["url"], "desde": o["desde"], "_copia": next(k for k, v in out.items() if v is o)}
    json.dump(dict(sorted(out.items())), open("busquedas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("bajar:", *[k for k, v in sorted(out.items()) if "_copia" not in v])
