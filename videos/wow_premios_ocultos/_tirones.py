"""cuadros repetidos y saltos dentro de cada toma del MASTER (lección de wow_oro_1_30), comparados con la toma original"""
import subprocess,glob,json,numpy as np,re
M=glob.glob('salida/*MASTER.mp4')[0]
T=dict(G1=(24.01,41.62),P10A=(47.26,56.79),P10B=(63.89,82.92),P10C=(87.67,98.39),P9A=(114.14,131.2),P9B=(135.95,151.29),P9C=(162.48,175.2),P8A=(204.72,215.94),P8B=(239.63,248.35),P7A=(259.57,273.16),P7B=(296.06,309.64),P6A=(332.94,349.12),P5A=(405.27,422.11),P4A=(463.05,479.51))
def lee(p,s,d):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(s),'-t',str(d),'-i',p,'-vf','scale=160:90','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,90,160).astype(np.int16)
def rep(a): d=np.abs(np.diff(a,axis=0)).mean((1,2)); return d
for k,(a,b) in T.items():
    m=rep(lee(M,a+.6,b-a-1.2)); o=rep(lee(f'atlas/render/{k}.mp4',.6,b-a-1.2)); 
    f=lambda d:int((d<.05).sum())
    med=np.median(m); s=[round(a+.6+i/30,2) for i in range(1,len(m)-1) if m[i]>3*max(m[i-1],m[i+1],.6)]
    print(k,'quietos master',f(m),'original',f(o),'de',len(m),'saltos',s[:6])
