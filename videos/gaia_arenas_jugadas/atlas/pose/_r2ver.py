import json, numpy as np, cv2, sys
from _pnp5 import proy
P=json.load(open('col_pentagono.json'))
p=json.loads(sys.argv[1]); out=sys.argv[2]
I=cv2.imread('R2_juego.jpg')
for (k,d),col in zip(P.items(),[(255,0,255),(0,255,255),(255,255,0)]):
    pts=proy([[a[0],d['y'],a[1]] for a in d['esquinas']],p).astype(int); cv2.polylines(I,[pts.reshape(-1,1,2)],True,col,3)
def caja(x0,x1,z0,z1,y0,y1,col):
    V=[[x,y,z] for x in (x0,x1) for y in (y0,y1) for z in (z0,z1)]
    v=proy(V,p).astype(int)
    for i in range(8):
        for j in range(i+1,8):
            if bin(i^j).count('1')==1: cv2.line(I,tuple(v[i]),tuple(v[j]),col,2)
for (px,pz) in ((2229.84,2809.79),(2253.75,2863.26),(2277.72,2809.55)):
    caja(px-6.25,px+6.25,pz-6.25,pz+6.25,3259.6,3268.6,(0,128,255))
    caja(px-2.55,px+2.55,pz-2.55,pz+2.55,3266.2,3279.3,(0,0,255))
cv2.imwrite(out,cv2.resize(I,(960,540)))
