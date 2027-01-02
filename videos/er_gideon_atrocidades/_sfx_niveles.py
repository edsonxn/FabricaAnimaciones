# dB propios (ventana de 0,2 s mas fuerte) de cada sonido de las tomas -> atlas/sfx_niveles.json; lo lee efectos.py para dejarlos >= 7 dB bajo la voz
import json,glob,os,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor as P
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S={os.path.splitext(os.path.basename(r))[0]:r for j in glob.glob('atlas/render/*_sfx.json') for t,r,v in json.load(open(j,encoding='utf8'))}
def m(k):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',S[k],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,'f4')
    return k,round(float(max(20*np.log10(np.sqrt((x[i:i+3200]**2).mean())+1e-9) for i in range(0,max(1,len(x)-3200),800))),1)
with P(4) as p: R=dict(p.map(m,sorted(S)))
json.dump(R,open('atlas/sfx_niveles.json','w',encoding='utf8'),indent=1); print(len(R),min(R.values()),max(R.values()))
