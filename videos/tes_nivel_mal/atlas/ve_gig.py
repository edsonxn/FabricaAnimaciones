"""vista previa del gigante con gig_pose.py SIN Blender (usa el .glb solo como malla en reposo): python ve_gig.py salida.png giro incl t1 t2 …"""
import sys, numpy as np
A = sys.argv; out = A[1]; sys.argv = [A[0], out, "gigante", A[2], A[3], *A[4:]]
src = open("ve_pose.py", encoding="utf8").read().replace("exec(src)\n", "exec(src)\nexec(open('_gigpre.py', encoding='utf8').read())\n", 1); exec(src)
