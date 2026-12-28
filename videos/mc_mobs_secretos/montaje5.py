"""scene-005: probadita de los 13 (clips propios ya bajados; abre con el phantom embistiendo, que es el puesto 13 que se rotula), el último plano es el mundo al atardecer. Va a medios/scene-005.mp4 (sin audio)."""
import json, os, subprocess, time, shutil
P=[(6,2.6),(16,2.6),(18,1.0),(22,2.6),(27,7.2),(34,3.4),(36,.6),(40,.6),(52,.6)]   # beat, segundo
b=next(x for x in json.load(open('beats.json',encoding='utf8')) if x['id']=='scene-005'); L=round(b['t1']-b['t0']+.3,3); d=.68
E=[(f'medios/scene-{k:03d}.mp4',s,d) for k,s in P]; E.insert(0,('medios/_phantom.mp4',.5,2.8)); E.append(('medios/scene-073.mp4',6.0,round(L-2.8-d*len(P),3)))
a=[]; [a.extend(['-ss',str(s),'-t',str(t),'-i',f]) for f,s,t in E]
fc=''.join(f'[{i}:v]scale=1920:1080,setsar=1,fps=30,setpts=PTS-STARTPTS[v{i}];' for i in range(len(E)))+''.join(f'[v{i}]' for i in range(len(E)))+f'concat=n={len(E)}:v=1[o]'
os.makedirs('medios/_respaldo',exist_ok=True)
if os.path.exists('medios/scene-005.mp4'): shutil.move('medios/scene-005.mp4',f'medios/_respaldo/scene-005_{int(time.time())}.mp4')
subprocess.run(['ffmpeg','-v','error','-y',*a,'-filter_complex',fc,'-map','[o]','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','medios/scene-005.mp4'],check=True)
for n in ('fuentes.json',):
    fu=json.load(open(n,encoding='utf8')); fu['scene-005']=dict(fu['scene-073'],titulo='(montaje de los clips 6,16,18,22,27,34,36,40,52,73)'); json.dump(fu,open(n,'w',encoding='utf8'),ensure_ascii=False,indent=1)
q=json.load(open('busquedas.json',encoding='utf8')); q['scene-005']={'_archivo':'montaje5.py'}; json.dump(q,open('busquedas.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
