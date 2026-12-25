import json,math,glob,os
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
def curva(ts,ys,t):
    n=len(ts)
    if n==1 or t<=ts[0]: return ys[0]
    if t>=ts[-1]: return ys[-1]
    h=[max(ts[i+1]-ts[i],1e-6) for i in range(n-1)];d=[(ys[i+1]-ys[i])/h[i] for i in range(n-1)];m=[0]*n
    for i in range(1,n-1):
        if d[i-1]*d[i]>0:
            w1=2*h[i]+h[i-1];w2=h[i]+2*h[i-1];m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])
    i=0
    while i<n-2 and t>ts[i+1]: i+=1
    s=(t-ts[i])/h[i];s2=s*s;s3=s2*s
    return (2*s3-3*s2+1)*ys[i]+(s3-2*s2+s)*h[i]*m[i]+(-2*s3+3*s2)*ys[i+1]+(s3-s2)*h[i]*m[i+1]
def proj(d,D,t,u,v,y=0):
    k=d['camara'];ts=[q['t'] for q in k];C=lambda f,e=0:curva(ts,[q.get(f,e) for q in k],t)
    o=((C('u')-.5)*100,C('sobre'),(C('v')-.5)*D);ri=math.radians(C('incl'));rg=math.radians(C('giro'));R=C('dist')
    c=(o[0]+R*math.cos(ri)*math.sin(rg),o[1]+R*math.sin(ri),o[2]+R*math.cos(ri)*math.cos(rg))
    f=[(o[i]-c[i])/R for i in range(3)];r=(-f[2],0,f[0]);L=math.hypot(r[0],r[2]);r=(r[0]/L,0,r[2]/L)
    up=(r[1]*f[2]-r[2]*f[1],r[2]*f[0]-r[0]*f[2],r[0]*f[1]-r[1]*f[0]);p=((u-.5)*100-c[0],y-c[1],(v-.5)*D-c[2]);z=sum(p[i]*f[i] for i in range(3))
    if z<=.05: return None
    q=540/math.tan(math.radians(C('fov',35)/2))/z
    return round(960+q*sum(p[i]*r[i] for i in range(3))),round(540-q*sum(p[i]*up[i] for i in range(3)))
def pos(c,t):
    if t<=c[0][0]: return c[0][1:3]
    for a,b in zip(c,c[1:]):
        if t<=b[0]:
            s=(t-a[0])/max(b[0]-a[0],1e-6); return [a[1]+(b[1]-a[1])*s,a[2]+(b[2]-a[2])*s]
    return c[-1][1:3]
def lin(k,t,e=0):
    if k is None: return e
    if not isinstance(k,list): return k
    return pos([[a,b,0] for a,b,*_ in k],t)[0]
L=json.load(open('tomas/_lista.json',encoding='utf8'))
for T in L:
    d=json.load(open(f'tomas/{T}.json',encoding='utf8')); dur=L[T][1]-L[T][0]
    tx=[k['textura'] for k in d['capas'] if k['tipo']=='mapa' and k.get('textura')]
    im=Image.open('C:/FabricaAnimaciones'+tx[0]);D=100*im.height/im.width
    for k in d['capas']:
        if k['tipo'] not in('modelo','vuelo','monticulo','bulto','papel_roto'): continue
        for w in('t0','t1'):
            t=k.get(w)
            if t is None or not .05<t<dur-.05: continue
            c=k.get('camina');u,v=pos(c,t) if c else (k.get('u'),k.get('v'))
            if u is None: continue
            y=lin(k.get('dy'),t); al=lin(k.get('alto'),t,1) or 1
            a=proj(d,D,t,u,v,y);b=proj(d,D,t,u,v,y+al)
            if not a or not b: continue
            if -60<a[0]<1980 and b[1]<1080 and a[1]>0: print(T,k['tipo'],k.get('ancla'),os.path.basename(k.get('gltf') or ''),w,t,'pies',a,'cabeza',b,'dy',round(y,2),'entra',k.get('entra'),'relieve' if any(q.get('relieve') for q in d['capas']) else '')
