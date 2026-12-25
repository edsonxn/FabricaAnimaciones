import sys,time; sys.path.insert(0,r"C:\FabricaAnimaciones\nucleo")
import mg_er as E, numpy as np
from PIL import Image
P=lambda s:"pegatinas/"+s+".png"
fs=[("nombre",E.nombre_amasijo(P("corona_bruja"),P("masa_eruditos")),(2.2,4.2,6.5),7.5),("semilla",E.semilla_magos([P("mascara_olivinus"),P("mascara_lazuli")],P("talisman_escuela")),(1.6,4.3,7.6),9),
("cabeza",E.cabeza_corte(P("lusat_corona")),(1.4,2.7,6.6),8),("piedra",E.piedra_viva(P("piedra_primigenia"),P("corona_bruja")),(2.4,3.6,6.8),8),("dos",E.dos_senales(fotos=(P("jerren"),P("sellen"))),(1.2,2.4,5.2),7)]
W,H=640,300; hoja=Image.new("RGB",(3*W,5*H),(96,110,90))
for r,(n,f,ts,dur) in enumerate(fs):
    for c,t in enumerate(ts):
        t0=time.time(); a=f(t,dur,[]); 
        if c==2: print(n,a.shape,round(time.time()-t0,2),"s/cuadro")
        i=Image.fromarray(a[...,[2,1,0,3]]); i.thumbnail((W,H)); hoja.paste(i,(c*W,r*H),i)
hoja.save("previews/mg_nuevos_prueba.jpg",quality=88)
