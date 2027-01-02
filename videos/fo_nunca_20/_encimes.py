# -*- coding: utf-8 -*-
"""Lista efectos encimados, los que caen dentro de una toma y los huecos (sin GPU)."""
import json
import secuencia_fx as S
c = S.cargar(); R = []
def lado(f, n):
    x = f.get('x', .5)
    if n.startswith('pegatina com_'): return 'com'
    if 'aviso' in n or 'misión' in n: return 'arriba' if f.get('y', .3) < .5 else 'abajo'
    if n.startswith('MG '): return 'T'
    return 'C' if .35 < x < .65 else ('I' if x < .5 else 'D')
for f in c.fx:
    if f.get('tipo') == 'video': continue
    r = (f['de'], f['a']); n = f.get('nombre', ''); R.append((r[0], r[1], lado(f, n), n))
R.sort(key=lambda r: r[:2]); L = [dict(id=k, de=v[0], a=v[1]) for k, v in json.load(open('atlas/tomas/_lista.json', encoding='utf8')).items()]
print('-- encimados')
for i, p in enumerate(R):
    for q in R[i + 1:]:
        if q[0] >= p[1] - .25: continue
        s = {p[2], q[2]}
        if p[2] == q[2] or 'T' in s or s == {'com', 'I'} or s == {'com', 'C'}:
            print(f"{p[0]:.1f}-{p[1]:.1f} {p[3]}  ||  {q[0]:.1f}-{q[1]:.1f} {q[3]}")
print('-- dentro de toma')
for a, b, z, n in R:
    for t in L:
        if a < t['a'] - .3 and b > t['de'] + .3: print(t['id'], f"{a:.1f}-{b:.1f}", n)
print('-- huecos > 7 s')
f = 0
for a, b in sorted([(a, b) for a, b, _, _ in R] + [(t['de'], t['a']) for t in L]):
    if a - f > 7: print(f"{f:.1f}-{a:.1f}")
    f = max(f, b)
