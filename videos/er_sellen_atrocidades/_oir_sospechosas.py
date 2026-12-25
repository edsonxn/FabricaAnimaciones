"""Oye con Whisper los trozos dudosos: transcripcion forzada en espanol, libre, y logprob en ambos."""
import json, librosa
from faster_whisper import WhisperModel
V='videos/er_sellen_atrocidades/voz/cands/%s_s1.wav'
wm=WhisperModel("large-v3",device="cuda",compute_type="float16")
L=[("p5_6",0,None),("p3_3",0,None),("p2_1",0,None),("p4b_5",0,None),("cierre_1",0,None),("cierre_1",5.2,7.3)]
for k,a,b in L:
    y,sr=librosa.load(V%k,sr=16000); y=y[int(a*16000):int(b*16000) if b else None]
    s,_=wm.transcribe(y,language="es",beam_size=5,condition_on_previous_text=False); s=list(s)
    t,i=wm.transcribe(y,beam_size=5,condition_on_previous_text=False); t=list(t)
    f=lambda z:"%.2f %s"%(sum(q.avg_logprob for q in z)/max(1,len(z)),"".join(q.text for q in z))
    print("##",k,a,b,"| libre:",i.language,"%.2f"%i.language_probability,"\n   ES:",f(s),"\n   LI:",f(t),flush=True)
