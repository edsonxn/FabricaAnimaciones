"""python barre_seg.py salida.jpg id:ini:fin:paso …  → cuadros exactos leyendo solo ese tramo (360p)"""
import sys, subprocess, os, yt_dlp
from PIL import Image, ImageDraw
from concurrent.futures import ThreadPoolExecutor
def uno(a):
    v,i,f,p=a.rsplit(':',3); i,f,p=float(i),float(f),float(p)
    with yt_dlp.YoutubeDL(dict(quiet=True,no_warnings=True,format='bv*[height<=360][protocol^=http]/18/bv*[height<=480]')) as y: u=y.extract_info('https://youtu.be/'+v,download=False)['url']
    d=f'previews/_c/s_{v}_{int(i)}'; os.makedirs(d,exist_ok=True)
    for x in os.listdir(d): os.remove(d+'/'+x)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(i),'-t',str(f-i),'-i',u,'-vf',f'fps=1/{p},scale=230:-2',d+'/%03d.jpg'])
    return v,i,p,[d+'/'+x for x in sorted(os.listdir(d))]
R=list(ThreadPoolExecutor(3).map(uno,sys.argv[2:])); ims=[]
for v,i,p,L in R:
    for k in range(0,len(L),8):
        r=Image.new('RGB',(8*232,146)); d=ImageDraw.Draw(r); d.text((2,1),v,fill='yellow')
        for j,x in enumerate(L[k:k+8]): r.paste(Image.open(x),(j*232,14)); d.text((j*232+100,1),f'{i+(k+j+.5)*p:.1f}s',fill='white')
        ims.append(r)
H=Image.new('RGB',(8*232,146*len(ims)))
for k,r in enumerate(ims): H.paste(r,(0,k*146))
H.save(sys.argv[1]); print(H.size)
