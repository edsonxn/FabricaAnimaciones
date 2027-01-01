import sys; sys.argv = ["x"]
from toma7 import S, V, D, C, BAJA, LLEGAN, BARRE, OTEA; from son import *
abre(S, "mus_des1", 8); ambiente("noche", -13, 0, C[10] + .2); ambiente("fogata", -9, BARRE + .15, C[13])
tema(0, C[7] - .02, 8, 1., (-3, -3), .3, .04)                       # la música se corta de golpe con el letrero
pone("mus_orgm1", 0); tema(BARRE + .3, C[12] - .05, 0, 1., (-4, -4), .15, .04)       # vuelve con la lumbre y se calla cuando nadie contesta
pasos(0, C[1], .30, -13, 1.); pon(.35, "lobo1", -22)
pasos(C[1], C[2], .36, -17, 1.); voz(1); pon(C[1] + .1, "papel", -14)
voz(2); pon(BAJA, "papel", -5, vel=1.1)
pasos(C[3], C[4], .40, -13, .85); voz(3)
for i, (a, cada, v) in enumerate(((C[4], .28, 1.), (C[5], .34, .85), (C[6], .15, 1.25))): pon(a - .06, "zum_c", -9, vel=1.1 + .1 * i); pasos(a, C[5 + i], cada, -10, v)
pon(C[5] + .15, "tf_suspiro", -12); pasos(C[7], LLEGAN, .15, -10, 1.25); pon(LLEGAN, "v_paso_d", -3, vel=.8); pon(LLEGAN + .06, "v_paso_b", -5, vel=.9)
voz(8); voz(9); pon(OTEA, "zum_c", -16, vel=1.2)
pon(BARRE, "zum_g", -3, vel=1.1); pon(BARRE + .26, "lanza_s", -12, dur=.5, sale=.2)
voz(11); pon(V[11], "poc1", -10, vel=.8)
pasos(C[12], C[13], .27, -9, .95); pon(C[12] + 1.5, "tf_suspiro", -16, vel=.9)
cierra()
