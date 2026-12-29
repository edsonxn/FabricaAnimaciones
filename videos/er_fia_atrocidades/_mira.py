"""Cuadros reales sueltos (clip + capa FX) en grande: python _mira.py salida.jpg t1 t2 …"""
import sys,os,cv2,numpy as np
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),'../../nucleo']
import secuencia_fx as SF
c=SF.cargar(); o=[]
for t in map(float,sys.argv[2:]):
    k=next((i for i,b in enumerate(c.bs) if b["t0"]<=t<b["t1"]),len(c.bs)-1); b=c.bs[k]; f=c.S._fuente(b,k,True,c)
    im=c.aplicar(c.envolver(f,b).cuadro(t),t)
    if getattr(f,"cap",None) is not None: f.cap.release()
    im=cv2.resize(im,(960,540),interpolation=cv2.INTER_AREA); cv2.putText(im,f"{t:.1f}",(8,24),0,.7,(90,214,255),2); o.append(im)
if len(o)%2: o.append(np.zeros_like(o[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+2]) for i in range(0,len(o),2)]),[1,85])
