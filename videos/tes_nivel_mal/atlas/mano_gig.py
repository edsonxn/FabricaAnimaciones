import re,sys,numpy as np
src=open('C:/FabricaAnimaciones/videos/tes_nivel_mal/atlas/mira_pose.py',encoding='utf8').read().split('fig, ax')[0]
sys.argv=['x','o',sys.argv[1] if len(sys.argv)>1 else 'gigante']; exec(src)
import matplotlib.pyplot as plt
nm=[n.get('name','') for n in N]
i=next(k for k,n in enumerate(N) if n.get('mesh') is not None and 'giant_base' in j['meshes'][n['mesh']]['name'])
sk=j['skins'][N[i]['skin']]; ib=acc(sk['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1); JN=[nm[a] for a in sk['joints']]
bind={n:np.linalg.inv(m)[:3,3] for n,m in zip(JN,ib)}
lado='R'
for k in ('Forearm','Hand','Index1','Index2','Index3','Middle1','Middle3','Ring1','Pinkie1','Pinkie3','Thumb1','Thumb2','Thumb3'):
    for n in JN:
        if k in n and 'Twist' not in n and (n.endswith('.R') or ' R ' in n): print(n,bind[n].round(1))
p=j['meshes'][N[i]['mesh']]['primitives'][0]; v=acc(p['attributes']['POSITION']); J=acc(p['attributes']['JOINTS_0']).astype(int); W=acc(p['attributes']['WEIGHTS_0'])
hs=[a for a,n in enumerate(JN) if any(q in n for q in('Hand','Index','Middle','Ring','Pinkie','Thumb')) and (n.endswith('.R') or ' R ' in n)]
sel=(np.isin(J,hs)*W).sum(1)>.5; h=v[sel]; print('malla mano',h.min(0).round(1),h.max(0).round(1))
fig,ax=plt.subplots(1,3,figsize=(18,6))
for a,(x,y) in zip(ax,((0,1),(0,2),(2,1))): 
    a.scatter(h[:,x],h[:,y],s=3,c='#999'); 
    for n in JN:
        if n in bind and (' R ' in n or n.endswith('.R')) and any(q in n for q in('Hand','Index','Middle','Ring','Pinkie','Thumb')): a.plot(bind[n][x],bind[n][y],'r.'); a.annotate(n[-7:],(bind[n][x],bind[n][y]),fontsize=6)
    a.set_aspect('equal'); a.set_title('xyz'[x]+'-'+'xyz'[y])
plt.savefig('C:/FabricaAnimaciones/videos/tes_nivel_mal/atlas/rev/_p.png',dpi=60)
