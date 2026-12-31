import sys,traza
from PIL import Image,ImageDraw
A='C:/FabricaAnimaciones/videos/novela_vancleef/set/'
n=sys.argv[1]; x0,z0,al=map(float,sys.argv[2:5])
al2=al
im=traza.foto([(A+g+'.glb',0,0,0,0,1,'matas') for g in n.split(',')],(x0,al,z0+.01),(x0,0,z0),60,1600,1000,niebla=1e7); d=ImageDraw.Draw(im); e=500/(al*.57735)
for i in range(-100,101,5):
    X=800+(i-x0)*e; Z=500+(i-z0)*e
    if 0<X<1600: d.line((X,0,X,1000),fill=(255,0,0) if i%10==0 else (120,60,60)); d.text((X+2,2),str(i),(255,255,0))
    if 0<Z<1000: d.line((0,Z,1600,Z),fill=(255,0,0) if i%10==0 else (120,60,60)); d.text((2,Z+2),str(i),(255,255,0))
im.save('previews/_x.jpg')
