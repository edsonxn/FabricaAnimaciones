# -*- coding: utf-8 -*-
"""Trazador rápido en CPU (numba, sin GPU): foto(lista, ojo, mira, fov, W, H) → imagen PIL. lista = [(glb, x, y, z, giro, esc, oculta)].
Con textura, corte de alfa, sol y sombra simple por normal; sirve para la hoja de caras y para las maquetas de escenarios. 1 s por foto."""
import io, math, os, sys, numpy as np, numba as nb
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(A, "../../nucleo/atlas3d")); import viste
TX, MA = {}, {}
def tex(m):
    k = (hash(m[0]), m[4])
    if k not in TX:
        im = Image.open(io.BytesIO(m[0])).convert("RGBA") if m[0] else Image.new("RGBA", (2, 2), (200, 200, 200, 255))
        if 512 < max(im.size) < 4096: im.thumbnail((512, 512))
        a = np.asarray(im, np.float32).copy(); a[..., :3] *= np.array(m[4], np.float32); TX[k] = a
    return TX[k]
def malla(g, oculta):
    k = (g, oculta)
    if k not in MA:
        MA[k] = [(P.astype(np.float32), U.astype(np.float32), I.reshape(-1, 3).astype(np.int64), tex(m), 0. if m[1] == "OPAQUE" else (m[2] or .5) * 255 if m[1] == "MASK" else 60., m[1] == "BLEND") for P, N, U, I, m in viste.piezas(g, oculta) if len(I)]
    return MA[k]
@nb.njit(cache=True, fastmath=True)
def pinta(Q, U, I, T, corte, F, W, H, img, Z, sol, amb, niebla, una=False):
    h, w = T.shape[:2]; near = .08
    for n in range(len(I)):
        a, b, c = Q[I[n, 0]], Q[I[n, 1]], Q[I[n, 2]]; e1, e2 = b - a, c - a
        nx, ny, nz = e1[1]*e2[2]-e1[2]*e2[1], e1[2]*e2[0]-e1[0]*e2[2], e1[0]*e2[1]-e1[1]*e2[0]; m = math.sqrt(nx*nx+ny*ny+nz*nz) + 1e-12
        if una and nx*a[0]+ny*a[1]+nz*a[2] < 0: continue      # como el motor: en los sets solo se pinta la cara de enfrente (27-dic)
        if nx*a[0]+ny*a[1]+nz*a[2] > 0: nx, ny, nz = -nx, -ny, -nz
        lz = amb + (1.05 - amb) * max(0., (nx*sol[0]+ny*sol[1]+nz*sol[2]) / m)
        P = np.empty((4, 3)); T2 = np.empty((4, 2)); k = 0
        for q in range(3):
            i, j = I[n, q], I[n, (q + 1) % 3]; zi, zj = Q[i, 2], Q[j, 2]
            if zi > near: P[k] = Q[i]; T2[k] = U[i]; k += 1
            if (zi > near) != (zj > near): f = (near - zi) / (zj - zi); P[k] = Q[i] + (Q[j] - Q[i]) * f; T2[k] = U[i] + (U[j] - U[i]) * f; k += 1
        for r in range(1, k - 1):
            x0, y0, x1, y1, x2, y2 = W/2+F*P[0,0]/P[0,2], H/2-F*P[0,1]/P[0,2], W/2+F*P[r,0]/P[r,2], H/2-F*P[r,1]/P[r,2], W/2+F*P[r+1,0]/P[r+1,2], H/2-F*P[r+1,1]/P[r+1,2]
            d = (y1-y2)*(x0-x2)+(x2-x1)*(y0-y2)
            if abs(d) < 1e-9: continue
            xa, xb = int(max(0, math.floor(min(x0, x1, x2)))), int(min(W-1, math.ceil(max(x0, x1, x2)))); ya, yb = int(max(0, math.floor(min(y0, y1, y2)))), int(min(H-1, math.ceil(max(y0, y1, y2))))
            i0, i1, i2 = 1/P[0,2], 1/P[r,2], 1/P[r+1,2]
            for y in range(ya, yb + 1):
                for x in range(xa, xb + 1):
                    A_ = ((y1-y2)*(x-x2)+(x2-x1)*(y-y2))/d; B_ = ((y2-y0)*(x-x2)+(x0-x2)*(y-y2))/d; C_ = 1-A_-B_
                    if A_ < -1e-6 or B_ < -1e-6 or C_ < -1e-6: continue
                    iz = A_*i0+B_*i1+C_*i2; z = 1/iz
                    if z >= Z[y, x]: continue
                    u = (A_*T2[0,0]*i0+B_*T2[r,0]*i1+C_*T2[r+1,0]*i2)*z; v = (A_*T2[0,1]*i0+B_*T2[r,1]*i1+C_*T2[r+1,1]*i2)*z
                    tx, ty = int((u % 1.)*w) % w, int((v % 1.)*h) % h
                    if T[ty, tx, 3] < corte: continue
                    Z[y, x] = z; g = 1 - math.exp(-z / niebla[3])
                    for q in range(3): img[y, x, q] = T[ty, tx, q]*lz*(1-g) + niebla[q]*g
def foto(lista, ojo, mira, fov=40, W=640, H=360, sol=(-.5, .75, .45), amb=.5, cielo=(150, 175, 200), niebla=900):
    C = np.array(ojo, float); d = np.array(mira, float) - C; d /= np.linalg.norm(d); r = np.cross(d, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, d); M = np.stack([r, u, d], 1); F = H/2/math.tan(math.radians(fov)/2)
    img = np.zeros((H, W, 3), np.float32) + np.array(cielo, np.float32); Z = np.full((H, W), 1e9); s = np.array(sol, float); s = (s/np.linalg.norm(s)) @ M; nie = np.array([*cielo, niebla], float)
    for g, x, y, z, giro, esc, oc in lista:
        R = viste._eje((0, 1, 0), giro) * esc
        for P, U, I, T, c, bl in malla(g if os.path.isabs(g) else os.path.join(A, g), oc): pinta(((P @ R.T + np.array([x, y, z]) - C) @ M).astype(np.float64), U.astype(np.float64), I, T, c, F, W, H, img, Z, s, amb, nie, c == 0 and 'set/' in g.replace(os.sep, '/'))
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
def cara(g, W=300, H=400, oculta="EyeGlow|-hand", cuerpo=False, giro=25, alto=None):
    """Retrato de 3/4 (o cuerpo entero): los modelos miran a +X."""
    V = np.concatenate([p[0][np.unique(p[2])] for p in malla(g if os.path.isabs(g) else os.path.join(A, g), oculta)]); y0, y1 = V[:, 1].min(), alto or V[:, 1].max(); h = y1 - y0; c = math.radians(giro)
    if cuerpo: m, D, f = y0 + h*.52, h*2.35, 27
    else: m, D, f = y0 + h*.86, h*1.05, 24
    cab = V[V[:, 1] > y0 + h*.8]; x0 = 0 if cuerpo else float(np.median(cab[:, 0])); return foto([(g, 0, 0, 0, 0, 1, oculta)], (x0 + D*math.cos(c), m + h*.03, D*math.sin(c)), (x0, m, 0), f, W, H, sol=(.8, .7, .6), amb=.6, cielo=(58, 60, 66))
