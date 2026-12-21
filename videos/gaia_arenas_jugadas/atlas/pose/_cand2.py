import sys, cv2, numpy as np, math
sys.path.insert(0, '.')
from proyecta import Escena
E = Escena('../../../_kit_atlas3d/wx/mundo/lordaeron_ruinas.glb', (1652, 1292), 170)
W,H=585,360; f=292
def cam(px,pz,yaw,pitch=40,d=25,h=3):
    y0=E.altura(px,pz) or 37
    yr=math.radians(yaw); fwd=np.array([math.sin(yr),0,-math.cos(yr)])
    return np.array([px,y0+h,pz])-fwd*d*math.cos(math.radians(pitch))+np.array([0,d*math.sin(math.radians(pitch)),0])
ims=[]
for P in [(1655,1250),(1675,1322)]:
    for yaw in range(0,360,45):
        im=E.render(cam(*P,yaw),yaw,40,f,W,H)
        cv2.putText(im,f'{P} y{yaw}',(6,22),0,.6,(0,255,255),2); ims.append(im)
g=np.vstack([np.hstack(ims[i:i+4]) for i in range(0,16,4)])
cv2.imwrite('cand2.jpg',g)
