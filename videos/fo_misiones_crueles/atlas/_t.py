"""_t.py T4 'expr' … : hora LOCAL de variables de una toma (corre _Tn con sys.settrace)"""
import sys,io,contextlib
import tomas as X
n=sys.argv[1]; V={}
def tr(f,e,a):
    if f.f_code.co_name=='_'+n:
        def l(f2,e2,a2):
            if e2=='return': V.update(f2.f_locals)
            return l
        return l
X.toma=lambda *a,**k:None
sys.settrace(tr); getattr(X,'_'+n)(); sys.settrace(None)
g=V['g0']; print(' '.join(f"{k}={v-g:.2f}" for k,v in sorted(((k,v) for k,v in V.items() if isinstance(v,float) and k[0]=='t' ),key=lambda z:z[1])))
print({k:[round(x-g,2) for x in v] for k,v in V.items() if isinstance(v,tuple) and len(v)==2 and all(isinstance(x,float) for x in v) and v[0]>=g-1})
