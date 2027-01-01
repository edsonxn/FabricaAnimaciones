"""Baja capturas de WoW de Wowpedia a pantallas/ (respaldo de las frases sin clip)."""
import json,urllib.request,urllib.parse,time,os
from io import BytesIO
from PIL import Image
U="https://wowpedia.fandom.com/api.php?"; H={'User-Agent':'image-lookup/1.0'}
L={'gnome_entrada':'Gnomeregan Entrance.jpg','gnome_dorm':'The Old Dormitory.jpg','gnome_pasillo':'GnomereganHalls.jpg','gnome_vieja':'Gnomeregan.jpg','gnome_tren':'Train Depot Cataclysm.jpg','gnome_jefes':'GRbosses.jpg','electro':'Electrocutioner 6000.jpg',
'mara_entrada':'Maraudon entrance.jpg','mara_bloodsworn':'Maraudon Bloodsworn.jpg','mara_hueco':'Noxious Hollow.jpg','mara_vyle':'Vyletongue Seat.jpg','mara_jefes':'Marabosses.jpg','theradras':"Theradras and Zaetar's Grave.jpg",
'garganta':'Searing Gorge.jpg','tierras':'Dustbowl.jpg','gadget1':'Tanaris 070910 014450 - Gadgetzan - Kirkburn 12319.jpg','gadget2':'Tanaris 071010 014006 - Gadgetzan - Kirkburn 12319.jpg','gadget3':'Gadgetzan cata.jpg','gadget4':'CataGadgetzan.jpg',
'everlook':'Everlook.jpg','everlook_noche':'Everlook-Night.jpg','winter':'Winterspring.jpg','winter_lago':"Lake Kel'Theril.jpg",
'crestagrana':'Redridge Mountains.jpg','crest_camino':'Redridge Highway.jpg','crest_puente':'Lakeshire-bridge.jpg','menethil':'Menethil Harbor.jpg','menethil_n':'Menethil Harbour (North).jpg','menethil_v':'Menethilharbor.JPG',
'costasur':'Southshore.jpg','costasur_v':'OldSouthshore.jpg','piedra':'Meeting stone.jpg','sanador':'Spirit Healer.jpg','sanador2':'Koiter.jpg','hyjal_ent':'Hyjal entrance.jpg','hyjal_pre':'Hyjal-Pre-Cataclysm.jpg',
'grifos':'Gryphon and Wyvern WoW Classic.jpg','grifo_rep':'Gryphons over Azeroth.jpg','subasta':'Auctionhouse.png','puerto':'Steamwheedle Port.jpg','puerto_b':'Steamwheedle Port buildings01.jpg','auberdine':'Auberdine.jpg','cascadas':'Earth Song Falls.jpg','celebras':'Celebras the Redeemed.jpg',
'barco_elune':'Elunes-blessing.jpg','barco_osprey':'Flying Osprey.jpg','barco_damsel':"Damsel's Luck.jpg",'tanaris':'Tanaris.jpg','tanaris_b':'Tanaris 070910 014742 - Kirkburn 12319.jpg','cienaga':'Green Island.jpg','kargath':'Kargath Ruins.jpg'}
if __name__=='__main__':
  for n,f in L.items():
    if os.path.exists(f'pantallas/{n}.jpg'): continue
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request(U+urllib.parse.urlencode(dict(action='query',titles='File:'+f,prop='imageinfo',iiprop='url',format='json')),headers=H),timeout=15))
        p=next(iter(d['query']['pages'].values()))
        if 'imageinfo' not in p: print('NO',n); continue
        im=Image.open(BytesIO(urllib.request.urlopen(urllib.request.Request(p['imageinfo'][0]['url'],headers=H),timeout=25).read())).convert('RGB')
        im.save(f'pantallas/{n}.jpg',quality=94); print(n,im.size,flush=True); time.sleep(.3)
    except Exception as e: print('ERR',n,e)
