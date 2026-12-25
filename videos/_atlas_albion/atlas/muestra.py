# muestra de modelos reales: un cuadro por pieza (t = 0.5, 1.5, …)
import json
S="steppe_dead_ground_10x20.glb"; A="steppe_dead_t1_tree_plain_"
J=[["t6_guildhall",-14,-14,20],["lootchest_avalon_01",8,4,-20],["pj_placas",3,8,40],["pj_cuero",9.5,9.5,-50],["pj_tela",5.5,11,160],[A+"a",17,-6,0],[A+"b",24,-22,60],[A+"c",-34,8,120],["level1",-6,11,40],["level1",17,10,150,1.2]]
R=lambda r:[["steppe_dead_cliff_12m_beach_corner_a",-9,-8,r],["steppe_dead_cliff_12m_beach_diagonal_left_a",16,-8,r],["pj_placas",3,9,10]]
G=[dict(suelo=S,piezas=[["pj_placas",0,0,0],["pj_cuero",-2,-.5,18],["pj_tela",2,-.5,-18],["level1",-6.2,-4.5,30],["lootchest_castle_01",6,-3.6,-65,.8],[A+"a",-9,-13,0],[A+"b",9,-16,70]]),
   dict(suelo=S,piezas=[["t8_guildhall",0,0,0],["pj_placas",3,19,0],["pj_cuero",0.5,20,10],["pj_tela",-2,19.4,0],[A+"a",22,8,0],[A+"b",-24,4,60]]),
   dict(suelo=S,piezas=[[A+"a",-9,-2,0],[A+"b",3,-8,60],[A+"c",16,-6,120],["level1",-3,5,40],["level1",9,6,150,1.3],["pj_placas",3,7,10]]),
   dict(suelo=S,piezas=J), dict(suelo=S,piezas=J,bri=2.4),
   dict(plano=["tex/worldmap_upscaled_Texture2D.png",60,120]), dict(plano=["tex/1356_hbs_fr_auto_t8_kpr_out_q4_Texture2D.png",80,80]),
   dict(suelo=S,piezas=R(0)),dict(suelo=S,piezas=R(90)),dict(suelo=S,piezas=R(180)),dict(suelo=S,piezas=R(270))]
cr=(.5,.5,5,62,34,0,30)
cam=[(.5,.5,3.6,12.5,20,-8,30),(.5,.5,8,84,36,-24,30),(.5,.49,5,48,32,8,30),(.5,.5,4,60,44,-16,30),(.5,.5,4,60,44,-16,30),(.5,.76,2,62,52,0,35),(.5,.5,2,74,50,-12,35),cr,cr,cr,cr]
for i,g in enumerate(G): g.update(de=i,a=i+1)
C=[dict(t=i+d,u=u,v=v,y=y,dist=di,incl=inc,giro=gi,fov=f) for i,(u,v,y,di,inc,gi,f) in enumerate(cam) for d in (0,.98)]
B=json.load(open("tomas/albion_robo.json",encoding="utf8")); capa=next(c for c in B["capas"] if c["tipo"]=="mapa")
E={k:B[k] for k in ("ancho","alto","fps","luz","near")}|dict(ambientacion=B["ambientacion"]|dict(sat=1.1,sol=1.6,relleno=1.0,vineta=.12))|dict(de=0,a=len(G),fondo="#20242a",modulos=["/nucleo/atlas3d/albion/muestra.js"],sol=[-34,60,40],desenfoque=.12,focoRango=30,bloom=.1,camara=C,capas=[capa,dict(tipo="albion_muestra",base="/videos/_atlas_albion/modelos/",grupos=G)])
json.dump(E,open("tomas/albion_muestra.json","w",encoding="utf8"),ensure_ascii=False); print("ok")
