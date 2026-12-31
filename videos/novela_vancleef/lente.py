# -*- coding: utf-8 -*-
"""¿Alguien se le encima a la cámara? Todos los cuadros, por código, sin GPU: python lente.py [bocas] [escenas]
Avisa cuando un cuerpo que NO es el del plano queda a menos de .45 yd del lente dentro de cuadro, o tapa más del 22 % del cuadro por delante de lo que se mira. (Los gestos de brazos no se calculan: el cuerpo es un cilindro.)"""
import math, sys, numpy as np
import prev
sys.stdout.reconfigure(encoding="utf8", errors="replace"); TODAS = "sopa asamblea cien obra carta despedida encargo escolta".split()
class Suave(prev.Toma):
    """el motor gira a la gente poco a poco: aquí también, para ver por dónde barre una cámara que sigue a alguien que voltea"""
    def rumbo(s, i, t): return math.atan2(*np.sum([(math.sin(g), math.cos(g)) for g in (prev.Toma.rumbo(s, i, t + k * .06) for k in range(-4, 5))], axis=0))
def cuadro(q, i, t):
    o, m, f = (np.array(v, float) if k < 2 else v for k, v in enumerate(q.camara(i, t))); p = q.L[i]; z = m - o; dm = np.linalg.norm(z); z /= dm; r = np.cross(z, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, z); h = math.tan(math.radians(f / 2)); R = []
    for n, c in q.act.items():
        if q.tr(n, t).get("oculto") or n == p.get("a") or n == p.get("b"): continue
        b = q.pos(n, t); al = c["altoYd"]; ra = .17 * al; y = min(max(o[1], b[1]), b[1] + al); d = math.dist(o, (b[0], y, b[2])) - ra; P = []
        for yy in np.linspace(b[1] + .05, b[1] + al, 7):
            v = np.array([b[0], yy, b[2]]) - o; pz = v @ z
            if pz > .05: P.append((v @ r / (pz * h * 16 / 9), v @ u / (pz * h), ra / (pz * h * 16 / 9), pz))
        if not P: continue
        P = np.array(P); x0, x1 = max(-1, (P[:, 0] - P[:, 2]).min()), min(1, (P[:, 0] + P[:, 2]).max()); y0, y1 = max(-1, P[:, 1].min()), min(1, P[:, 1].max()); tapa = max(0, x1 - x0) * max(0, y1 - y0) / 4
        if tapa > .02 and P[:, 3].min() < dm - .3 and (d < .45 or tapa > .22): R.append((n, d, tapa))
    return R
def revisa(n):
    q = Suave(n); a0 = q.D["de"]; k = int(round((q.D["a"] - a0) * 30)); V = {}; B = {}; an = None
    for j in range(k):
        t = a0 + j / 30; i = max(x for x, p in enumerate(q.L) if p["de"] <= t)
        o = np.array(q.camara(i, t)[0]); v = np.linalg.norm(o - an[1]) * 30 if an and an[0] == i else 0; an = (i, o)
        if v > 5: B.setdefault(i, []).append((j / 30, v))
        for c, d, tp in cuadro(q, i, t): V.setdefault((i, c), []).append((j / 30, d, tp))
    print(f"{n}: {k} cuadros, {len(V)} avisos")
    for (i, c), L in sorted(V.items()): p = q.L[i]; print(f"   +{L[0][0]:.2f} a +{L[-1][0]:.2f}  {c:8} a {min(x[1] for x in L):.2f} yd, tapa hasta {max(x[2] for x in L):.0%}  (plano {i}: {p.get('a') or 'libre'}{' sobre ' + p['b'] if p.get('hombro') else ''})")
    for i, L in B.items(): print(f"   +{L[0][0]:.2f} a +{L[-1][0]:.2f}  BARRIDO de cámara a {max(x[1] for x in L):.0f} yd/s (plano {i}: sigue a {q.L[i].get('a')}, que voltea)")
def bocas(n):
    """quien habla: ¿su cara cae dentro del cuadro y mira hacia la cámara? Avisa el tramo de cada línea en que no (la voz fuera de cuadro a propósito también sale: decidir). El cuerpo es recto: a quien se agacha o cabecea (Mamporro) hay que verlo en cuadros."""
    import cine_v as K
    q = Suave(n); a0 = q.D["de"]; print(f"{n}: boca de quien habla")
    for l, i, *_ in K.E[n]["lineas"]:
        t0 = K.T[l]; t1 = t0 + K.V[l]["dur"]
        if i not in q.act: print(f"   {l}: {i} no está en la escena"); continue
        M = {"fuera de cuadro": [], "de espaldas": []}
        for t in np.arange(max(t0, a0), min(t1, q.D["a"] - .03), 1 / 15):
            j = max(x for x, p in enumerate(q.L) if p["de"] <= t); o, m, f = q.camara(j, t); o, m = map(np.array, (o, m)); z = m - o; z /= np.linalg.norm(z); r = np.cross(z, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, z); h = math.tan(math.radians(f / 2))
            al = q.act[i]["altoYd"]; g = q.rumbo(i, t); e = np.array([math.cos(g), 0, -math.sin(g)]); b = q.pos(i, t) + [0, al * .88, 0] + e * al * .07; v = b - o; pz = v @ z; X, Y = v @ r / (max(pz, .01) * h * 16 / 9), v @ u / (max(pz, .01) * h)
            if pz < .05 or abs(X) > .96 or abs(Y) > .95: M["fuera de cuadro"].append(t - a0)
            elif e @ (o - b) / np.linalg.norm(o - b) < -.25: M["de espaldas"].append(t - a0)
        for w, L in M.items():
            if len(L) >= 5: print(f"   {l} {i}: {w} +{L[0]:.2f} a +{L[-1]:.2f} ({len(L) / 15:.1f} de {t1 - t0:.1f} s)")
def fija(n):
    """cámara que sigue a alguien: lo acompaña, pero no gira con él. Se queda con el rumbo que más dura en el plano (`fija` = segundo del que sale), y si ahí alguien queda encima del lente, con el siguiente mejor"""
    import json; f = f"{prev.A}/toma/{n}.json"; q = Suave(n); k = 0
    for i, p in enumerate(q.L):
        if not p.get("sigue") or p.get("b") or p.get("hombro") or p.get("papel") or "libre" in p or "a" not in p: continue
        de = max(p["de"], q.D["de"]); fin = q.L[i + 1]["de"] if i + 1 < len(q.L) else q.D["a"]; T = np.arange(de + .02, fin - .02, .1); G = [q.rumbo(p["a"], t) for t in T]; dif = lambda a, b: abs(math.atan2(math.sin(a - b), math.cos(a - b)))
        if max(dif(g, G[0]) for g in G) < math.radians(12): continue
        def nota(j): p["fija"] = round(float(T[j]), 3); return sum(dif(g, G[j]) > .6 for g in G) + 2 * sum(bool(cuadro(q, i, t)) for t in T)
        j = min(range(len(T)), key=nota); p["fija"] = round(float(T[j]), 3); k += 1
    if k: json.dump(q.D, open(f, "w", encoding="utf8"), ensure_ascii=False)
    print(f"  {n}: {k} cámaras que seguían ya no giran")
if __name__ == "__main__":
    for n in [x for x in sys.argv[1:] if x != "bocas"] or TODAS: (bocas if "bocas" in sys.argv else revisa)(n)
