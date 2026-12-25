# -*- coding: utf-8 -*-
"""Láminas del Atlas de Sellen: baja de Fandom (API) y recorta con rembg en CPU → atlas/fotos/<n>.png + hoja _medir/fotos_hoja.jpg"""
import os, sys, json, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
A=os.path.dirname(os.path.abspath(__file__)); F=os.path.join(A,'fotos'); C=os.path.join(F,'_crudo')
T={'sellen_pie':'ER NPC Sellen (Waypoint Ruins) (9.16).png','sellen_cara':'ER Character Face Sorceress Sellen.png','sellen_coronas':'ER Render Sellen Crowns.png',
 'sellen_bola':'ER Render Sellen Graven Mass.png','sellen_busto':'ER NPC Closeup Sellen.png','azur_pie':'ER NPC Azur (9.16).png','azur_busto':'ER NPC Closeup Azur.png',
 'lusat_pie':'ER NPC Lusat (9.16).png','lusat_busto':'ER NPC Closeup Lusat.png','jerren_pie':'ER NPC Jerren (Redmane Castle) (9.16).png','jerren_cara':'ER Character Face Castellan Jerren.png',
 'jerren_busto':'ER NPC Closeup Jerren.png','bola_cabezas':'ER Graven Mass.png','bola_inactiva':'ER Graven Mass Inactive.png','piedra_primigenia':"ER Icon Key Item Sellen's Primal Glintstone.png",
 'cometa_azur':'ER Icon Spell Comet Azur.png','corona_azur':"ER Icon Armor Azur's Glintstone Crown.png",'corona_lusat':"ER Icon Armor Lusat's Glintstone Crown.png",'gracia_azur':'ER Site of Grace Primeval Sorcerer Azur.png','talisman_masa':'ER Icon Talisman Graven-Mass Talisman.png'}
op=urllib.request.build_opener(); op.addheaders=[('User-Agent','Mozilla/5.0')]
q=urllib.parse.urlencode(dict(action='query',titles='|'.join('File:'+x for x in T.values()),prop='imageinfo',iiprop='url',format='json'))
d=json.load(op.open('https://eldenring.fandom.com/api.php?'+q,timeout=40)); U={p['title'][5:]:p['imageinfo'][0]['url'] for p in d['query']['pages'].values() if 'imageinfo' in p}
def baja(k):
    r=os.path.join(C,k+'.png')
    if not os.path.exists(r):
        b=op.open(U[T[k]],timeout=60).read(); open(r,'wb').write(b)
    return k
with ThreadPoolExecutor(6) as ex: list(ex.map(baja,T))
os.environ['OMP_NUM_THREADS']='6'
from rembg import remove,new_session
s=new_session('isnet-general-use',providers=['CPUExecutionProvider']); ims=[]
for k in T:
    im=Image.open(os.path.join(C,k+'.png')).convert('RGBA'); im.thumbnail((1200,1200)); dst=os.path.join(F,k+'.png')
    if im.getextrema()[3][0]>=250 and k not in('gracia_azur',): im=remove(im,session=s)
    b=im.getchannel('A').point(lambda a:255 if a>12 else 0).getbbox(); im=im.crop(b) if b else im; im.save(dst); ims.append((k,im))
from PIL import ImageDraw
h=Image.new('RGB',(5*250,4*250),'#4a5a70'); dr=ImageDraw.Draw(h)
for i,(k,im) in enumerate(ims):
    m=im.copy(); m.thumbnail((240,225)); x,y=i%5*250,i//5*250; h.paste(m,(x+5,y+20),m); dr.text((x+5,y+4),f'{k} {im.size}',fill='white')
h.save(os.path.join(A,'_medir','fotos_hoja.jpg'),quality=88)
