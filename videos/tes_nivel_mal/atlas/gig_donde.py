"""dónde cae la cabeza de la maza (en unidades de la toma, desde el gigante) con gig_pose.py: python gig_donde.py giro alto"""
import sys, numpy as np
import gig_pose; G_, AL = float(sys.argv[1]), float(sys.argv[2]); gig_pose.MZ = "R" if "--glb-R" in sys.argv else "L"; ESP = -1 if "--glb-R" in sys.argv else 1
s = open('ve_pose.py', encoding='utf8').read().split('for t in ts:')[0].replace("exec(src)\n", "exec(src)\nexec(open('_gigpre.py',encoding='utf8').read())\n", 1)
sys.argv = ['x', 'o.png', 'gigante', '0', '0', '1']; exec(s)
c = np.vstack([a.reshape(-1, 3) for a, q in tris(0) if q[0] != 214]); H = np.ptp(c[:, 1]); pie = c[c[:, 1] < c[:, 1].min() + .04 * H]; o = (pie.min(0) + pie.max(0)) / 2; g = np.radians(G_)
for t in (0, .47, .88, 1.14, 1.25, 1.33, 1.38, 1.7, 2.2):
    m = np.vstack([a.reshape(-1, 3) for a, q in tris(t) if q[0] == 214]); d = (m - o) / H; k = np.argsort(-np.hypot(d[:, 0], d[:, 2]))[:60]; q = d[k].mean(0); q[0] *= ESP
    print(t, 'x,z,alto (u)', np.round(np.array((np.cos(g) * q[0] + np.sin(g) * q[2], -np.sin(g) * q[0] + np.cos(g) * q[2], q[1], d[:, 1].max())) * AL, 2))
