import pickle,numpy as np,sys,json
def choques(D,a,b):
    V=D['V']; d=b-a; L=np.linalg.norm(d); d=d/L
    e1=V[:,1]-V[:,0]; e2=V[:,2]-V[:,0]; p=np.cross(d,e2); det=(e1*p).sum(1); ok=np.abs(det)>1e-9
    inv=np.where(ok,1/np.where(ok,det,1),0); s=a-V[:,0]; u=(s*p).sum(1)*inv; q=np.cross(s,e1); v=(q*d).sum(1)*inv; t=(q*e2).sum(1)*inv
    m=ok&(u>=0)&(v>=0)&(u+v<=1)&(t>0.3)&(t<L-0.3)
    return sorted(set((round(float(x),1),str(n)) for x,n in zip(t[m],D['NM'][m])))
if __name__=='__main__':
    D=pickle.load(open(sys.argv[1],'rb')); A=np.array(json.loads(sys.argv[2]),float); B=np.array(json.loads(sys.argv[3]),float)
    for h in json.loads(sys.argv[4]):
        a=A.copy();a[1]+=h;b=B.copy();b[1]+=h; print('altura +%.1f'%h, 'largo %.1f yd'%np.linalg.norm(b-a), choques(D,a,b)[:6])
