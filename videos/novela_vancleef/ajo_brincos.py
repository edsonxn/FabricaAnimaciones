# -*- coding: utf-8 -*-
"""Ajolote, 27-dic: lo que `cuerpos.py` y `pisadas.py` NO miran. CPU, segundos: python -X utf8 ajo_brincos.py [escenas] [--todo]
Lee toma/<escena>.json y la medición toma/_cuerpos_<escena>.json (15 instantes por segundo; la hace cuerpos.py). Tiempos relativos, a la vista:
  OBJETO   una cosa aparece, desaparece o salta de lugar a media toma (sin corte de cámara)
  TAPA     mano o antebrazo delante de la cara (basta un instante si es el del plano)
  ALTA     mano por encima de la frente en plano cercano (el «gancho»): bien si saluda o golpea, mal si solo platica
  TROMPO   el torso gira más de 80° en 0.33 s
  RESORTE  la cadera sube o baja más de 0.25 yd en 0.2 s (sentarse, pararse, agacharse)
El aviso dice DÓNDE mirar; se confirma en tira."""
import collections, json, math, os, re, sys, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); TODO = "--todo" in sys.argv
TODAS = "sopa asamblea cien obra carta despedida encargo escolta".split()
nom = lambda g: os.path.basename(g)[:-4]
fam = lambda g: {"sobre": "carta", "hoja": "carta"}.get(re.split(r"_", nom(g))[0], re.split(r"_", nom(g))[0])
def grupos(I, h=2):
    g = []
    for i in I:
        if g and i - g[-1][-1] <= h: g[-1].append(i)
        else: g.append([i])
    return g
