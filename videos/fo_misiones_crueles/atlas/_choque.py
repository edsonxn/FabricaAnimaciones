"""_choque.py T1 [radio]: qué pieza del sitio tiene la cámara encima o delante (a menos de `radio` unidades del mapa), cada .25 s. Respeta `oculta` como atlas.js."""
import json,re,sys,math,numpy as np,trimesh
T=sys.argv[1]; R=float(sys.argv[2]) if len(sys.argv)>2 else .45; d=json.load(open(f"tomas/{T}.json",encoding="utf-8")); K=d["camara"]
S=[c for c in d["capas"] if c["tipo"]=="modelo" and "/sec_" in c.get("gltf","")]; CA={}
def carga(g):
    if g not in CA:
        s=trimesh.load("../../.."+g,process=False,force="scene"); L=[]
        for n in s.graph.nodes_geometry:
            M,k=s.graph[n]; m=s.geometry[k]; v=trimesh.transform_points(m.vertices,M); t=v[m.faces]; r=np.random.default_rng(0); A=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)/2
            kk=np.clip((A/150).astype(int)+1,1,1500); i=np.repeat(np.arange(len(t)),kk); a,b=r.random((2,len(i))); f=a+b>1; a[f],b[f]=1-a[f],1-b[f]; L.append((n,t[i,0]+a[:,None]*(t[i,1]-t[i,0])+b[:,None]*(t[i,2]-t[i,0])))
        CA[g]=L
    return CA[g]
def kv(t,k,df=0):
    for a,b in zip(K,K[1:]):
        if a["t"]<=t<=b["t"]: q=(t-a["t"])/(b["t"]-a["t"]+1e-9); q=q*q*(3-2*q); return a.get(k,df)+(b.get(k,df)-a.get(k,df))*q
    return K[-1].get(k,df)
for t in np.arange(0,d["a"],.25):
    if kv(t,"dist")>4: continue
    u,v,D,i,g,s=[kv(t,k) for k in ("u","v","dist","incl","giro","sobre")]; i,g=math.radians(i),math.radians(g); B=np.array([u*100,s,v*100]); C=B+D*np.array([math.sin(g)*math.cos(i),math.sin(i),math.cos(g)*math.cos(i)]); f=(B-C)/D; H={}
    for c in S:
        if not c["t0"]<=t<=c["t1"]: continue
        for n,p in carga(c["gltf"]):
            if c.get("oculta") and re.search(c["oculta"],n.replace(".",""),re.I) : continue
            q=p*c["escala"]+[c["u"]*100,0,c["v"]*100]-C; r=np.linalg.norm(q,axis=1); e=(r<R)&(q@f>.3*r)&(r>0) | (r<.06)
            if e.sum()>3: H[n]=(int(e.sum()),round(float(r[e].min()),2))
    if H: print(f"{t:5.2f}",sorted(H.items(),key=lambda z:-z[1][0])[:5])
