"""_clips.py : clips pedidos en tomas/*.json que el vivo_* no trae, y personajes que faltan"""
import json,struct,os
for T in ("T1","T2","T3","T4","T5"):
    d=json.load(open(f"tomas/{T}.json",encoding="utf-8")); vis=set()
    for c in d["capas"]:
        g=str(c.get("gltf")); n=os.path.basename(g)[:-4]; p=f"../../_kit_atlas3d/modelos_fo/{n}.glb"
        if not os.path.exists(p): vis.add((n,"FALTA")); continue
        if "vivo_" not in g: continue
        b=open(p,"rb").read(); J=json.loads(b[20:20+struct.unpack("<I",b[12:16])[0]]); A={a["name"]:len(a["samplers"]) for a in J["animations"]}
        for a in c["anims"]:
            if not A.get(a[1]): vis.add((n,a[1],tuple(sorted(A.items()))))
    print(T,vis)
