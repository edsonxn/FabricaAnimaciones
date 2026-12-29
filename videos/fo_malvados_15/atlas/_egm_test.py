import sys,struct; sys.path.insert(0,"C:/FabricaAnimaciones/nucleo/atlas3d/bethesda")
import modelo as MO
m=MO._abre(MO.JUEGOS["fo"]["mallas"]); t=MO._abre(MO.JUEGOS["fo"]["texturas"])
H="meshes/characters/"
for r in [H+"head/headhuman",H+"head/headold",H+"head/headfemale",H+"head/headoldfemale",H+"head/eyelefthuman",H+"hair/hairbase",H+"hair/eyebrowm",H+"hair/shades",H+"hair/hairpompadour",H+"hair/beardmustache","meshes/armor/headgear/red beret/red_beret","meshes/armor/headgear/trooperhelmet/trooperhelm","meshes/armor/cass/cass_hat"]:
    b=MO.bsa.buscar(m,r+".egm")
    if b:
        d=b.lee(r+".egm"); print(r,d[:8],struct.unpack_from("<4I",d,8),len(d))
    else: print(r,"SIN egm")
for f in ("0008d749","00092bd2","000ec7a1","000e8994","0010c6f3","001300aa"):
    for s in ("_0","_1",""):
        r=f"textures/characters/facemods/falloutnv.esm/{f}{s}.dds"; b=MO.bsa.buscar(t,r); print(r,bool(b), b.lee(r)[:4] if b else "", struct.unpack_from("<II",b.lee(r),12) if b else "")
for r in ("textures/armor/1950stylecasual01/outfit02fold.dds","textures/armor/1950stylecasual01/outfit02m.dds","textures/armor/1950stylesuit/outfitdarkf.dds"): print(r,bool(MO.bsa.buscar(t,r)))
