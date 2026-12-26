"""Cuadros reales (clip + capa) de los segundos pedidos: python avance/cuadros.py salida.jpg t1 t2 …"""
import os, sys, importlib.util
import cv2, numpy as np
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D); sys.path[:0]=[D, os.path.join(D,"../../nucleo")]
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import secuencia_fx as SF
c=SF.cargar(); S=c.S; M=[]
for t in map(float,sys.argv[2:]):
    k=next(j for j,b in enumerate(c.bs) if b["t0"]<=t<b["t1"]); b=c.bs[k]
    m=cv2.resize(c.aplicar(c.envolver(S._fuente(b,k,True,c),b).cuadro(t),t),(640,360),interpolation=cv2.INTER_AREA); cv2.putText(m,f"{t:.1f}",(8,352),0,.6,(0,255,255),2); M.append(m)
while len(M)%4: M.append(np.zeros_like(M[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(M[i:i+4]) for i in range(0,len(M),4)]),[1,88])
