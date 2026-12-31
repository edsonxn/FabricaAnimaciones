import sys,json,struct,numpy as np
def cajas(f):
    b=open(f,"rb").read(); n=struct.unpack("<I",b[12:16])[0]; j=json.loads(b[20:20+n]); bi=28+n; R=[]
    def acc(i):
        a=j["accessors"][i]; v=j["bufferViews"][a["bufferView"]]; k=dict(SCALAR=1,VEC2=2,VEC3=3,VEC4=4)[a["type"]]; t={5126:"f4",5125:"u4",5123:"u2",5121:"u1"}[a["componentType"]]; return np.frombuffer(b,"<"+t,a["count"]*k,bi+v.get("byteOffset",0)+a.get("byteOffset",0)).reshape(-1,k)
    for nd in j["nodes"]:
        if "mesh" not in nd: R.append((nd.get("name"),None,nd.get("translation"),None,None)); continue
        for p in j["meshes"][nd["mesh"]]["primitives"]:
            P=acc(p["attributes"]["POSITION"]); R.append((nd.get("name"),(P.min(0).round(1).tolist(),P.max(0).round(1).tolist()),nd.get("translation"),j["materials"][p["material"]].get("name") if "material" in p else None,(P,acc(p["indices"]).reshape(-1,3))))
    return R
if __name__=="__main__":
    import re
    for q in cajas(sys.argv[1]):
        if re.search(sys.argv[2],str(q[0])+str(q[3])): print(q[:4])
