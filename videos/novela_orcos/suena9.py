import sys; sys.argv = ["x"]
from toma9 import S, V, D, C, V5, q; from son import *
abre(S, "mus_fantasma", 0)
NEG = (7, 12, 15)
def trote(p, db=-16, vel=.9, n=0):
    "cinco pares de pies, apagados; cada vuelta más arrastrados"
    for i in range(5): pasos(C[p] + .03 + .061 * i, C[p + 1], (.29, .31, .34, .38)[n] + .008 * i, db - 2 * (i % 2), vel - .06 * n - .03 * i)
for p, n in ((0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (8, 1), (9, 1), (10, 1), (11, 1), (13, 2), (14, 2), (16, 3), (17, 3), (18, 3), (19, 3), (20, 3), (21, 2)): trote(p, -15 if p not in S.V else -21, n=n)
# el más allá: el ambiente se corta en seco cada vez que entran a la cueva
for a, b in ((0, 7), (8, 12), (13, 15), (16, 22)): ambiente("mus_fantasma", -13, C[a], C[b]); tema(C[a], C[b], 3 + C[a], 1., (-7, -7), .25 if a == 0 else .05, .02)
for p in (3, 9, 17): pon(C[p] + .05, "campana", 1, dur=2.6, sale=1.2); pon(C[p] + .05, "maza2", -20, vel=.6)
voz(1, eco=.3); voz(2, eco=.3); voz(4, eco=.3); voz(10, eco=.3)
pon(V[2] + D[2] + .02, "o_suspiro", -16, dur=.4)
voz(18); voz(19); voz(21)
# «¡La última!» los cinco a la vez
for c, t, db in (("9_5", 0, 0), ("curita_11", .05, -3), ("mio_9", .02, -2)): voz(0, db, c, V5 + t)
# negros: cada muerte más corta y más tonta
t = C[7]; pon(t, "imp_kill03", -7, dur=.3, sale=.05); pon(t + .05, "maza_crit", -1); pon(t + .13, "o_muere", -5, dur=.5, sale=.12); pon(t + .22, "maza1", -2); pon(t + .28, "t_muere", -9, dur=.32, sale=.08); pon(t + .33, "poc2", -5)
t = C[12]; pon(t, "maza2", 0); pon(t + .05, "o_herida3", -5, dur=.35, sale=.08); pon(t + .18, "caida_b", -3); pon(t + .3, "imp_funny", -13, dur=.45, sale=.1)
t = C[15]; pon(t, "maza1", 0); pon(t + .06, "o_no2", -4, dur=.25, sale=.05)
for p in (6, 11, 14): pon(C[p], "zum_m", -12, vel=1 + .1 * NEG.index(p + 1))
pon(C[20] + .3, "tf_suspiro", -15); pon(C[20] + .65, "o_suspiro", -14, dur=.6, sale=.2)
pon(C[21] + .12, "zum_c", -14, vel=.8); pon(V[21] + 1.5, "zum_c", -15)
cierra(cola=.3)
