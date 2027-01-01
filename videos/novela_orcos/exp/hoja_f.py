"hoja de una escena final: python exp/hoja_f.py salida.jpg archivo.mp4 n [ini fin]"
import sys,subprocess; from PIL import Image, ImageDraw
o,p,n,*R=sys.argv[1:]; n=int(n); d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p])); a,b=map(float,R) if R else (0,d); C=[]
for i in range(n):
    t=a+(b-a)*(i+.5)/n; r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',p,'-frames:v','1','-vf','scale=480:270','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; m=Image.frombytes('RGB',(480,270),r); ImageDraw.Draw(m).text((5,5),f'{t:.2f}',fill=(255,255,0)); C.append(m)
H=Image.new('RGB',(1920,270*((n+3)//4))); [H.paste(m,(480*(i%4),270*(i//4))) for i,m in enumerate(C)]; H.save(o,quality=86)
