"""¿Cada ancla de efectos.py existe UNA vez en el guion? (sin timeline)"""
import re,guion,efectos as e
from secuencia_fx import _norm as n
T=' '.join(n(w) for E in guion.ESCENAS for f in E['frases'] for w in re.sub(r'\[.*?\]','',f).split()); T=' '.join(T.split())
def chk(a,q):
    if isinstance(a,tuple): a=a[0]
    if isinstance(a,str):
        k=' '.join(' '.join(n(w) for w in a.split('|')[0].split()).split()); c=(' '+T+' ').count(' '+k+' ')
        if c!=1: print(c,q,'·',a)
print(len(e.FX),'efectos',len(e.PISTAS),'sonidos')
for f in e.FX:
    for a in [f.get('en'),f.get('de'),f.get('a'),*f.get('marcas',[])]: chk(a,f['nombre'])
for p in e.PISTAS: chk(p['en'],'sfx '+p['sfx'])
