"""timeline estimado con las tomas REALES de voz (palabras.json) mientras sale timeline.json: pre .5, .385 entre frases, escena a compás de 2.5 s"""
import json,math,sys
sys.path.insert(0,'videos/tes_enemigos_mal'); import guion as g
P=json.load(open('videos/tes_enemigos_mal/voz/palabras.json',encoding='utf-8')); T=0; E=[]
for e in g.ESCENAS:
    t=T+(e.get('pre') or .5); F=[]
    for i,s in enumerate(e['frases']):
        k=f"{e['id']}_{i}"; p=P.get(k)
        if not p:
            import re; W=re.sub(r'\[.*?\]','',s).split(); d=len(W)/2.45; p=dict(dur=d,words=[dict(w=x,s=d*j/len(W),e=d*(j+.9)/len(W)) for j,x in enumerate(W)]); print('estimada',k)
        w=[dict(w=x['w'],s=round(t+x['s'],3),e=round(t+x['e'],3)) for x in p['words']]; F.append(dict(key=k,texto=s,t0=round(t,3),t1=w[-1]['e'],words=w)); t+=p['dur']+.385
    fin=T+math.ceil((t+.3-T)/2.5)*2.5; E.append(dict(id=e['id'],t0=T,t1=fin,frases=F)); T=fin
json.dump(dict(total=T,escenas=E),open('videos/tes_enemigos_mal/atlas/_timeline_estimado.json','w',encoding='utf-8'),ensure_ascii=False); print('total',T); 
for e in E: print(e['id'],e['t0'],[ (f['key'][-1],round(f['t0'],1),round(f['t1'],1)) for f in e['frases']])
