import sys,traza
from PIL import Image
A='C:/FabricaAnimaciones/videos/novela_vancleef/'
K=dict(obra=(['barco','camarote','fondo_boca_dia','obra','fondo_cueva'],(13,5,24)),colina=(['colina','fondo_colina'],(14,1.7,-9)),arroyo=(['arroyo','lomas_arroyo','fondo_arroyo'],(20,1.8,5)),torre=(['torre','fondo_torre'],(0,1.7,3)),bodega=(['bodega','fondo_bodega'],(-3,1.7,-3)))
for n in sys.argv[1:]:
    sets,C=K[n]; S=Image.new('RGB',(1920,1080))
    for i,(gx,gz,up) in enumerate(((1,0,.1),(.7,.7,.1),(0,1,.1),(-.7,.7,.1),(-1,0,.1),(-.7,-.7,.1),(0,-1,.1),(.7,-.7,.1),(.01,.6,.5))):
        im=traza.foto([(A+f'set/{g}.glb',0,0,0,0,1,'matas') for g in sets],C,(C[0]+gx*10,C[1]+up*10,C[2]+gz*10),62,640,360,cielo=(255,0,255),niebla=9000); S.paste(im,(i%3*640,i//3*360))
    S.save(f'previews/_x_{n}.jpg')
