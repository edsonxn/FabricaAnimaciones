# -*- coding: utf-8 -*-
"""Objetos que cambian pegados a un corte: python corte_objetos.py [escena …] (sin navegador)
Cada «lleva» y cada adorno con hora: compara el primer cuadro en que cambia con el primer cuadro del plano. Avisa si el cambio cae 1-6 cuadros después o antes del corte (se ve brincar),
si pasa a medio plano con el objeto en cuadro, o si en el corte algo desaparece/aparece sin relevo y la mano (o el sitio) está en cuadro en los dos lados."""
import bisect, json, math, os, sys
import prev
TOD = "sopa asamblea cien obra carta despedida encargo escolta cena canon ropero papi camino cocina tomas sopa2".split()
HU = {"HandR": "mR", "HandL": "mL", "SpineUp": "pecho", "Head": "cab"}
def vista(P, i, t, p):
    C, M, fov = P.camara(i, t)[:3]; F = [m - c for m, c in zip(M, C)]; n = math.hypot(*F); F = [v / n for v in F]; r = [-F[2], 0, F[0]]; n = math.hypot(*r) or 1; r = [v / n for v in r]; u = [r[1] * F[2] - r[2] * F[1], r[2] * F[0] - r[0] * F[2], r[0] * F[1] - r[1] * F[0]]
    d = [a - b for a, b in zip(p, C)]; w = sum(a * b for a, b in zip(d, F))
    if w < .05: return None
    q = w * math.tan(math.radians(fov / 2)); return sum(a * b for a, b in zip(d, r)) / q * 9 / 16, sum(a * b for a, b in zip(d, u)) / q, w
def corre(n):
    P = prev.Toma(n); D = P.D; de, a, fps = D["de"], D["a"], D["fps"]; cua = lambda t: math.ceil((t - de) * fps - 1e-4); N = cua(a); L = P.L; CO = [max(0, cua(p["de"])) for p in L]
    J = json.load(open(f"toma/_cuerpos_{n}.json", encoding="utf8")); Q = {round((x[0] - de) * fps): x[1]["o"] for x in J}; ks = sorted(Q)
    y0 = sorted(x[1]["c"][1] - P.camara(max(0, bisect.bisect([p["de"] for p in L], x[0]) - 1), x[0])[0][1] for x in J[::7]); y0 = y0[len(y0) // 2]
    def cuerpo(id, f):
        if not ks: return {}
        j = min(range(max(0, bisect.bisect(ks, f) - 2), min(len(ks), bisect.bisect(ks, f) + 2)), key=lambda k: abs(ks[k] - f)); return Q[ks[j]].get(id) or {}
    plano = lambda f: bisect.bisect(CO, f) - 1
    ev = []      # (cuadro, nombre, dueño, «+»|«-», función que dice si está en cuadro en f)
    for c in D["capas"]:
        for q in c.get("lleva") or []:
            hu = HU.get(q.get("hueso") or ("Hand" + ((q.get("agarra") or {}).get("mano") or "R")), "mR")
            def ve(f, c=c, hu=hu):
                p = cuerpo(c["id"], f).get("p", {}).get(hu)
                if not p: return None
                return vista(P, plano(f), de + f / fps, (p[0], p[1] - y0, p[2]))
            for w, s in (("de", "+"), ("a", "-")):
                if w in q and 0 < cua(q[w]) < N: ev.append((cua(q[w]), str(q.get("gltf") or list(q)[:3]).split("/")[-1].replace(".glb", ""), c["id"], s, ve))
        if c.get("tipo") == "adornos":
            for q in c["lista"]:
                x = ((q["u"] - .5) * 460, q["yg"], (q["v"] - .5) * 460)
                for w, s in (("de", "+"), ("a", "-")):
                    if w in q and 0 < cua(q[w]) < N: ev.append((cua(q[w]), str(q.get("gltf") or list(q)[:3]).split("/")[-1].replace(".glb", ""), "(puesto)", s, lambda f, x=x: vista(P, plano(f), de + f / fps, x)))
        if c.get("tipo") == "movil":
            for w, s in (("de", "+"), ("a", "-")):
                if w in c and 0 < cua(c[w]) < N: ev.append((cua(c[w]), str(c.get("gltf")).split("/")[-1].replace(".glb", ""), "(movil)", s, None))
    ev.sort(key=lambda e: e[0]); M = []
    for f, g, o, s, ve in ev:
        i = min(range(len(CO)), key=lambda k: abs(CO[k] - f)); k = f - CO[i]; den = lambda v: v is not None and abs(v[0]) < 1.05 and -1.15 < v[1] < 1.05
        try: A, B = (den(ve(f - 1)), den(ve(f))) if ve else (None, None)
        except KeyError: A = B = None
        rel = [h[1] + "·" + h[2] for h in ev if abs(h[0] - f) <= 2 and h[3] != s]
        t = "TARDE" if 0 < k <= 8 else "ANTES" if -8 <= k < 0 else "corte" if k == 0 else "medio"
        M.append((t, f, k, s + g, o, "vis" if A else "no", "vis" if B else "no", ",".join(rel) or "SIN RELEVO"))
    return M
if __name__ == "__main__":
    for n in sys.argv[1:] or TOD:
        print("==", n)
        for t, f, k, g, o, A, B, r in corre(n):
            malo = (t == "TARDE" and B == "vis") or (t == "ANTES" and A == "vis") or (t == "medio" and "vis" in (A, B) and "SIN" in r) or (t == "corte" and (A, B) == ("vis", "vis") and "SIN" in r)
            if malo: print(f"  {t:6} +{f/30:6.2f} (cuadro {f}, {k:+d} del corte) {g:22} {o:10} antes {A:3} después {B:3} {r}")
