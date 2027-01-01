import sys; sys.argv = ["x"]
from toma5 import S, V, D, C, POC, POC2, HACHA, LENA, VOLTEA, SOPLA, ENTREGA, CAE, LLEGA; from son import *
abre(S, "mus_orgm1", .2); ambiente("amb1", -18, 0, C[23])
def ronca(a, b, k=0, u=.8):
    t = a
    while t < b - .25: pon(t + .05, "o_bosteza", -7 + k, vel=.62, dur=min(.42, b - t), entra=.08, sale=.12); pon(t + .47, "o_suspiro", -13 + k, vel=.8, dur=.25, sale=.1); t += u
def poc(t, k=0): pon(t - .16, "zum_m", -5 + k, vel=1.3); pon(t, "poc1", 3 + k); pon(t, "maza1", -4 + k, vel=1.2); pon(t + .03, "v_clanc_metal", -15 + k, vel=1.5)
def hacha(t, k=0): pon(t - .2, "zum_c", -9 + k, vel=1.1); pon(t, f"lena{1 + int(t * 7) % 3}", 1 + k); pon(t + .01, "maza2", -8 + k, vel=.8); pon(t + .4, "v_paso_b", -10 + k)
son_t = tema
son_t(C[0], C[3] - .02, 4, 1., (-5, -5), .1, .03)
ronca(C[0], C[1], 2, .7); pasos(C[1], C[1] + .62, .11, -6, 1.2); [pon(C[1] + .1 + .22 * i, "zum_c", -13, vel=1.2) for i in range(3)]; ronca(C[1] + .3, C[2], -6)
voz(2); poc(POC)                                                                              # la música se corta con el golpe
voz(4); pon(C[4] + .36, "zum_c", -9, vel=1.7, dur=.18); pon(C[4] + .72, "zum_c", -8, vel=2.0, dur=.18)
son_t(C[5], C[7] + .3, 22, 1., (-8, -8), .15, .5); voz(5); voz(6); voz(7)                      # …y en «Nadie la lee» se queda sin nada
for i, h in enumerate(HACHA): hacha(h, 2 if i < 2 else -7)
[pon(t, "v_paso_b", -3, vel=1.1 + .07 * i) for i, t in enumerate(LENA)]; pon(C[10] + .02, "zum_g", -9, vel=1.2)
son_t(C[8], C[14] - .1, 31, 1., (-3, -8), .03, .4); pasos(C[11], C[12], .36, -10, 1.0); voz(11); voz(12); voz(13); voz(14)
son_t(C[15], CAE - .04, 40, 1., (-2, -1), .05, .04)                                            # heroica: nace un garrote
[pon(C[15] + .13 * i, "papel", -5, vel=.8 + .2 * (i % 2), dur=.12) for i in range(5)]; [pon(C[16] + .09 * i, "papel", -6, vel=1.3 + .3 * (i % 2), dur=.08) for i in range(7)]
pon(SOPLA - .06, "o_suspiro", 0, vel=1.3); pon(SOPLA, "zum_g", -10, vel=1.6); pon(ENTREGA, "recoge", -2); pon(ENTREGA + .3, "mision_ya", -4)
pon(CAE, "zum_m", -7, vel=.7); pon(CAE + .3, "caida_c", 3); pon(CAE + .3, "maza1", -7, vel=.7); ronca(C[20] + .1, C[21], -8)
pasos(C[20], LLEGA, .11, -7, 1.2); voz(20); poc(POC2)
pon(C[22] + .1, "zum_g", -6, vel=.7); son_t(C[22] + .25, C[23], 2, 1., (0, 0), .08, .12); [pon(C[22] + .35 + .11 * i, f"o_viva{1 + i % 2}", -12 + (i % 3), vel=.9 + .05 * (i % 5), dur=.7, sale=.2) for i in range(8)]
cierra()
