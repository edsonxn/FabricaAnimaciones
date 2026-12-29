"""largo de cada peinado del juego (por CPU, sin Blender): z mínima y ancho de sus vértices"""
import sys,struct,numpy as np
sys.path.insert(0,'C:/FabricaAnimaciones/nucleo/atlas3d/bethesda')
import modelo as MO, nif as N
B=MO._abre(MO.JUEGOS['fo']['mallas']); r=[]
for a in B:
    for x in a.lista('meshes/characters/hair/hair*.nif'):
        if 'child' in x or 'ghoul' in x: continue
        d=a.lee(x)
        T,pos,cad,_=N._bloques(d)
        k=0
        for t,o in zip(T,pos):
            if t in('NiTriShapeData','NiTriStripsData'):
                n=struct.unpack_from('<H',d,o+4)[0]
                if d[o+8]: 
                    v=np.frombuffer(d,'<f4',n*3,o+9).reshape(-1,3); r.append((float(v[:,2].min()),x.split('/')[-1],k,n,v.min(0).round(1),v.max(0).round(1),[c for c in cad if 'hat' in c.lower() or 'hair' in c.lower()][:5]))
                k+=1
for q in sorted(r,key=lambda q:q[0]): print(*q)
