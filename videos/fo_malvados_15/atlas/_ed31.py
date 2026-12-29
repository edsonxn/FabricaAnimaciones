import json,struct,os
def cam(f,pares):
    s=open(f,encoding='utf8',newline='').read()
    for a,b in pares:
        assert s.count(a)==1,(f,a,s.count(a)); s=s.replace(a,b)
    open(f,'w',encoding='utf8',newline='').write(s)
cam('_t3.txt',[('[tBom - .02, .36], [KT[1][0] - .05, .36]','[tBom - .02, .6], [KT[1][0] - .05, .6]'),(', oculta=r"walllong\\.?00[12](?!\\d)"','')])
cam('_t4.txt',[('    c.append(flecha(HD, mas(GOM, .4, .4), tPre - .1','    dx_, dy_ = (GOM[0] - HD[0]), (GOM[1] - HD[1]); k_ = 3.3 / (dx_ ** 2 + dy_ ** 2) ** .5 / 100      # 28-dic: la punta cae al pie de la presa, no encima\n    c.append(flecha([round(HD[0] + dx_ * k_, 5), round(HD[1] + dy_ * k_, 5)], mas(GOM, .4, .4), tPre - .1'),
 ('[tf + .05, 30], [tf + .3, 6], [tGen + .2, 5]','[tf + .05, 20], [tf + .3, 3], [tGen + .2, 2.5]'),
 ('    for i in range(7):                                                     # la batalla','    c.append(dict(tipo="humo_columna", puntos=[[*pq(2700, -2950), .85, hq(4350) + .5], [*pq(-2900, -2950), .75, hq(4350) + .4]], alto=3.6, capas=16, chispas=6, viento=[.3, -.2], color="#8d8178", brasa=False, opMax=.62, semilla=97, op=[[tBat - .05, 0], [tBat + .3, 1], [tGen + .2, .9], [tGen + .5, 0]]))\n    for i in range(7):                                                     # la batalla')])
p="C:/FabricaAnimaciones/videos/_kit_atlas3d/modelos_fo/sec_mccarran_base.glb"
b=open(p,'rb').read(); k=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+k]); r=b[20+k:]
for x in j['nodes']:
    if x.get('name') in('walllong.001','walllong.002'): print('fuera',x['name'],x.pop('mesh',None))
s=json.dumps(j,separators=(',',':')).encode(); s+=b' '*(-len(s)%4)
open(p+'.tmp','wb').write(struct.pack('<4sII',b'glTF',2,20+len(s)+len(r))+struct.pack('<I4s',len(s),b'JSON')+s+r); os.replace(p+'.tmp',p)
