import sys,os
os.chdir("C:/FabricaAnimaciones"); sys.path[:0]=["C:/FabricaAnimaciones/nucleo/atlas3d/bethesda","C:/FabricaAnimaciones/videos/fo_secretos_15/atlas"]
import nif as N, personas as P, glob
from nif import _bloques,_L,_net,FORMAS
import modelo as MO
def formas(b):
    # misma lectura que difusas(), pero en orden y sin pisar nombres repetidos
    src=open(N.__file__,encoding="utf8").read(); a=src.index("def difusas"); z=src.index("ALFA = {}"); s=src[a:z].replace("out = {}","out = []").replace("out[nombre] = d","out.append((nombre,d))")
    g=dict(N.__dict__); g["ALFA"]={}; exec(s,g); return g["difusas"](b)
vis=set()
for k,v in P.PERS.items():
    for n in v["nifs"]:
        r=n["nif"] if isinstance(n,dict) else n
        if r in vis: continue
        vis.add(r)
        h=[b.leer(r) if hasattr(b,"leer") else None for b in [MO.bsa.buscar(MO._abre(MO.JUEGOS["fo"]["mallas"]),r)] if b] if 0 else None
        x=MO.bsa.buscar(MO._abre(MO.JUEGOS["fo"]["mallas"]),r)
        if k=="vivo_empleado_2" and "outfit" in r: print(type(x), str(x)[:120])
        try: b=x if isinstance(x,bytes) else (x[0].leer(r) if isinstance(x,(tuple,list)) else x.lee(r))
        except Exception as e:
            print("??",r,e); continue
        F=formas(b); no=[f[0] for f in F]; du={q for q in no if no.count(q)>1}
        if any(len({d for q2,d in F if q2==q})>1 for q in du): print("DUP",k,r,[(q,d) for q,d in F if q in du])
