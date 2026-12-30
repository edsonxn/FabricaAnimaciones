"mide las tomas de voz y dice qué se entiende"
import glob,numpy as np,soundfile as sf,parselmouth as P,faster_whisper as F
m=F.WhisperModel("small",device="cpu",compute_type="int8")
for f in sorted(glob.glob("audio/eleven/*.mp3")):
    a,r=sf.read(f); a=a if a.ndim==1 else a.mean(1); n=r//50; e=np.array([np.sqrt((a[i:i+n]**2).mean()) for i in range(0,len(a),n)]); on=e>.04*e.max(); T=[]; i=0
    while i<len(on):
        if on[i]:
            j=i
            while j<len(on) and on[j:j+4].any(): j+=1
            T.append((round(i*.02,2),round(j*.02,2))); i=j
        i+=1
    p=P.Sound(a,r).to_pitch(None,40,400).selected_array["frequency"]; p=p[p>0]; S,I=m.transcribe(f,language=None); S=[s.text.strip() for s in S]; print(f[13:-4],round(len(a)/r,2),"tramos",T,"tono",round(float(np.median(p))) if len(p) else 0,I.language,S,flush=True)
