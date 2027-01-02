# -*- coding: utf-8 -*-
"""Segundos del MISMO tramo de clip que salen más de una vez (A LA VISTA). python _rep.py"""
import json,collections,sys
sys.argv=['x']
F=json.load(open('fuentes.json',encoding='utf8')); BL=json.load(open('beats.json',encoding='utf8')); B={b['id']:b for b in BL}
try:
    import _plan_clips as P; TAPA=getattr(P,'TAPA',[])
except Exception as e: TAPA=[]; print(e)
V=collections.defaultdict(list)
for s,f in F.items():
    if s not in B or not f.get('_corte'): continue
    t=B[s]['t0']
    for k,i,d in json.loads(f['_corte']):
        v,a,z=k.split('|')[:3]
        vis=[x/10 for x in range(int(t*10),int((t+d)*10)) if x/10<B[s]['t1'] and not any(p[0]<=x/10<p[1] for p in TAPA)]
        if len(vis)>2: V[v].append((round(float(a)+i,1),round(float(a)+i+d,1),round(vis[0],1),round(len(vis)/10,1),s))
        t+=d
tot=0; R=[]
for v,l in V.items():
    c=collections.Counter()
    for a,z,t,n,s in l:
        for x in range(int(a*2),int(z*2)): c[x]+=1
    ex=sum(n-1 for n in c.values())/2
    if ex: R.append((ex,v,F and next((f.get('titulo') for f in F.values() if f['video']==v),''),l)); tot+=ex
print('repetido a la vista',tot,'s; TAPA',TAPA)
for ex,v,ti,l in sorted(R,key=lambda x:-x[0]): print('\n',v,ex,ti); print('   ',' · '.join(f"{int(t//60)}:{t%60:04.1f}[{a}-{z} {n}s {s[6:]}]" for a,z,t,n,s in sorted(l,key=lambda x:x[2])))
print('\nVIDEOS MAS USADOS'); 
for v,l in sorted(V.items(),key=lambda x:-sum(q[3] for q in x[1]))[:14]: print(v,len(l),'planos',round(sum(q[3] for q in l)),'s')
