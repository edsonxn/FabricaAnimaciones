import lugar,math,os,numpy as np,collections
L=lugar.ARROYO; cx,cz=lugar.MAX-L['centro'][0],lugar.MAX-L['centro'][1]
c=np.load('set/arroyo_alto.npz')['c']
def pon(n,t='29_52'):
    for w in lugar.filas(t):
        f=lugar.ruta(lugar.ADT,w)
        if os.path.basename(f)==n+'.obj':
            po=np.array([lugar.MAX-float(w['PositionX']),float(w['PositionY']),lugar.MAX-float(w['PositionZ'])]); R=lugar.rz(90+float(w['RotationY']))@lugar.ry(float(w['RotationX']))@lugar.rx(float(w['RotationZ'])); return f,lugar.C@R@lugar.C.T,po-c
if __name__=='__main__':
    for n in ('az_deadmines_a_set0','moonbrook_humantwostory_set2'):
        f,M,p=pon(n); G=collections.defaultdict(list)
        for g,tx,b,P,N,U,i in lugar.obj(f): G[g,i].append((P@M.T+p).reshape(-1,3))
        print(n,p)
        for (g,i),q in G.items():
            q=np.concatenate(q); a,b=q.min(0),q.max(0)
            if a[0]<60 and b[0]>20 and b[2]>-30 or n.startswith('moon'): print('  ',g,i,a.round(1),b.round(1),len(q)//3)
