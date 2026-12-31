"""copia de tomas/ con maniquí donde falta el .glb, para que chequeo.py mida cuadro y tiempos sin esperar a la GPU → tomas_sim/"""
import json, os, re, shutil, glob
A = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(A, "../../_kit_atlas3d/modelos_fo"); D = os.path.join(A, "tomas_sim"); shutil.rmtree(D, ignore_errors=True); os.makedirs(D); F = set()
for f in glob.glob(os.path.join(A, "tomas", "*.json")):
    s = open(f, encoding="utf-8").read()
    def q(m):
        if os.path.exists(os.path.join(M, m.group(1) + ".glb")): return m.group(0)
        F.add(m.group(1)); return m.group(0).replace(m.group(1), "vivo_courier")
    open(os.path.join(D, os.path.basename(f)), "w", encoding="utf-8").write(re.sub(r"modelos_fo/(\w+)\.glb", q, s))
print("faltan:", *sorted(F))
