"""Pega la interfaz encima de los vistazos: python exp/junta.py salida.jpg img:t,t,t …"""
import sys; A=sys.argv[1:]; sys.argv=["post_1.py","ver"]; sys.path.insert(0,"."); import post_1 as P, numpy as np, cv2; from PIL import Image
o=[]
for a in A[1:]:
    f,ts=a.split(":"); im=Image.open(f).convert("RGB"); L=ts.split(","); w=im.width//len(L)
    for i,t in enumerate(L): t=float(t); q=np.asarray(im.crop((i*w,0,i*w+w,w*9//16)).resize((1920,1080))); e=P.encima(t); q=Image.fromarray(q).convert("RGBA"); e and q.alpha_composite(e); o.append(np.asarray(q.convert("RGB").resize((800,450))))
Image.fromarray(np.vstack([np.hstack(o[i:i+3]) for i in range(0,len(o),3)])).save(A[0],quality=88)
