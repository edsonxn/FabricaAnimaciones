import json,struct,sys
from collections import Counter
for n in sys.argv[1:]:
    d=open(f"../../_kit_atlas3d/modelos_fo/sec_{n}.glb","rb").read(); L=struct.unpack("<I",d[12:16])[0]; J=json.loads(d[20:20+L])
    N=J["nodes"]; print(n,len(N),"nodos",len(J["meshes"]),"mallas","escenas",len(J["scenes"][0]["nodes"]),Counter(tuple(sorted(x)) for x in N).most_common(4))
    for x in N[:6]: print("  ",{k:(v if k!="children" else len(v)) for k,v in x.items()})
    print("  ext",J.get("extensionsUsed"))
