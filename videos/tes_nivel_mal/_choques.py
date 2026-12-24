"""Efectos propios que caen encima de una toma Atlas (fuera de sus ventanas de clip).   python _choques.py"""
import json,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[os.getcwd(),'../../nucleo']
import secuencia_fx as SF
c=SF.cargar()
T=json.load(open('atlas/_lista.json'))
if isinstance(T,list): T={x['id']:(x['de'],x['a']) for x in T}
for i,f in enumerate(c.fx):
    a,b=f.get('t0',f.get('de')),f.get('t1',f.get('a'))
    if a is None or f.get('tipo')=='video': continue
    for k,(x,y) in T.items():
        if min(b,y)-max(a,x)>.1: print(k,round(x,1),round(y,1),'<-',i,round(a,1),round(b,1),f.get('nombre') or f.get('tipo'), {z:(str(v)[:40]) for z,v in f.items() if z in('x','y')})
