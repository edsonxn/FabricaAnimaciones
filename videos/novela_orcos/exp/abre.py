import json,struct,numpy as np
def abre(f):
    b=open(f,"rb").read(); n=struct.unpack("<I",b[12:16])[0]; d=json.loads(b[20:20+n]); B=b[28+n:]
    def ac(i):
        a=d["accessors"][i]; v=d["bufferViews"][a["bufferView"]]; c={"SCALAR":1,"VEC2":2,"VEC3":3,"VEC4":4,"MAT4":16}[a["type"]]; t={5126:"<f4",5123:"<u2",5125:"<u4",5121:"u1"}[a["componentType"]]; o=v.get("byteOffset",0)+a.get("byteOffset",0); s=v.get("byteStride",0); z=np.dtype(t).itemsize*c
        if s and s!=z: return np.stack([np.frombuffer(B,t,c,o+k*s) for k in range(a["count"])])
        return np.frombuffer(B,t,c*a["count"],o).reshape(-1,c)
    def img(i): v=d["bufferViews"][d["images"][d["textures"][i]["source"]]["bufferView"]]; return B[v.get("byteOffset",0):v.get("byteOffset",0)+v["byteLength"]]
    return d,ac,img
