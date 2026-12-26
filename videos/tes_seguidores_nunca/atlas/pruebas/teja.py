import json,struct,io,numpy as np
from PIL import Image
p='../../_kit_atlas3d/modelos_tes/calor_vela_techo.glb'; f=open(p,'rb').read()
n=struct.unpack('<I',f[12:16])[0]; j=json.loads(f[20:20+n]); B=f[20+n+8:]
bv=j['bufferViews'][109]; o=bv.get('byteOffset',0); im=Image.open(io.BytesIO(B[o:o+bv['byteLength']])).convert('RGBA'); a=np.array(im); print(im.size,(a[...,3]<128).mean())
vis=a.copy(); h,w=a.shape[:2]; rgb=a[...,:3].astype(float); hueco=a[...,3]<128
im.convert('RGBA').resize((512,512*h//w)).save('rev/_tex0.png')
# relleno: copia de la misma textura desplazada, primero la que tape mas; oscurecida un poco (teja de debajo)
out=rgb.copy(); falta=hueco.copy(); rng=np.random.default_rng(3)
for k in range(400):
    if not falta.any(): break
    best=None
    for _ in range(12):
        dy,dx=int(rng.integers(0,h)),int(rng.integers(0,w)); r=~np.roll(hueco,(dy,dx),(0,1))
        s=(r&falta).sum()
        if best is None or s>best[0]: best=(s,dy,dx,r)
    s,dy,dx,r=best; m=r&falta; out[m]=np.roll(rgb,(dy,dx),(0,1))[m]*.72; falta&=~r
print('falta',falta.mean())
t=Image.fromarray(np.clip(out,0,255).astype('uint8')); t.resize((512,512*h//w)).save('rev/_tex1.png')
q=io.BytesIO(); t.save(q,'JPEG',quality=92); d=q.getvalue(); d+=b'\0'*(-len(d)%4)
assert o+bv['byteLength']+3>=len(B.rstrip(b'\0')), 'no es el ultimo'
B2=B[:o]+d; bv['byteLength']=len(d); j['buffers'][0]['byteLength']=len(B2); j['images'][13]['mimeType']='image/jpeg'
j['materials'][0].pop('alphaMode',None); j['materials'][0].pop('alphaCutoff',None)
J=json.dumps(j).encode(); J+=b' '*(-len(J)%4)
open(p,'wb').write(struct.pack('<4sII',b'glTF',2,12+8+len(J)+8+len(B2))+struct.pack('<I4s',len(J),b'JSON')+J+struct.pack('<I4s',len(B2),b'BIN\0')+B2)
