import numpy as np,cv2
from _pose import M,vista
m=M('modelos/vivo_mensajero_cava_s15.glb'); o=[]
for q in ('P_DLCPittShovel01:0','P_Scrap,01:0','P_Scrap03:0','P_Scrap04:0','P_Scrap:0','P_Scrar02:0'):
    ms=m.malla('hoyo',3,solo=lambda n:n in(q,'P_DLCPittShovel01:0'))
    v=np.vstack([x[1] for x in ms if x[0]!='P_DLCPittShovel01:0'] or [ms[0][1]]); c=(v.min(0)+v.max(0))/2; print(q,v.min(0).round(),v.max(0).round())
    ms=[(a,b-np.array([-85,0,-88]),d,e,f) for a,b,d,e,f in ms]
    im=vista(ms,yaw=30,incl=30,yc=68,alto=50,W=600,H=450); cv2.putText(im,q,(5,20),0,.6,(0,255,255),1); o.append(im)
cv2.imwrite('../previews/_camara/z_p.jpg',np.vstack([np.hstack(o[:3]),np.hstack(o[3:])]))
