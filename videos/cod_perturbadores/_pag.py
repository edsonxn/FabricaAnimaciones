import sys,os
from PIL import Image
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'_sb')
out=sys.argv[1]; g=[Image.open(os.path.join(D,a.replace(':','_')+'.jpg')) for a in sys.argv[2:]]
g=[x.resize((960,int(x.height*960/x.width))) for x in g]
c=[[],[]];h=[0,0]
for x in g:
    i=0 if h[0]<=h[1] else 1; c[i].append((h[i],x)); h[i]+=x.height
s=Image.new('RGB',(1920,max(h)))
for i in (0,1):
    for y,x in c[i]: s.paste(x,(i*960,y))
s.save(os.path.join(D,out+'.jpeg'),quality=84); print(out,s.size)
