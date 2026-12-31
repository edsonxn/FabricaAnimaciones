"""cada animación que piden las tomas existe en su personaje (PERS o el .glb ya hecho)"""
import json,glob,os,re,struct,ast
M="../../_kit_atlas3d/modelos_fo/"; U={}
for f in glob.glob("tomas/T*.json"):
    if "sfx" in f: continue
    for c in json.load(open(f,encoding="utf-8"))["capas"]:
        g=re.search(r"(vivo_\w+)\.glb",str(c.get("gltf","")))
        if g:
            for a in c.get("anims") or []: U.setdefault(g[1],set()).add(a[1])
P=open("personas.py",encoding="utf-8").read()
for n,cl in sorted(U.items()):
    if os.path.exists(M+n+".glb"):
        b=open(M+n+".glb","rb").read(); L=struct.unpack("<I",b[12:16])[0]; H={a["name"] for a in json.loads(b[20:20+L]).get("animations",[])}; o="glb"
    else:
        l=re.findall(rf'"{n}": dict\(.*?(?=\n    "vivo_|\n\}})',P,re.S); H=set(re.findall(r'\b[CH]\("(\w+)"'," ".join(l))); o="PERS" if l else "NO ESTÁ"
    print(n,o,"FALTAN" if cl-H else "ok",sorted(cl-H))
