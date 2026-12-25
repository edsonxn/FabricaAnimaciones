import cv2,sys,numpy as np
v=cv2.VideoCapture('final/T2.mp4'); P='../previews/_camara/'
def g(ts,sal,n,w):
    o=[]
    for t in ts:
        v.set(cv2.CAP_PROP_POS_FRAMES,round(t*30)); ok,f=v.read(); f=cv2.resize(f,(w,w*9//16),interpolation=cv2.INTER_AREA); cv2.putText(f,f'{t:.2f}',(6,w*9//16-8),0,.7,(0,255,255),2); o.append(f)
    o+=[np.zeros_like(o[0])]*(-len(o)%n); cv2.imwrite(P+sal+'.jpg',np.vstack([np.hstack(o[i:i+n]) for i in range(0,len(o),n)]),[1,88])
r=lambda a,b,p:list(np.arange(a,b+1e-6,p))
g(r(27.9,29.0,1/30),'T2v_caida',5,400); g(r(24,25.2,1/30),'T2v_agarre',5,400)
g(r(0,6,.4),'T2v_a',3,640); g(r(9,18,.5),'T2v_b',3,640); g(r(34,40,.4),'T2v_c',3,640); g([41.5,43,43.5,44,44.5,44.9,45.1,45.3,45.6],'T2v_d',3,640)
