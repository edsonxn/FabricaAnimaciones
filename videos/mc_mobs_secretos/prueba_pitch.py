import subprocess,numpy as np
from scipy.signal import resample, stft, correlate2d
R='videos/_kit_atlas3d/modelos_mc/sounds/mob/'
def a(p):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',R+p,'-ac','1','-ar','22050','-f','f32le','-'],capture_output=True).stdout,np.float32); return x/ (abs(x).max()+1e-9)
def S(x):
    f,t,z=stft(x,22050,nperseg=1024,noverlap=768); m=np.log1p(30*abs(z[4:200])); return (m-m.mean())/(m.std()+1e-9)
def best(low,orig):
    A=a(low);B=a(orig);res=[]
    for k in np.arange(.45,1.06,.025):
        C=resample(B,int(len(B)/k)); s1,s2=S(A),S(C)
        if s1.shape[1]<s2.shape[1]: s1,s2=s2,s1
        n=s2.shape[1]; c=max((s1[:,i:i+n]*s2).mean() for i in range(s1.shape[1]-n+1)); res.append((round(float(c),3),round(float(k),3)))
    return max(res),len(A)/22050,len(B)/22050
for l,o in [('ravager/idle5.ogg','villager/no3.ogg'),('ravager/idle5.ogg','villager/no1.ogg'),('ravager/idle5.ogg','villager/no2.ogg'),('ravager/idle5.ogg','villager/idle1.ogg'),('ravager/idle4.ogg','evocation_illager/idle3.ogg'),('ravager/idle4.ogg','evocation_illager/idle1.ogg'),('ravager/death1.ogg','pillager/death1.ogg'),('ravager/stun3.ogg','zombie_villager/say1.ogg'),('ravager/stun3.ogg','zombie_villager/say2.ogg')]:
    try: print(l,o,best(l,o))
    except Exception as e: print(l,o,repr(e))
