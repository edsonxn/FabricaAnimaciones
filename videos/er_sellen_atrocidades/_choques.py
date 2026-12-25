"""FX nuestros que caen ENCIMA de una toma Atlas fuera de sus ventanas de clip."""
import json, os, sys
AQ=os.path.dirname(os.path.abspath(__file__)); os.chdir(AQ); sys.path[:0]=[AQ, os.path.join(AQ,'..','..','nucleo')]
import secuencia_fx as SF
c=SF.cargar(); L=json.load(open('atlas/tomas/_lista.json')); V=json.load(open('atlas/tomas/_ventanas.json',encoding='utf-8'))
for i,d in enumerate(c.fx):
    a,b=d.get('de'),d.get('a')
    if d.get('nombre','').startswith('toma 3D') or a is None: continue
    for n,(t0,t1) in L.items():
        x,y=max(a,t0),min(b,t1)
        if y-x<.3: continue
        lib=sum(max(0,min(y,v[1])-max(x,v[0])) for v in V.get(n,[]))
        if y-x-lib>.3: print(f"{n:11s} toma {t0:.1f}-{t1:.1f} | fx {a:.1f}-{b:.1f} encima {y-x-lib:.1f}s {d['nombre'][:80]}")
