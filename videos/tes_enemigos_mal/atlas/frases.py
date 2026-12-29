import json,sys
T={f['key']:f for e in json.load(open('../timeline.json',encoding='utf8'))['escenas'] for f in e['frases']}; L=json.load(open('tomas/_lista.json')); V=json.load(open('tomas/_ventanas.json'))
for n in sys.argv[1:]:
    a,b=L[n]; print(f"## {n} · {a:.1f}-{b:.1f} s global · ventanas de clip real (la toma no se ve) local: {[[round(x-a,1),round(y-a,1)] for x,y,_ in V.get(n,[])]}")
    for k,f in T.items():
        if f['t1']>a and f['t0']<b: print(f"  [{k}] "+' '.join(f"{w['w']}({w['s']-a:.1f})" for w in f['words']))
