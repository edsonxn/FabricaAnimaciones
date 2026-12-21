"""Escribe el líquido de la peste (piso verde del patio del WMO llevado a la altura L) como OBJ en glTF."""
import sys, json
sys.path.insert(0, '.')
from proyecta import Escena
import ajusta as AJ
glb, L, sal = sys.argv[1], float(sys.argv[2]), sys.argv[3]
E = Escena(glb, [1655, 1290], 170); A = AJ.Ajuste(E, [1655, 1290])
T = A.piso[A.piso[..., 1].max(1) < L].copy(); T[..., 1] = L
with open(sal, "w") as f:
    for t in T:
        for p in t: f.write("v %.3f %.3f %.3f\n" % tuple(p))
    for i in range(len(T)): f.write("f %d %d %d\n" % (3*i+1, 3*i+2, 3*i+3))
print(len(T), "triángulos")
