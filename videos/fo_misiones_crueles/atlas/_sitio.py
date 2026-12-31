"""_sitio.py <dio> [--extra modelo x y z giro esc …] --cams "x y z dist incl giro fov; …" → previews/_camara/_s.jpg : un escenario suelto en pie (relieve subido), cámara en coordenadas del juego (z = altura de la mira)"""
import sys, json, os, subprocess
A=sys.argv[1:]; sys.argv=["x"]
import tomas as T, cv2
S=T.DIO(A[0]); llano="--llano" in A
caps=[T.MAPA()]+([] if llano else T.ESCENARIO(S,[(0,60)],suave=True))+([T.ciudad(S,A[0]+("_llano" if os.path.exists(f"../../_kit_atlas3d/modelos_fo/sec_{A[0]}_llano.glb") else ""),0,60)] if llano else [])
if "--extra" in A:
    e=A[A.index("--extra")+1].split(";")
    for q in e:
        m,x,y,z,g,k=q.split(); uv=T.pt(S,float(x),float(y))
        caps.append(dict(tipo="modelo",gltf=T.MF+m+".glb",u=uv[0],v=uv[1],yAbs=round((T.suelo(S,uv) if not llano else 0) if z=="a" else T.alto_dio(S,float(z)) if not llano else (float(z)-json.load(open(f"../../_kit_atlas3d/modelos_fo/sec_{A[0]}.json"))["centro"][2])*S["escala"],3),escala=S["escala"]*float(k),giro=float(g),nivel=0,t0=0,t1=60,**({"anims":[[0,"quieto"]]} if "vivo" in m else {})))
c0=A[A.index("--cams")+1].split(";"); K=[]
for i,q in enumerate(c0):
    x,y,z,d,inc,g,f=map(float,q.split()); uv=T.pt(S,x,y); k=T.cy(10+i,uv,T.alto_dio(S,z) if not llano else (z-json.load(open(f"../../_kit_atlas3d/modelos_fo/sec_{A[0]}.json"))["centro"][2])*S["escala"],d,inc,g,f); K.append(k)
json.dump(dict(a=60,capas=caps,camara=K+([dict(K[0],t=99)] if len(K)<2 else [])),open("tomas/_s.json","w"))
subprocess.run([sys.executable,"-X","utf8","_cpu.py","_s","--g","--sal","_s","--t"]+[str(10+i) for i in range(len(c0))]); os.remove("tomas/_s.json")
