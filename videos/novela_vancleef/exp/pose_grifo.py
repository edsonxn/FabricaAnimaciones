import json,struct,numpy as np,sys
from PIL import Image,ImageDraw
def carga(f):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; g=json.loads(b[20:20+n]); return g,b[20+n+8:]
def acc(g,B,i):
    a=g['accessors'][i]; v=g['bufferViews'][a['bufferView']]; k={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}[a['type']]; dt={5126:np.float32,5123:np.uint16,5121:np.uint8,5125:np.uint32}[a['componentType']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); s=v.get('byteStride')
    if s and s!=k*np.dtype(dt).itemsize: return np.stack([np.frombuffer(B,dt,k,o+j*s) for j in range(a['count'])])
    return np.frombuffer(B,dt,a['count']*k,o).reshape(-1,k)
def Rq(q): x,y,z,w=q/np.linalg.norm(q); return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def pose(f,anim,t):
    g,B=carga(f); N=g['nodes']; T=[np.array(n.get('translation',[0,0,0]),float) for n in N]; Q=[np.array(n.get('rotation',[0,0,0,1]),float) for n in N]; S=[np.array(n.get('scale',[1,1,1]),float) for n in N]; toc=set()
    if anim:
        an=next(a for a in g['animations'] if a['name'].startswith(anim+' '))
        for c in an['channels']:
            s=an['samplers'][c['sampler']]; k=acc(g,B,s['input'])[:,0]; v=acc(g,B,s['output']); i=np.clip(np.searchsorted(k,t)-1,0,len(k)-1); j=min(i+1,len(k)-1); w=0 if j==i else np.clip((t-k[i])/(k[j]-k[i]),0,1); x=v[i]*(1-w)+(v[j] if (v[i]@v[j]>0 or c['target']['path']!='rotation') else -v[j])*w; q=c['target']; {'translation':T,'rotation':Q,'scale':S}[q['path']][q['node']]=x.astype(float); toc.add(q['node'])
    pa={c:i for i,n in enumerate(N) for c in n.get('children',[])}; M={}
    def mun(i):
        if i in M: return M[i]
        m=np.eye(4); m[:3,:3]=Rq(Q[i])*S[i]; m[:3,3]=T[i]; M[i]=mun(pa[i])@m if i in pa else m; return M[i]
    sk=g['skins'][0]; ib=acc(g,B,sk['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1); JM=np.stack([mun(j)@ib[k] for k,j in enumerate(sk['joints'])]); P=[]
    for n in N:
        if 'mesh' not in n or 'skin' not in n: continue
        for p in g['meshes'][n['mesh']]['primitives']:
            a=p['attributes']; V=np.c_[acc(g,B,a['POSITION']),np.ones(g['accessors'][a['POSITION']]['count'])]; J=acc(g,B,a['JOINTS_0']); W=acc(g,B,a['WEIGHTS_0']).astype(float); W=W/W.sum(1,keepdims=True); P.append(np.einsum('nk,nkij,nj->ni',W,JM[J],V)[:,:3])
    return np.concatenate(P),{N[j]['name']:mun(j)[:3,3] for j in sk['joints']},{N[i].get('name') for i in toc}
if __name__=='__main__':
    im=Image.new('RGB',(1500,900),(30,30,30)); d=ImageDraw.Draw(im)
    for k,(a,t) in enumerate([(None,0),('Stand',0),('Stand',1),('Settle',.5),('MountSpecial',1.),('MountSpecial',1.8),('Walk',.3),('CombatWound',.4),('ShuffleLeft',.2),('StandWound',.4)]):
        V,H,toc=pose('npc/grifo_a.glb',a,t); x0,y0=k%5*300+150,k//5*450+400
        for z,y in V[::2][:,[2,1]]: d.point((x0+z*28,y0-y*28),(230,210,160))
        d.text((x0-140,y0-380),f'{a} {t} ancho {np.ptp(V[:,2]):.1f} alto {np.ptp(V[:,1]):.1f}',(255,255,255))
        if a=='Stand' and t==0:
            _,H0,_=pose('npc/grifo_a.glb',None,0); print('alas (|z|>1):',[(n,np.round(p,1).tolist(),n in toc) for n,p in H0.items() if abs(p[2])>.9])
    im.save('previews/_x.jpg')
