"""_plantag.py <glb> cx cy cz x0 x1 y0 y1 paso [piso]: planta en letras de cualquier sec_*.glb hecho por nif_cpu (coordenadas del juego) por triángulos"""
import sys, numpy as np, trimesh
n=sys.argv[1]; cx,cy,cz,x0,x1,y0,y1,p=map(float,sys.argv[2:10]); piso=float(sys.argv[10]) if len(sys.argv)>10 else 0
s=trimesh.load("../../_kit_atlas3d/modelos_fo/"+n+".glb",process=False,force="scene"); X=int((x1-x0)/p)+1; Y=int((y1-y0)/p)+1; G=np.zeros((Y,X),bool); Sf=np.full((Y,X),-9e9)
for nd in s.graph.nodes_geometry:
    M,g=s.graph[nd]; m=s.geometry[g]; v=trimesh.transform_points(m.vertices,M); t=v[m.faces]
    A=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)/2; k=np.clip((A/(p*p/6)).astype(int)+2,2,900)
    r=np.random.default_rng(1); i=np.repeat(np.arange(len(t)),k); a,b=r.random((2,len(i))); f=a+b>1; a[f],b[f]=1-a[f],1-b[f]
    q=t[i,0]+a[:,None]*(t[i,1]-t[i,0])+b[:,None]*(t[i,2]-t[i,0]); q=np.vstack([q,v])
    x=q[:,0]+cx; y=cy-q[:,2]; h=q[:,1]+cz-cz-piso; I=((x-x0)/p).astype(int); J=((y-y0)/p).astype(int); o=(I>=0)&(I<X)&(J>=0)&(J<Y); e=o&(h>9)&(h<105); G[J[e],I[e]]=True
    o2=o&(h<=9); np.maximum.at(Sf,(J[o2],I[o2]),h[o2])
print("       "+"".join(str(int((x0+i*p)//100)%10) for i in range(X)))
for j in range(Y-1,-1,-1): print(f"{int(y0+j*p):6d} "+"".join("#" if G[j,i] else ("." if Sf[j,i]>-60 else " ") for i in range(X)))
