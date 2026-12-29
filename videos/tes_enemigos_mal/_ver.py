import sys; sys.path.insert(0,r'C:/FabricaAnimaciones/videos/tes_enemigos_mal')
from _limpia import limpia
f,a,n=sys.argv[1],sys.argv[2],int(sys.argv[3])
t=limpia(f); i=t.find(a); print('=====',f,a,i); print(t[i:i+n])
