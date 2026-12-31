import sys, traza, lugar; from PIL import Image
def v(n, cams, sal, cielo=(236,150,86), W=640, H=360, extra=[], sol=(1.,.45,.35), nie=300, amb=.55, cols=3):
    a=lugar.alto(n); f=lambda p:(p[0], float(a(__import__('numpy').array([float(p[0])]),__import__('numpy').array([float(p[2])]))[0])+p[1], p[2]); S=Image.new("RGB",(W*cols,H*((len(cams)+cols-1)//cols)))
    for k,(o,m,fv) in enumerate(cams): S.paste(traza.foto([(f"set/{n}.glb",0,0,0,0,1,None)]+extra,f(o),f(m),fv,W,H,sol=sol,amb=amb,cielo=cielo,niebla=nie),(W*(k%cols),H*(k//cols)))
    S.save(sal,quality=88)
