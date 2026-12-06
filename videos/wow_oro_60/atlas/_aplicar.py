import sys,os
A=os.path.dirname(os.path.abspath(__file__))
t=open(os.path.join(A,'tomas.py'),encoding='utf-8').read()
cierre='json.dump(LISTA, open(os.path.join(AQUI, "tomas", "_lista.json")'
i=t.index(cierre)
for n in sys.argv[1:]:
    src=open(os.path.join(A,f'_nuevo_{n}.py'),encoding='utf-8').read()
    if f'toma("{n[:-1]}_1"' in t[:i] or f"toma('{n[:-1]}_1'" in t[:i]:
        print('ya aplicado',n); continue
    t=t[:i]+src.rstrip()+'\n\n'+t[i:]; i=t.index(cierre); print('aplicado',n)
open(os.path.join(A,'tomas.py'),'w',encoding='utf-8').write(t)
