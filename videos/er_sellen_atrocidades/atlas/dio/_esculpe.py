# -*- coding: utf-8 -*-
"""Relieve a mano (24-dic): perdicion = meseta con acantilado, SIN los falsos lagos (b* bajo de la cresta) y con la loma de la
Cuarta Iglesia; gelmir = VOLCÁN: borde del cráter alto, lava hundida, laderas que bajan hasta el corte. Parte de _alt.orig.png."""
import os,json,cv2,numpy as np
D=os.path.dirname(os.path.abspath(__file__)); P=lambda n:os.path.join(D,n)
def guarda(z,f): cv2.imwrite(P(z+'_alt.png'),(np.clip(f,0,1)*65535).astype(np.uint16))
el=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
# --- perdicion
o=cv2.imread(P('perdicion_alt.orig.png'),-1).astype(np.float32)/65535; h,w=o.shape
m=cv2.morphologyEx((o>.02).astype(np.uint8),cv2.MORPH_CLOSE,el(81)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,el(41))
d=cv2.distanceTransform(m,cv2.DIST_L2,5); cau=np.clip(d/34,0,1)**.6
C=(.335,.845,.405,.925); px=lambda u,v:(int((u-C[0])/(C[2]-C[0])*w),int((v-C[1])/(C[3]-C[1])*h))
yy,xx=np.mgrid[:h,:w]; dom=lambda uv,r,k:k*np.exp(-(((xx-px(*uv)[0])**2+(yy-px(*uv)[1])**2)/(2*(r*w)**2)))
f=cau*(.62+dom((.3665,.8755),.10,.24)-dom((.3625,.8868),.05,.10)+.10*cv2.GaussianBlur(o,(0,0),16)); f=cv2.GaussianBlur(f,(0,0),7)*(cv2.GaussianBlur(m.astype(np.float32),(0,0),3)>.5); guarda('perdicion',f)
cv2.imwrite(P('perdicion_agua.png'),np.zeros_like(cv2.imread(P('perdicion_agua.png'),-1)) if cv2.imread(P('perdicion_agua.png'),-1).ndim==2 else cv2.imread(P('perdicion_agua.png'),-1)*0)
# --- gelmir
o=cv2.imread(P('gelmir_alt.orig.png'),-1).astype(np.float32)/65535; h,w=o.shape; r=cv2.resize(cv2.imread(P('gelmir_rec.jpg')),(w,h))
H=cv2.cvtColor(r,cv2.COLOR_BGR2HSV); lava=(((H[...,0]<14)|(H[...,0]>174))&(H[...,1]>165)&(H[...,2]>95)).astype(np.uint8); lava=cv2.morphologyEx(cv2.morphologyEx(lava,cv2.MORPH_OPEN,el(5)),cv2.MORPH_CLOSE,el(91))
n,lab,st,_=cv2.connectedComponentsWithStats(lava); lava=(lab==1+np.argmax(st[1:,4])).astype(np.uint8)
d=cv2.distanceTransform(1-lava,cv2.DIST_L2,5)/w; m=(o>.02).astype(np.uint8); b=cv2.distanceTransform(m,cv2.DIST_L2,5)/w
f=.42*(lava>0)+(lava==0)*(.42+.55*np.clip(d/.075,0,1)**1.3)*np.where(d<.075,1,np.exp(-(np.maximum(d-.075,0)/.24)**1.4)*.8+.2)
f=f*np.clip(b/.05,0,1)**.8+.09*(cv2.GaussianBlur(o,(0,0),9)-.8)*(d>.02)*np.clip(b/.05,0,1); guarda('gelmir',cv2.GaussianBlur(f.astype(np.float32),(0,0),9))
print('lava %',lava.mean()*100)
L=[]
for z in('perdicion','gelmir'):
    a=cv2.imread(P(z+'_alt.png'),-1).astype(np.float32)/65535; a=cv2.resize(a,(600,int(600*a.shape[0]/a.shape[1]))); gy,gx=np.gradient(a*110); s=np.clip(.6-gx*.35-gy*.35,0,1); L.append(np.hstack([(a*255).astype(np.uint8),(s*255).astype(np.uint8)])[:560])
cv2.imwrite(P('../_pruebas/dio2.jpg'),np.vstack(L))
