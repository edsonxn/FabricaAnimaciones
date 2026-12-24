"""POSE del gigante en numpy puro (la usan mazo_gigante.py en Blender y ve_gig.py en la vista previa). Coordenadas de Blender: frente = FR·Y, arriba = Z.
OJO (24-dic): giant.nif viene en A (brazos YA colgando ~25° abiertos), no en T. Antes se bajaban «otra vez» y cada brazo cruzaba el pecho hacia el
lado contrario (lo vio Edson). Ahora primero se SUBEN a la horizontal (alza) y desde ahí se cuentan los ángulos."""
import math, numpy as np
AX, AY, AZ = np.eye(3)
def rot(eje, g):
    e = np.array(eje, float); e /= np.linalg.norm(e); a = math.radians(g); K = np.array([[0, -e[2], e[1]], [e[2], 0, -e[0]], [-e[1], e[0], 0]])
    return np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K
def giro(p, g, eje):
    M = np.eye(4); R = rot(eje, g); p = np.array(p, float); M[:3, :3] = R; M[:3, 3] = p - R @ p; return M
def suave(x):
    x = min(1, max(0, x)); return x * x * (3 - 2 * x)
# ángulos medidos desde «abajo» hacia el frente: u = brazo, c = codo, t = torso (− = hacia delante), y = cuánto baja desde la horizontal
KS = [(0, dict(u=6, c=30, t=0, y=70)), (.18, dict(u=38, c=92, t=6, y=66)), (.34, dict(u=132, c=80, t=14, y=60)), (.44, dict(u=142, c=84, t=17, y=58)), (.53, dict(u=27, c=6, t=-26, y=72)),
      (.68, dict(u=23, c=8, t=-28, y=72)), (1, dict(u=6, c=30, t=0, y=70))]
MUNECA = 38
MZ = "L"      # mano de la maza: la del lado del golpe en cámara; así los dos brazos se ven separados
def val(f, k):
    for (a, A), (b, B) in zip(KS, KS[1:]):
        if f <= b:
            x = (f - a) / (b - a); x = x ** 2.2 if b == .53 else suave(x)
            return A[k] + (B[k] - A[k]) * x
    return KS[-1][1][k]
class Pose:
    def __init__(s, hombro, codo, mano, esp1, esp2, cue, FR, sx):
        s.__dict__.update(hombro=hombro, codo=codo, mano=mano, esp1=esp1, esp2=esp2, cue=cue, FR=FR, sx=sx); s.alza = {}
        for q in "RL":
            d = np.array(codo[q], float) - np.array(hombro[q], float); s.alza[q] = -sx[q] * math.degrees(math.atan2(-d[2], abs(d[0])))
    def __call__(s, f):
        u, c, t, y = (val(f, k) for k in "ucty"); res = 1.2 * math.sin(2 * math.pi * f); FR, sx = s.FR, s.sx
        T1 = giro(s.esp1, FR * t * .5 + res * .3, AX); T2 = T1 @ giro(s.esp2, FR * t * .5, AX)
        G = {"cuerpo": np.eye(4), "pierna": np.eye(4), "torso1": T1, "torso2": T2, "cabeza": T2 @ giro(s.cue, -FR * t * .55, AX)}
        for q in "RL":
            m = q == MZ; uu, cc, yy = (u, c, y) if m else (-8 + .2 * t, 11 + res, 68)      # el brazo libre cuelga a plomo aunque el torso se incline
            B = T2 @ giro(s.hombro[q], FR * (uu - t), AX) @ giro(s.hombro[q], sx[q] * yy, AY) @ giro(s.hombro[q], s.alza[q], AY)
            eje = rot(AY, -s.alza[q]) @ AZ      # bisagra del codo, llevada a la pose original
            G["clav" + q] = T2; G["brazo" + q] = B; A = B @ giro(s.codo[q], FR * sx[q] * cc, eje); G["ante" + q] = A
            G["mano" + q] = A @ giro(s.mano[q], -FR * MUNECA, AX) if m else A
        return G
