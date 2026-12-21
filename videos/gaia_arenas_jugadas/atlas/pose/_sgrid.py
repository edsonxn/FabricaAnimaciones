import sys,json,cv2,numpy as np
from _soft import carga,render
D=carga(); ref=cv2.resize(cv2.imread('R2_juego.jpg'),(640,360))
P=json.loads(sys.argv[1]); out=sys.argv[2]; rows=[]
for p in P:
    im=render(D,p,640,360)
    a=cv2.addWeighted(ref,.55,im,.45,0); cv2.putText(a,str([round(x,1) for x in p[:6]]),(5,350),0,.45,(0,255,255),1)
    rows.append(np.hstack([im,a]))
cv2.imwrite(out,np.vstack(rows))
