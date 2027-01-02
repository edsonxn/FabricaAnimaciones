"""Baja capturas de la wiki de Elden Ring a pantallas/ (respaldo de las frases sin clip)."""
import json,urllib.request,urllib.parse,time,os
from io import BytesIO
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
U="https://eldenring.fandom.com/api.php?"; H={'User-Agent':'image-lookup/1.0'}
L={'gideon_pelea':'ER Gideon Boss.png','gideon_pelea2':'Eldenringofnirboss.jpg','gideon_mesa':'Eldenringgideonofnir.jpg','nepheli_velo':'ER NPC Nepheli (Stormveil) (9.16).png','seluvis_torre':'Preceptor Big hat upward angle.png','seluvis_npc':'ER NPC Seluvis (1.1).png',
'hewg':'Eldenringhewgnpc.jpg','roderika':'Eldenringspirittuner.jpg','roderika_npc':'ER NPC Roderika (Roundtable Hold) (1.1).png','ensha_inv':'ER Ensha Invader.png',
'mesa_4k':'Roundtable Hold Table of Lost Grace - MENU Load 00009 PS5- compressed.png','despacho':"ER Roundtable Hold Gideon's Study.png",'mesa_sala':'ER Roundtable Hold Hall.png','mesa_este':'ER Roundtable Hold Eastern Wing.png','mesa_norte':'ER Roundtable Hold Northern Wing.png','mesa_balcon':'ER Roundtable Hold Balcony.png','mesa_dedos':'ER Roundtable Hold Two Fingers.png','mesa_comedor':'ER Roundtable Hold Dining Room.png',
'aldea_gracia':'ER Site of Grace Village of the Albinaurics.png','aldea_a':'ER Village of the Albinaurics.jpeg','ceniza_trono':'ER Site of Grace Ashen Capital Elden Throne.png','ceniza_santuario':'ER Site of Grace Ashen Capital Erdtree Sanctuary.png','ceniza_cama':"ER Site of Grace Ashen Capital Queen's Bedchamber.png",'ceniza_capital':'ER Site of Grace Ashen Capital Leyndell, Capital of Ash.png',
'espinas':'ER Erdtree Thorns.png','espinas_muro':'ER Erdtree Wall of Thorns.png','arbol_4k':'Limgrave Erdtree - MENU Load 00002 PS5.png','mohg_1':'ER Mohg Phase 1.png','mohg_2':'ER Mohg Phase 2.png'}
L.update({'radahn':'ER General Radahn.jpg','aeonia':'ER Concept Art Battle of Aeonia.png','ranni_c':'ER.Ranni Quest cutscene 2.jpg','ranni_t':'Eldenringrannibodytower.jpg',
'rennala_1':'ER Rennala Phase 1.png','rennala_2':'ER Rennala Phase 2.png','sellen_bola':'Eldenringsellensphere.jpg','sellen_art':'ER Concept Art Sellen.jpg','frenesi':'ER Concept Art Frenzied Flame Proscription.png','frenesi_torre':'Frenzy tower.png','tres_dedos':'ER Concept Art Three Fingers.png',
'maliketh':'ER Maliketh, the Black Blade.png','maliketh_2':'ER Maliketh Phase 2.png','enia_art':'ER Concept Art FingerReader1.jpg','seluvis_alta':'Seluvis Rise.png','aldea_2':'ER Village of the Albinaurics 2.jpeg',
'forja_k':'ER Forge of the Giants.png','forja_g':'ER Site of Grace Forge of the Giants.png','nieve_1':'ER Site of Grace Zamor Ruins.png','nieve_2':'ER Site of Grace Freezing Lake.png','nieve_3':'ER Mountaintops of the Giants Bridge.png','rold':'ER Site of Grace Grand Lift of Rold.png',
'miq_estatua':'ER Render Statue Miquella01.png','miq_cuerpo':'ER Render Miquella Corpse.png','miq_dlc':'Consort of Miquella Boss.jpg','ordina':'Ordina Liturgical Town.png'})
if __name__=='__main__':
  for n,f in L.items():
    if os.path.exists(f'pantallas/{n}.jpg'): continue
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request(U+urllib.parse.urlencode(dict(action='query',titles='File:'+f,prop='imageinfo',iiprop='url',format='json')),headers=H),timeout=15))
        p=next(iter(d['query']['pages'].values()))
        if 'imageinfo' not in p: print('NO',n); continue
        u=p['imageinfo'][0]['url']; im=Image.open(BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=25).read())); a=im.mode in('RGBA','LA'); im=im.convert('RGBA'); b=Image.new('RGBA',im.size,(18,18,20,255)); b.alpha_composite(im)
        b.convert('RGB').save(f'pantallas/{n}.jpg',quality=94); open('pantallas/_fuentes.txt','a',encoding='utf8').write(f'{n}\t{u}\n'); print(n,im.size,a,flush=True); time.sleep(.3)
    except Exception as e: print('ERR',n,e)
