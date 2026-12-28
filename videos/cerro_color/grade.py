import cv2, numpy as np
cv2.setNumThreads(2)
W,H=1080,1920
def ss(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def gf(I,p,r,e):
    b=lambda x: cv2.blur(x,(r,r)); mI,mp=b(I),b(p); a=(b(I*p)-mI*mp)/(b(I*I)-mI*mI+e); return b(a)*I+b(mp-a*mI)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); yy/=H; xx/=W
_v=np.sqrt(((xx-.5)/.85)**2+((yy-.47)/.72)**2); VIG=ss(_v,.45,1.05)[...,None]
LOOKS={
 'FINAL':dict(hz=.44,det=.40,gs=.88,gh=-6,sk=.20,wm=.105,ct=.68,ex=1.05,sh=.014),
 'A':dict(hz=.40,det=.36,gs=.88,gh=-5,sk=.17,wm=.075,ct=.62,ex=1.05,sh=.012),
 'B':dict(hz=.46,det=.42,gs=.82,gh=-9,sk=.22,wm=.125,ct=.72,ex=1.05,sh=.016)}
def grade(bgr,p,seed=0,grano=.011):
    x=bgr.astype(np.float32)/255
    if x.shape[0]!=H: x=np.clip(cv2.resize(x,(W,H),interpolation=cv2.INTER_LANCZOS4),0,1)
    b,g,r=cv2.split(x); L=.0722*b+.7152*g+.2126*r
    azul=ss(b-r,.06,.24)*ss(L,.20,.38)                       # cielo + cerro con bruma
    azul=np.clip(gf(L,azul,41,2e-3),0,1)
    # cerro = azul menos luminoso y abajo de la cresta; cielo = lo demas
    cielo=azul*(1-ss(yy,.36,.43))+azul*ss(L,.50,.56)*(1-ss(yy,.42,.5)); cielo=np.clip(cielo,0,1)
    cerro=azul*ss(yy,.33,.39)*(1-ss(L,.52,.62))
    cerro=np.clip(gf(L,cerro,31,1e-3),0,1)
    # quitar bruma del cerro
    A=np.array([.70,.56,.47],np.float32); t=1-p['hz']*cerro[...,None]; x=np.clip((x-A)/np.maximum(t,.3)*1.0+A - .10*p['hz']*cerro[...,None],0,1)
    # bajar el tinte azul que deja la bruma
    lum=(x@np.array([.0722,.7152,.2126],np.float32))[...,None]
    x=x+(lum-x)*(.40*cerro[...,None]); x[...,2]+=.010*cerro; x[...,1]+=.014*cerro; x[...,0]-=.012*cerro
    sol=cerro*ss(L,.40,.56); x[...,2]+=.034*sol; x[...,1]+=.016*sol; x[...,0]-=.026*sol   # sol en las laderas
    # detalle local (nubes y cerro mas que pasto)
    lum=x@np.array([.0722,.7152,.2126],np.float32)
    base=gf(lum,lum,61,6e-3); fin=gf(lum,lum,9,1e-3)
    k=p['det']*(.10+.90*np.clip(cerro+ss(lum,.62,.8)*(yy<.45),0,1))*(1-.75*cielo*(1-ss(lum,.6,.75)))
    nl=np.clip(lum+k*(fin-base),1e-3,1); x=x*(nl/np.maximum(lum,1e-3))[...,None]
    # HSV por zonas
    h=cv2.cvtColor(np.clip(x,0,1),cv2.COLOR_BGR2HSV); hh,s,v=cv2.split(h)
    ver=ss(hh,38,62)*(1-ss(hh,130,165))*ss(s,.12,.35)
    hh=hh+ver*p['gh']; s=s*(1-ver*(1-p['gs'])); v=v*(1-.06*ver)
    s=s*(1+.10*cielo*(1-ss(v,.8,.95))); hh=hh-5*cielo*ss(s,.2,.4)
    v=v*(1-p['sk']*cielo*(1-ss(v,.74,.92))*(1-.75*ss(yy,.02,.36)))   # cielo mas hondo arriba
    x=cv2.cvtColor(cv2.merge([hh%360,np.clip(s,0,1),np.clip(v,0,1)]),cv2.COLOR_HSV2BGR)
    x=x+(np.sqrt(np.clip(x,1e-5,1))-x)*(.13*ss(yy,.50,.62)*(1-azul))[...,None]   # abre las sombras del pasto
    # resplandor suave en altas luces
    lum=x@np.array([.0722,.7152,.2126],np.float32)
    hi=x*ss(lum,.68,.95)[...,None]; sm=cv2.resize(hi,(W//4,H//4),interpolation=cv2.INTER_AREA)
    gl=cv2.resize(cv2.GaussianBlur(sm,(0,0),9)*.6+cv2.GaussianBlur(sm,(0,0),28)*.4,(W,H)); gl*=np.array([.80,.95,1.10],np.float32)
    x=1-(1-np.clip(x,0,1))*(1-.20*np.clip(gl,0,1))
    # tono: sombras frias, luces calidas, curva de cine
    x*=p['ex']; lum=(x@np.array([.0722,.7152,.2126],np.float32))[...,None]
    lo=1-ss(lum,.0,.45); up=ss(lum,.35,.9)
    x=x+lo*p['sh']*np.array([1.,.35,-.6],np.float32)+up*p['wm']*np.array([-.75,.10,.60],np.float32)*(1-.65*(cielo*(1-ss(lum[...,0],.62,.8)))[...,None])
    x=np.clip(x,0,1); c=x*x*(3-2*x); x=x+(c-x)*.42*p['ct']
    x=.022+x*(.968-.022)
    x*=1-.26*VIG
    rng=np.random.default_rng(seed); n=cv2.GaussianBlur(rng.standard_normal((H,W),np.float32),(0,0),.8)*1.9
    lum=(x@np.array([.0722,.7152,.2126],np.float32)); x=x+(n*grano*(1-.6*np.abs(2*lum-1)))[...,None]
    return (np.clip(x,0,1)*255+.5).astype(np.uint8)
