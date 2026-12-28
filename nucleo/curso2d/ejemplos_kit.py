import json,subprocess,io,os,glob
from PIL import Image
G=json.load(open('nucleo/curso2d/galeria.json',encoding='utf-8')); M=dict(kurz='plano',acuarela='acuarela',pizarra='pizarra',cuaderno='cuaderno',recortes='recortes',vector='vector')
D='D:/CursoFabrica/kit/estilos/ejemplos/'
for n,s in M.items():
    v=G[n]['pieza']; f=f'videos/{v}/salida/{v}_MASTER.mp4'
    if not os.path.exists(f): print('falta',v); continue
    I=Image.new('RGB',(1440,540),'white'); E=G[n]['escenas']; T=[E[round(i*(len(E)-1)/5)][1] for i in range(6)]
    for i,t in enumerate(T):
        b=subprocess.run([r'C:\ffmpeg\bin\ffmpeg.exe','-v','error','-ss',str(t),'-i',f,'-frames:v','1','-vf','scale=476:-2:flags=lanczos','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
        I.paste(Image.open(io.BytesIO(b)),(i%3*482,i//3*272))
    I.crop((0,0,1440,540)).save(D+s+'.jpg',quality=86)
