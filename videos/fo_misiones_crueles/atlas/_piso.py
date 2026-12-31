"""_piso.py <sec glb> x y [x y …] : alturas z del juego donde la vertical corta el modelo"""
import sys, trimesh, numpy as np, json
n=sys.argv[1]; s=trimesh.load(f"../../_kit_atlas3d/modelos_fo/sec_{n}.glb",force="scene"); c=json.load(open(f"../../_kit_atlas3d/modelos_fo/sec_{n}.json"))["centro"]
P=list(map(float,sys.argv[2:]))
for X,Y in zip(P[::2],P[1::2]):
    q=np.array([X-c[0],-(Y-c[1])]); o=[]
    for nd in s.graph.nodes_geometry:
        M,g=s.graph[nd]; m=s.geometry[g]; v=trimesh.transform_points(m.vertices,M); t=v[m.faces][:,:,[0,2]]; y=v[m.faces][:,:,1]
        if not (v[:,[0,2]].min(0)<=q).all() or not (v[:,[0,2]].max(0)>=q).all(): continue
        a,b,d=t[:,0],t[:,1],t[:,2]; cr=lambda p,r:p[:,0]*r[:,1]-p[:,1]*r[:,0]
        A=cr(b-a,d-a); A=np.where(abs(A)<1e-9,1e9,A); w1=cr(q-a,d-a)/A; w2=cr(b-a,q-a)/A; k=(abs(cr(b-a,d-a))>1)&(w1>=0)&(w2>=0)&(w1+w2<=1)
        o+=[(round(float(z)+c[2]),nd[:22]) for z in ((1-w1-w2)*y[:,0]+w1*y[:,1]+w2*y[:,2])[k]]
    print(int(X),int(Y),sorted(set(o)))
