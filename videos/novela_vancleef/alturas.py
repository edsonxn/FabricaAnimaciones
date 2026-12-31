"""python alturas.py set x0 x1 z0 z1 paso → altura del techo (lo más alto) y del primer piso, en una reja"""
import sys,numpy as np,traza
A='C:/FabricaAnimaciones/videos/novela_vancleef/set/'
def cae(T,x,z):
    a,b,c=T[:,0],T[:,1],T[:,2]; d=(b[:,0]-a[:,0])*(c[:,2]-a[:,2])-(c[:,0]-a[:,0])*(b[:,2]-a[:,2]); mal=abs(d)<1e-6; d=np.where(mal,1,d)
    u=((x-a[:,0])*(c[:,2]-a[:,2])-(c[:,0]-a[:,0])*(z-a[:,2]))/d; v=((b[:,0]-a[:,0])*(z-a[:,2])-(x-a[:,0])*(b[:,2]-a[:,2]))/d
    k=~mal&(u>=0)&(v>=0)&(u+v<=1); return np.sort((a[:,1]+u*(b[:,1]-a[:,1])+v*(c[:,1]-a[:,1]))[k])
if __name__=='__main__':
    n=sys.argv[1]; x0,x1,z0,z1,p=map(float,sys.argv[2:7]); T=np.concatenate([q[0][q[2]] for q in traza.malla(A+n+'.glb','')])
    T=T[(T[:,:,0].max(1)>x0-1)&(T[:,:,0].min(1)<x1+1)&(T[:,:,2].max(1)>z0-1)&(T[:,:,2].min(1)<z1+1)]
    xs=np.arange(x0,x1+.01,p); print('z\\x  '+' '.join(f'{x:5.1f}' for x in xs))
    for z in np.arange(z0,z1+.01,p):
        q=[cae(T,x+.013,z+.017) for x in xs]; print(f'{z:5.1f}',' '.join(f'{h[-1]:5.1f}' if len(h) else '  .  ' for h in q))
