"""3 cuadros por clip de los beats dados (o todos) → previews/_clips_N.jpg   python _hojas.py [beats…]"""
import json,os,subprocess,sys,glob
from PIL import Image,ImageDraw,ImageFont
B=json.load(open('beats.json',encoding='utf-8')); B=B if isinstance(B,list) else B.get('beats',B)
q=[int(x) for x in sys.argv[1:]] or list(range(1,len(B)+1))
F=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',15); W,H=300,169; os.makedirs('previews/_c3',exist_ok=True)
for f in glob.glob('previews/_clips_*.jpg'): os.remove(f)
celdas=[]
for n in q:
    f=f'medios/scene-{n:03d}.mp4'
    if not os.path.exists(f): print('falta',n); continue
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout or 0)
    im=Image.new('RGB',(W*3,H+20)); dr=ImageDraw.Draw(im)
    for k,p in enumerate((.04,.5,.93)):
        o=f'previews/_c3/scene-{n:03d}_{k}.jpg'
        subprocess.run(['ffmpeg','-y','-v','error','-ss',str(d*p),'-i',f,'-frames:v','1','-vf',f'scale={W}:{H}',o])
        if os.path.exists(o): im.paste(Image.open(o),(W*k,20))
    b=B[n-1]; t=str(b.get('texto') or b.get('narracion') or b.get('narration') or b.get('frase') or '')
    dr.text((3,1),f'{n} {d:.1f}s {t[:95]}',font=F,fill=(255,255,0)); celdas.append(im)
for i in range(0,len(celdas),20):
    c=celdas[i:i+20]; h=Image.new('RGB',(W*6+6,(H+22)*((len(c)+1)//2)))
    for j,x in enumerate(c): h.paste(x,((j%2)*(W*3+6),(j//2)*(H+22)))
    h.save(f'previews/_clips_{i//20+1}.jpg',quality=85)
