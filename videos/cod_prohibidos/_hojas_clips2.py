# -*- coding: utf-8 -*-
"""Hojas rápidas: 3 cuadros por clip con -ss antes de -i, 8 a la vez. python _hojas_clips2.py 57 90"""
import json,os,subprocess,sys,textwrap
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
import io
B={b['id']:b for b in json.load(open('beats.json',encoding='utf8'))}
a=sys.argv[1:]; ids=[f'scene-{int(x):03d}' for x in a[1:]] if a[0]=='l' else [f'scene-{i:03d}' for i in range(int(a[0]),int(a[1])+1)]
ids=[i for i in ids if os.path.exists(f'medios/{i}.mp4')]
F=ImageFont.truetype('arial.ttf',15)
def c(x):
    i,k=x; L=B[i]['t1']-B[i]['t0']
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(max(0,L*k)),'-i',f'medios/{i}.mp4','-frames:v','1','-vf','scale=320:180','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
    return Image.open(io.BytesIO(r)).convert('RGB') if r else Image.new('RGB',(320,180),'red')
K=(.04,.35,.65,.95)
with ThreadPoolExecutor(6) as ex: im=list(ex.map(c,[(i,k) for i in ids for k in K]))
for h in range(0,len(ids),10):
    g=ids[h:h+10]; s=Image.new('RGB',(1600,180*len(g)),(20,20,20)); d=ImageDraw.Draw(s)
    for r,i in enumerate(g):
        for q in range(4): s.paste(im[(h+r)*4+q],(q*320,r*180))
        d.multiline_text((1288,r*180+6),i+'\n'+'\n'.join(textwrap.wrap(B[i]['texto'],40)),font=F,fill='white')
    s.save(f'previews/medios/r_{h//10}.jpg',quality=80)
print(len(ids),ids[0],ids[-1])
