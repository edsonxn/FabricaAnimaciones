# -*- coding: utf-8 -*-
"""Cámaras y gente de una toma ya escrita, en yardas (réplica aproximada de `ojo` de capas_ermitano.js, sin huesos): sirve para revisar que el
relleno no tape a nadie y para sacar pruebas del escenario vacío.
  python cam_aj.py tapa <set_v/x.glb> <toma>…      qué piezas de relleno se meten entre la cámara y la gente, o quedan pegadas al lente
  camaras(toma) → [dict(t, i, tipo, cam, mira, fov, gente=[(id, cabeza, pecho)])]"""
import json, math, sys, os, numpy as np
A0 = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A0, os.path.join(A0, "../../nucleo/atlas3d")]
def gira(v, g): c, s = math.cos(math.radians(g)), math.sin(math.radians(g)); return np.array([v[0] * c + v[2] * s, v[1], -v[0] * s + v[2] * c])
def camaras(n, carpeta="toma3", en=.6):
    d = json.load(open(f"{A0}/{carpeta}/{n}.json", encoding="utf8")); mu = next(c for c in d["capas"] if c["tipo"] == "mundo"); x0, x1, z0, z1 = mu["marco"]; xz = lambda u, v: (x0 + u * (x1 - x0), z0 + v * (z1 - z0)); G = {c["id"]: c for c in d["capas"] if c["tipo"] == "actor"}; L = d["capas"][-1]["lista"]; R = []
    def tramo(a, t): q = a["tramos"][0]; [q := m for m in a["tramos"] if t >= m["de"]]; return q
    def pos(k, t):
        a = G[k]; q = tramo(a, t)
        if "camina" in q: c = q["camina"]; x, z = xz(np.interp(t, [p[0] for p in c], [p[1] for p in c]), np.interp(t, [p[0] for p in c], [p[2] for p in c]))
        else: x, z = xz(q["u"], q["v"])
        return np.array([x, q.get("yg", a.get("yg", 0)), z])
    def alto(k, t): r = tramo(G[k], t).get("reposo", ""); return G[k].get("altoYd", 1.9) * (.76 if "Sit" in r else .7 if "Kneel" in r else 1)
    def frente(k, t):
        q = tramo(G[k], t); p = pos(k, t)
        if "camina" in q: e = pos(k, t + .2) - pos(k, t - .2)
        else: e = np.zeros(3)
        if np.hypot(e[0], e[2]) < .02: m = q.get("mira"); e = np.array([math.sin(math.radians(m)), 0, math.cos(math.radians(m))]) + p if isinstance(m, (int, float)) else (pos(m, t) if isinstance(m, str) and m in G else np.array([xz(*m[:2])[0], 0, xz(*m[:2])[1]]) if m and not isinstance(m, str) else p + [0, 0, 1]); e = e - p
        e[1] = 0; return e / max(np.linalg.norm(e), 1e-6)
    for i, p in enumerate(L):
        t0 = max(p["de"], d["de"]); t1 = min(L[i + 1]["de"] if i + 1 < len(L) else d["a"], d["a"])
        if t1 <= d["de"] or t0 >= d["a"]: continue
        t = t0 + (t1 - t0) * en; h = p.get("hasta", {}); N = lambda q, df: (p.get(q, df) + (h.get(q, p.get(q, df)) - p.get(q, df)) * en); ge = [(k, pos(k, t) + [0, alto(k, t) * .9, 0], pos(k, t) + [0, alto(k, t) * .6, 0]) for k in G]
        if "libre" in p:
            q = p["libre"]; w = {k: v + (h.get(k, v) - v) * en for k, v in q.items()}; x, z = xz(w["u"], w["v"]); mira = np.array([x, w.get("yg", 0), z]); a, b = math.radians(w["incl"]), math.radians(w["giro"]); cam = mira + w["dist"] * np.array([math.sin(b) * math.cos(a), math.sin(a), math.cos(b) * math.cos(a)]); fov = w.get("fov", 40); tipo = "libre"
        else:
            te = t if p.get("sigue") else p.get("en", t0); a, b = p["a"], p.get("b"); pa = pos(a, te); pb = pos(b, te) if b else None; e = (pb - pa) * [1, 0, 1] if b else frente(a, te); e = e / max(np.linalg.norm(e), 1e-6); fov = N("fov", 35); tipo = "plano"
            if p.get("hombro"):
                m0, c0 = pa + [0, alto(a, te) * .9, 0], pb + [0, alto(b, te) * .9, 0]; ej = (c0 - m0) * [1, 0, 1]; ej /= max(np.linalg.norm(ej), 1e-6); la = np.array([ej[2], 0, -ej[0]]); mira = m0 + la * N("lado", 0) + [0, N("baja", -.05), 0]; cam = c0 + ej * N("atras", 1) + la * p["hombro"] * N("sep", .55) + [0, N("alto", .12), 0]
            elif p.get("papel"): continue
            else:
                mira = pa + (pb - pa) * N("medio", 0) if b else pa.copy(); mira = mira + [0, alto(a, te) * N("h", .88), 0]; dr = gira(e, N("ang", 30)); co = np.array([dr[2], 0, -dr[0]]) * N("lado", 0); cam = mira + dr * N("lejos", 2) + [0, N("alto", 0), 0] + co; mira = mira + co
        R.append(dict(t=t, i=i, tipo=tipo, de=t0, a=t1, cam=cam, mira=mira, fov=fov, gente=ge, foco=p.get("a")))
    return R
