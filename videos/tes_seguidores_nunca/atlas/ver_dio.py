import json, sys, numpy as np
from PIL import Image, ImageDraw
N=sys.argv[1:]; o=Image.new('RGB',(len(N)*400,2*400))
for i,n in enumerate(N):
    ter=json.load(open(f'diorama/{n}.json')); pol=json.load(open(f'diorama/{n}_pol.json')); ca=ter['caja']
    alt=Image.open(f'diorama/{n}_alt.png'); a=np.asarray(alt.convert('F')); a=a/a.max()
    m=Image.new('L',alt.size); P=lambda W:[((u-ca[0])/(ca[2]-ca[0])*W,(v-ca[1])/(ca[3]-ca[1])*W) for u,v in pol]; ImageDraw.Draw(m).polygon(P(alt.width),fill=255); mm=np.asarray(m)>0
    q=a[mm]*ter['alto']; print(n,'min',round(float(q.min()),2),'p5-p95',[round(float(x),2) for x in np.percentile(q,(5,50,95))],'max',round(float(q.max()),2),'z',ter['hmin'],ter['hmax'])
    im=Image.fromarray((a*255).astype('u1')).convert('RGB').resize((400,400)); ag=Image.open(f'diorama/{n}_agua.png').convert('L').resize((400,400)); im.paste((40,110,220),(0,0),ag.point(lambda v:200 if v>60 else 0)); ImageDraw.Draw(im).polygon(P(400),outline='red'); o.paste(im,(i*400,0))
    im=Image.open(f'diorama/{n}_pin.png').convert('RGB').resize((400,400)); o.paste(im,(i*400,400))
o.save('rev/dioramas.jpg',quality=80)
