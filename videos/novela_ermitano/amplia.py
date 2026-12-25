"""python amplia.py salida.jpg [rep] esc:seg[:x,y,ancho]…  → cuadros ampliados (aclarados)"""
import sys,glob
from PIL import Image,ImageDraw
P=[]
for a in sys.argv[2:]:
    q=a.split(':'); f=glob.glob(f'previews/rep*/r_{q[0]}/a3d_r_{q[0]}_{q[1]}.jpg')[0]
    im=Image.open(f).convert('RGB'); W,H=im.size
    if len(q)>2:
        x,y,w=map(float,q[2].split(',')); im=im.crop((int(x*W),int(y*H),int((x+w)*W),int((y+w)*H)))
    im=im.resize((660,371)).point(lambda v:int(255*(v/255)**(1/1.4))); ImageDraw.Draw(im).text((4,4),a,fill='yellow'); P.append(im)
o=Image.new('RGB',(1986,(len(P)+2)//3*374))
for i,im in enumerate(P): o.paste(im,(i%3*663,i//3*374))
o.save(sys.argv[1],quality=90)
