# -*- coding: utf-8 -*-
"""beats.json por FRASE (29-dic-2026): cada frase del guion estrena su clip justo cuando empieza (así el clip nunca se queda en el puesto
anterior). Frases < 2.6 s se juntan con la siguiente (salvo la del número); las de > 9.5 s se parten en su pausa. Correr en vez de `fab.py beats`."""
import json, math, os, shutil, sys
sys.path.insert(0, os.path.abspath("../../nucleo")); sys.path.insert(0, ".")
import secuencia as S
import _escribir_busquedas as B
tl = json.load(open("timeline.json", encoding="utf-8"))
pal, total = S._palabras(tl), float(tl["total"])
tr = []                                             # (t0, t1, clave)
for i, e in enumerate(tl["escenas"]):
    fr = e["frases"]
    sig = float(tl["escenas"][i + 1]["frases"][0]["t0"]) - .22 if i + 1 < len(tl["escenas"]) else total
    ini = [float(f["t0"]) - (.22 if j == 0 else .14) for j, f in enumerate(fr)]
    for j, f in enumerate(fr):
        fin = ini[j + 1] if j + 1 < len(fr) else sig
        if j == len(fr) - 1 and (e["id"], "post") in B.F and sig - float(f["t1"]) > 5:
            m = float(f["t1"]) + .25
            tr += [(ini[j], m, (e["id"], j)), (m, sig, (e["id"], "post"))]
        else:
            tr.append((ini[j], fin, (e["id"], j)))
tr[0] = (0.0,) + tr[0][1:]
jun = []
for a, b, k in tr:                                  # junta las cortas con la que sigue (o con la anterior al final de la escena)
    if jun and jun[-1][2][0] == k[0] and jun[-1][1] - jun[-1][0] < 2.6 and jun[-1][2][1] != 0:
        jun[-1] = (jun[-1][0], b, k)
    elif jun and jun[-1][2][0] == k[0] and b - a < 2.0 and k[1] != "post":
        jun[-1] = (jun[-1][0], b, jun[-1][2])
    else:
        jun.append((a, b, k))
out = []
for a, b, k in jun:
    d = b - a
    n = 1 if d <= 9.5 else max(2, math.ceil(d / 9.0))
    ts = [a] + (S._cortes(pal, a, b, d / n) if n > 1 else []) + [b]
    for q in range(len(ts) - 1):
        x, y = ts[q], ts[q + 1]
        out.append(dict(id=f"scene-{len(out) + 1:03d}", t0=round(x, 3), t1=round(y, 3), tipo="video", clip_s=8, clave=list(k), parte=q, sal=round(x - a, 2),
                        texto=" ".join(p["w"] for p in pal if x - .13 <= p["s"] < y - .13)))
out[-1]["t1"] = total
json.dump(out, open("beats.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
shutil.copyfile("timeline.json", "timeline_beats.json")
ds = [x["t1"] - x["t0"] for x in out]
print(len(out), "beats", round(min(ds), 1), round(sum(ds) / len(ds), 1), round(max(ds), 1), "| cortos:", [(x["id"], round(x["t1"] - x["t0"], 1)) for x in out if x["t1"] - x["t0"] < 2.6])
