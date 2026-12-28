import subprocess,numpy as np
SR=48000
def pcm(f,ss=None,t=None):
    c=["ffmpeg","-v","error"]+(["-ss",str(ss),"-t",str(t)] if ss is not None else [])+["-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"]
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).astype(float)
def banda(x,a,b):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X[(f<a)|(f>b)]=0;return np.fft.irfft(X,len(x))
for t,n in [(48.17,"demo_mecha_lenta"),(76.89,"demo_mecha"),(78.35,"demo_mecha_lenta"),(310.38,"demo_creaking"),(54.03,"demo_explosion")]:
    s=pcm(f"sfx/{n}.mp3"); s=np.trim_zeros(s)
    P=np.abs(np.fft.rfft(s))**2;f=np.fft.rfftfreq(len(s),1/SR);c=np.cumsum(P)/P.sum()
    lo,hi=[f[np.searchsorted(c,q)] for q in(.05,.95)]
    r=[]
    for g in("salida/mc_mobs_secretos_MASTER.mp4","audio/fx.wav"):
        v=pcm(g,t-.4,len(s)/SR+1.2)
        for a,b in((20,20000),(lo,hi),(3000,16000)):
            x,y=banda(v,a,b),banda(s,a,b); N=len(x)+len(y)
            C=np.fft.irfft(np.fft.rfft(x,N)*np.conj(np.fft.rfft(y,N)),N)[:max(1,len(x)-len(y))]
            k=int(np.argmax(np.abs(C))); w=x[k:k+len(y)]
            r.append(f"{abs(C[k])/np.sqrt((w@w)*(y@y)+1e-12):.2f}@{k/SR-.4:+.2f}s {10*np.log10((w@w)/len(w)+1e-12):.0f}dB")
    print(n,t,f"dur {len(s)/SR:.2f} banda {lo:.0f}-{hi:.0f}Hz"," | ".join(r),flush=True)
