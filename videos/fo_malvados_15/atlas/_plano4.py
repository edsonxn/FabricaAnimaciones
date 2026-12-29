import json, sys, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, os, importlib.util
AQ=os.path.dirname(os.path.abspath(__file__))+"/"; C="C:/FabricaAnimaciones/videos/_kit_atlas3d/bethesda_crudo/fo/"
sp=importlib.util.spec_from_file_location("pu",AQ+"pueblos.py"); pu=importlib.util.module_from_spec(sp); sp.loader.exec_module(pu)
q=("creosote","sage","rubble","litter","fx","decal","yucca","cinder","camplog","swsec","swtrim","swsingle","swdouble","roadend","roadchunk","roadstr")
n=sys.argv[1]; S=pu.SITIOS[n]; x0,y0=map(float,sys.argv[2:4]) if len(sys.argv)>3 else S["centro"][:2]; r=float(sys.argv[4]) if len(sys.argv)>4 else S["ciudad"]
f,a=plt.subplots(figsize=(15,15)); d=json.load(open(C+S["refs"]+"_wl.json"))
for m,x,y,z,rx,ry,rz,e in d["refs"]:
    if abs(x-x0)<r and abs(y-y0)<r and not any(k in m for k in q):
        b=m.split("/")[-1][:-4]; a.plot(x,y,"r."); a.text(x,y,f"{b[:18]} {round(z)} r{round(rz*57.3)%360}",fontsize=7,rotation=15)
a.set_xlim(x0-r,x0+r); a.set_ylim(y0-r,y0+r); a.set_aspect("equal"); a.grid(alpha=.3); f.tight_layout(); f.savefig(AQ+f"_planes/_p_{n}.png",dpi=72)
