import sys; sys.argv = ["x"]
from toma4 import S, V, D, C, CAEN, LETRERO, AUS, MUERDE, TOC, DESPIERTA, CAE, LLEGA, DESMAYA; from son import *; import son
abre(S, "mus_orgm2", .2); ambiente("amb1", -18, 0, C[14]); ambiente("noche", -14, C[14])
def toc(t, k=0): pon(t - .02, "j_ataque1", -10 + k, dur=.32, vel=1.1); pon(t, "maza1", -3 + k, vel=.85); pon(t + .01, "v_paso_a", -4 + k, vel=.8)
son.tema(C[4] - .06, AUS + .05, 2.0, 1., (1, 2), .03, .02)                                    # heroica… y se corta en seco
for i, t in enumerate(CAEN): pon(C[i] + .02, "invita", -4, vel=1 + .06 * i); pon(t - .12, "zum_c", -8, vel=1.1); pon(t + .08, f"caida_{'abc'[i]}", -1); pon(t + .10, "v_clanc_chico", -10, vel=1 + .1 * i)
pon(LETRERO - .2, "zum_g", -4, vel=.8); pon(LETRERO, "mazon_piedra", 0, vel=.75); pon(LETRERO, "mazon_crit", -3, vel=.7); pon(LETRERO + .24, "caida_a", -7); pon(LETRERO + .26, "caida_b", -8)
voz(5); pon(V[5] + .04, "zum_m", -9, vel=1.2); voz(6); pon(C[6] + .08, "ojos1", -12, dur=.3)
pon(AUS, "ui_pestana", 1); pon(AUS + .1, "zum_g", -15, vel=.5, sale=.4)
pasos(C[9], MUERDE, .07, -7, 1.5); pon(C[9] + .02, "j_aggro1", -5, dur=.6, sale=.1); toc(MUERDE, 1); toc(TOC[0], 2); toc(C[11] + .5, -4); toc(C[11] + 1.05, -4)
pon(C[11] + .27, "zum_c", -14, vel=1.3); pon(C[11] + .74, "zum_c", -14, vel=1.1)
n = int((C[14] - C[12]) / .2)                                                                  # el día se va en segundo y medio
for i in range(n): toc(C[12] + .2 * i + .14, -7 + .3 * i)
pone("mus_seca3", .2); son.tema(C[12], C[14] - .04, 30, 2.3, (-6, 0), .1, .04); pon(C[12], "zum_g", -5, vel=.7); pon(C[13], "zum_m", -6, vel=.8); [pon(C[13] + .06 + .07 * i, "papel", -9, vel=1.6 + .1 * i, dur=.15) for i in range(6)]
pone("mus_noche1", .2); son.tema(C[14] + .1, DESPIERTA, 6, 1., (-7, -7), .4, .05)
pon(C[14] + .2, "gallina_chickenwounda", -6, vel=1.0); toc(C[14] + .55, -5); toc(TOC[1], -1); pon(TOC[1] + .3, "o_suspiro", -13, vel=1.5)
pasos(C[16], LLEGA, .13, -6, 1.25); pon(LLEGA, "patina1", -10, dur=.25); voz(17); toc(V[17] + D[17] + .1, -5)
pon(DESPIERTA, "ui_pestana", 1); pon(DESPIERTA + .06, "gallina_chickenwounda", -1, vel=1.15); [pon(DESPIERTA + .12 + .09 * i, "papel", -10, vel=1.8, dur=.09) for i in range(8)]
voz(19); toc(TOC[2], 3)
pon(CAE, "o_muere", -3); pon(CAE + .34, "caida_c", 2); pon(CAE + .34, "mazon_piedra", -8, vel=.8); pon(CAE + .4, "v_clanc_metal", -9)
for i, t in enumerate((.02, .3, .6)): pon(C[22] + t, ("j_aggro2", "j_herida2", "j_aggro3")[i], -4, dur=.45, sale=.1, vel=1.25); pon(C[22] + t + .28, "v_paso_b", -4)
pon(DESMAYA, "j_muere", -4, dur=.8, sale=.2); pon(DESMAYA + .24, "caida_b", 0); cierra()
