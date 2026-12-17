import json,sys,os,re,statistics as st
os.chdir('C:/FabricaAnimaciones'); sys.stdout.reconfigure(encoding='utf-8')
D={v['video']:v for v in json.load(open('canales/metricas/ret_comentarios_cronicas_tamriel.json',encoding='utf-8'))}
def despike(cv):
    w=[x[1] for x in cv]; out=w[:]; sp=[]
    for i in range(1,len(w)-1):
        if w[i]-max(w[i-1],w[i+1])>0.012 or (i+2<len(w) and w[i]-w[i-1]>0.012 and w[i+1]-w[i-1]>0.012 and w[i+2]<w[i-1]+0.005):
            out[i]=(w[i-1]+w[i+1])/2 if w[i+1]<w[i] else w[i-1]; sp.append(i)
    # second pass for 2-point spikes
    for i in range(1,len(w)-1):
        if out[i]-max(out[i-1],out[i+1])>0.012: out[i]=(out[i-1]+out[i+1])/2; sp.append(i)
    return [(cv[i][0],out[i]) for i in range(len(w))], sorted(set(sp))
largos=[v for v in D.values() if v['duracion']>900]
DS={k:despike(v['curva']) for k,v in D.items()}
tip=[st.median(DS[v['video']][0][i][1] for v in largos) for i in range(100)]
print("típica despicada (n=%d):"%len(largos),' '.join(f"{(i+1)}%:{tip[i]:.3f}" for i in (9,19,29,39,49,59,69,79,89,98,99)))
def norm(s): return re.sub(r'[^a-záéíóúñü0-9 ]','',s.lower())
for v in sys.argv[1:]:
    r=D[v]; dur=r['duracion']; tl=json.load(open(f'videos/{v}/timeline.json',encoding='utf-8')); T=r['timeline_total']
    cv,sp=DS[v]; c=[(x*dur,w) for x,w in cv]
    def niv(t):
        for (a,wa),(b,wb) in zip(c,c[1:]):
            if a<=t<=b: return wa+(wb-wa)*(t-a)/(b-a)
        return c[0][1] if t<c[0][0] else c[-1][1]
    frases=[f for e in tl['escenas'] for f in e.get('frases',[])]
    def esc(t):
        for e in tl['escenas']:
            if e['t0']<=t<e['t1']: return e['id']
        return 'fin'
    def frase(t):
        for f in frases:
            if f['t0']-0.8<=t<=f['t1']+0.8: return f['texto']
        return '(sin voz)'
    print(f"\n=== {v}  picos de 1 punto quitados en s: {[int(cv[i][0]*dur) for i in sp]}")
    print(f" 30s={niv(30):.3f} 60s={niv(60):.3f} 2min={niv(120):.3f} 10%={cv[9][1]:.3f} 30%={cv[29][1]:.3f} 40%={cv[39][1]:.3f} mitad={niv(dur/2):.3f} 70%={cv[69][1]:.3f} 90%={cv[89][1]:.3f} fin_voz={niv(T-20):.3f} 100%={cv[99][1]:.3f}")
    print(" vs típica 10/30/40/50/70/90:", ' '.join(f"{cv[i][1]-tip[i]:+.3f}" for i in (9,29,39,49,69,89)), f" caída 30→40%: {100*(cv[29][1]-cv[39][1]):.1f}pp (típica {100*(tip[29]-tip[39]):.1f})")
    # tasas por tramo
    def rate(a,b): return (niv(a)-niv(b))*100/((b-a)/60)
    print(f" pp/min: 0-30s {rate(0,30):.1f} | 30-60s {rate(30,60):.1f} | 1-2min {rate(60,120):.1f} | 2-5 {rate(120,300):.2f} | 5-12 {rate(300,720):.2f} | 12-fin voz-90 {rate(720,T-110):.2f} | últimos 90s de voz {rate(T-110,T-20):.2f} | pantalla final {rate(T-20,dur):.1f}")
    # escenas
    print(" escenas pp/min:", ' '.join(f"{e['id']}={rate(e['t0'],e['t1']):.1f}" for e in tl['escenas'] if e['t1']-e['t0']>8))
    # ventanas de 60 s, pasos de 10 s, top 5 no solapadas por exceso sobre la tasa local (mediana del video 2-fin)
    base=rate(120,T-110)
    W=[]
    t=60
    while t+60<=T-20:
        W.append((rate(t,t+60)-base,t)); t+=10
    W.sort(key=lambda x:-x[0]); used=[]
    print(f" BAJONES (60 s, exceso sobre {base:.2f} pp/min):")
    for ex,a in W:
        if any(abs(a-u)<60 for u in used): continue
        used.append(a); print(f"  {a//60:.0f}:{a%60:02.0f}-{(a+60)//60:.0f}:{(a+60)%60:02.0f} +{ex:.2f} [{esc(a+30)}] «{frase(a+20)[:140]}» / «{frase(a+45)[:90]}»")
        if len(used)>=5: break
    W.sort(key=lambda x:x[0]); used=[]
    print(" AGUANTAN (60 s, menos pérdida):")
    for ex,a in W:
        if any(abs(a-u)<60 for u in used): continue
        used.append(a); print(f"  {a//60:.0f}:{a%60:02.0f}-{(a+60)//60:.0f}:{(a+60)%60:02.0f} {ex:+.2f} [{esc(a+30)}] «{frase(a+20)[:140]}»")
        if len(used)>=4: break
    # comentarios
    src=open(f'videos/{v}/efectos.py',encoding='utf-8',errors='ignore').read(); coms=[]
    for m in re.finditer(r'com\(\(\s*"([^"]+)"\s*,\s*([-\d.]+)\)\s*,\s*(\w+)\s*,\s*dur=([\d.]+)',src):
        anc=norm(m.group(1)); 
        for f in frases:
            if anc in norm(f['texto']): coms.append((f['t0'],f['t1'],m.group(3)));break
    for m in re.finditer(r'\bcom\(\s*"([^"]+)"\s*,\s*(\w+)',src):
        anc=norm(m.group(1))
        for f in frases:
            if anc in norm(f['texto']): coms.append((f['t0'],f['t1'],m.group(2)));break
    coms.sort(); U=[]
    for a,b,n in coms:
        if U and a<=U[-1][1]+2: U[-1]=(U[-1][0],max(U[-1][1],b),U[-1][2]+','+n)
        else: U.append((a,b,n))
    print(" bloques de comentario (frase de voz completa) pp/min dentro vs 90s alrededor:")
    for a,b,n in U:
        if b-a<6: continue
        alr=[]
        for s,e in ((a-90,a),(b,b+90)):
            s,e=max(s,45),min(e,T-25)
            if e-s>=30: alr.append(rate(s,e))
        print(f"  {a//60:.0f}:{a%60:02.0f}-{b//60:.0f}:{b%60:02.0f} ({b-a:.0f}s) {rate(a,b):.2f} vs {st.mean(alr) if alr else float('nan'):.2f}  {n[:50]}")
    tomas=json.load(open(f'videos/{v}/atlas/tomas/_lista.json',encoding='utf-8')) if os.path.exists(f'videos/{v}/atlas/tomas/_lista.json') else {}
    for k,(a,b) in sorted(tomas.items(),key=lambda kv:kv[1][0]):
        alr=[]
        for s,e in ((a-60,a),(b,b+60)):
            s,e=max(s,40),min(e,T-25)
            if e-s>=20: alr.append(rate(s,e))
        print(f"  ATLAS {k} {a//60:.0f}:{a%60:02.0f}-{b//60:.0f}:{b%60:02.0f} {rate(max(a,30),b):.2f} vs {st.mean(alr) if alr else float('nan'):.2f}")

