import nif_cpu as N, trimesh, numpy as np
f="meshes/characters/hair/haircombover.nif"; N.escribe(N.MF+"pelo_suelto.glb",[[f,0,0,0,0,0,0,1]],[0,0,0],extra={f:dict(quita="^hat")})
s=trimesh.load(N.MF+"pelo_suelto.glb",force="scene",process=False); print(s.bounds.round(1).tolist())
c=s.bounds.mean(0); c[1]=s.bounds[0][1]; T=np.eye(4); T[:3,3]=-c; s.apply_transform(T); open(N.MF+"pelo_suelto.glb","wb").write(s.export(file_type="glb"))
