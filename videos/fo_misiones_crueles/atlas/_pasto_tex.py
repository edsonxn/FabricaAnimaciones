"""31-dic: las matas salieron BLANCAS en cuadros reales: sacar_modelos.py no halló la difusa. Mete grasswastelandcomp01.dds (Textures2.bsa) en pasto_*.glb, con recorte."""
import sys,json,struct,glob,io,os; sys.path.insert(0,"C:/FabricaAnimaciones/nucleo/atlas3d/bethesda"); import bsa
import numpy as np; from PIL import Image
D="C:/Program Files (x86)/Steam/steamapps/common/Fallout New Vegas/Data/"; b=bsa.abrir([D+"Fallout - Textures2.bsa"])[0]
b.saca("textures/landscape/grass/grasswastelandcomp01.dds","_tmpnif"); f=glob.glob("_tmpnif/**/grasswastelandcomp01.dds",recursive=True)[0]
im=Image.open(f).convert("RGBA"); a=np.array(im); print(im.size,"alfa",a[...,3].min(),a[...,3].max(),"cubierto",(a[...,3]>107).mean().round(2))
B=io.BytesIO(); im.save(B,"PNG"); png=B.getvalue(); im.save("_tmpnif/pasto.png")
for g in sorted(glob.glob("../../_kit_atlas3d/modelos_fo/pasto_*.glb")):
    d=open(g,"rb").read(); L=struct.unpack("<I",d[12:16])[0]; J=json.loads(d[20:20+L]); bi=bytearray(d[28+L:]) 
    uv=all("TEXCOORD_0" in p["attributes"] for m in J["meshes"] for p in m["primitives"]); print(os.path.basename(g),"uv",uv)
    if J.get("images") or not uv: continue
    while len(bi)%4: bi.append(0)
    J["bufferViews"].append(dict(buffer=0,byteOffset=len(bi),byteLength=len(png))); bi+=png
    while len(bi)%4: bi.append(0)
    J["buffers"][0]["byteLength"]=len(bi); J["images"]=[dict(bufferView=len(J["bufferViews"])-1,mimeType="image/png")]; J["samplers"]=[dict(magFilter=9729,minFilter=9987)]; J["textures"]=[dict(source=0,sampler=0)]
    for m in J["materials"]: m["pbrMetallicRoughness"]=dict(baseColorTexture=dict(index=0),metallicFactor=0,roughnessFactor=1); m["alphaMode"]="MASK"; m["alphaCutoff"]=.42; m["doubleSided"]=True
    j=json.dumps(J).encode(); j+=b" "*(-len(j)%4)
    open(g,"wb").write(struct.pack("<4sII",b"glTF",2,12+8+len(j)+8+len(bi))+struct.pack("<I4s",len(j),b"JSON")+j+struct.pack("<I4s",len(bi),b"BIN\0")+bytes(bi))
