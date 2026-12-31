"""_ver.py <sitio|sec_x> llano|foso|rel  cx cy  [dist incl giro sobre]×n : mira un sitio con el visor CPU (toma suelta tomas/_v.json)"""
import sys, json, subprocess, os
AQ = os.path.dirname(os.path.abspath(__file__))
A = sys.argv[1:]; sys.argv = ["x"]; import tomas as K
n, modo = A[:2]; x, y = map(float, A[2:4]); C = [list(map(float, a.split(","))) for a in A[4:]]
if modo == "foso": S = dict(__import__("pueblos").INTER[n.replace("_abierto", "")], uv=K.L["vault_34"], escala=.004, estiraY=1.0); c = [K.ciudad(S, n, 0, 99)]
else: S = K.DIO(n); c = K.EN_MAPA(S, 0, 99, n=n + "_llano") if modo == "llano" else K.ESCENARIO(S, [(0, 90)], suave=True)
g_ = float(__import__("os").environ.get("GIRA", 0)); P = K.pt(S, x, y)
if g_:
    import math; c = [K.ciudad(S, n + "_llano", 0, 99, giro=g_)]; a = math.radians(g_); d = ((x - S["centro"][0]) * S["escala"], -(y - S["centro"][1]) * S["escala"]); P = K.mas(S["uv"], d[0] * math.cos(a) + d[1] * math.sin(a), -d[0] * math.sin(a) + d[1] * math.cos(a))
if 1: K.toma("_v", 0, 60, [K.MAPA()] + c, [K.cs(3 + 2 * i, P, *q[:4]) for i, q in enumerate(C)], sol=[-20, 40, 42], desenfoque=[[0, 0]])
r = subprocess.run([sys.executable, "-X", "utf8", "_cpu.py", "_v", "--sal", "_v", "--t", *[str(3 + 2 * i) for i in range(len(C))]], capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=AQ); print((r.stdout + r.stderr)[-600:])
