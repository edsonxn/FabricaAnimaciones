import json,os,subprocess,sys
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
import fijar
B={b['id']:b for b in json.load(open('beats.json',encoding='utf8'))}
W=[(0.3,24.2),(57.2,91.2),(100.7,126.3),(158.5,178.9),(194.5,214),(239,261.5),(263,283.5),(306.2,338.5),(344.1,377.4),(390.6,442),(446,491.6),(500.9,532.7),(573.6,596.7),(597.1,615.1)]
ks=[int(a) for a in sys.argv[1:]] or sorted(fijar.F)
def job(k):
    b=B[f'scene-{k:03d}']; T=[b['t0']+x*.25 for x in range(int((b['t1']-b['t0'])*4))]; T=[t for t in T if not any(a<=t<=c for a,c in W)]
    o=[]
    for i in range(5):
        t=T[min(len(T)-1,int((i+.5)*len(T)/5))]; f=f'previews/_c/v{k}_{i}.jpg'
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f"{t-b['t0']:.2f}",'-i',f"medios/{b['id']}.mp4",'-frames:v','1','-vf','scale=310:-2',f]); o.append((f,t-b['t0']))
    return k,o
R=list(ThreadPoolExecutor(4).map(job,ks))
for h in range(0,len(R),9):
    H=Image.new('RGB',(5*313,9*192)); d=ImageDraw.Draw(H)
    for r,(k,o) in enumerate(R[h:h+9]):
        d.text((3,r*192+2),f"{k} {fijar.F.get(k)} | {B[f'scene-{k:03d}']['texto'][:150]}",fill='yellow')
        for i,(f,t) in enumerate(o):
            if os.path.exists(f): H.paste(Image.open(f),(i*313,r*192+15)); d.text((i*313+4,r*192+16),f'+{t:.1f}',fill='red')
    H.save(f'previews/clipsv_{h//9+1}.jpg'); print(f'previews/clipsv_{h//9+1}.jpg')
