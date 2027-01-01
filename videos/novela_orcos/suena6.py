import sys; sys.argv = ["x"]
from toma6 import S, V, D, C, GOLPES, BRILLA, DADO, VOLTEAN, FLEXIONA, TOMA_, PALPA, GORRO, PONE; from son import *
abre(S, "mus_orgm2", .2); ambiente("amb2", -18, 0, C[21])
tema(C[0], BRILLA - .05, 8, 1., (-6, -6), .05, .05)
for i, h in enumerate(GOLPES): pon(h - .1, "zum_m", -9, vel=1.4); pon(h, ("maza1", "poc1", "maza2")[i], 0); pon(h + .05, f"o_ataque{1 + i}", -9)
pon(GOLPES[0] + .02, "imp_kill03", -9, dur=.5, sale=.1); pon(C[1] - .04, "caida_a", -3); pon(C[1] + .32, "caida_c", 0)
pon(BRILLA - .05, "botin", 1); pon(BRILLA, "nivel2", -10, dur=1.6, sale=.6)
tema(BRILLA, DADO - .02, 20, 1., (-5, -4), .1, .03); pon(C[3] + .1, "o_salto", -30); voz(3)                      # la música se corta con el dado
pon(DADO, "ui_boton", 2); [pon(DADO + d, "moneda", -8 - 2 * i, vel=1.5, dur=.12) for i, d in enumerate((.02, .09, .15))]; pon(DADO + .22, "poc1", -5)
pon(C[5] + .3, "tf_suspiro", -2); [pon(VOLTEAN + .07 * i, "zum_c", -9, vel=1.3 + .1 * i) for i in range(4)]
pon(FLEXIONA - .1, "zum_g", -5, vel=1.2); pon(FLEXIONA + .06, "maza1", -5, vel=.8); pon(FLEXIONA + .08, "o_carga1", -5, dur=.9, sale=.3)
voz(8); voz(9); voz(10); voz(11); pon(C[11] + .25, "o_bosteza", -20, vel=.8, dur=.5, sale=.2)
tema(C[12], C[15], 34, 1., (-5, -4), .02, .06)
for i, h in enumerate(TOMA_): pon(h - .14, "zum_m", -8, vel=1.3 + .15 * i); pon(h, "recoge", 0, vel=1 + .1 * i); pon(h, "ui_boton", -3); pon(h + .06, "moneda", -10, vel=1.5, dur=.14)
voz(12); voz(13); voz(14)
[pon(t, "v_paso_b", -4 - i, vel=1.3) for i, t in enumerate(PALPA)]; pon(PALPA[2] + .1, "tf_suspiro", -6, vel=1.15)
voz(16); pon(V[16], "ui_boton", -3); pon(V[16] + .02, "agua_c", -9, dur=.5, sale=.2)
pon(GORRO, "botin", 1); pon(GORRO + .05, "nivel2", -11, dur=1.0, sale=.4); tema(C[17], PONE, 20, 1., (-5, -5), .05, .03)
pon(PONE, "caida_b", -6, vel=1.4); pon(PONE, "poc1", -9); voz(19)
tema(C[20], C[21], 2, 1., (-4, -4), .12, .12); voz(20)
cierra()
