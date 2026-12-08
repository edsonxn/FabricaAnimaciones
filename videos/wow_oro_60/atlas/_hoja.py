import sys,subprocess,os
from PIL import Image
i=sys.argv[1]; d=float(sys.argv[2]); n=int(sys.argv[3])
mp4=f"videos/wow_oro_60/atlas/render/{i}.mp4"; tmp=f"videos/wow_oro_60/atlas/render/_h_{i}"
os.makedirs(tmp,exist_ok=True)
ims=[]
for k in range(n):
    t=d*(k+.5)/n; f=f"{tmp}/{k}.jpg"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-ss",str(t),"-i",mp4,"-frames:v","1","-vf","scale=640:360",f],check=True)
    ims.append(Image.open(f))
cols=3; rows=(n+cols-1)//cols
S=Image.new("RGB",(640*cols,360*rows))
for k,im in enumerate(ims): S.paste(im,((k%cols)*640,(k//cols)*360))
S.thumbnail((1400,1400)); S.save(f"videos/wow_oro_60/previews/atlas_{i}.jpg",quality=85)
