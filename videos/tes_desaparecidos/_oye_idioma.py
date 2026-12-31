# Coteja los avisos de idioma: la frase ENTERA y la oración con su contexto, con idioma LIBRE (sin decirle que es español)
import librosa,json
from faster_whisper import WhisperModel
wm=WhisperModel('large-v3',device='cuda',compute_type='int8_float16'); I=json.load(open('videos/tes_desaparecidos/voz/idioma.json',encoding='utf8'))
for k in 'intro_0 p1_4 p4_0 p4_3 p5_4 p1_1'.split():
    y,sr=librosa.load(f'videos/tes_desaparecidos/voz/final/{k}.wav',sr=16000)
    S,i=wm.transcribe(y,language=None,beam_size=5); print(k,'ENTERA',i.language,round(i.language_probability,2),' '.join(s.text for s in S),flush=True)
    for q in I[k]:
        if q['p']<.8:
            t=y[int(max(0,q['t0']-.1)*sr):int((q['t1']+.1)*sr)]; S,i=wm.transcribe(t,language=None,beam_size=5)
            print('   SOLA',i.language,round(i.language_probability,2),' '.join(s.text for s in S),flush=True)
