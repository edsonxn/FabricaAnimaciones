# Comprueba que cada ancla de efectos.py exista una sola vez en el guion.  python _anclas.py
import sys, re, unicodedata
sys.path[:0] = ['.', '../../nucleo']
import efectos as e, guion as g
nz = lambda s: re.sub(r' +', ' ', re.sub(r'[^a-z0-9 ]+', '', ''.join(c for c in unicodedata.normalize('NFD', re.sub(r'\[.*?\]', '', s).lower()) if unicodedata.category(c) != 'Mn'))).strip()
T = ' | '.join(nz(f) for x in g.ESCENAS for f in x['frases'])
print(len(e.FX), 'FX', len(e.NV), 'NV', len(e.PISTAS), 'pistas', len(e.TOMAS), 'tomas')
for f in e.FX + e.PISTAS + e.NV:
    for a in [f.get('en')] + list(f.get('marcas') or []):
        if isinstance(a, str):
            b, _, n = a.partition('#'); c = T.count(nz(b))
            if c < int(n or 1) or (c > 1 and not n): print(c, a)
