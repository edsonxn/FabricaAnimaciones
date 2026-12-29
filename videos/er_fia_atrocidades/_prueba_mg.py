import sys,time; sys.path.insert(0,r"C:\FabricaAnimaciones\nucleo")
import mg_er as E
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
P=lambda s:"pegatinas/"+s+".png"
L=lambda s:"pantallas/"+s+".jpg"
def casos(): return [("precio",lambda:E.precio_abrazo(P("bendicion"),P("fia")),(1.4,3.4,6.6),7.5),("marca",lambda:E.marca_partida(P("godwyn"),P("ranni")),(2.4,3.7,6.4),7.5),
("alma",lambda:E.alma_compartida(P("d_cazador"),P("d_hermano")),(1.5,4.4,6.4),7.5),("capas",lambda:E.capas_sueno([P("fia"),L("raigambre"),L("torre_godwyn"),L("trono_principe")],["Fia duerme","El sueño","Fortissax","Godwyn"]),(1.2,2.5,5.0),8.5),
("orden",lambda:E.orden_corregido(P("runa_reparadora")),(1.5,3.0,6.6),7.5)]
W,H=640,300
def uno(r):
    n,f,ts,dur=casos()[r]; f=f(); fila=Image.new("RGB",(3*W,H),(96,110,90))
    for c,t in enumerate(ts):
        t0=time.time(); a=f(t,dur,[])
        if c==2: print(n,a.shape,round(time.time()-t0,2),"s/cuadro",flush=True)
        i=Image.fromarray(a[...,[2,1,0,3]]); i.thumbnail((W,H)); fila.paste(i,(c*W,0),i)
    return fila
if __name__=="__main__":
    hoja=Image.new("RGB",(3*W,5*H))
    with ProcessPoolExecutor(5) as ex:
        for r,x in enumerate(ex.map(uno,range(5))): hoja.paste(x,(0,r*H))
    hoja.save("previews/mg_nuevos_prueba.jpg",quality=88)
