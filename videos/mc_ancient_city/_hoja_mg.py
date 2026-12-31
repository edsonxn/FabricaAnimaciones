import mg_mc_ciudad as C, numpy as np
from PIL import Image
S=[(C.dial([(1,"FOOTSTEP","item/leather_boots.png"),(8,"EAT OR DRINK","item/golden_apple.png")],8),5,(1,2.5),(1.6,3.2)),
(C.horno(),9,(.5,1.5,4,6,7.5),(5,8.4)),
(C.archivos(["barracks","camp_1","chamber_1","ice_box_1","sauna_1"],"planos.json"),6,(.4,1.2,2,2.8,3.6),(1,3.4)),
(C.perdida(),5,(.1,2),(3.5,)),(C.notas(),5,(.4,),(1.4,)),
(C.codigo(["sfx_mob_healthyWarden_idle.ogg","sfx_mob_healthyWarden_sing_singleNoteF-_01.wav","sfx_mob_healthyWarden_sing_singleNoteF-_02.wav"],"healthyWarden","healthy warden","THE SINGER'S OWN SOUND FILES"),6,(1.5,3),(4,))]
L=[]
for f,d,m,ts in S:
    for t in ts:
        a=f(t,d,m); bg=np.full((1080,1920,3),(70,60,50),np.float32); al=a[...,3:4]/255.; L.append(Image.fromarray((bg*(1-al)+a[...,:3]*al).astype(np.uint8)[...,::-1]).resize((640,360)))
H=Image.new('RGB',(1920,360*((len(L)+2)//3)))
for i,q in enumerate(L): H.paste(q,(i%3*640,i//3*360))
H.save('previews_mg.jpg',quality=88)
