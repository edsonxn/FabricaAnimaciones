import sys,re; sys.path.insert(0,"C:/FabricaAnimaciones/nucleo/atlas3d/bethesda"); import bsa,os
b=bsa.abrir(["C:/Program Files (x86)/Steam/steamapps/common/Fallout New Vegas/Data/Fallout - Sound.bsa"])[0]
L=sorted({os.path.splitext(os.path.basename(str(x).lower().replace("\\","/")))[0] for x in b.lista() if "/voice/" not in str(x).lower().replace("\\","/")})
for k in sys.argv[1:]: print("##",k,*[x for x in L if re.search(k,x)][:26])
