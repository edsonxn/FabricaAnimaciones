from PIL import Image,ImageDraw,ImageFont
import glob,os
L=sorted(glob.glob('capturas/*.png'));c=4;W,H=480,290;f=ImageFont.truetype('arial.ttf',15)
h=Image.new('RGB',(W*c,H*((len(L)+c-1)//c)));d=ImageDraw.Draw(h)
for i,p in enumerate(L):
    h.paste(Image.open(p).convert('RGB').resize((480,270)),((i%c)*W,(i//c)*H+20));d.text(((i%c)*W+3,(i//c)*H+1),os.path.basename(p),font=f,fill='yellow')
h.save('_sb/_capt.jpg',quality=85)
