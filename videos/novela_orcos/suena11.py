import sys; sys.argv = ["x"]
from toma11 import S, V, D, C, q, SALE, GOLPE, ATR, PISA, GRANDE, HUND; from son import *
abre(S, "mus_orgm1", 0); ambiente("noche", -11, 0, C[2]); ambiente("amb2", -22, 0, C[14]); ambiente("playa", -14, C[16], C[20])
def ronca(t, db=-3): pon(t, "o_bosteza", db, vel=.62, dur=.55, entra=.08, sale=.2); pon(t + .5, "o_suspiro", db - 3, vel=.58, dur=.45, sale=.2)
def zancada(a, b, db=-8): pasos(a, b, .19, db, 1.15)
def tropel(a, b, db=-12): [pasos(a + .043 * i, b, .20 + .006 * i, db - i % 2, 1.05 - .05 * i) for i in range(4)]
pon(C[0] + .45, "t_bosteza", -13, dur=.5, sale=.2)
for i in range(int((C[2] - C[1]) / .055)): pon(C[1] + .055 * i, "ui_clic", -9 - 2 * (i % 2), vel=1.25)
ronca(C[1] + .05, -5)
pon(SALE, "zum_g", -5, vel=1.2); zancada(SALE, C[3], -5); pon(SALE + .25, "tf_suspiro", -14, dur=.4, sale=.15)
voz(3, eco=.3); voz(4, eco=.3); pon(V[4] + D[4] + .02, "zum_c", -20)
# música heroica: entra con la fe de los cuatro y solo se apaga cuando se hunde el último
tema(C[5], HUND[4] + .05, 10, 1.04, (-3, -1), .04, .08)
pon(C[5] + .03, "o_carga1", -6, dur=.8, sale=.2); pon(C[5] + .12, "t_viva", -11, dur=.7, sale=.2); tropel(C[5], C[6], -9)
zancada(C[6], C[7], -8); ronca(C[6] + .05, 0); pon(C[6] + 1.0, "o_bosteza", -2, vel=.62, dur=.4, sale=.1)
for i, h in enumerate(GOLPE): zancada(C[7 + i], C[8 + i], -11); pon(h, ("maza1", "maza2", "maza_crit")[i], 1); pon(h + .02, ("imp_kill02", "imp_kill04", "imp_kill03")[i], -4, dur=.36, sale=.08, vel=1.1); pon(h + .04, "zum_c", -9)
pon(C[10] + .02, "hechizo_f", -4, vel=.85, dur=.7, sale=.2); pon(C[10] + .22, "o_risa", -5, vel=.86, eco=.5, dur=.56, sale=.08)
zancada(C[11], C[12], -9); pon(ATR, "mazon_crit", 3); pon(ATR + .03, "o_muere", -4, vel=.85, eco=.3, dur=.45, sale=.1); pon(ATR + .2, "caida_c", -3)
tropel(C[12], C[13], -11)
for i, h in enumerate(PISA): pon(h, ("poc1", "maza1", "poc2", "maza2")[i], -1); pon(h + .01, ("o_herida1", "o_herida2", "o_herida3", "o_no3")[i], -8, vel=.88, dur=.16, sale=.04)
pon(GRANDE, "mazon", 1, vel=.7); pon(GRANDE + .02, "mision_si", 3); [pon(GRANDE + .3 + .32 * i, "hechizo_s", -12, vel=1.3 + .1 * i, dur=.4, sale=.2) for i in range(4)]; tropel(C[13], C[13] + .8, -16)
for p in (14, 15, 16): zancada(C[p], C[p + 1], -10); tropel(C[p], C[p + 1], -13)
pon(C[14], "zum_g", -9); ronca(C[14] + .1, -5); pon(C[16], "zum_m", -9)
tropel(C[17], C[19], -18); voz(17); voz(18)
for i, h in enumerate(HUND):
    for t in [C[19] + .16 * n + .04 * i for n in range(20)]:
        if t < h - .25 and t > h - 1.6: pon(t, "agua_c", -13, vel=1.1 + .05 * i, dur=.25, sale=.08)
    pon(h - .06, ("agua_g", "agua_m")[i % 2], 1, vel=(.9, 1.0, 1.08, 1.16, .84)[i]); pon(h + .06, "bebe", -7, vel=.8 + .06 * i, dur=.3, sale=.1)
cierra(cola=.35)
