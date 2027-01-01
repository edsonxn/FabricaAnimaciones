"""cuadros repetidos y saltos dentro de cada toma del MASTER (lección de wow_oro_1_30), comparados con la toma original"""
import subprocess,glob,json,numpy as np,re
M=glob.glob('salida/*MASTER.mp4')[0]
T={k:(a,b) for k,(a,b) in json.load(open('atlas/tomas/_lista.json')).items()} if isinstance(json.load(open('atlas/tomas/_lista.json')),dict) else {}
def lee(p,s,d):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-t',str(d),'-i',p,'-vf','scale=160:90','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,90,160).astype(np.int16)
def rep(a): d=np.abs(np.diff(a,axis=0)).mean((1,2)); return d
for k,(a,b) in T.items():
    m=rep(lee(M,a+.6,b-a-1.2)); o=rep(lee(f'atlas/salida/{k}.mp4',.6,b-a-1.2)); 
    f=lambda d:int((d<.05).sum())
    med=np.median(m); s=[round(a+.6+i/30,2) for i in range(1,len(m)-1) if m[i]>3*max(m[i-1],m[i+1],.6)]
    print(k,'quietos master',f(m),'original',f(o),'de',len(m),'saltos',s[:6])
