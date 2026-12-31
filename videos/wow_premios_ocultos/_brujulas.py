import sys; sys.path[:0]=['.','../../nucleo']
import efectos as E, mg_ocultos as O
from PIL import Image
T=Image.new('RGB',(1920,1080*2//1),(60,40,40)); y=0; n=0
C=[]
for f in E.FX:
    d=f if isinstance(f,dict) else {}
    s=str(f)
    if 'brujula' in s[:400]: C.append(f); print(s[:330])