def revisa(n):
    import prev
    q = prev.Toma(n); e = q.D; L = json.load(open(f"{A}/toma/_cuerpos_{n}.json", encoding="utf8")); T = np.array([x[0] for x in L]); dt = float(np.median(np.diff(T))); t0 = e["de"]; o = []
    PL = q.L; pl = lambda t: max([i for i, p in enumerate(PL) if p["de"] <= t + 1e-6] or [0]); cortes = [p["de"] for p in PL]; K = [pl(t) for t in T]; ac = {c["id"]: c for c in e["capas"] if c["tipo"] == "actor"}
    vie = f"{A}/toma/{n}.json"; aviso = " (OJO: la medición es más vieja que la toma)" if os.path.getmtime(vie) > os.path.getmtime(f"{A}/toma/_cuerpos_{n}.json") else ""
    en = lambda t: int(np.clip(np.searchsorted(T, t), 0, len(T) - 1))
    def hueso(i, k, id):
        m = L[i][1]["o"].get(id); return np.array(m["p"][k]) if m and k in m["p"] else None
    def cuadro(t, p):
        """¿el punto se ve en el cuadro? (sin mirar si algo lo tapa)"""
        if p is None: return False
        c, m, f = q.camara(pl(t), t); c, m = np.array(c, float), np.array(m, float); z = (m - c) / np.linalg.norm(m - c); r = np.cross(z, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, z); v = p - c; d = v @ z; h = math.tan(math.radians(f / 2))
        return .05 < d < 12 and abs(v @ r) < d * h * 16 / 9 and abs(v @ u) < d * h
    # OBJETO
    S = []
    for id, c in ac.items():
        for z in [z for z in c.get("lleva") or [] if "gltf" in z]:
            ma = (z.get("agarra") or {}).get("mano") or ("L" if str(z.get("hueso", "")).endswith("L") else "R"); k = "m" + ma if "agarra" in z or "Hand" in str(z.get("hueso", "")) else "pecho"
            S.append((fam(z["gltf"]), z.get("de", -1e9), z.get("a", 1e9), f"{id} ({k})", lambda i, id=id, k=k: hueso(i, k, id)))
    for z in q.ad: x, y = q.X(z["u"], z["v"]); S.append((fam(z["gltf"]), z.get("de", -1e9), z.get("a", 1e9), nom(z["gltf"]) + " puesto", lambda i, p=np.array([x, z["yg"], y]): p))
    ev = collections.defaultdict(lambda: ([], []))
    for f, a, b, d, p in S:
        if b <= a: continue
        for t, s in ((a, 1), (b, 0)):
            if t0 + .05 < t < e["a"] - .05: ev[round(t, 2), f][s].append((d, p))
    for (t, f), (sal, ent) in sorted(ev.items()):
        if min(abs(t - c) for c in cortes) < .05 and not TODO: continue
        i = en(t); an = [(d, p(max(0, i - 1))) for d, p in sal]; de = [(d, p(i)) for d, p in ent]
        for d, p in de:
            j = min(an, key=lambda x: np.linalg.norm(x[1] - p) if x[1] is not None and p is not None else 9, default=None)
            if j is None or j[1] is None or p is None:
                if cuadro(t, p): o.append((t, t, pl(t), f, "OBJETO", f"aparece: {d}"))
            else:
                an.remove(j); g = np.linalg.norm(j[1] - p)
                if g > .3 and (cuadro(t, p) or cuadro(t, j[1])): o.append((t, t, pl(t), f, "OBJETO", f"salta {g:.2f} yd: {j[0]} → {d}"))
        for d, p in an:
            if cuadro(t, p): o.append((t, t, pl(t), f, "OBJETO", f"desaparece: {d}"))
    # CUERPOS
    for id, c in ac.items():
        M = [x[1]["o"].get(id) for x in L]; esc = c.get("altoYd", 2) / 2.05; H = []; Y = []; C = []
        for i, m in enumerate(M):
            if not m: H.append(0); Y.append(np.nan); C.append(np.nan); continue
            P, s = m["p"], m["s"]; cam = np.array(L[i][1]["c"]); cab = np.array(P["cab"]) + [0, .1 * esc, 0]; v = np.linalg.norm(cab - cam); ta = 0
            f = q.camara(K[i], T[i])[2]; r = .105 * esc / (v * math.tan(math.radians(f / 2))); vis = s["cab"][2] and abs(s["cab"][0]) < 1 and abs(s["cab"][1]) < 1.05 and v < 9
            # la cara mira a cámara: de espaldas no importa
            hl, hr = P.get("hL"), P.get("hR")
            if hl and hr:
                w = np.array(hr) - np.array(hl); w[1] = 0; fr = np.cross([0, 1, 0], w); Y.append(math.atan2(w[2], w[0]))
                ca = (cam - cab) * [1, 0, 1]; ok = abs(fr @ ca) > .35 * np.linalg.norm(fr) * np.linalg.norm(ca)
            else: Y.append(np.nan); ok = False
            if vis and ok:
                cx, cy = s["cab"][0] * 16 / 9, s["cab"][1] + .1 * esc / (v * math.tan(math.radians(f / 2)))
                for l in "LR":
                    if "m" + l not in s or "c" + l not in s or not s["m" + l][2]: continue
                    a = np.array([s["c" + l][0] * 16 / 9, s["c" + l][1]]); b = np.array([s.get("d" + l, s["m" + l])[0] * 16 / 9, s.get("d" + l, s["m" + l])[1]]); z = b - a; k = np.clip(((np.array([cx, cy]) - a) @ z) / max(z @ z, 1e-9), 0, 1); p3 = np.array(P["c" + l]) + k * (np.array(P["m" + l]) - np.array(P["c" + l]))
                    if np.linalg.norm(a + k * z - [cx, cy]) < r * .9 and np.linalg.norm(p3 - cam) < v - .05: ta = 1
            H.append(ta); C.append(P["cad"][1])
        nv = lambda i: M[i] and M[i]["s"]["pecho"][2] and abs(M[i]["s"]["pecho"][0]) < 1 and abs(M[i]["s"]["pecho"][1]) < 1.2 and np.linalg.norm(np.array(M[i]["p"]["pecho"]) - L[i][1]["c"]) < 14
        for g in grupos([i for i, h in enumerate(H) if h], 1):
            if len(g) >= 3 or PL[K[g[0]]].get("a") == id: o.append((T[g[0]], T[g[-1]], K[g[0]], id, "TAPA", f"{len(g) * dt:.1f} s" + ("" if PL[K[g[0]]].get("a") == id else " (no es el del plano)")))
        AL = [i for i, m in enumerate(M) if m and m["s"]["cab"][2] and abs(m["s"]["cab"][0]) < 1 and abs(m["s"]["cab"][1]) < 1 and np.linalg.norm(np.array(m["p"]["cab"]) - L[i][1]["c"]) < 3.5 and any(m["p"]["m" + l][1] > m["p"]["cab"][1] + .12 * esc and abs(m["s"]["m" + l][0]) < 1 for l in "LR" if "m" + l in m["p"])]
        for g in grupos(AL, 1):
            if len(g) >= 2: o.append((T[g[0]], T[g[-1]], K[g[0]], id, "ALTA", f"mano arriba de la frente {len(g) * dt:.1f} s"))
        ok = lambda i, d: i >= d and K[i] == K[i - d] and nv(i) and nv(i - d)
        G = [i for i in range(len(T)) if ok(i, 5) and abs(math.remainder(Y[i] - Y[i - 5], 2 * math.pi)) > math.radians(80)]
        for g in grupos(G): o.append((T[g[0] - 5], T[g[-1]], K[g[0]], id, "TROMPO", f"{max(abs(math.degrees(math.remainder(Y[i] - Y[i - 5], 2 * math.pi))) for i in g):.0f}° en 0.33 s"))
        R = [i for i in range(len(T)) if ok(i, 3) and abs(C[i] - C[i - 3]) > .25 * esc]
        for g in grupos(R): m = max((abs(C[i] - C[i - 3]) for i in g)); o.append((T[g[0] - 3], T[g[-1]], K[g[0]], id, "RESORTE", f"cadera {m:.2f} yd en 0.2 s"))
    print(f"{n}: {len(o)} avisos{aviso}")
    for a, b, k, id, que, d in sorted(o): print(f"   p{k:<2} +{a - t0:5.1f}{'' if b == a else f' a +{b - t0:5.1f}':10} {id:9} {que:8} {d}")
    return o
if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8", errors="replace")
    for n in [x for x in sys.argv[1:] if not x.startswith("--")] or TODAS:
        if os.path.exists(f"{A}/toma/_cuerpos_{n}.json"): revisa(n)
        else: print(n, "sin medir: correr cuerpos.py")
