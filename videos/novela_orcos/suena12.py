import sys; sys.argv = ["x"]
from toma12 import S, V, D, C, q, ABRE, CAEPEZ, PLOP, POC, SORBO, BR, JALA; from son import *
abre(S, "mus_orgm1", 0); ambiente("amb1", -20, 0, C[20]); ambiente("amb2", -19, C[21], C[25])
# gloria hasta que leen el premio: se desinfla
tema(0, C[3] + .70, 12, 1.04, (-3, -1), .06, .55); pon(C[0] + .05, "campana", -16, dur=1.6, sale=.8)
[pon(C[1] + .13 * i, "agua_c", -19, vel=1.3 + .07 * (i % 4), dur=.16, sale=.05) for i in range(8)]
pon(ABRE, "mision_abre", 0); [pon(ABRE + .06 + .16 * i, "hechizo_s", -13, vel=1.35 + .12 * i, dur=.5, sale=.25) for i in range(4)]; pon(ABRE + .1, "oa_suspiro", -13, dur=.6, sale=.2)
pon(C[3] + .46, "zum_c", -10); pon(C[3] + .72, "o_trompetilla", -6, vel=.72, dur=1.0, sale=.3)
voz(4); voz(5); voz(7); voz(8); voz(9); voz(10); voz(12)
pon(CAEPEZ, "zum_c", -20, vel=1.3); pon(PLOP, "poc1", -5, vel=.8); pon(PLOP + .01, "agua_c", -8, dur=.2, sale=.06); pon(PLOP + .24, "agua_c", -15, vel=1.2, dur=.15, sale=.05)
pon(V[7] + .10, "ui_clic", -4); pon(V[7] + .12, "botin", -10); pon(V[8] + 1.55, "o_bosteza", -12, dur=.9, sale=.3) if D[8] < 1.6 else None
[pon(C[11] + .42 * i + .05, "ui_clic", -19, vel=.7 + .1 * i) for i in range(4)]
pon(C[12] + .05, "papel", -12); pon(BR, "zum_g", -2); [pasos(BR + .04 * i, C[13] + .5, .09, -9 - 2 * i, 1.35) for i in range(3)]; pon(BR + .05, "o_carga2", -12, dur=.45, sale=.25)
pasos(C[14] + .05, C[15], .34, -9, .95); pon(C[14] + .3, "papel", -15)
pon(C[15] + .7, "o_suspiro", -10, dur=.4, sale=.15); pasos(C[16], C[17], .38, -3, .8); pon(C[17] + .1, "o_suspiro", -9, vel=.85, dur=.5, sale=.2); pon(C[17] + 1.15, "o_risa", -13, vel=.95, dur=.55, sale=.2)
voz(18); pon(C[19], "zum_g", -5); pon(POC, "mazon_crit", 4); pon(POC, "caida_c", 0); [pon(POC + .03 + .05 * i, "ui_falla", -9 - 2 * i, vel=1.5 + .2 * i, dur=.25, sale=.1) for i in range(3)]
pon(C[20] + .15, "alarma", -3)
pone("mus_orgi", 2); tema(C[21], C[22] + .1, 2, 1., (0, 0), .05, .5)
pon(C[22], "zum_m", -10); pon(C[22] + .5, "o_salto", -17); pon(C[23] + .5, "zum_c", -14); pon(JALA + .15, "poc3", -14); pon(C[23] + .85, "ui_boton", -14)
pasos(C[23], C[23] + .3, .2, -12, .9); voz(24); pon(SORBO, "bebe", -1); pon(SORBO + .28, "bebe", -5, vel=.9)
cierra(cola=.6)
