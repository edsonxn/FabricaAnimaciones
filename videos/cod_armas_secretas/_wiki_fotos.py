"""Baja capturas del juego de la wiki de CoD a pantallas/ (respaldo de los puestos sin clip)."""
import json,urllib.request,urllib.parse,time,os
U="https://callofduty.fandom.com/api.php?"; H={'User-Agent':'image-lookup/1.0'}
L={'gersh_agujero':'Gersch device black hole BO3.jpg','gersh_tercera':'Gersh Device third person BO3.jpg','gersh_bo1':'Gersch Device Black Hole BO.png',
'asc_cohete':'Black Ops Ascension Rocket.jpg','asc_plataforma':'Ascension Rocket Platform.png','asc_vista':'Ascension View BO3.png','asc_bo1':'BO Ascension.jpg',
'vr11_dispara':'V-R11 Firing BO.JPG','vr11_efecto':'V-R11 Effects BO.png','vr11_victima':'V-R11 Victim BO.jpg','vr11_recarga':'V-R11 Reloading BO.png','cotd_faro':'Lighthouse CotD BO.png','cotd_faro2':'Lighthouse Call of the Dead BO.jpg',
'hs10_five':'CODBO Five hs10.jpg','hs10_piso':'HS-10 Dive to Prone BO.png','orion_arte':'DeathOfOrion ConceptArt BO4.jpg',
'ix_grupo':'Crew IX Zombies BO4.jpg','ix_enemigos':'EnemyStaff IX Zombies BO4.jpg','ix_tigre':'Diego vs Tiger IX BO4.png','ix_trono':'Diego Throne IX BO4.png','ix_destructor':'Destroyer March IX BO4.png'}
for n,f in L.items():
    if os.path.exists(f'pantallas/{n}.jpg'): continue
    d=json.load(urllib.request.urlopen(urllib.request.Request(U+urllib.parse.urlencode(dict(action='query',titles='File:'+f,prop='imageinfo',iiprop='url',format='json')),headers=H),timeout=20))
    p=next(iter(d['query']['pages'].values()))
    if 'imageinfo' not in p: print('NO',n); continue
    from io import BytesIO; from PIL import Image
    im=Image.open(BytesIO(urllib.request.urlopen(urllib.request.Request(p['imageinfo'][0]['url'],headers=H),timeout=30).read())).convert('RGB')
    im.save(f'pantallas/{n}.jpg',quality=94); print(n,im.size); time.sleep(.5)
