# render por software (CPU, pintor) del GLB del coliseo para comparar poses sin GPU
import numpy as np, trimesh, cv2, json, sys, pickle, os
GLB='C:/FabricaAnimaciones/videos/_kit_atlas3d/wx/mundo/maldraxxus_coliseo.glb'
CACHE='_soft_coliseo.pkl'
def carga(cx=2253.8, cz=2836, R=75):
    if os.path.exists(CACHE): return pickle.load(open(CACHE,'rb'))
    sc=trimesh.load(GLB,force='scene'); V=[];C=[];N=[];NM=[]
    for node in sc.graph.nodes_geometry:
        T,gn=sc.graph[node]; g=sc.geometry[gn]
        v=trimesh.transform_points(g.vertices,T); f=g.faces; tri=v[f]; cen=tri.mean(1)
        m=(np.hypot(cen[:,0]-cx,cen[:,2]-cz)<R)
        if not m.any(): continue
        col=np.full((len(f),3),150.)
        try:
            vis=g.visual
            if hasattr(vis,'uv') and vis.uv is not None and getattr(vis.material,'baseColorTexture',None) is not None:
                im=np.asarray(vis.material.baseColorTexture.convert('RGB'),float); h,w=im.shape[:2]
                uv=vis.uv[f].mean(1); uu=(uv[:,0]%1*(w-1)).astype(int); vv=((1-uv[:,1]%1)*(h-1)).astype(int); col=im[vv,uu]
            elif hasattr(vis,'material') and getattr(vis.material,'baseColorFactor',None) is not None:
                col[:]=np.asarray(vis.material.baseColorFactor[:3],float)
        except Exception as e: pass
        n=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
        V.append(tri[m]);C.append(col[m]);N.append(n[m]);NM+= [node]*int(m.sum())
    d=dict(V=np.concatenate(V),C=np.concatenate(C),N=np.concatenate(N),NM=np.array(NM))
    pickle.dump(d,open(CACHE,'wb')); return d
def render(D,p,W=960,H=540,oculta=None):
    tx,tz,ty,d,yaw,pitch,vfov,ppx=p
    y,pi=np.radians(yaw),np.radians(pitch)
    fw=np.array([np.sin(y)*np.cos(pi),-np.sin(pi),-np.cos(y)*np.cos(pi)]); Cc=np.array([tx,ty,tz])-d*fw
    r=np.array([np.cos(y),0,np.sin(y)]); up=np.cross(r,fw); f=540/np.tan(np.radians(vfov)/2)
    V=D['V']-Cc; z=V@fw; X=ppx+f*(V@r)/z; Y=540-f*(V@up)/z
    ok=(z>0.5).all(1)
    if oculta is not None: ok&=~np.array([oculta in s for s in D['NM']])
    L=np.array([.4,.8,.3]);L/=np.linalg.norm(L)
    sh=.45+.55*np.abs(D['N']@L)
    cols=np.clip(D['C']*sh[:,None],0,255)
    idx=np.where(ok)[0]; idx=idx[np.argsort(-z[idx].mean(1))]
    s=W/1920; im=np.zeros((H,W,3),np.uint8)
    pts=np.stack([X,Y],-1)*s
    for i in idx:
        q=pts[i]
        if np.abs(q).max()>5000: continue
        cv2.fillConvexPoly(im,np.round(q*4).astype(np.int32),tuple(int(c) for c in cols[i][::-1]),lineType=cv2.LINE_AA,shift=2)
    return im
if __name__=='__main__':
    D=carga(); print(len(D['V']),'tri')
    p=json.loads(sys.argv[1]); out=sys.argv[2]
    im=render(D,p,oculta=sys.argv[3] if len(sys.argv)>3 else None)
    ref=cv2.resize(cv2.imread(sys.argv[4] if len(sys.argv)>4 else 'R2_juego.jpg'),(960,540))
    cv2.imwrite(out,np.hstack([im,cv2.addWeighted(ref,.5,im,.5,0)]))
