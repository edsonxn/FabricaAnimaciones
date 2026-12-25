import json,glob,os,sys
for f in sorted(glob.glob("tomas/P*.json")+glob.glob("tomas/G*.json")):
    a=json.load(open(sys.argv[1]+"/"+os.path.basename(f),encoding="utf8")) if os.path.exists(sys.argv[1]+"/"+os.path.basename(f)) else None; b=json.load(open(f,encoding="utf8"))
    if a is None: print(f,"NUEVA"); continue
    def d(x,y,p=""):
        if type(x)!=type(y) and not(isinstance(x,(int,float)) and isinstance(y,(int,float))): return [(p,x,y)]
        if isinstance(x,dict): return sum([d(x.get(k),y.get(k),p+"."+k) for k in sorted(set(x)|set(y))],[])
        if isinstance(x,list):
            if len(x)!=len(y): return [(p,len(x),len(y))]
            return sum([d(u,v,p+f"[{i}]") for i,(u,v) in enumerate(zip(x,y))],[])
        return [] if x==y else [(p,x,y)]
    D=d(a,b); n=[q for q in D if isinstance(q[1],(int,float)) and isinstance(q[2],(int,float))]
    print(os.path.basename(f), len(D),"cambios; mayor", round(max([abs(q[2]-q[1]) for q in n] or [0]),3), [q for q in D if "dur" in q[0] or "inicio" in q[0]][:3], [q for q in D if q not in n][:2])