def en_cuadro(c, P, margen=1.05):
    f = c["mira"] - c["cam"]; f = f / np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= max(np.linalg.norm(r), 1e-6); u = np.cross(r, f); v = np.asarray(P) - c["cam"]; z = v @ f; k = math.tan(math.radians(c["fov"] / 2)); return (z > .05) & (np.abs(v @ u) < z * k * margen) & (np.abs(v @ r) < z * k * 16 / 9 * margen), z
def golpea(T, o, d, lejos):
    """primer triángulo de T (n, 3, 3) que corta el rayo o→d antes de `lejos`"""
    e1, e2 = T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]; h = np.cross(d, e2); a = (e1 * h).sum(1); ok = np.abs(a) > 1e-10; f = np.where(ok, 1 / np.where(ok, a, 1), 0); s = o - T[:, 0]; u = f * (s * h).sum(1); q = np.cross(s, e1); v = f * (q @ d); t = f * (e2 * q).sum(1); m = ok & (u >= 0) & (v >= 0) & (u + v <= 1) & (t > .02) & (t < lejos); return float(t[m].min()) if m.any() else None
def tapa(T, tomas, carpeta="toma3", nombre=lambda i: ""):
    """T = triángulos del relleno; avisa de cada plano en que algo se cruza ante cabeza o pecho, o a menos de .45 yd del lente dentro del cuadro"""
    C = T.mean(1); mal = 0
    for n in tomas:
        for c in camaras(n, carpeta):
            for k, cab, pe in c["gente"]:
                for que, P in (("cabeza", cab), ("pecho", pe)):
                    d = P - c["cam"]; l = np.linalg.norm(d); d /= l
                    if l < .6 or not en_cuadro(c, P)[0]: continue
                    g = golpea(T, c["cam"], d, l - .25)
                    if g: w = c["cam"] + d * g; mal += 1; print(f"  {n} t={c['t']:.1f} ({c['tipo']}): tapa {que} de {k} a {g:.1f} de {l:.1f} yd, en ({w[0]:.1f}, {w[1]:.1f}, {w[2]:.1f})")
            f, z = en_cuadro(c, C); m = f & (z < .5)
            if m.any(): j = np.where(m)[0][0]; mal += 1; print(f"  {n} t={c['t']:.1f}: {m.sum()} triángulos pegados al lente en ({C[j][0]:.1f}, {C[j][1]:.1f}, {C[j][2]:.1f})")
    print("tapados:", mal); return mal
def triangulos(glb, patron="relleno|lejos"):
    import re; from recorta_wmo import leer, datos
    j, B = leer(glb); L = [datos(j, B, p["attributes"]["POSITION"])[datos(j, B, p["indices"]).ravel()].reshape(-1, 3, 3) for m in j["meshes"] if re.search(patron, m.get("name", "")) for p in m["primitives"]]; return np.concatenate(L).astype(float)
if __name__ == "__main__" and sys.argv[1] == "tapa": tapa(triangulos(sys.argv[2]), sys.argv[3:])
