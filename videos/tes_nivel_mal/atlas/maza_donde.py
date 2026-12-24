# dónde cae la cabeza de la maza en el clip «mazo» (coordenadas del .glb, en alturas de gigante)
import json, struct, sys, numpy as np
b=open("C:/FabricaAnimaciones/videos/_kit_atlas3d/modelos_tes/gigante.glb","rb").read(); L=struct.unpack("<I",b[12:16])[0]; j=json.loads(b[20:20+L]); B=b[28+L:]
CT={5126:("f4",4),5123:("u2",2),5121:("u1",1),5125:("u4",4)}; NC=dict(SCALAR=1,VEC2=2,VEC3=3,VEC4=4,MAT4=16)
def acc(i):
    a=j["accessors"][i]; v=j["bufferViews"][a["bufferView"]]; d,s=CT[a["componentType"]]; n=NC[a["type"]]; o=v.get("byteOffset",0)+a.get("byteOffset",0); st=v.get("byteStride",0) or s*n
    return np.array([np.frombuffer(B,d,n,o+st*k) for k in range(a["count"])],dtype=float)
an=j["animations"][0]; TR={}
for c in an["channels"]: s=an["samplers"][c["sampler"]]; TR[(c["target"]["node"],c["target"]["path"])]=(acc(s["input"])[:,0],acc(s["output"]))
def val(n,p,t,d):
    if (n,p) in TR: T,V=TR[(n,p)]; return V[np.argmin(abs(T-t))]
    return np.array(j["nodes"][n].get(p,d),float)
def M(n,t):
    if "matrix" in j["nodes"][n]: return np.array(j["nodes"][n]["matrix"]).reshape(4,4).T
    x,y,z,w=val(n,"rotation",t,[0,0,0,1]); R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
    m=np.eye(4); m[:3,:3]=R*val(n,"scale",t,[1,1,1]); m[:3,3]=val(n,"translation",t,[0,0,0]); return m
pad={h:i for i,n in enumerate(j["nodes"]) for h in n.get("children",[])}
def W(n,t): m=M(n,t); return W(pad[n],t)@m if n in pad else m
def pieles(filtro,t):
    out=[]
    for ni,n in enumerate(j["nodes"]):
        if "mesh" not in n: continue
        for p in j["meshes"][n["mesh"]]["primitives"]:
            if filtro not in j["materials"][p["material"]]["name"]: continue
            s=j["skins"][n["skin"]]; I=acc(s["inverseBindMatrices"]).reshape(-1,4,4).transpose(0,2,1); J=np.array([W(q,t)@I[k] for k,q in enumerate(s["joints"])])
            v=acc(p["attributes"]["POSITION"]); v=np.c_[v,np.ones(len(v))]; jo=acc(p["attributes"]["JOINTS_0"]).astype(int); w=acc(p["attributes"]["WEIGHTS_0"]); out.append(sum(w[:,k,None]*np.einsum("nij,nj->ni",J[jo[:,k]],v) for k in range(4))[:,:3])
    return np.vstack(out)
c=pieles("giant_base",0); H=np.ptp(c[:,1]); pie=c[:,1].min(); ce=(c[c[:,1]<pie+.1*H]).mean(0); f=c[c[:,1]<pie+.04*H]
print("altura",H,"pies centro",ce,"pies caja",f.min(0),f.max(0))
for t in (0,.6,1.0,1.2,1.3,1.38,1.6,2.0):
    m=pieles("GiantClub",t); d=m-ce; k=np.argsort(-np.hypot(d[:,0],d[:,2]))[:20]; q=m[k].mean(0); bajo=m[m[:,1].argmin()]
    print(t,"punta x,y,z/H",np.round([(q[0]-ce[0])/H,(q[1]-pie)/H,(q[2]-ce[2])/H],2),"mas bajo",np.round([(bajo[0]-ce[0])/H,(bajo[1]-pie)/H,(bajo[2]-ce[2])/H],2))
