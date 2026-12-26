# papel en blanco alrededor del mapa (sin el espejo del motor): colcha de retazos limpios del MISMO mapa, difuminada; alfa 0 dentro del mapa
import numpy as np
from PIL import Image, ImageFilter
Image.MAX_IMAGE_PIXELS=None
O=1.2; W=4096; H=3072; k=W/(1+2*O)            # px por ancho de mapa
a=Image.open('C:/FabricaAnimaciones/videos/_atlas_tamriel/mapas/skyrim_8k.jpg').convert('RGB'); s=1600
b=np.asarray(a.resize((s,1200),Image.LANCZOS)).astype(np.float32)
z=[(10,4,1580,88),(8,690,60,60) if 0 else (1505,560+80,90,440),(300,900,150,100),(700,1120,200,75),(1100,1100,480,95)]
rng=np.random.default_rng(5); media=np.array([b[y:y+h,x:x+w].reshape(-1,3).mean(0) for x,y,w,h in z]).mean(0)
def ruido(n,seed):
    r=np.random.default_rng(seed).random((max(3,n*3//4),n)).astype(np.float32); q=np.asarray(Image.fromarray(r).resize((W,H),Image.BICUBIC)); return (q-q.mean())/q.std()
g=.050*ruido(9,1)+.045*ruido(22,2)+.035*ruido(60,3)+.022*ruido(170,4)+.014*ruido(500,5)+.02*ruido(2000,6)
man=ruido(34,9); g=g-.05*np.clip(man-1.2,0,2)
c=media*(1+g)[...,None]*np.stack([1+0*g,1-.02*g,1-.35*g],-1)
l=(c@np.array([.299,.587,.114]))[...,None]; c=c*.8+l*np.array([.93,.9,.85])*.2                      # = gris .2 del mapa
uu=(np.arange(W)+.5)/W*(1+2*O)-O; vv=(np.arange(H)+.5)/H*(1+2*O)-O; U,V=np.meshgrid(uu,vv)
d=np.maximum(np.maximum(-U,U-1),np.maximum(-V,V-1))                   # >0 fuera
sm=lambda x:(lambda t:t*t*(3-2*t))(np.clip(x,0,1))
al=np.maximum(sm((np.maximum(np.maximum(-U,U-1),V-1)+.004)/.035),sm((-V+.005)/.085)); bo=np.asarray(Image.fromarray(b.astype('uint8')).filter(ImageFilter.GaussianBlur(26))).astype(np.float32)
# el borde del mapa (color difuminado del filo) se prolonga hacia fuera y se funde con el papel: no se ve la costura
xi=np.clip(U*1600,14,1585).astype(int); yi=np.clip(V*1200,14,1185).astype(int); tb=bo[yi,xi]/media; tb=np.clip(tb,.45,1.35)
tb=np.asarray(Image.fromarray((tb*150).astype('uint8')).filter(ImageFilter.GaussianBlur(14))).astype(np.float32)/150
kk=(1-sm(d/.45))[...,None]; c=c*(tb*kk+(1-kk))
c=c*(1-.45*sm(d/1.1))[...,None]
Image.fromarray(np.dstack([np.clip(c,0,255),al*255]).astype('uint8'),'RGBA').save('img/mas_papel.png'); Image.fromarray(np.clip(c,0,255).astype('uint8')).resize((1024,768)).save('rev/_zz.jpg')

m=Image.new('RGB',(W,H)); m.paste(a.resize((round(k),round(k*.75))),(round(O*k),round(O*H/(1+2*O)))); q=Image.open('img/mas_papel.png'); m.paste(q,(0,0),q); m.crop((round(.6*k),round(.4*k),round(2.8*k),round(2.2*k))).resize((1200,982)).save('rev/_zz.jpg')
