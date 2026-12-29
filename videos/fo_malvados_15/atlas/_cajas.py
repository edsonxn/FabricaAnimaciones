import json,numpy as np,sys
from _mat import J
def M(n):
    if "matrix" in n: return np.array(n["matrix"]).reshape(4,4).T
    T=np.eye(4); x,y,z,w=n.get("rotation",[0,0,0,1]); s=n.get("scale",[1,1,1]); R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]); T[:3,:3]=R*np.array(s); T[:3,3]=n.get("translation",[0,0,0]); return T
def cajas(g):
    j,_=J(g); o=[]
    def r(i,P):
        n=j["nodes"][i]; W=P@M(n)
        if "mesh" in n:
            C=[]
            for p in j["meshes"][n["mesh"]]["primitives"]:
                a=j["accessors"][p["attributes"]["POSITION"]]; C+=[(W@np.array([x,y,z,1]))[:3] for x in (a["min"][0],a["max"][0]) for y in (a["min"][1],a["max"][1]) for z in (a["min"][2],a["max"][2])]
            C=np.array(C); o.append((n.get("name"),j["meshes"][n["mesh"]].get("name"),C.min(0).round(),C.max(0).round()))
        for k in n.get("children",[]): r(k,W)
    for i in j["scenes"][j.get("scene",0)]["nodes"]: r(i,np.eye(4))
    return o
if __name__=="__main__":
    for x in cajas(sys.argv[1]):
        if max(x[3]-x[2])>float(sys.argv[2]): print(x[0],"|",x[1],x[2],x[3])
