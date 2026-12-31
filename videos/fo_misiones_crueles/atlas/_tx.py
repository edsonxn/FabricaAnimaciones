"""_tx.py regex | saca ruta.dds destino.png  · busca/saca texturas del juego"""
import sys,re,glob,io; sys.path.insert(0,"C:/FabricaAnimaciones/nucleo/atlas3d/bethesda"); import bsa
D="C:/Program Files (x86)/Steam/steamapps/common/Fallout New Vegas/Data/"
B=bsa.abrir(glob.glob(D+"Fallout - Textures*.bsa"))
if sys.argv[1]=="saca":
    from PIL import Image
    for b in B:
        if sys.argv[2] in [str(x).lower().replace("\\","/") for x in b.lista()]:
            Image.open(io.BytesIO(b.lee(sys.argv[2]))).convert("RGBA").save(sys.argv[3]); print("ok",sys.argv[3]); break
else:
    for b in B:
        for x in b.lista():
            x=str(x).lower().replace("\\","/")
            if re.search(sys.argv[1],x) and not re.search(r"_[ngme]\.|_nm\.|_em\.",x): print(x)
