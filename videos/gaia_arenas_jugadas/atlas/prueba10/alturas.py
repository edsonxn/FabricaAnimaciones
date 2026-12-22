# Alturas de la arena de Lordaeron cada 2 yd (vista cenital en texto) para colocar jugadores sin meterlos en un muro
import numpy as np, trimesh
s = trimesh.load("videos/_kit_atlas3d/wx/mundo/lordaeron_ruinas.glb", force="scene")
m = s.to_geometry() if hasattr(s, "to_geometry") else s.dump(concatenate=True)
v, f = np.asarray(m.vertices), np.asarray(m.faces)
X0, X1, Z0, Z1, P = 1610, 1726, 1226, 1340, 2.0
t = v[f]; ok = (t[:, :, 0].max(1) > X0) & (t[:, :, 0].min(1) < X1) & (t[:, :, 2].max(1) > Z0) & (t[:, :, 2].min(1) < Z1) & (t[:, :, 1].min(1) > 28) & (t[:, :, 1].min(1) < 41)
t = t[ok]; nx, nz = int((X1 - X0) / P), int((Z1 - Z0) / P); H = np.full((nz, nx), np.nan)
for a, b, c in t:
    d = (b[0]-a[0])*(c[2]-a[2]) - (c[0]-a[0])*(b[2]-a[2])
    if abs(d) < 1e-6: continue
    i0, i1 = max(0, int((min(a[0], b[0], c[0])-X0)/P)), min(nx-1, int((max(a[0], b[0], c[0])-X0)/P)); j0, j1 = max(0, int((min(a[2], b[2], c[2])-Z0)/P)), min(nz-1, int((max(a[2], b[2], c[2])-Z0)/P))
    if i1 < i0 or j1 < j0: continue
    x = X0+(np.arange(i0, i1+1)+.5)*P; z = (Z0+(np.arange(j0, j1+1)+.5)*P)[:, None]
    u = ((x-a[0])*(c[2]-a[2]) - (c[0]-a[0])*(z-a[2]))/d; w = ((b[0]-a[0])*(z-a[2]) - (x-a[0])*(b[2]-a[2]))/d
    y = a[1]+u*(b[1]-a[1])+w*(c[1]-a[1]); y = np.where((u >= 0) & (w >= 0) & (u+w <= 1) & (y < 44), y, np.nan)
    H[j0:j1+1, i0:i1+1] = np.fmax(H[j0:j1+1, i0:i1+1], y)
print("     " + "".join(f"{int(X0+i*P)%1000:<6d}" if i % 3 == 0 else "" for i in range(nx)))
for j in range(nz): print(int(Z0+j*P), "".join("  " if np.isnan(h) else f"{int(round(h))%100:02d}" for h in H[j]))
