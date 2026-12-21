import sys, cv2, numpy as np, math
sys.path.insert(0, '.')
from proyecta import Escena
E = Escena('../../../_kit_atlas3d/wx/mundo/lordaeron_ruinas.glb', (1652, 1292), 170)
for p in [(1660,1250),(1680,1325),(1665,1278),(1620,1300)]:
    print(p, E.altura(*p))
y0 = E.altura(1660,1250)
W,H=878,540
ims=[]
# candidatos: jugador en P, cámara detrás a dist d mirando con yaw
cands=[((1650,1255),180),((1650,1255),135),((1680,1325),0),((1680,1325),-45),((1640,1330),30),((1690,1245),-150)]
for (px,pz),yaw in cands:
    d=22; pitch=30
    y=math.radians(yaw)
    fwd=np.array([math.sin(y),0,-math.cos(y)])
    C=np.array([px,y0+2,pz])-fwd*d*math.cos(math.radians(pitch))+np.array([0,d*math.sin(math.radians(pitch)),0])
    im=E.render(C,yaw,pitch,500,W,H)
    cv2.putText(im,f'{px},{pz} yaw{yaw}',(10,30),0,.8,(0,255,255),2)
    ims.append(im)
g=np.vstack([np.hstack(ims[i:i+2]) for i in range(0,6,2)])
cv2.imwrite('cand.jpg',g)
