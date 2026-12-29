"""Rutas y desvíos por las calles reales de Juchipila (OpenStreetMap, valle.json + nombres). Metros del valle: x oriente, y norte.
R = Red(); R.ruta((x,y),(x,y), cerradas=[((x,y),(x,y)),…]) → (metros, [puntos]). `cerradas` = tramos tapados (de esquina a esquina).
OJO: sin sentidos de circulación (no están en los datos): decir «por lo menos» o comprobar con Edson."""
import json, heapq, math, os
RA = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
CARRO = {0, 1, 2, 3, 4, 5, 9}
class Red:
    def __init__(s):
        v = json.load(open(os.path.join(RA, 'nucleo/face3d/canon/valle.json'), encoding='utf8')); s.g = {}; s.nom = json.load(open(os.path.join(RA, 'comida_juchipila/web/calles_nombres.json'), encoding='utf8'))
        s.calles = [(t, [(p[i], p[i + 1]) for i in range(0, len(p), 2)]) for t, _, p in v['calles']]
        for t, p in s.calles:
            if t in CARRO:
                for a, b in zip(p, p[1:]):
                    if a != b: d = math.dist(a, b); s.g.setdefault(a, {})[b] = d; s.g.setdefault(b, {})[a] = d
    def cerca(s, q): return min(s.g, key=lambda n: math.dist(n, q))
    def tramo(s, a, b): return s.ruta(a, b)[1]
    def ruta(s, a, b, cerradas=()):
        a, b = s.cerca(a), s.cerca(b); no = set()
        for x, y in cerradas:
            p = s.ruta(x, y)[1]; no |= set(zip(p, p[1:])) | set(zip(p[1:], p))
        D = {a: 0}; de = {}; H = [(0, a)]
        while H:
            d, u = heapq.heappop(H)
            if u == b: break
            if d > D[u]: continue
            for w, l in s.g[u].items():
                if (u, w) not in no and d + l < D.get(w, 1e18): D[w] = d + l; de[w] = u; heapq.heappush(H, (d + l, w))
        if b not in D: return None, []
        p = [b]
        while p[-1] != a: p.append(de[p[-1]])
        return D[b], p[::-1]
