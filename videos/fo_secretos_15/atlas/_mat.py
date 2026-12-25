import json,struct,sys,os,re
K=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","_kit_atlas3d","modelos_fo")
def J(n):
    b=open(os.path.join(K,n+".glb"),"rb").read(); l=struct.unpack("<I",b[12:16])[0]; return json.loads(b[20:20+l]),b[28+l:]
if __name__=="__main__":
    j,_=J(sys.argv[1]); rx=re.compile(sys.argv[2] if len(sys.argv)>2 else ".",re.I)
    for i,n in enumerate(j["nodes"]):
        if "mesh" in n and rx.search(n.get("name","")+j["meshes"][n["mesh"]].get("name","")):
            for p in j["meshes"][n["mesh"]]["primitives"]:
                m=j["materials"][p["material"]] if "material" in p else {}; pb=m.get("pbrMetallicRoughness",{}); a=j["accessors"][p["attributes"]["POSITION"]]; tx=pb.get("baseColorTexture"); im=j["images"][j["textures"][tx["index"]]["source"]] if tx else {}
                print(i,n.get("name"),"|",m.get("name"),m.get("alphaMode"),m.get("alphaCutoff"),"2s" if m.get("doubleSided") else "",pb.get("baseColorFactor"),"IMG",im.get("name"),im.get("mimeType"),[round(x,1) for x in a["min"]],[round(x,1) for x in a["max"]],a["count"])
