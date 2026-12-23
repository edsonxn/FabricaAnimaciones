# -*- coding: utf-8 -*-
"""Pruebas de los escenarios vestidos sin tocar las tomas de dirección: copia toma3/<n>.json a toma_aj/ con el escenario de set_v/ y el cielo oscuro.
python toma_aj.py <n>… [--vacia i,j,k] [--viejo] [--alto 720]
  --vacia: sin actores, con las cámaras de los planos i,j,k (un segundo cada uno) · --viejo: escenario y cielo de antes (para comparar)"""
import json, os, sys, copy
from cam_aj import camaras, A0
CIELO = dict(                                                       # arriba, horizonte, bajo el horizonte, nubes, color de nube, niebla, fondo
    ocaso=("#121a34", "#333f63", "#1a2138", .6, "#37426a", "#28335a", "#161c30"),
    noche=("#0a1022", "#26304f", "#121828", .5, "#2a355a", "#2c3a62", "#0e1424"),
    amanecer=("#4a5667", "#7d8890", "#4d565e", .85, "#5d6873", "#5b6672", "#4c5660"))
MODO = {**{n: "ocaso" for n in "choza1 choza2 choza4 plaza puesto".split()}, **{n: "noche" for n in "choza3 choza5 choza6 taller tumba batalla lecciones camino encuentro cementerio alcaldia alcaldia2".split()}, **{n: "amanecer" for n in "final vela alcaldia3 alcaldia4 despacho".split()}}
def cielo(d, modo, n=""):
    a, h, b, k, nc, ni, fo = CIELO[modo]; d["fondo"] = fo
    for c in d["capas"]:
        if c["tipo"] == "ambiente": c["cielo"] = dict(arriba=a, horizonte=h, abajo=b, nubes=k, nubeColor=nc)
        if c["tipo"] == "pro" and "/choza" in next(q for q in d["capas"] if q["tipo"] == "mundo")["gltf"]: c.setdefault("niebla", dict(densidad=.01, base=3.6, alto=3, rayo="#ffcf9a", rayos=.2, horizonte=.8, max=70, grumos=.7, g=.5))      # la noche azul que se ve por la puerta
        if c["tipo"] == "pro" and "niebla" in c: c["niebla"].update(color=ni, colorNoche=ni); c["niebla"]["densidad"] = max(c["niebla"]["densidad"], (.016 if n in ("plaza", "final") else dict(ocaso=.03, noche=.034, amanecer=.02)[modo])) if "/choza" not in next(q for q in d["capas"] if q["tipo"] == "mundo")["gltf"] else (.03 if n == "tumba" else .016)
def hace(n, planos=None, viejo=False, alto=None):
    d = json.load(open(f"{A0}/toma3/{n}.json", encoding="utf8")); mu = next(c for c in d["capas"] if c["tipo"] == "mundo"); sal = ("viejo_" if viejo else "") + ("v_" if planos is not None else "") + n
    if not viejo:
        if os.path.exists(f"{A0}/set_v/" + os.path.basename(mu["gltf"])): mu["gltf"] = mu["gltf"].replace("/set/", "/set_v/")
        cielo(d, MODO[n], n)
    if alto: d["alto"], d["ancho"] = alto, alto * 16 // 9
    if planos is not None:
        x0, x1, z0, z1 = mu["marco"]; L = d["capas"][-1]["lista"]; R = {c["i"]: c for c in camaras(n)}; import numpy as np, math; N = []; lz = d["capas"][-1].get("luz")
        for k, i in enumerate(planos or sorted(R)):
            if i not in R: continue
            c = R[i]; v = c["cam"] - c["mira"]; l = float(np.linalg.norm(v)); q = dict(u=(c["mira"][0] - x0) / (x1 - x0), v=(c["mira"][2] - z0) / (z1 - z0), yg=float(c["mira"][1]), dist=l, incl=math.degrees(math.asin(v[1] / l)), giro=math.degrees(math.atan2(v[0], v[2])), fov=c["fov"]); N.append(dict(de=len(N) + .01667, libre=q, **({"luz": L[i]["luz"]} if "luz" in L[i] else {})))
        d["capas"][-1]["lista"] = N; d["de"], d["a"] = 0, len(N); d["capas"] = [c for c in d["capas"] if c["tipo"] not in ("actor", "hilo", "sombra_viva", "chispazo", "madeja", "fogata")]
        for c in d["capas"]:
            if c["tipo"] == "adornos": c["lista"] = [x for x in c["lista"] if os.path.exists(A0 + "/../.." + x["gltf"]) and "de" not in x]
            for q in ("de", "a"): c.pop(q, None) if c["tipo"] != "planos" else None
    os.makedirs(f"{A0}/toma_aj", exist_ok=True); json.dump(d, open(f"{A0}/toma_aj/{sal}.json", "w", encoding="utf8"), ensure_ascii=False); return sal, (len(d["capas"][-1]["lista"]) if planos is not None else 0)
if __name__ == "__main__":
    a = sys.argv[1:]; P = None; v = "--viejo" in a; al = int(a[a.index("--alto") + 1]) if "--alto" in a else None
    if "--vacia" in a: x = a[a.index("--vacia") + 1:]; P = [int(i) for i in x[0].split(",")] if x and x[0][0].isdigit() else []
    for n in a:
        if n.startswith("--") or n[0].isdigit(): break
        print(*hace(n, P, v, al))
