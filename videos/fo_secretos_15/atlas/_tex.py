import sys, os
sys.path.insert(0, r"C:\FabricaAnimaciones\nucleo\atlas3d\bethesda")
import modelo as MO
T = MO._abre(MO.JUEGOS["fo"]["texturas"])
if sys.argv[1] == "saca":
    import bsa
    for t in sys.argv[3:]:
        b = bsa.buscar(T, t); p = os.path.join(sys.argv[2], os.path.basename(t)[:-4] + ".png"); MO.a_png(b.lee(t), p); print(p)
else:
    for q in sys.argv[1:]:
        for b in T:
            for r in b.lista(q): print(r)
