# pinta cada animación propia en 4 momentos para cazar errores antes de la hoja
import sys; sys.path[:0]=['.','../../nucleo']
import efectos as E, traceback
from concurrent.futures import ThreadPoolExecutor
def p(d):
    o=[]
    for q in (.05,.3,.6,.93):
        try: d['fn'](d['dur']*q,d['dur'],d.get('marcas') or [])
        except Exception as e: o.append(f"{d['nombre']} @{q}: {e!r}")
    return o[:1]
L=[d for d in E.FX if d['tipo']=='mg']
with ThreadPoolExecutor(6) as x: R=[a for o in x.map(p,L) for a in o]
print(len(L),'piezas ·',len(R),'fallan'); print('\n'.join(R))
