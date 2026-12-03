# -*- coding: utf-8 -*-
"""Recorrido de la carretera MEX 54 (OSM vía Overpass, 3-dic-2026: fuente/osm_54.json) de sur a norte,
de antes de El Remolino (lat 21.348) a El Tule, pasando San Isidro (lat 21.512; el usuario: «desde el Remolino hasta San Isidro Apozol, ya allá por el Tule»): camino más corto en el grafo de los tramos.
Salida: fuente/ruta54.json  {pts: [[lat, lon]...] cada ~1 m, acc: metros acumulados}."""
import json, math, os
import networkx as nx
AQUI = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(AQUI, 'fuente', 'osm_54.json'), encoding='utf-8'))
LAT0, LON0 = 21.4088359, -103.1163234
KX = 111320.0 * math.cos(math.radians(LAT0)); KY = 110574.0
def m(p): return ((p[1]-LON0)*KX, (p[0]-LAT0)*KY)
G = nx.Graph()
for w in d['elements']:
    if w['type'] != 'way': continue
    g = [(round(p['lat'], 7), round(p['lon'], 7)) for p in w['geometry']]
    for a, b in zip(g, g[1:]):
        (ax, ay), (bx, by) = m(a), m(b)
        G.add_edge(a, b, weight=math.hypot(bx-ax, by-ay))
def cerca(lat):
    return min(G.nodes, key=lambda n: abs(n[0]-lat) + (0 if -103.14 < n[1] < -103.08 else 1))
a, b = cerca(21.348), cerca(21.512)
camino = nx.shortest_path(G, a, b, weight='weight')
pts = []; acc = []; tot = 0.0
for p, q in zip(camino, camino[1:]):
    (ax, ay), (bx, by) = m(p), m(q); L = math.hypot(bx-ax, by-ay); n = max(1, int(L))
    for k in range(n):
        f = k / n; pts.append([p[0]+(q[0]-p[0])*f, p[1]+(q[1]-p[1])*f]); acc.append(tot + L*f)
    tot += L
pts.append(list(camino[-1])); acc.append(tot)
print('largo %.2f km  lat %.4f -> %.4f' % (tot/1000, pts[0][0], pts[-1][0]))
json.dump(dict(pts=pts, acc=acc), open(os.path.join(AQUI, 'fuente', 'ruta54.json'), 'w'))
