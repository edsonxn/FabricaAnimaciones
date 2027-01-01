from toma2 import S, V, D, CLIC, HUYE, FRENA, SUSP, C; from son import *; import son
abre(S, "mus_seca3", .2); W = .2; ambiente("amb1", -18)
son.tema(0, HUYE + .15, W + 24, 1., (1, 2), .04, .5)                      # Durotar, solemne… y se desinfla cuando todos se van
son.tema(C[7] + .02, FRENA - .02, W + 4, 1.06, (1, 1), .03, .28)           # corren: vuelve; se corta con el frenón
son.tema(C[11] + .1, V[13] - .25, W + 33, .9, (-6, -5), .5, .4)            # a lo lejos
pon(0, "zum_g", -5, vel=.6); pon(.5, "zum_m", -8, vel=.6); pon(C[1] - .25, "zum_c", -8, vel=.8); pon(C[0] + 1.55, "o_viva2", -9, dur=.6, sale=.2)
pon(C[1] - .06, "zum_c", -7); pon(C[1] + .1, "o_bosteza", -8, dur=.75, vel=1.15, sale=.1); pon(C[2] - .2, "o_ataque1", -7, dur=.3, vel=.8)
for i, c_ in enumerate(CLIC): pon(C[2 + i], "mision_abre", -5, dur=.3, sale=.05); pon(c_, "ui_boton", 0); pon(c_ + .02, "mision_va", -3, dur=.7, sale=.3)
for i in range(6): pon(HUYE + .035 * i + .04, "v_paso_" + "abcd"[i % 4], -4, vel=1.1 + .07 * i)
pon(HUYE + .06, "huye", -7); pon(HUYE + .1, "zum_g", -4, vel=1.1); pasos(HUYE + .2, C[6] + .5, .07, -10, 1.7)
pon(C[6] + .5, "v_paso_a", -19, vel=1.5); pon(SUSP, "o_suspiro", -3, vel=.85)
pasos(C[7], FRENA - .03, .10, -6, 1.3); pasos(C[7] + .05, FRENA, .13, -9, 1.0); [pon(t, "v_clanc_chico", -16, vel=1 + .1 * (i % 3)) for i, t in enumerate(np.arange(C[7] + .1, FRENA, .31))]
voz(8); voz(9); pon(V[9] + D[9] + .02, "ojos1", -10, dur=.3)
pon(FRENA - .12, "patina1", -5, dur=.45); [pon(FRENA + .055 * i, ("punio_g1", "v_clanc_metal", "punio_g2", "v_clanc1", "punio_g3", "v_clanc2")[i], -4 - (i % 2) * 2, vel=.9 + .05 * i) for i in range(1, 6)]; pon(FRENA + .1, "o_herida1", -7, dur=.4); pon(FRENA + .22, "t_ataque1", -9, dur=.35)
pon(C[11] + .33, "zum_c", -9, vel=.8); pon(C[12] + .1, "papel", -6)
import scipy.signal as _s; pon(C[12] + .25, "t_hola1", -11, vel=.8, baja=900, dur=.55); pon(C[12] + .85, "t_hola2", -12, vel=.85, baja=900, dur=.6)          # murmullo de trol
voz(13); pon(V[14] - .36, "o_suspiro", -14, dur=.35); voz(14); cierra()
