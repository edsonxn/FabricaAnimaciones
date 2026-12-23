"""Evalúa cámara y poses de TODOS los cuadros sin pintarlos (≈1 min): correr antes del render para cazar divisiones entre cero y similares."""
import json,sys,os,traceback
sys.path[:0]=[os.getcwd(),os.path.abspath('../../nucleo')]
import escenas
P=escenas.PLANOS; mal=set(); n=0
for i in range(0,int(json.load(open("timeline.json",encoding="utf-8"))["total"]*24)):
    t=i/24
    k=max(j for j,p in enumerate(P) if t>=p.T_INI)
    for m in ([P[k-1]] if k and t<P[k].T_INI+.8 else [])+[P[k]]:
        try: m.camara(t); list(m.poses(t)); n+=1
        except Exception as e:
            kk=(m.__name__,repr(e))
            if kk not in mal: mal.add(kk); print(round(t,3),kk); traceback.print_exc(limit=-2)
print(n,'cuadros evaluados; fallas:',len(mal))
